#!/usr/bin/env python3
"""Orquestador de la Oleada 2 (capa territorial IRPF): Planner -> Coder + Oracle.

La Oleada 2 no se puede lanzar con el patrón de la Oleada 1. Allí el backlog era una lista
cerrada de 20 tickets escritos a mano; aquí el backlog **lo produce el Planner leyendo cada
norma autonómica fijada** en `sources/ccaa/2026/<ccaa>/`, y cada ticket lo implementan en
paralelo dos agentes que no se ven entre sí:

1. **Planner** (`prompt-planner <ccaa>`). Lee la norma fijada de esa comunidad en
   `sources/ccaa/2026/<ccaa>/` (ruta y huella de `sources/MANIFEST.json`) y escribe el
   fragmento `docs/wave2_backlog/<ccaa>.json` con: los `scopes` y la **`catala-metadata`
   congelada** (el texto exacto de las declaraciones, con su SHA-256), los umbrales de
   frontera, las `edge_classes` con `edge_classes_strict: true`, los `test_files` del Coder y
   del Oracle y la partición en tickets de **≤3 artículos** sobre un bloque homogéneo. No
   escribe Catala.
2. **Coder** (`prompt-coder <ticket_id>`). Recibe la spec congelada y el texto fijado; escribe
   su `.catala_en.md` y su `test_file`. Corre `clerk typecheck` global y **solo los tests de su
   módulo**, y cierra con `docs/ticket_reports/<ticket_id>__coder.json`.
3. **Oracle** (`prompt-oracle <ticket_id>`). **No ve el código del Coder.** Recibe la spec
   congelada, el texto fijado y la ruta de su propio fichero de tests; escribe
   `test_<mod>_oracle.catala_en.md` (fronteras `0`, `u-0.01`, `u`, `u+0.01` y las clases de
   entrada declaradas) y cierra con `<ticket_id>__oracle.json`.

El orquestador **exige la `catala-metadata` congelada antes de lanzar** al Coder y al Oracle:
sin ella los dos escribirían contra dos lecturas distintas de la norma. `verify-scope` cierra
el contrato de archivos por rol y es la puerta de la auditoría *streaming* por rama.

Uso:
    python3 scripts/orchestrate_wave2.py list [--ccaa galicia]
    python3 scripts/orchestrate_wave2.py prompt-planner <ccaa>
    python3 scripts/orchestrate_wave2.py prompt-coder <ticket_id>
    python3 scripts/orchestrate_wave2.py prompt-oracle <ticket_id>
    python3 scripts/orchestrate_wave2.py verify-scope <ticket_id|ccaa> --role planner|coder|oracle

Código de salida: 1 si el ticket no existe, si falta la congelación o si el worktree tocó
archivos fuera del contrato del rol.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# El backlog de la Oleada 2 vive en `docs/wave2_backlog/<ccaa>.json` (un fragmento por comunidad,
# el que escribe el Planner) y en `docs/WAVE2_BACKLOG.json` (la fusión que mantiene el Integrador y
# que leen `check_repo.py` y `check_boundaries.py`).

# Las 15 comunidades de régimen común de `docs/GLOSSARY.md` (§ CommonRegimeAutonomousCommunity),
# con el slug con el que se nombran las carpetas de `sources/ccaa/2026/`. Las 4 forales y las 2
# ciudades con Estatuto no entran en la Oleada 2A/2B.
COMMON_REGIME_CCAA = {
    "andalucia": "Andalusia",
    "aragon": "Aragon",
    "asturias": "Asturias",
    "illes_balears": "BalearicIslands",
    "canarias": "CanaryIslands",
    "cantabria": "Cantabria",
    "castilla_y_leon": "CastileAndLeon",
    "castilla_la_mancha": "CastileLaMancha",
    "cataluna": "Catalonia",
    "extremadura": "Extremadura",
    "galicia": "Galicia",
    "la_rioja": "LaRioja",
    "madrid": "Madrid",
    "murcia": "Murcia",
    "comunitat_valenciana": "ValencianCommunity",
}

ROLES = ("planner", "coder", "oracle")

# Máximo de artículos por ticket (`docs/PLAN.md` §3.B: 1 a 3 artículos relacionados).
MAX_ARTICLES_PER_TICKET = 3


# --------------------------------------------------------------------------------------------
# Carga y validación del backlog
# --------------------------------------------------------------------------------------------


def backlog_paths(root: Path = ROOT) -> list[Path]:
    """El backlog agregado de la Oleada 2 y sus fragmentos por CCAA, en orden estable."""
    paths: list[Path] = []
    aggregated = root / "docs" / "WAVE2_BACKLOG.json"
    if aggregated.is_file():
        paths.append(aggregated)
    fragments = root / "docs" / "wave2_backlog"
    if fragments.is_dir():
        paths.extend(sorted(fragments.glob("*.json")))
    return paths


def load_manifest(root: Path = ROOT) -> dict[str, dict]:
    """Entradas de `sources/MANIFEST.json` indexadas por `id`."""
    manifest = root / "sources" / "MANIFEST.json"
    if not manifest.is_file():
        return {}
    data = json.loads(manifest.read_text(encoding="utf-8"))
    return {norm["id"]: norm for norm in data.get("norms", []) if norm.get("id")}


def norm_for_ccaa(root: Path, ccaa: str) -> dict | None:
    """Norma fijada de una comunidad: la entrada del MANIFEST con su `ccaa`."""
    for norm in load_manifest(root).values():
        if norm.get("ccaa") == ccaa:
            return norm
    return None


def wrap_backlog(data: dict, path: str) -> dict:
    """Forma cargada de un fragmento: ruta, `ccaa`, `freeze` normalizado y sus tickets."""
    return {
        "path": path,
        "ccaa": data.get("ccaa"),
        "freeze": data.get("planner_freeze") or {},
        "tickets": [ticket for ticket in data.get("tickets") or [] if isinstance(ticket, dict)],
    }


def load_wave2(root: Path = ROOT) -> list[dict]:
    """Backlogs de la Oleada 2 ya cargados, en orden estable de ruta."""
    loaded: list[dict] = []
    for path in backlog_paths(root):
        data = json.loads(path.read_text(encoding="utf-8"))
        loaded.append(wrap_backlog(data, path.relative_to(root).as_posix()))
    return loaded


def find_ticket(root: Path = ROOT, ticket_id: str = "") -> tuple[dict, dict] | None:
    """(ticket, backlog que lo declara) o None. El ticket hereda el `freeze` de su backlog."""
    for backlog in load_wave2(root):
        for ticket in backlog["tickets"]:
            if isinstance(ticket, dict) and str(ticket.get("id")) == ticket_id:
                return ticket, backlog
    return None


def catala_metadata_of(ticket: dict, backlog: dict) -> str:
    """La `catala-metadata` congelada del ticket; si no tiene propia, la del backlog."""
    text = ticket.get("catala_metadata") or backlog.get("freeze", {}).get("catala_metadata") or ""
    return text if isinstance(text, str) else ""


def digest(text: str) -> str:
    """SHA-256 del texto congelado, con la misma forma en el backlog y en la comprobación."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def freeze_problems(ticket: dict, backlog: dict) -> list[str]:
    """Lo que falta para poder lanzar Coder y Oracle sobre este ticket.

    La regla es la del contrato: sin `catala-metadata` congelada por el Planner **y** con su
    huella correcta, el Coder y el Oracle leerían la norma por su cuenta y producirían dos
    modelos distintos del mismo artículo.
    """
    problems: list[str] = []
    text = catala_metadata_of(ticket, backlog)
    if not text.strip():
        problems.append(
            "el Planner no ha congelado la `catala-metadata` (falta `planner_freeze.catala_metadata` "
            "en el backlog o `catala_metadata` en el ticket)"
        )
        return problems

    declared = ticket.get("catala_metadata_sha256") or backlog.get("freeze", {}).get(
        "catala_metadata_sha256"
    )
    if not declared:
        problems.append("la `catala-metadata` congelada no lleva su `catala_metadata_sha256`")
    elif str(declared) != digest(text):
        problems.append(
            "el `catala_metadata_sha256` declarado no coincide con la huella del texto congelado "
            "(la spec se editó después de congelarla): vuelve a congelarla con el Planner"
        )

    articles = ticket.get("articles") or []
    if not isinstance(articles, list) or not articles:
        problems.append("el ticket no declara `articles`")
    elif len(articles) > MAX_ARTICLES_PER_TICKET:
        problems.append(
            f"el ticket cubre {len(articles)} artículos y el máximo es {MAX_ARTICLES_PER_TICKET} "
            "(docs/PLAN.md §3.B)"
        )
    if not ticket.get("edge_classes_strict"):
        problems.append("el ticket no declara `edge_classes_strict: true` (estándar de la Oleada 2)")
    if not ticket.get("oracle_test_file"):
        problems.append("el ticket no declara `oracle_test_file`: el Oracle no tendría dónde escribir")
    return problems


