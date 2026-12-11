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
   del Oracle y la partición en tickets de **≤3 artículos** sobre un bloque homogéneo, y las
   relaciones entre deducciones que ningún ticket ve por separado (`incompatibilities` y
   `global_caps`, obligatorias aunque estén vacías: `docs/wave2_backlog/schema.json`). No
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

Los prompts del Coder y del Oracle no mandan leer siete documentos enteros (2.978 líneas): llevan
incrustado el **extracto exacto del BOE** que el ticket tiene fijado en `source_lines`
(`extract_boe_excerpts`, con techo de 450 líneas y las redacciones de 2027 solo citadas como
excluidas), una **chuleta de 20 líneas** con las reglas duras de Catala 1.3.2 y de los ADR, y solo los
**apartados de ADR** que nombran el ticket o su comunidad y sus artículos (`relevant_adr_excerpts`).
La lista completa de ADR sigue en el prompt como consulta si surge una duda.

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
import re
import subprocess
import sys
import textwrap
import unicodedata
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

# Trampas de lectura por comunidad, copiadas de `sources/README.md` (§ «Riesgos por comunidad para
# el Planner» y «Desviaciones respecto de los identificadores del backlog»). El prompt del Planner
# emite **solo** las de su comunidad: una trampa de otra comunidad no es información, es ruido que
# el Planner acaba aplicando donde no toca.
PLANNER_TRAPS: dict[str, tuple[str, ...]] = {
    "cataluna": (
        "El IRPF de esta comunidad es idéntico en las dos versiones y no cambia para 2026: la"
        " escala del art. 611-1 y las deducciones de los arts. 612-1 a 612-15 se leen del fichero"
        " fijado `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md`.",
        "El **art. 684-2** sí cambia: el cuerpo del fichero fijado lo da por derogado con efectos"
        " 1-2-2027 (Ley 11/2026). Para citarlo en su redacción de 2026 usa **solo** la instantánea"
        " `CCAA_CATALUNA_PRE2027_A`"
        " (`sources/ccaa/2026/cataluna/pre2027/BOE-A-2024-6951.pre2027-0d3f84b70944.md`, commit"
        " `0d3f84b70944`). No mezcles fuentes en el mismo ticket: el art. 684-2 sale de la"
        " instantánea y el resto (611-1, 612-x) del fichero fijado.",
    ),
    "comunitat_valenciana": (
        "La escala de 2026 es la del **cuerpo del art. 2** de la Ley 13/1997 (del 8,8 % al 29,35 %,"
        " según el art. 18 de la Ley 5/2026). La de 2027 (del 8,7 % al 29,25 %, disposición"
        " transitoria 3.ª de la misma ley) está en el mismo fichero dentro de una nota «Téngase en"
        " cuenta»: transcribe la del cuerpo y **nunca** la de la nota.",
        "Aquí **no hay instantánea `pre2027` posible**: las dos redacciones entraron en el mismo"
        " commit (`fe91e63d3118`), así que el commit anterior es la redacción de 2025, no la de"
        " 2026. No la busques ni la pidas.",
    ),
    "la_rioja": (
        "El **art. 32.8** (deducción para fomentar la fijación de población ocupada en el medio"
        " rural) está **anulado** por la STC 63/2026, de 22 de septiembre, y el cuerpo lo marca"
        " «(Anulado)»: esa deducción no se modela ni se le da ticket.",
    ),
    "murcia": (
        "La escala vigente es la del **art. 2** (Ley 14/2018), **no** la de la disposición"
        " adicional quinta: la DA 5.ª fija escalas solo para 2019, 2020, 2021 y 2022.",
    ),
    "extremadura": (
        "La escala de 2026 es la de la **Ley 2/2026, de 3 de agosto** (disposición final 2.1),"
        " con **efectos desde el 1 de enero de 2026** por su disposición final 7: es la tabla del"
        " cuerpo fijado (7,75 % a 25 %). La anterior (art. único.3 de la Ley 1/2025) ya no es la"
        " aplicable al ejercicio, así que no cites una copia anterior a agosto.",
    ),
    "canarias": (
        "El **Decreto-ley 5/2026, de 27 de julio** (`BOC-j-2026-90221`, en vigor desde el"
        " 15-8-2026) **no está consolidado** ni en el BOE ni en la copia fijada, y solo modifica el"
        " art. 37 (vivienda habitual en el ITP), ajeno al tramo autonómico del IRPF: el IRPF"
        " canario de 2026 es el del art. 18 bis. Nadie modela el art. 37 como si fuera el texto de"
        " 2026.",
    ),
    "castilla_la_mancha": (
        "El tramo está **completo** en la Ley 8/2013: arts. 1 a 12 nonies (deducciones), art. 13"
        " (normas comunes) y art. 13 bis (escala), que es el fichero fijado. La Ley 9/2008 que"
        " citaban los backlogs antiguos está **derogada** por la disposición derogatoria de la"
        " propia Ley 8/2013: no falta ninguna norma y no hay deuda que anotar por ella.",
    ),
}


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


def planner_report_path(ccaa: str) -> str:
    """Cierre JSON de la comunidad para el Planner (`docs/ticket_reports/README.md`)."""
    return f"docs/ticket_reports/{ccaa}__planner.json"


def planner_report_admitted(ccaa: str) -> bool:
    """Si `verify-scope --role planner` admite el cierre JSON de la comunidad.

    Ese rol se verifica contra su fragmento y `allowed_files` no le da ningún otro archivo, así que
    hoy el cierre del Planner no se puede depositar sin romper la puerta. El prompt no lo pide
    mientras no se admita y no se cambia el contrato de `verify-scope` (`AGENTS.md` §5.8): el día
    que la puerta lo admita, el prompt lo pedirá solo.
    """
    planner_backlog = {"path": f"docs/wave2_backlog/{ccaa}.json"}
    return planner_report_path(ccaa) in allowed_files({}, planner_backlog, "planner")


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