def require_frozen(ticket: dict, backlog: dict, *, role: str) -> list[str]:
    """Problemas de congelación, con el rol que los sufre delante para que el mensaje sea útil."""
    return [f"[{role}] {problem}" for problem in freeze_problems(ticket, backlog)]


# --------------------------------------------------------------------------------------------
# Contrato de archivos por rol
# --------------------------------------------------------------------------------------------


def report_path(ticket_id: str, role: str) -> str:
    """Cierre JSON obligatorio del rol (`docs/ticket_reports/README.md`)."""
    return f"docs/ticket_reports/{ticket_id}__{role}.json"


def allowed_files(ticket: dict, backlog: dict, role: str) -> list[str]:
    """Archivos que el rol puede crear o editar. Cualquier otro cambio lo rechaza la puerta."""
    if role == "planner":
        return [backlog["path"]]
    if role == "coder":
        allowed = [str(ticket.get("target_file") or ""), str(ticket.get("test_file") or "")]
        # El prompt del Coder le pide proponer los términos nuevos en su fichero de glosario.
        return [path for path in allowed if path] + [
            report_path(str(ticket["id"]), "coder"),
            f"docs/glossary_proposals/{ticket['id']}.md",
        ]
    if role == "oracle":
        # El Oracle no escribe ni el módulo ni los tests del Coder: solo su propio fichero (y su
        # cierre). Si el prefijo del módulo aparece aquí, el Oracle podría ver la implementación.
        allowed = [str(ticket.get("oracle_test_file") or "")]
        return [path for path in allowed if path] + [report_path(str(ticket["id"]), "oracle")]
    return []


def forbidden_changes(changed: list[str], allowed: list[str]) -> list[str]:
    """Los cambios que caen fuera del contrato, ordenados."""
    def is_allowed(path: str) -> bool:
        return any(path == entry or (entry.endswith("/") and path.startswith(entry)) for entry in allowed)

    return sorted(path for path in changed if not is_allowed(path))


def changed_files(root: Path, base: str) -> list[str]:
    """Archivos cambiados desde `base` según git, incluidos los no rastreados."""
    out = subprocess.check_output(
        ["git", "diff", "--name-only", f"{base}...HEAD"], text=True, cwd=root
    )
    dirty = subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=all"], text=True, cwd=root
    )
    changed = {line.strip() for line in out.splitlines() if line.strip()}
    changed |= {line[3:].strip() for line in dirty.splitlines() if line.strip()}
    return sorted(changed)


# --------------------------------------------------------------------------------------------
# Prompts
# --------------------------------------------------------------------------------------------


def norm_references(root: Path, ccaa: str) -> tuple[str, str]:
    """(ruta fijada de la norma, id del MANIFEST) de una comunidad, o ("", "") si no está."""
    norm = norm_for_ccaa(root, ccaa)
    if norm is None:
        return "", ""
    return f"{norm['local_path']} ({norm['boe_id']}, commit {norm['commit']})", str(norm["id"])