def adr_paths(root: Path) -> list[str]:
    """Todos los ADR de `docs/ADR/` salvo la plantilla, en orden: los prompts los listan enteros
    para que un ADR nuevo llegue a Planners, Coders y Oracles sin tocar este script."""
    directory = root / "docs" / "ADR"
    if not directory.is_dir():
        return []
    return [
        f"docs/ADR/{path.name}"
        for path in sorted(directory.glob("[0-9][0-9][0-9]-*.md"))
        if not path.name.startswith("000-")
    ]


def adr_reading_list(root: Path) -> str:
    """`docs/ADR/001-….md`, `docs/ADR/002-….md`, … para incrustar en un prompt."""
    return ", ".join(f"`{path}`" for path in adr_paths(root)) or "(ninguno)"


# --------------------------------------------------------------------------------------------
# Chuleta de reglas duras (Coder y Oracle)
# --------------------------------------------------------------------------------------------

# Las reglas que un Coder no puede incumplir y que hasta ahora solo estaban en `docs/CATALA_1X_SPEC.md`
# (115 líneas), los ADR (1.500 líneas entre todos) y `AGENTS.md`. Se incrustan en 15-20 líneas: el
# texto completo se queda como consulta, pero el agente arranca sabiendo lo que rompe el repo.
CHEATSHEET = (
    "## Chuleta de reglas duras (Catala 1.3.2) — incumplirlas deja el repo en rojo\n"
    "- Dinero con `$`, **nunca** `€` (no parsea en `catala_en`), y dos decimales como mucho.\n"
    "- Booleanos `and` / `or`; la negación `not (…)`, **con paréntesis**.\n"
    "- Contrato de cada entrada en un comentario: `-- campo: valor` (qué entrega el llamador y con qué cita).\n"
    "- `Money.min` / `Money.max` con paréntesis en el segundo argumento: `Money.max of $0, (a - b)`.\n"
    "- `Decimal.truncate` / `integer of` truncan hacia cero en **unidades**, no en céntimos: para dos\n"
    "  decimales, multiplica por 100, trunca a `integer` y divide por 10.000 (ADR 003 §3.e).\n"
    "- `label` / `exception` para las excepciones legales: prohibido `not cond_B` para silenciar un\n"
    "  `Conflict` (`AGENTS.md` §1.2); encadena excepciones, nunca hermanas.\n"
    "- Redondeo único (ADR 003 §3.d): la cadena en `decimal` y una sola conversión a `money`, nunca dos\n"
    "  productos o divisiones encadenados sobre `money`.\n"
    "- Suelo `$0` en toda deducción y en **cada sumando** por separado (ADR 003 §4.1).\n"
    "- Cuotas de titularidad, porcentajes y fracciones que prorratean se acotan en `[0, 1]` (ADR 003 §3.e.2).\n"
    "- Divisores a salvo de cero con `Integer.max of (n, 1)`.\n"
    "- En una escala el límite es del tramo inferior y la «cuota íntegra» del BOE cierra la comprobación\n"
    "  (ADR 003 §1.2).\n"
    "- Un test por frontera: cada umbral `u` en `u-0.01`, `u` y `u+0.01`; `$0` en `$0` y `$0.01`.\n"
    "- Nunca una línea que empiece por `>` fuera de una directiva Catala (`> Module`, `> Using`,\n"
    "  `> Include`): Catala lee cualquier `>` inicial como directiva de módulo. Las notas del BOE\n"
    "  tipo `> <small>…</small>` se copian **sin el `>` inicial** (o sangradas), o el `typecheck`\n"
    "  global rompe y el ticket entero se para.\n"
    "- Prohibido un `/tmp` fijo: `mktemp -d` o un directorio del worktree sin commitear.\n"
    "- Los ADR mandan: el de abajo resuelve tus artículos y tu módulo lo cumple; si la spec congelada\n"
    "  contradice el BOE, ábrelo como duda, no lo cambies.\n"
)


# --------------------------------------------------------------------------------------------
# Extracto exacto del BOE que el ticket tiene fijado
# --------------------------------------------------------------------------------------------

# Techo del texto legal que se incrusta en un prompt. Los tickets de la Oleada 2 apuntan a ficheros
# de 1.400 a 7.000 líneas y el agente solo necesita su rango: por encima de este techo el prompt
# deja de pegar bloques y dice cuáles quedan para lectura selectiva, en vez de cortar en silencio.
BOE_EXCERPT_LINE_CEILING = 450

# Una referencia con rango es `ruta:inicio-fin`, con las líneas 1-indexadas e inclusivas.
_SOURCE_RANGE = re.compile(r"^(?P<path>.+):(?P<start>\d+)-(?P<end>\d+)$")

# Redacciones con efectos 1 de enero de 2027: `AGENTS.md` §5.10 manda excluirlas. La etiqueta del
# Planner las marca (`nota_2027_excluida`) y lo único admisible es citarlas como excluidas, jamás
# pegarlas como si fueran texto vigente.
_EXCLUDED_MARKERS = ("excluida", "excluido", "2027")


def source_line_refs(ticket: dict) -> list[tuple[str, str]]:
    """Pares `(etiqueta, referencia)` de `ticket['source_lines']`.

    El Planner lo escribe como dict `{etiqueta: "sources/…md:A-B"}`. Se acepta también una lista de
    referencias sueltas (la etiqueta es la propia referencia) para no romper un fragmento que las
    escriba así.
    """
    raw = ticket.get("source_lines")
    if isinstance(raw, dict):
        return [(str(label), str(ref)) for label, ref in raw.items() if isinstance(ref, str)]
    if isinstance(raw, list):
        return [(str(ref), str(ref)) for ref in raw if isinstance(ref, str)]
    return []