def build_planner_prompt(root: Path, ccaa: str) -> str:
    norm_line, norm_id = norm_references(root, ccaa)
    identifier = COMMON_REGIME_CCAA.get(ccaa, "?")
    return f"""Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Legal Planner**.
Comunidad autónoma: `{ccaa}` (valor de `CommonRegimeAutonomousCommunity`: `{identifier}`).

Lee ANTES de escribir nada, enteros: `AGENTS.md` (§2 y §5 de Oleada 2), `docs/PLAN.md` (§3.B y
§3.E), `docs/ADR/003-convenciones-de-modelado.md`, `docs/GLOSSARY.md`, `docs/CATALA_1X_SPEC.md`
y `sources/README.md`.

Texto legal fijado de esta comunidad (el único admisible):
- `{norm_line}`
- Entrada del MANIFEST: `{norm_id}` (no inventes rutas ni cifras de otra norma).

Tu entrega es UN fichero: `docs/wave2_backlog/{ccaa}.json`. No escribes Catala ni tocas `src/`.

## Qué tiene que llevar el fragmento

1. `ccaa: "{ccaa}"`, `wave: 2` y `source_norm: "{norm_id}"`.
2. `planner_freeze` con la **`catala-metadata` congelada**: el texto exacto de los bloques
   ```catala-metadata``` de todos los módulos de la comunidad (declaración de `scope` con sus
   `input`, `internal`, `output` y sub-`scope`, y los tipos compartidos), y su
   `catala_metadata_sha256` (SHA-256 del texto, sin normalizar). Congelarla es el paso que
   desbloquea al Coder y al Oracle: `prompt-coder`/`prompt-oracle` se niegan a arrancar sin ella.
3. `tickets`: lista de tickets atómicos, cada uno con
   - `id` (`W2-<CCAA>-NN`), `module_name` (nomenclatura de `docs/GLOSSARY.md`), `ccaa`;
   - `articles`: **1 a 3 artículos relacionados** de un bloque homogéneo (escala autonómica,
     mínimo autonómico o un bloque de deducciones con la misma estructura). Prohibido meter 10
     artículos heterogéneos en un ticket;
   - `target_file` (`src/ccaa/2026/{ccaa}/<modulo>.catala_en.md`) y el par de tests
     `test_file` (Coder) y `oracle_test_file` (Oracle, `<modulo>_oracle`), ambos en
     `src/ccaa/tests/`;
   - `scopes` con sus entradas y salidas, tomados de la `catala-metadata` congelada;
   - `boundary_thresholds`: los umbrales en dinero del texto literal (`"$0"`, `"$12,450.00"`, …)
     y los umbrales de edad o porcentaje tal como los escribe el BOE. Solo son umbrales los
     **límites con los que se compara una entrada** (base, renta, importe pagado): esos llevan
     `u-0.01`, `u` y `u+0.01`. Una **cuantía fija** que el scope devuelve (p. ej. el mínimo de
     5.956,65 €) no es un umbral: va en `fixed_amounts`, no en `boundary_thresholds`;
   - `edge_classes`: las clases de `scripts/check_boundaries.py`
     (`negative_money`, `zero_divisor`, `empty_and_singleton_list`, `boundary_dates`) más
     `zero_divisor_fields` si esta comunidad divide por meses, días, períodos o miembros con un
     nombre propio;
   - `edge_classes_strict: true` (obligatorio en la Oleada 2);
   - `produces` / `consumes` con el mismo formato que `docs/WAVE1_BACKLOG.json`: la cuota
     autonómica que consume la base liquidable general y la del ahorro de la Oleada 1
     (`Tax_bases_integration`, `Tax_base_reductions`) y lo que publica el módulo nuevo.

## Trampas de esta oleada (léelas antes de fijar umbrales)

- **Notas «Téngase en cuenta» con redacción 2027.** Cataluña y la Comunitat Valenciana traen en
  las notas de consolidación la redacción con efectos posteriores a 2026. Transcribe **solo** la
  redacción vigente del ejercicio 2026: lo que solo aparece en una nota «Téngase en cuenta» con
  efectos 1 de enero de 2027 se excluye y se anota en el fragmento (`excluded_2027_notes`).
- **Castilla-La Mancha**: la Ley 9/2008 de deducciones autonómicas **no está** en legalize-es y
  no está fijada en `sources/`. No la cites: el ticket de esa comunidad solo puede cubrir lo que
  exista en la norma fijada, y la deducción que falte se documenta como deuda (`open_doubts`).
- **Texto literal.** Todo párrafo legal que se copie a un módulo tiene que existir byte a byte en
  `{norm_id}`; `scripts/check_legal_text.py` lo comprueba contra `sources/`.
- **Redondeo (ADR 003 §3.d).** Ninguna magnitud compuesta de varias operaciones se redondea dos
  veces: se arrastra en `decimal` y se convierte a `money` una sola vez. La escala autonómica se
  modela con `Fiscal_math.ProgressiveScale`, sin reimplementar la aritmética.

## Cierre

- Escribe `docs/wave2_backlog/{ccaa}.json` y nada más (lo comprueba
  `python3 scripts/orchestrate_wave2.py verify-scope {ccaa} --role planner`).
- Antes de terminar: `python3 scripts/check_boundaries.py` y `python3 scripts/check_repo.py` en
  verde, y `python3 scripts/orchestrate_wave2.py list --ccaa {ccaa}` listando tus tickets con su
  congelación.
- Informe final: tickets y artículos de cada uno, umbrales extraídos, clases de entrada, notas
  2027 excluidas y dudas abiertas (con `needs_adr` cuando la duda pida un ADR)."""