def _excluded_in_2027(label: str) -> bool:
    """Si la etiqueta de `source_lines` nombra una redacción de 2027 (o ya marcada como excluida)."""
    folded = label.lower()
    return any(marker in folded for marker in _EXCLUDED_MARKERS)


def extract_boe_excerpts(root: Path, ticket: dict) -> dict:
    """Texto literal que el ticket tiene fijado, con sus rangos ya resueltos contra `sources/`.

    Devuelve un dict con cinco listas y el recuento de líneas:

    - `blocks`: `{label, ref, path, start, end, text, lines, blockquotes}` con el texto exacto de
      `sources/`, líneas 1-indexadas e inclusivas, listo para pegar byte a byte. `blockquotes` cuenta
      las líneas que empiezan por `>` (notas del BOE tipo `> <small>…</small>`): Catala las lee como
      directivas de módulo, así que hay que quitarles el `>` al copiarlas.
    - `excluded`: las etiquetas de redacción 2027. **Su texto no se lee**: van como aviso
      «EXCLUIDO (redacción 2027, NO copiar)».
    - `optional`: referencias sin `:A-B` (una ruta con su artículo entre paréntesis) o rutas que no
      existen en este checkout. Se citan como lectura opcional y no fallan.
    - `omitted`: bloques que no caben en `BOE_EXCERPT_LINE_CEILING`, con su número de líneas.
    - `total_lines`, `blockquote_lines`, `ceiling`: lo que se ha incrustado, cuántas líneas del
      extracto empiezan por `>` y el techo que se aplicó.
    """
    blocks: list[dict] = []
    excluded: list[dict] = []
    optional: list[dict] = []
    omitted: list[dict] = []
    total = 0

    for label, ref in source_line_refs(ticket):
        if _excluded_in_2027(label):
            excluded.append({"label": label, "ref": ref.strip()})
            continue

        match = _SOURCE_RANGE.match(ref.strip())
        lines: list[str] | None = None
        start = end = 0
        path_text = ""
        if match is not None:
            path_text = match.group("path")
            start, end = int(match.group("start")), int(match.group("end"))
            source = root / path_text
            if source.is_file() and start >= 1 and end >= start:
                content = source.read_text(encoding="utf-8").splitlines()
                if start <= len(content):
                    end = min(end, len(content))
                    lines = content[start - 1 : end]

        if lines is None:
            optional.append({"label": label, "ref": ref.strip()})
            continue

        if total + len(lines) > BOE_EXCERPT_LINE_CEILING:
            omitted.append({"label": label, "ref": ref.strip(), "lines": len(lines)})
            continue

        blocks.append(
            {
                "label": label,
                "ref": ref.strip(),
                "path": path_text,
                "start": start,
                "end": end,
                "text": "\n".join(lines),
                "lines": len(lines),
                "blockquotes": sum(1 for line in lines if line.startswith(">")),
            }
        )
        total += len(lines)

    return {
        "blocks": blocks,
        "excluded": excluded,
        "optional": optional,
        "omitted": omitted,
        "total_lines": total,
        "blockquote_lines": sum(block["blockquotes"] for block in blocks),
        "ceiling": BOE_EXCERPT_LINE_CEILING,
    }


def _fence_for(text: str) -> str:
    """Valla de código que no choca con el texto incrustado."""
    fence = "```"
    while fence in text:
        fence += "`"
    return fence


def render_boe_excerpts(excerpts: dict, norm_line: str = "") -> str:
    """Sección del prompt con el texto literal del BOE ya resuelto."""
    norm = f"Norma fijada de la comunidad (el único texto admisible): `{norm_line}`.\n" if norm_line else ""
    if excerpts["blocks"]:
        count = (
            f"Son {excerpts['total_lines']} líneas exactas de `sources/`, sacadas de los `source_lines`\n"
            f"del ticket (techo {excerpts['ceiling']}). Pégalo **intacto**: `scripts/check_legal_text.py`\n"
            "compara párrafo a párrafo contra `sources/`; prohibido resumir o parafrasear. Si te hace\n"
            "falta un párrafo que no está aquí, ábrelo en `sources/` con la ruta y las líneas de su bloque.\n"
        )
    else:
        count = (
            "El ticket no declara `source_lines` con rango, así que aquí no se incrusta texto legal:\n"
            "léelo en la norma fijada y cita las líneas en el cierre.\n"
        )
    parts = [f"## Texto literal fijado del BOE (listo para copiar byte a byte)\n\n{norm}{count}"]
    if excerpts.get("blockquote_lines"):
        # Las notas del BOE vienen a veces como `> <small>…</small>`. Catala lee cualquier línea
        # que empiece por `>` como directiva de módulo, así que el aviso va aquí, en el encabezado
        # del bloque, sin tocar ni una línea del extracto (es texto literal y los tests lo comparan
        # byte a byte contra `sources/`).
        parts.append(
            f"Ninguna de las {excerpts['blockquote_lines']} línea(s) de este extracto que empiezan\n"
            "por `>` es una directiva de módulo: son notas del BOE (`> <small>…</small>`). Al\n"
            "copiarlas a un `.catala_en.md`, **quita el `>` inicial** o sangra la línea: Catala\n"
            "trata cualquier `>` inicial como directiva (`> Module`, `> Using`, `> Include`) y rompe\n"
            "el `typecheck` global.\n"
        )
    for block in excerpts["blocks"]:
        fence = _fence_for(block["text"])
        parts.append(
            f"### {block['label']} — `{block['path']}` líneas {block['start']}–{block['end']}\n"
            f"\n{fence}text\n{block['text']}\n{fence}\n"
        )
    if excerpts["excluded"]:
        parts.append(
            "### Redacciones de 2027 excluidas (no son texto vigente)\n"
            "\n"
            + "\n".join(
                f"- EXCLUIDO (redacción 2027, NO copiar): {item['ref']}" for item in excerpts["excluded"]
            )
            + "\n"
        )
    if excerpts["optional"]:
        parts.append(
            "### Lectura opcional (sin rango fijado o ruta ausente en este checkout)\n"
            "\n"
            + "\n".join(f"- `{item['ref']}`" for item in excerpts["optional"])
            + "\n"
        )
    if excerpts["omitted"]:
        parts.append(
            f"### Fuera del techo de {excerpts['ceiling']} líneas: lectura selectiva\n"
            "\n"
            "No pegados para no inflar el prompt; ábrelos solo si te hacen falta:\n"
            "\n"
            + "\n".join(
                f"- `{item['label']}`: `{item['ref']}` ({item['lines']} líneas)"
                for item in excerpts["omitted"]
            )
            + "\n"
        )
    return "\n".join(parts)