def build_coder_prompt(root: Path, ticket: dict, backlog: dict) -> str:
    ticket_id = str(ticket["id"])
    ccaa = str(ticket.get("ccaa") or backlog.get("ccaa") or "")
    norm_line, _norm_id = norm_references(root, ccaa)
    metadata = catala_metadata_of(ticket, backlog).strip()
    scopes = "\n".join(f"- {scope}" for scope in ticket.get("scopes") or []) or "- (los de la spec)"
    thresholds = ", ".join(str(t) for t in ticket.get("boundary_thresholds") or []) or "(no aplica)"
    articles = ", ".join(str(a) for a in ticket.get("articles") or [])
    return f"""Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `{ticket_id}` — comunidad `{ccaa}` — artículos: {articles}.

Lee ANTES de escribir nada, enteros: `AGENTS.md` (§2, §3 y §5), `docs/CATALA_1X_SPEC.md`,
`docs/GLOSSARY.md`, `docs/ADR/003-convenciones-de-modelado.md` y `sources/README.md`.

Texto legal fijado: `{norm_line}`. Copia el texto del BOE **literalmente**; prohibido resumir o
parafrasear (`scripts/check_legal_text.py` compara párrafo a párrafo contra `sources/`).

## Spec congelada por el Planner (no la cambies)

Esta es la `catala-metadata` congelada del ticket, con su huella
`{ticket.get('catala_metadata_sha256') or backlog.get('freeze', {}).get('catala_metadata_sha256')}`.
Si crees que está mal, **no la edites**: cierra el ticket con la duda en `open_doubts`.
Tu módulo ya existe como esqueleto en `main`, con la interfaz pública de esta spec. Si el
esqueleto lleva líneas de sub-scope comentadas (`# [sub-scope de la spec congelada; …]`), sustituye
su bloque `catala-metadata` por la spec de aquí **completa y sin cambios** al escribir el bloque
`catala` que define las entradas de esos sub-scopes.

```catala-metadata
{metadata}
```

Scopes obligatorios:
{scopes}

Umbrales de frontera del backlog (los válidos son los del texto legal; cada umbral `u` lleva tests
en `u-0.01`, `u` y `u+0.01`, y `$0` en `$0` y `$0.01`): {thresholds}

## Archivos que puedes crear o editar

- `{ticket.get('target_file')}` (tu módulo)
- `{ticket.get('test_file')}` (tus tests de frontera)
- `{report_path(ticket_id, 'coder')}` (cierre JSON)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`{ticket.get('oracle_test_file')}`): sus casos son ciegos y verlos invalida la auditoría.

## Reglas del contrato

- `label`/`exception` para las excepciones legales; prohibido `not cond_B` para silenciar un
  `Conflict` (`AGENTS.md` §1.2). Las condiciones `not` que sean literales del BOE se justifican en
  el comentario del módulo.
- Nombres: los de la spec congelada y `docs/GLOSSARY.md`; un término nuevo se propone en
  `docs/glossary_proposals/{ticket_id}.md`.
- Redondeo único (ADR 003 §3.d): la cadena se calcula en `decimal` y se convierte a `money` una
  sola vez; nunca dos productos o divisiones encadenados sobre `money`.
- Todo dato que la norma no define entra como `input` documentado; prohibido inventar cifras.

## Comprobaciones antes de cerrar (todo en verde)

1. `LD_LIBRARY_PATH= nix develop --command bash -euo pipefail -c 'clerk typecheck'` — global: el
   typecheck es del proyecto entero, no de tu módulo.
2. `LD_LIBRARY_PATH= nix develop --command bash -euo pipefail -c 'clerk test'` **solo de tu
   módulo**: los tests de los demás módulos son de sus tickets y no bloquean tu entrega.
3. `python3 scripts/check_repo.py --skip-symbol-index --skip-wave2-closures` (el índice y la puerta de cierres los completa el Integrador al fusionar, cuando ya existe el Oracle) y `python3 scripts/check_contracts.py`.
4. `python3 scripts/orchestrate_wave2.py verify-scope {ticket_id} --role coder`.

## Cierre JSON obligatorio

Escribe `{report_path(ticket_id, 'coder')}` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.
Commits en español en la rama del worktree; sin push ni PR."""