# --------------------------------------------------------------------------------------------
# ADR filtrados al ticket
# --------------------------------------------------------------------------------------------

_ADR_HEADING = re.compile(r"^(?P<hashes>#{1,6})\s+(?P<title>\S.*)$")
_ADR_SECTION_NUMBER = re.compile(r"^(?P<number>\d+(?:\s+bis)?)[.)]\s")

# Normas estatales: sus artículos no identifican un apartado de ADR autonómico y sus convenciones
# (arts. 56.3, 61.4.ª, 74, 76, 77) ya están en la chuleta y en los ADR 003/004. Se usan solo para el
# respaldo por comunidad, no para seleccionar apartados.
_STATE_NORM_PREFIXES = ("LIRPF", "RIRPF", "LIS", "LIVA", "TRLITPyAJD")


def _fold(text: str) -> str:
    """Texto comparable: sin acentos, sin guiones bajos ni medios y con espacios simples."""
    decomposed = unicodedata.normalize("NFKD", text)
    without_accents = "".join(char for char in decomposed if not unicodedata.combining(char))
    compact = without_accents.replace("-", " ").replace("_", " ")
    return " ".join(compact.lower().split())


def _mentions(haystack: str, needle: str) -> bool:
    """Si `needle` aparece en `haystack` como palabra completa (evita `612 1` dentro de `612 13`)."""
    if not needle:
        return False
    return re.search(rf"(?<![0-9a-z]){re.escape(needle)}(?![0-9a-z])", haystack) is not None


def adr_sections(root: Path = ROOT) -> list[dict]:
    """Apartados numerados de los ADR (`###`/`####`), con su cuerpo y el epígrafe que los contiene.

    El ADR se parte por encabezados de nivel 3 o más; un encabezado de nivel 1 o 2 cierra el
    apartado en curso (es el título del ADR o una sección general como «Decisión adoptada»). Así
    cada apartado se puede incrustar solo, sin arrastrar el ADR entero.
    """
    sections: list[dict] = []
    for rel in adr_paths(root):
        text = (root / rel).read_text(encoding="utf-8")
        current: dict | None = None
        parent = ""
        for line in text.splitlines():
            heading = _ADR_HEADING.match(line)
            level = len(heading.group("hashes")) if heading else 0
            if heading and level >= 3:
                current = {"adr": rel, "title": heading.group("title").strip(), "parent": parent, "body": []}
                sections.append(current)
                if level == 3:
                    # Un `### 12. …` numerado es un apartado más; el epígrafe contenedor es el
                    # `### Comunitat Valenciana` que lo precede, no el apartado anterior.
                    parent = "" if _ADR_SECTION_NUMBER.match(current["title"]) else current["title"]
                continue
            if heading and level <= 2:
                current = None
                parent = ""
                continue
            if current is not None:
                current["body"].append(line)

    for section in sections:
        section["body"] = "\n".join(section["body"]).strip()
        number = _ADR_SECTION_NUMBER.match(section["title"])
        section["number"] = number.group("number") if number else ""
        # El epígrafe contenedor cuenta como contexto: en el ADR 005 los apartados se numeran por
        # comunidad (`### Comunitat Valenciana` → `#### 12. …`, que es el apartado 12 de la CV).
        section["folded"] = _fold(f"{section['title']}\n{section['parent']}\n{section['body']}")
        section["header_folded"] = _fold(f"{section['title']}\n{section['parent']}")
    return [section for section in sections if section["body"]]


def section_label(section: dict) -> str:
    """`ADR §12 (Comunitat Valenciana)` para citar un apartado concreto sin ambigüedad."""
    reference = f"§{section['number']}" if section["number"] else section["title"]
    return f"{reference} ({section['parent']})" if section["parent"] else reference


def _article_needles(article: str) -> list[str]:
    """Formas con las que un ADR cita un artículo del ticket.

    `Galicia 5.Tres` se busca entero y como `5.Tres`, que es la forma abreviada del ADR. Un artículo
    de numeración simple (`Andalucía 9`) **no** se busca como `9` —un dígito suelto aparece en
    cualquier apartado—: se busca como `art. 9`, `arts. 9` o `artículo 9`. Los artículos estatales
    (`LIRPF 74`) no se usan para filtrar: sus convenciones están en la chuleta y en el ADR 003.
    """
    text = str(article).strip()
    if not text:
        return []
    needles = [_fold(text)]
    head, _, body = text.partition(" ")
    if not body or head.upper() in _STATE_NORM_PREFIXES:
        return needles
    if body.isdigit():
        needles.extend(_fold(f"{prefix} {body}") for prefix in ("art.", "arts.", "artículo"))
    else:
        needles.append(_fold(body))
    return needles