def build_oracle_prompt(root: Path, ticket: dict, backlog: dict) -> str:
    ticket_id = str(ticket["id"])
    ccaa = str(ticket.get("ccaa") or backlog.get("ccaa") or "")
    norm_line, _norm_id = norm_references(root, ccaa)
    metadata = catala_metadata_of(ticket, backlog).strip()
    articles = ", ".join(str(a) for a in ticket.get("articles") or [])
    thresholds = ", ".join(str(t) for t in ticket.get("boundary_thresholds") or []) or "(no aplica)"
    edges = ", ".join(str(e) for e in ticket.get("edge_classes") or []) or "(no declaradas)"
    return f"""Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Test & Oracle**.
Ticket `{ticket_id}` — comunidad `{ccaa}` — artículos: {articles} — módulo `{ticket.get('module_name')}`.

Eres el Oracle ciego de este ticket. **No leas ni abras el módulo del Coder ni sus tests**: no
forman parte de tu material y no se te dan sus rutas a propósito. Tu valor es que tus casos se
deduzcan del texto legal y de la spec, no de la implementación: si un caso falla, el hallazgo es
que el módulo o la spec están mal, y se escala con el cierre JSON.

Material que sí tienes:

1. El texto legal fijado: `{norm_line}`. Léelo entero en la parte de tus artículos.
2. La spec congelada por el Planner (huella
   `{ticket.get('catala_metadata_sha256') or backlog.get('freeze', {}).get('catala_metadata_sha256')}`):

```catala-metadata
{metadata}
```

3. Tu fichero de tests: `{ticket.get('oracle_test_file')}`.

## Qué escribes

Un fichero `.catala_en.md` de tests con escenarios `#[test]` independientes y valores esperados
**deducidos del texto legal a mano** (no de una ejecución). Cubre, como mínimo:

- Las fronteras de cada umbral declarado: `u-0.01`, `u` y `u+0.01` de cada importe y el valor
  exacto de los umbrales en años o porcentajes. Umbrales del backlog: {thresholds}.
- Las clases de entrada declaradas: {edges}. Cada clase necesita su evidencia: un importe
  negativo literal, un divisor a `$0`/`0`, una lista vacía y otra de un solo elemento, y una fecha
  de fin de mes o un 29 de febrero bisiesto.
- Los tramos de la escala autonómica en sus límites (el límite pertenece al tramo inferior,
  ADR 003 §1.2) y la coherencia de la columna «cuota íntegra» del cuadro del BOE.
- La cadena de excepciones: cada `label` que el texto haga prevalecer sobre otro.

## Comprobaciones y cierre

1. `LD_LIBRARY_PATH= nix develop --command bash -euo pipefail -c 'clerk typecheck'`.
2. **Tu puerta es `clerk typecheck` en verde**, que prueba que tus tests encajan con la
   `catala-metadata` congelada. NO ejecutes `clerk test` como criterio de entrega: trabajas en
   paralelo al Coder sobre un esqueleto sin lógica y tus aserciones fallarían por construcción.
   El cruce de tus tests contra la implementación lo hace la auditoría *streaming* al juntar las
   dos ramas.
3. `python3 scripts/orchestrate_wave2.py verify-scope {ticket_id} --role oracle`: solo puedes
   haber tocado `{ticket.get('oracle_test_file')}` y `{report_path(ticket_id, 'oracle')}`.
4. Escribe `{report_path(ticket_id, 'oracle')}` con `docs/ticket_reports/schema.json`, con
   `open_doubts` para cada discrepancia entre la spec congelada y el texto legal (severidad
   `alta` y `needs_adr: true` si la spec contradice el BOE).

**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.
Commits en español en la rama del worktree; sin push ni PR. En el informe, di qué casos escribiste,
con el cálculo a mano de cada valor esperado desde el BOE, para que la auditoría *streaming* los
cruce con la implementación."""


# --------------------------------------------------------------------------------------------
# Comandos
# --------------------------------------------------------------------------------------------


def cmd_list(args: argparse.Namespace) -> int:
    backlogs = load_wave2(args.root)
    if not backlogs:
        print(
            "No hay backlog de Oleada 2: el Planner aún no ha escrito ningún "
            "docs/wave2_backlog/<ccaa>.json",
            file=sys.stderr,
        )
        return 1
    total = 0
    for backlog in backlogs:
        if args.ccaa and backlog.get("ccaa") != args.ccaa:
            continue
        for ticket in backlog["tickets"]:
            if not isinstance(ticket, dict):
                continue
            total += 1
            problems = freeze_problems(ticket, backlog)
            state = "congelada" if not problems else f"PENDIENTE ({len(problems)})"
            articles = ", ".join(str(a) for a in ticket.get("articles") or []) or "-"
            print(
                f"{ticket.get('id')} | {backlog.get('ccaa')} | {ticket.get('module_name')} | "
                f"{articles} | {state}"
            )
    if not total:
        print(f"Sin tickets para la comunidad '{args.ccaa}'", file=sys.stderr)
        return 1
    return 0


def cmd_prompt_planner(args: argparse.Namespace) -> int:
    ccaa = args.ccaa
    if ccaa not in COMMON_REGIME_CCAA:
        print(
            f"Comunidad desconocida: '{ccaa}'. Las 15 de régimen común son: "
            + ", ".join(sorted(COMMON_REGIME_CCAA)),
            file=sys.stderr,
        )
        return 1
    if norm_for_ccaa(args.root, ccaa) is None:
        print(
            f"No hay norma fijada para '{ccaa}' en sources/MANIFEST.json: "
            "fija la ley autonómica antes de lanzar al Planner",
            file=sys.stderr,
        )
        return 1
    print(build_planner_prompt(args.root, ccaa))
    return 0


def _resolve(args: argparse.Namespace, *, role: str) -> tuple[dict, dict] | None:
    """Ticket y backlog del argumento, con la congelación exigida delante."""
    found = find_ticket(args.root, args.ticket_id)
    if found is None:
        print(
            f"Ticket no encontrado en la Oleada 2: {args.ticket_id}. "
            "El Planner tiene que escribirlo en docs/wave2_backlog/<ccaa>.json",
            file=sys.stderr,
        )
        return None
    ticket, backlog = found
    problems = require_frozen(ticket, backlog, role=role)
    if problems:
        print(
            f"ERROR [{args.ticket_id}]: no se puede lanzar el rol '{role}' sin la spec congelada:",
            file=sys.stderr,
        )
        for problem in problems:
            print(f"  - {problem}", file=sys.stderr)
        return None
    return ticket, backlog