def _relevance_needles(ticket: dict, backlog: dict) -> tuple[list[str], list[str], list[str]]:
    """(agujas del ticket, agujas de sus artículos, agujas de su comunidad) para filtrar los ADR."""
    ticket_needles: list[str] = []
    ticket_id = str(ticket.get("id") or "")
    if ticket_id:
        ticket_needles.append(_fold(ticket_id))
    article_needles: list[str] = []
    for article in ticket.get("articles") or []:
        article_needles.extend(_article_needles(article))
    ccaa = str(ticket.get("ccaa") or backlog.get("ccaa") or "")
    ccaa_needles = [_fold(ccaa)] if ccaa else []
    return (
        [needle for needle in ticket_needles if needle],
        [needle for needle in article_needles if needle],
        [needle for needle in ccaa_needles if needle],
    )


def relevant_adr_excerpts(root: Path, ticket: dict, backlog: dict) -> dict:
    """Los apartados de ADR que hablan de este ticket, no los siete ADR enteros.

    Un apartado entra si nombra el `id` del ticket, o si nombra **su comunidad y uno de sus
    artículos** (la comunidad sola es demasiado amplia, y el artículo solo choca con otra comunidad
    que numera igual: el art. 5.Cuatro de Extremadura no es el de Galicia). Si nada lo nombra, se cae
    al respaldo por comunidad; si tampoco, `sections` queda vacío y `basis` en `""`, y el prompt deja
    la lista completa de ADR como consulta.
    """
    ticket_needles, article_needles, ccaa_needles = _relevance_needles(ticket, backlog)
    sections = adr_sections(root)

    def names_ticket(section: dict) -> bool:
        return any(_mentions(section["folded"], needle) for needle in ticket_needles)

    def in_community(section: dict) -> bool:
        # Solo el encabezado: el cuerpo cita a las demás comunidades como precedente («las escalas
        # ya integradas —Andalucía (art. 23) y Madrid (art. 1)—»), y eso no es un apartado andaluz.
        return any(_mentions(section["header_folded"], needle) for needle in ccaa_needles)

    def names_article(section: dict) -> bool:
        return any(_mentions(section["folded"], needle) for needle in article_needles)

    selected = [s for s in sections if names_ticket(s) or (in_community(s) and names_article(s))]
    basis = "ticket"
    if not selected:
        selected = [s for s in sections if in_community(s)]
        basis = "comunidad" if selected else ""
    return {"sections": selected, "basis": basis, "adrs": adr_paths(root)}


def render_adr_excerpts(relevant: dict, root: Path = ROOT) -> str:
    """Sección del prompt con los apartados de ADR que aplican al ticket."""
    intro = (
        "## ADR que aplican a este ticket (solo los apartados que lo mencionan)\n"
        "\n"
        "No los leas enteros: aquí está lo que un ADR dice de tus artículos, y manda sobre tu lectura.\n"
    )
    if not relevant["sections"]:
        consult = ", ".join(f"`{path}`" for path in relevant["adrs"]) or "(ninguno)"
        return (
            f"{intro}\nNingún apartado de los ADR menciona este ticket ni sus artículos. Si te surge una\n"
            f"duda, consulta solo el que corresponda: {consult}.\n"
        )

    reason = (
        "elegidos porque nombran el ticket o sus artículos"
        if relevant["basis"] == "ticket"
        else "elegidos porque nombran esta comunidad (ninguno cita el ticket por su nombre)"
    )
    consult = ", ".join(f"`{path}`" for path in relevant["adrs"]) or "(ninguno)"
    parts = [f"{intro}\nSon {len(relevant['sections'])} apartados {reason}. Lista completa de ADR, solo\npara consulta si ninguno resuelve tu duda: {consult}.\n"]
    for section in relevant["sections"]:
        parts.append(f"### `{section['adr']}` {section_label(section)}\n\n{section['body']}\n")
    return "\n".join(parts)


def build_planner_prompt(root: Path, ccaa: str) -> str:
    norm_line, norm_id = norm_references(root, ccaa)
    identifier = COMMON_REGIME_CCAA.get(ccaa, "?")
    traps = PLANNER_TRAPS.get(ccaa) or ()
    traps_section = (
        "\n".join(
            textwrap.fill(trap, width=98, initial_indent="- ", subsequent_indent="  ")
            for trap in traps
        )
        if traps
        else f"- Ninguna documentada para `{ccaa}`: `sources/README.md` no anota riesgo propio de "
        "esta comunidad, así que aplican solo las reglas generales de arriba."
    )
    closing_report = (
        f"- Escribe también `{planner_report_path(ccaa)}` con el esquema de\n"
        "  `docs/ticket_reports/schema.json`, que es lo que exige\n"
        "  `python3 scripts/collect_reports.py --strict`."
        if planner_report_admitted(ccaa)
        else f"- No escribas `{planner_report_path(ccaa)}`: `verify-scope --role planner`\n"
        "  solo admite el fragmento, así que el cierre del Planner no se pide (y el contrato de\n"
        "  `verify-scope` no se cambia aquí)."
    )
    return f"""Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Legal Planner**.
Comunidad autónoma: `{ccaa}` (valor de `CommonRegimeAutonomousCommunity`: `{identifier}`).

Lee ANTES de escribir nada, enteros: `AGENTS.md` (§2 y §5 de Oleada 2), `docs/PLAN.md` (§3.B y
§3.E), `docs/GLOSSARY.md`, `docs/CATALA_1X_SPEC.md`, `docs/wave2_backlog/schema.json`,
`sources/README.md` y todos los ADR: {adr_reading_list(root)}.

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
4. `incompatibilities`: **obligatoria, aunque sea `[]`**. Una entrada por grupo de deducciones que
   el texto declara incompatibles, con `article`, `deductions` y `chooser` obligatorios y, cuando
   ayude al Integrador, `basis`, `rule`, `resolution` y `tickets`; la forma exacta está en
   `docs/wave2_backlog/schema.json` (`properties.incompatibilities.items`) y
   `docs/wave2_backlog/galicia.json` trae ejemplos completos. Vive en el fragmento y no en un
   ticket porque el conflicto es entre deducciones de tickets distintos y el cierre del art.
   77.1.b) LIRPF las suma todas: un fragmento que no la declara deja al Integrador sumando dos
   incompatibles.
   - Cada deducción se nombra `<scope>.<salida>`, **igual que en `tickets[].produces`**
     (`GaliciaSchoolMaterialsDeduction.school_materials_deduction`), no con el nombre legal de la
     deducción ni con su título periodístico.
   - `chooser: "contribuyente"` cuando la ley deja la elección al contribuyente: las dos
     deducciones se publican y es el llamador quien entrega `$0` en la que no aplica (ADR 004 §2).
   - `chooser: "modelo"` cuando el precepto no deja elegir: el scope lo resuelve con
     `label`/`exception`, nunca con una condición negativa en el llamador (AGENTS.md §1.2).
5. `global_caps`: **obligatoria, aunque sea `[]`**. Los topes que abarcan varias deducciones o
   varios miembros de la unidad familiar: límite conjunto de un bloque de inversiones, tope por
   descendiente o por persona, límite de base imponible que condiciona varias deducciones,
   prorrateo por declaración.
   - `scope` es una lista **cerrada** del esquema: `contribuyente`, `declaracion`,
     `unidad_familiar`, `descendiente`, `ascendiente`, `menor_acogido`, `vivienda`, `inversion`,
     `entidad` o `ejercicio`. Nombra **la unidad que agota el tope, no la que lo consume**: un
     límite de 105 € «por descendiente matriculado» va con `scope: "descendiente"`, no con
     `"declaracion"`.
   - `amount` lleva la cuantía o el porcentaje en el formato del backlog (`"$105.00"`,
     `"10 %"`). Si el tope es una fórmula que depende del número de miembros, el importe va en
     `rule` y `amount` se omite.
   - Las deducciones que el tope abarca se nombran `<scope>.<salida>`, como en `produces`.
   - El tope de **una sola** deducción que no depende de nada más va en `tickets[].fixed_amounts`,
     no aquí.

El fragmento tiene que **validar contra `docs/wave2_backlog/schema.json`**: lo comprueba
`python3 scripts/check_repo.py` con el validador de `scripts/collect_reports.py` (el repo no
depende de `jsonschema`). Una clave obligatoria que falte, un `chooser` que no sea «contribuyente»
o «modelo», un `scope` fuera de la lista cerrada o una deducción que no tenga la forma
`<scope>.<salida>` dejan el repo en rojo.

## Trampas de esta oleada (léelas antes de fijar umbrales)

Reglas generales, para cualquier comunidad:

- **Notas «Téngase en cuenta» con redacción 2027.** Transcribe **solo** la redacción vigente del
  ejercicio 2026: lo que solo aparece en una nota «Téngase en cuenta» con efectos 1 de enero de
  2027 se excluye y se anota en el fragmento (`excluded_2027_notes`). Si la reforma de 2027 está en
  el **cuerpo** del fichero fijado (el precepto queda derogado o sustituido con esos efectos), no
  lo leas del cuerpo: usa su redacción de 2026 desde la instantánea `pre2027` del `MANIFEST`, que
  es una entrada más con su propio `commit`.
- **Texto literal.** Todo párrafo legal que se copie a un módulo tiene que existir byte a byte en
  `{norm_id}`; `scripts/check_legal_text.py` lo comprueba contra `sources/`.
- **Redondeo (ADR 003 §3.d).** Ninguna magnitud compuesta de varias operaciones se redondea dos
  veces: se arrastra en `decimal` y se convierte a `money` una sola vez. La escala autonómica se
  modela con `Fiscal_math.ProgressiveScale`, sin reimplementar la aritmética.

Trampas de `{ccaa}` documentadas en `sources/README.md` (se emiten solo las de esta comunidad):

{traps_section}

## Lecciones de la Oleada 2A (ADR 004)

- **(a) Los límites «adicionales» o conjuntos se contrastan, no se deducen.** Todo tope
  «adicional» o límite conjunto se comprueba contra el Manual Práctico de Renta de la AEAT antes de
  congelarlo, y si la ley sigue ambigua la duda se deja en `open_doubts` con `needs_adr: true` en
  lugar de congelar una lectura propia. Precedente (ADR 004 §6): el Coder y el Oracle de W2-GA-07
  sumaron los dos topes del art. 5.Nueve y el cruce ciego dio 100 % de acuerdo; coincidir no es
  acertar cuando los dos leyeron la misma ley mal.
- **(b) Las incompatibilidades entre deducciones las resuelve el llamador salvo que la ley las
  resuelva** (ADR 004 §2): se declaran en `incompatibilities` con `chooser` y el scope no elige por
  su cuenta.
- **(c) Acotaciones obligatorias** (ADR 003 §4.1 y §3.e.2): toda deducción en cuota se acota en
  `$0` —una minoración nunca es negativa— y toda cuota de titularidad, porcentaje o fracción que
  prorratea se acota en `[0, 1]`.
- **(d) Los topes por persona y los importes «a partir del tercero» van explícitos.** Un tope por
  descendiente o por persona y un importe por hijo «a partir del tercero» no se doblan ni se
  reagrupan en una fórmula agregada: van en `global_caps` si abarcan varias deducciones o varios
  miembros, y en `tickets[].fixed_amounts` si son una cuantía fija de una deducción.
- **(e) El nombre de fichero casa con su `> Module`.** Catala resuelve los módulos por nombre de
  fichero: `<modulo>.catala_en.md` y su `> Module <Modulo>` tienen que coincidir, y el `target_file`
  del ticket es la ruta de ese fichero.
- **(f) `mktemp -d`, nunca un `/tmp` fijo.** Un directorio compartido se pisa con los demás agentes
  que trabajan en paralelo.

## Cierre

- Escribe `docs/wave2_backlog/{ccaa}.json` y nada más (lo comprueba
  `python3 scripts/orchestrate_wave2.py verify-scope {ccaa} --role planner`).
- Antes de terminar: `python3 scripts/check_boundaries.py` y `python3 scripts/check_repo.py` en
  verde, y `python3 scripts/orchestrate_wave2.py list --ccaa {ccaa}` listando tus tickets con su
  congelación.
- **No ejecutes `python3 scripts/wire_wave2.py {ccaa} --check`**: el cableado y su comprobación son
  del Integrador, después de la auditoría. Lo que sí tienes que garantizar es que el fragmento sea
  **cableable**: `target_file`, `test_file` y `oracle_test_file` con nombres únicos frente a las
  demás comunidades (`wire_wave2.py` falla si un test choca con el de otra comunidad) y el nombre
  de fichero del módulo igual a su `> Module`.
{closing_report}
- Cada `consumes[].name` debe ser un `input`/`context` declarado en el `scope` de tu
  `catala-metadata` y cada `produces[].name` un `output`; lo comprueba `check_repo.py`. Un nombre
  que el scope congelado no declara (consumir `general_tax_base` donde la escala declara
  `general_taxable_base`) deja el repo en rojo al congelar, sin esperar a integrar el ticket.
- Informe final: tickets y artículos de cada uno, umbrales extraídos, clases de entrada, notas
  2027 excluidas, `incompatibilities` y `global_caps` declaradas y dudas abiertas (con `needs_adr`
  cuando la duda pida un ADR)."""