def cmd_prompt_coder(args: argparse.Namespace) -> int:
    resolved = _resolve(args, role="coder")
    if resolved is None:
        return 1
    ticket, backlog = resolved
    print(build_coder_prompt(args.root, ticket, backlog))
    return 0


def cmd_prompt_oracle(args: argparse.Namespace) -> int:
    resolved = _resolve(args, role="oracle")
    if resolved is None:
        return 1
    ticket, backlog = resolved
    print(build_oracle_prompt(args.root, ticket, backlog))
    return 0


def cmd_verify_scope(args: argparse.Namespace) -> int:
    role = args.role
    if role not in ROLES:
        print(f"Rol desconocido: '{role}'. Roles: {', '.join(ROLES)}", file=sys.stderr)
        return 1

    if role == "planner" and args.ticket_id in COMMON_REGIME_CCAA:
        ccaa = args.ticket_id
        # El Planner escribe el fragmento de su comunidad; el backlog agregado puede
        # regenerarse al fusionarlos, así que también cuenta como suyo.
        backlogs = [backlog for backlog in load_wave2(args.root) if backlog.get("ccaa") == ccaa]
        if not backlogs:
            print(
                f"No hay fragmento para la comunidad '{ccaa}': "
                f"el Planner debe escribir docs/wave2_backlog/{ccaa}.json",
                file=sys.stderr,
            )
            return 1
        allowed = [backlog["path"] for backlog in backlogs]
        label = ccaa
    else:
        found = find_ticket(args.root, args.ticket_id)
        if found is None:
            print(f"Ticket no encontrado en la Oleada 2: {args.ticket_id}", file=sys.stderr)
            return 1
        ticket, backlog = found
        allowed = allowed_files(ticket, backlog, role)
        if not allowed:
            print(
                f"ERROR [{args.ticket_id}]: el backlog no declara los ficheros del rol '{role}'",
                file=sys.stderr,
            )
            return 1
        label = str(ticket["id"])

    changed = changed_files(args.root, args.base)
    forbidden = forbidden_changes(changed, allowed)
    if forbidden:
        print(
            f"ERROR [{label}] rol '{role}': el agente tocó archivos fuera de su contrato:",
            file=sys.stderr,
        )
        for path in forbidden:
            print(f"  - {path}", file=sys.stderr)
        return 1
    print(f"OK [{label}] rol '{role}': cambios acotados a {allowed}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Orquestador de la Oleada 2 de Quod")
    parser.add_argument(
        "--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="Lista los tickets de la Oleada 2 y su estado de congelación")
    p_list.add_argument("--ccaa", help="Filtrar por comunidad (slug de sources/ccaa/2026/)")
    p_list.set_defaults(func=cmd_list)

    p_planner = sub.add_parser(
        "prompt-planner", help="Prompt del Planner: lee la norma fijada y escribe el fragmento con la spec congelada"
    )
    p_planner.add_argument("ccaa", help="Slug de la comunidad (p. ej. galicia)")
    p_planner.set_defaults(func=cmd_prompt_planner)

    p_coder = sub.add_parser("prompt-coder", help="Prompt del Coder de un ticket con la spec congelada")
    p_coder.add_argument("ticket_id", help="Ticket del fragmento (p. ej. W2-GA-01)")
    p_coder.set_defaults(func=cmd_prompt_coder)

    p_oracle = sub.add_parser("prompt-oracle", help="Prompt del Oracle ciego de un ticket")
    p_oracle.add_argument("ticket_id", help="Ticket del fragmento (p. ej. W2-GA-01)")
    p_oracle.set_defaults(func=cmd_prompt_oracle)

    p_verify = sub.add_parser("verify-scope", help="Verifica que el rol solo tocó sus archivos")
    p_verify.add_argument("ticket_id", help="Ticket del fragmento, o el slug de la CCAA para el Planner")
    p_verify.add_argument("--role", required=True, choices=ROLES, help="Rol que se verifica")
    p_verify.add_argument("--base", default="main", help="Rama o commit base del worktree (por defecto main)")
    p_verify.set_defaults(func=cmd_verify_scope)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