def build_coder_prompt(root: Path, ticket: dict, backlog: dict) -> str:
    ticket_id = str(ticket["id"])
    ccaa = str(ticket.get("ccaa") or backlog.get("ccaa") or "")
    norm_line, _norm_id = norm_references(root, ccaa)
    metadata = catala_metadata_of(ticket, backlog).strip()
    scopes = "\n".join(f"- {scope}" for scope in ticket.get("scopes") or []) or "- (los de la spec)"
    thresholds = ", ".join(str(t) for t in ticket.get("boundary_thresholds") or []) or "(no aplica)"
    articles = ", ".join(str(a) for a in ticket.get("articles") or [])
    target_file = str(ticket.get("target_file") or "")
    test_file = str(ticket.get("test_file") or "")
    return f"""Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Catala Coder**.
Ticket `{ticket_id}` — comunidad `{ccaa}` — artículos: {articles}.

{CHEATSHEET}
{render_boe_excerpts(extract_boe_excerpts(root, ticket), norm_line)}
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

{render_adr_excerpts(relevant_adr_excerpts(root, ticket, backlog), root)}
## Archivos que puedes crear o editar

- `{target_file}` (tu módulo)
- `{test_file}` (tus tests de frontera)
- `{report_path(ticket_id, 'coder')}` (cierre JSON)
- `docs/glossary_proposals/{ticket_id}.md` (solo si propones un término nuevo para `docs/GLOSSARY.md`)

Cualquier otro cambio hace fallar `verify-scope`. **No escribas ni leas el fichero del Oracle**
(`{ticket.get('oracle_test_file')}`): sus casos son ciegos y verlos invalida la auditoría.

## Verificación (rápida: una sola sesión de `nix develop`)

Mientras escribes, itera **solo** con el intérprete: detecta el error de sintaxis o de contrato en
segundos y no compila los tres backends para nada (el cruce compilado lo corre
`cross_check_wave2.py` al fusionar tu rama con la del Oracle).

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

- Iteración: `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret {test_file}'`

Puerta de cierre, en este orden y con **una sola** invocación a `nix develop`:

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck && clerk test --backend interpret {test_file}'`
   — el `typecheck` es del proyecto entero (siempre); el `test` es **solo de tu módulo**.
2. `python3 scripts/check_legal_text.py --file {target_file}` — compara tu texto párrafo a párrafo
   contra `sources/` en 0,3 s. Si este checkout aún no tiene `--file` (llega con la fusión de
   `Pipe 3/4` y responde «unrecognized arguments»), corre `python3 scripts/check_legal_text.py` sin
   argumentos (~58 s) y espera: no lo omitas.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope {ticket_id} --role coder`
   — el texto legal ya lo comprobó el paso 2 (de ahí `--skip-legal-text`) y el índice de símbolos y la
   puerta de cierres los completa el Integrador al fusionar. `check_boundaries.py` es la puerta de
   las fronteras: cada umbral `u` en `u-0.01`, `u` y `u+0.01`, y la evidencia de las clases de borde
   que declara el ticket; si tu fichero no la cubre, el cruce automático no puede dar verde.

No corras `clerk test` de otros módulos ni `--backend ocaml|python|c`: son de sus tickets y del cruce.

## Cierre JSON obligatorio

Escribe `{report_path(ticket_id, 'coder')}` con el esquema de `docs/ticket_reports/schema.json`:
`thresholds_verified`, `edge_classes_verified` (solo las cuatro clases cerradas), `decisions`
(con `adr` cuando la decisión se apoye en un ADR), `open_doubts` y `checks_run` con `status` y
`duration_seconds` medidos.
**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
Commits en español en la rama del worktree; sin push ni PR."""


def build_oracle_prompt(root: Path, ticket: dict, backlog: dict) -> str:
    ticket_id = str(ticket["id"])
    ccaa = str(ticket.get("ccaa") or backlog.get("ccaa") or "")
    norm_line, _norm_id = norm_references(root, ccaa)
    metadata = catala_metadata_of(ticket, backlog).strip()
    articles = ", ".join(str(a) for a in ticket.get("articles") or [])
    thresholds = ", ".join(str(t) for t in ticket.get("boundary_thresholds") or []) or "(no aplica)"
    edges = ", ".join(str(e) for e in ticket.get("edge_classes") or []) or "(no declaradas)"
    oracle_test_file = str(ticket.get("oracle_test_file") or "")
    return f"""Proyecto Quod: Oleada 2 (capa territorial del IRPF), rol **Test & Oracle**.
Ticket `{ticket_id}` — comunidad `{ccaa}` — artículos: {articles} — módulo `{ticket.get('module_name')}`.

Eres el Oracle ciego de este ticket. **No leas ni abras el módulo del Coder ni sus tests**: no
forman parte de tu material y no se te dan sus rutas a propósito. Tu valor es que tus casos se
deduzcan del texto legal y de la spec, no de la implementación: si un caso falla, el hallazgo es
que el módulo o la spec están mal, y se escala con el cierre JSON.

{CHEATSHEET}
{render_boe_excerpts(extract_boe_excerpts(root, ticket), norm_line)}
## Spec congelada por el Planner (material de trabajo, no la edites)

Huella `{ticket.get('catala_metadata_sha256') or backlog.get('freeze', {}).get('catala_metadata_sha256')}`.
Si contradice el BOE, no la cambies: ábrelo como duda.

```catala-metadata
{metadata}
```

{render_adr_excerpts(relevant_adr_excerpts(root, ticket, backlog), root)}
## Qué escribes

Un fichero `.catala_en.md` de tests con escenarios `#[test]` independientes y valores esperados
**deducidos del texto legal a mano** (no de una ejecución). Tu fichero: `{oracle_test_file}`.
Cubre, como mínimo:

- Las fronteras de cada umbral declarado: `u-0.01`, `u` y `u+0.01` de cada importe y el valor
  exacto de los umbrales en años o porcentajes. Umbrales del backlog: {thresholds}.
- Las clases de entrada declaradas: {edges}. Cada clase necesita su evidencia: un importe
  negativo literal, un divisor a `$0`/`0`, una lista vacía y otra de un solo elemento, y una fecha
  de fin de mes o un 29 de febrero bisiesto.
- Los tramos de la escala autonómica en sus límites (el límite pertenece al tramo inferior,
  ADR 003 §1.2) y la coherencia de la columna «cuota íntegra» del cuadro del BOE.
- La cadena de excepciones: cada `label` que el texto haga prevalecer sobre otro.

## Comprobaciones y cierre

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`: la máquina admite como mucho dos
compilaciones a la vez (`flock`) y el script espera su plaza; no lo saltes ni lances `clerk` suelto.

1. `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck'` (una sola
   sesión de `nix develop`; el `typecheck` es del proyecto entero).
2. **Tu puerta es `clerk typecheck` en verde**, que prueba que tus tests encajan con la
   `catala-metadata` congelada. NO ejecutes `clerk test` como criterio de entrega: trabajas en
   paralelo al Coder sobre un esqueleto sin lógica y tus aserciones fallarían por construcción.
   El cruce de tus tests contra la implementación lo hace la auditoría *streaming* al juntar las
   dos ramas.
3. `python3 scripts/orchestrate_wave2.py verify-scope {ticket_id} --role oracle`: solo puedes
   haber tocado `{oracle_test_file}` y `{report_path(ticket_id, 'oracle')}`.
4. `python3 scripts/check_boundaries.py`: es la puerta de las fronteras de tu fichero. Cada umbral
   `u` del ticket necesita `u-0.01`, `u` y `u+0.01`, y cada clase de borde declarada su evidencia
   (importe negativo literal, divisor a `$0`/`0`, lista vacía y lista de un solo elemento, y fecha de
   fin de mes o 29 de febrero bisiesto). Si falta alguna, el cruce automático no puede dar verde.
5. Escribe `{report_path(ticket_id, 'oracle')}` con `docs/ticket_reports/schema.json`, con
   `open_doubts` para cada discrepancia entre la spec congelada y el texto legal (severidad
   `alta` y `needs_adr: true` si la spec contradice el BOE).

**No uses ficheros compartidos en `/tmp`** (copias de seguridad, sondas, borradores): otros agentes trabajan en paralelo y se pisan. Usa un directorio propio creado con `mktemp -d` o uno dentro de tu worktree que no commitees. Antes de commitear, comprueba que tu fichero empieza por `> Using` de TU módulo y que sus scopes llevan TU prefijo.

**Ninguna otra línea de tu fichero puede empezar por `>`**: fuera de las directivas Catala (`> Module`, `> Using`, `> Include`), Catala lee cualquier `>` inicial como directiva de módulo y el `typecheck` global rompe. Las notas del BOE tipo `> <small>…</small>` que copies del extracto van **sin el `>` inicial** o sangradas.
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
