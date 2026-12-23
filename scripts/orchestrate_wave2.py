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
4. **Blind Auditor** (`prompt-auditor <ticket_id> [--base]`). Sin historial del Coder: recibe el
   diff de los tres ficheros del ticket contra la base (o su contenido completo si el ticket ya
   está en ella, para auditar a posteriori), el texto fijado y la spec congelada; revisa
   literalidad, hacks anti-conflicto, redondeos y devengo, y cierra con `<ticket_id>__auditor.json`,
   su único fichero.

La Oleada 2C añade los cuatro territorios forales (`FORAL_TERRITORIES`: Navarra, Bizkaia, Gipuzkoa
y Álava). Tienen ley propia del IRPF, así que su Planner es otro (`build_foral_planner_prompt`):
la ley foral completa, sin heredar nada de `src/lirpf/2026/`, y las dudas a su ADR de territorio.
Los prompts del Planner y del Auditor llevan la red de seguridad de la 2B entera
(`SAFETY_NET_RULES`, `docs/WAVE2C_SAFETY_NET.md`); los del Coder y el Oracle, solo sus reglas.

El orquestador **exige la `catala-metadata` congelada antes de lanzar** al Coder y al Oracle:
sin ella los dos escribirían contra dos lecturas distintas de la norma. `verify-scope` cierra
el contrato de archivos por rol y es la puerta de la auditoría *streaming* por rama.

Desde el ADR 013 la misma cola implementa las **specs estatales** (`docs/wave4_backlog/*.json`,
`docs/wave5_backlog/*.json`, `docs/wave6_backlog/*.json`), que tienen la misma forma por ticket pero
no declaran `ccaa`: se llaman por su `identifier` (`sociedades`, `isd_donaciones`) y su fuente legal
son los ids de `sources/MANIFEST.json` que fijan en `source_norm`/`norm_ids`, no una comunidad. Los
prompts son los mismos; donde un ticket autonómico dice «comunidad» y «norma fijada de la
comunidad», un ticket estatal dice la norma del fragmento. Los fragmentos y sus nombres los resuelve
`scripts/backlog_fragments.py`: aquí no se repite ningún `glob` ni se asume `src/ccaa`.

Los prompts del Coder y del Oracle no mandan leer siete documentos enteros (2.978 líneas): llevan
incrustado el **extracto exacto del BOE** que el ticket tiene fijado en `source_lines`
(`extract_boe_excerpts`, con techo de 450 líneas y las redacciones de 2027 solo citadas como
excluidas), una **chuleta de 20 líneas** con las reglas duras de Catala 1.3.2 y de los ADR, y solo los
**apartados de ADR** que nombran el ticket o su comunidad y sus artículos (`relevant_adr_excerpts`).
La lista completa de ADR sigue en el prompt como consulta si surge una duda.

Uso:
    python3 scripts/orchestrate_wave2.py list [--ccaa galicia]
    python3 scripts/orchestrate_wave2.py prompt-planner <ccaa>       # común o foral (navarra, bizkaia…)
    python3 scripts/orchestrate_wave2.py prompt-coder <ticket_id>
    python3 scripts/orchestrate_wave2.py prompt-oracle <ticket_id>
    python3 scripts/orchestrate_wave2.py prompt-auditor <ticket_id> [--base main]
    python3 scripts/orchestrate_wave2.py safety-net                   # docs/WAVE2C_SAFETY_NET.md
    python3 scripts/orchestrate_wave2.py verify-scope <ticket_id|ccaa> --role planner|coder|oracle|auditor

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

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402  (hermano del script, no un paquete)

ROOT = Path(__file__).resolve().parents[1]

# Los tickets viven en los fragmentos del Planner (`docs/wave2_backlog/<ccaa>.json` para las
# comunidades, `docs/wave4_backlog/sociedades.json`, `docs/wave5_backlog/isd_donaciones.json`, …
# para las specs estatales) y en `docs/WAVE2_BACKLOG.json`, la fusión que mantiene el Integrador y
# que leen `check_repo.py` y `check_boundaries.py`. Dónde está cada fragmento y cómo se llama lo
# sabe `scripts/backlog_fragments.py`; aquí no se repite ningún `glob`.
AGGREGATED_BACKLOG = Path("docs") / "WAVE2_BACKLOG.json"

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

# Siglas de ticket de régimen común (`W2-<sigla>-NN`), tal como las usan los fragmentos ya
# congelados. Las forales van en `FORAL_TERRITORIES`; entre las dos tablas no se repite ninguna.
COMMON_REGIME_TICKET_PREFIXES = {
    "andalucia": "AN",
    "aragon": "AR",
    "asturias": "AS",
    "illes_balears": "IB",
    "canarias": "CA",
    "cantabria": "CB",
    "castilla_y_leon": "CL",
    "castilla_la_mancha": "CM",
    "cataluna": "CT",
    "extremadura": "EX",
    "galicia": "GA",
    "la_rioja": "LR",
    "madrid": "M",
    "murcia": "MU",
    "comunitat_valenciana": "CV",
}

# Los cuatro territorios forales de la Oleada 2C (ADR 001, § Territorio). Navarra tiene convenio
# económico y es el constructor `Navarre` de `ForalTerritory`; los tres territorios históricos del
# concierto vasco son constructores de `BasqueHistoricalTerritory` y llegan a `ForalTerritory` como
# `Basque content …`. Cada uno tiene **ley propia del IRPF** (escala, mínimos, reducciones y
# deducciones propios): no es un tramo autonómico de la LIRPF, así que su Planner es otro
# (`build_foral_planner_prompt`). `expected_norm` es la norma matriz prevista; la que manda es la
# que el orquestador fije en `sources/MANIFEST.json` con `ccaa: <slug>`.
FORAL_TERRITORIES: dict[str, dict[str, str]] = {
    "navarra": {
        "name": "Comunidad Foral de Navarra",
        "regime": "convenio económico",
        "enumeration": "ForalTerritory",
        "constructor": "Navarre",
        "foral_territory": "Navarre",
        "ticket_prefix": "NA",
        "expected_norm": (
            "Decreto Foral Legislativo 4/2008, Texto Refundido de la Ley Foral del Impuesto sobre la"
            " Renta de las Personas Físicas (`BON-n-2008-90013`)"
        ),
        "adr": "docs/ADR/ADR_2C_navarra_bizkaia.md",
    },
    "bizkaia": {
        "name": "Territorio Histórico de Bizkaia",
        "regime": "concierto económico",
        "enumeration": "BasqueHistoricalTerritory",
        "constructor": "Bizkaia",
        "foral_territory": "Basque content Bizkaia",
        "ticket_prefix": "BI",
        "expected_norm": "Norma Foral 13/2013, del Impuesto sobre la Renta de las Personas Físicas",
        "adr": "docs/ADR/ADR_2C_navarra_bizkaia.md",
    },
    "gipuzkoa": {
        "name": "Territorio Histórico de Gipuzkoa",
        "regime": "concierto económico",
        "enumeration": "BasqueHistoricalTerritory",
        "constructor": "Gipuzkoa",
        "foral_territory": "Basque content Gipuzkoa",
        "ticket_prefix": "SS",
        "expected_norm": "Norma Foral 3/2014, del Impuesto sobre la Renta de las Personas Físicas",
        "adr": "docs/ADR/ADR_2C_gipuzkoa_alava.md",
    },
    "alava": {
        "name": "Territorio Histórico de Álava",
        "regime": "concierto económico",
        "enumeration": "BasqueHistoricalTerritory",
        "constructor": "Alava",
        "foral_territory": "Basque content Alava",
        "ticket_prefix": "VI",
        "expected_norm": "Norma Foral 33/2013, del Impuesto sobre la Renta de las Personas Físicas",
        "adr": "docs/ADR/ADR_2C_gipuzkoa_alava.md",
    },
}

# Todos los territorios de la Oleada 2 (slug -> constructor de `Fiscal_types`): los 15 de régimen
# común de la 2A/2B y los 4 forales de la 2C. Es lo que admiten `prompt-planner` y `verify-scope
# --role planner`.
WAVE2_TERRITORIES: dict[str, str] = {
    **COMMON_REGIME_CCAA,
    **{slug: data["constructor"] for slug, data in FORAL_TERRITORIES.items()},
}

TICKET_PREFIXES: dict[str, str] = {
    **COMMON_REGIME_TICKET_PREFIXES,
    **{slug: data["ticket_prefix"] for slug, data in FORAL_TERRITORIES.items()},
}


def is_foral(ccaa: str) -> bool:
    """Si el slug es uno de los cuatro territorios forales de la Oleada 2C."""
    return ccaa in FORAL_TERRITORIES


def ticket_prefix(ccaa: str) -> str:
    """Sigla de ticket del territorio (`GA`, `NA`, …) o `""` si el slug no es de la Oleada 2."""
    return TICKET_PREFIXES.get(ccaa, "")


ROLES = ("planner", "coder", "oracle", "auditor")

# Máximo de artículos por ticket (`AGENTS.md` §5.3: 1 a 3 artículos relacionados).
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
    """Todos los backlogs que la cola sabe leer, en orden estable.

    Primero la fusión del Integrador (de ahí salen los tickets de la Oleada 2 ya registrados) y
    detrás los fragmentos del Planner de **todas** las oleadas con spec congelada, en el orden que
    fija `scripts/backlog_fragments.py`: los de la Oleada 2 primero —para que nada que ya dependía
    de su orden cambie— y después los estatales (`docs/wave4_backlog/`, `docs/wave5_backlog/`, …).
    """
    paths: list[Path] = []
    aggregated = root / AGGREGATED_BACKLOG
    if aggregated.is_file():
        paths.append(aggregated)
    paths.extend(backlog_fragments.fragment_paths(root))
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


def norms_for_backlog(root: Path, backlog: dict) -> list[dict]:
    """Normas fijadas que modela un fragmento estatal, en el orden de su `source_norm`/`norm_ids`.

    Los fragmentos estatales no tienen `ccaa`: la fuente legal son los ids del
    `sources/MANIFEST.json` que declaran. Si el MANIFEST de este checkout no tiene una entrada, se
    cae al `source` que el propio fragmento congela (`local_path`, `boe_id`, `commit`) para que el
    prompt siga citando la ruta fijada en vez de dejarla vacía.
    """
    manifest = load_manifest(root)
    primary = str(backlog.get("source_norm") or "")
    declared = [primary, *(str(norm) for norm in backlog.get("norm_ids") or [])]
    norms: list[dict] = []
    for norm_id in dict.fromkeys(norm_id for norm_id in declared if norm_id):
        norm = manifest.get(norm_id)
        if norm is not None:
            norms.append(norm)
            continue
        source = backlog.get("source") or {}
        if norm_id == primary and source.get("local_path"):
            norms.append({"id": norm_id, **source})
    return norms


def wrap_backlog(data: dict, path: str) -> dict:
    """Forma cargada de un fragmento: ruta, nombre, `freeze` normalizado y sus tickets.

    El nombre va en `ccaa` por herencia de la Oleada 2, pero un fragmento estatal no declara
    `ccaa`: se llama por su `identifier` (`sociedades`, `isd_donaciones`), que es lo que devuelve
    `backlog_fragments.fragment_slug`. La fusión del Integrador no es un fragmento y se queda sin
    nombre propio.
    """
    rel = Path(path)
    is_fragment = rel != AGGREGATED_BACKLOG
    slug = data.get("ccaa")
    if not slug and is_fragment:
        slug = backlog_fragments.fragment_slug(data, rel)
    return {
        "path": path,
        "ccaa": slug,
        "wave": backlog_fragments.fragment_wave(data, rel) or data.get("wave"),
        "tax": data.get("tax"),
        "identifier": data.get("identifier"),
        "source_norm": data.get("source_norm"),
        "norm_ids": [str(norm) for norm in data.get("norm_ids") or []],
        "source": data.get("source") or {},
        "freeze": data.get("planner_freeze") or {},
        "tickets": [ticket for ticket in data.get("tickets") or [] if isinstance(ticket, dict)],
    }


def load_wave2(root: Path = ROOT) -> list[dict]:
    """Backlogs de todas las oleadas ya cargados, en orden estable de ruta."""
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
            "(AGENTS.md §5.3)"
        )
    if not ticket.get("edge_classes_strict"):
        problems.append("el ticket no declara `edge_classes_strict: true` (estándar de la Oleada 2)")
    if not ticket.get("oracle_test_file"):
        problems.append("el ticket no declara `oracle_test_file`: el Oracle no tendría dónde escribir")
    return problems


def require_frozen(ticket: dict, backlog: dict, *, role: str) -> list[str]:
    """Problemas de congelación, con el rol que los sufre delante para que el mensaje sea útil."""
    return [f"[{role}] {problem}" for problem in freeze_problems(ticket, backlog)]


# Estados de contrato que impiden lanzar: el contrato no está decidido y un prompt convertiría una
# propuesta en código (ADR 038 §17.5 y §17.10).
LAUNCH_BLOCKING_CONTRACT_STATES = ("bloqueado", "dependencia_pendiente")


def launch_gate_problems(ticket: dict, backlog: dict) -> list[str]:
    """Por qué no se puede lanzar Coder ni Oracle sobre este ticket (ADR 038 §17.10).

    `launch: false` no es una nota al margen: es la decisión del Planner de que el ticket no se
    lanza hasta que la revisión personal la levante. Un `contract_state` bloqueado —o un scope
    bloqueado dentro de un ticket que publica otros— tampoco se lanza.

    Es la **única** lectura de la puerta: la comparten la planificación de la cola
    (`run_wave2_queue.plan_of`), la emisión de prompts (`build_coder_prompt`,
    `build_oracle_prompt` y `prompt-coder`/`prompt-oracle`), la expansión del *scheduler*
    (`wave2c_scheduler.expand_planner`) y la ejecución (`_launch` y `launchable`). Dos lecturas
    distintas de «esto no se lanza» es la forma de que una de las dos se olvide.
    """
    problems: list[str] = []
    identifier = str(ticket.get("id") or "?")
    if ticket.get("launch") is False:
        gate = " ".join(str(ticket.get("launch_gate") or "").split())
        problems.append(
            f"{identifier}: 'launch' es false"
            + (f" (condición de lanzamiento: {gate})" if gate else "; no declara 'launch_gate'")
        )
    state = str(ticket.get("contract_state") or "").strip()
    if state in LAUNCH_BLOCKING_CONTRACT_STATES:
        problems.append(f"{identifier}: 'contract_state' es '{state}' y el contrato no está decidido")
    blocked = [
        str(entry.get("scope"))
        for entry in ticket.get("scope_states") or []
        if isinstance(entry, dict) and entry.get("state") == "bloqueado"
    ]
    if blocked:
        problems.append(
            f"{identifier}: scope(s) bloqueado(s) en 'scope_states': {', '.join(blocked)}"
        )
    return problems


def require_launchable(ticket: dict, backlog: dict, *, role: str) -> list[str]:
    """Problemas de lanzamiento con el rol delante.

    El rol `auditor` queda fuera: audita lo ya entregado y su puerta es `verify-scope`. El Planner
    tampoco se bloquea aquí: no implementa el contrato, lo congela.
    """
    if role not in ("coder", "oracle"):
        return []
    return [f"[{role}] {problem}" for problem in launch_gate_problems(ticket, backlog)]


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
    if role == "auditor":
        # El Blind Auditor no corrige: lee el diff y deja su veredicto. Su único fichero es el
        # cierre; un hallazgo vuelve a la rama del Coder o del Oracle, no lo arregla él.
        return [report_path(str(ticket["id"]), "auditor")]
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


def norm_reference_line(norm: dict) -> str:
    """Ruta y procedencia de una entrada del MANIFEST, como la citan los prompts."""
    if norm.get("source_kind") == "foral_official_pdf":
        return (
            f"{norm['local_path']} (texto derivado del PDF oficial `{norm.get('original_path', '')}`, "
            f"SHA-256 {str(norm.get('original_sha256', ''))[:12]}…, consolidado a "
            f"{norm.get('consolidated_as_of', '?')}; ADR 008)"
        )
    return f"{norm['local_path']} ({norm.get('boe_id', '')}, commit {norm.get('commit', '')})"


def norm_references(root: Path, ccaa: str) -> tuple[str, str]:
    """(ruta fijada de la norma, id del MANIFEST) de una comunidad, o ("", "") si no está."""
    norm = norm_for_ccaa(root, ccaa)
    if norm is None:
        return "", ""
    return norm_reference_line(norm), str(norm["id"])


def territory_slug(ticket: dict, backlog: dict) -> str:
    """Slug de territorio de la Oleada 2 del ticket, o `""` si el ticket es de una norma estatal."""
    ccaa = str(ticket.get("ccaa") or backlog.get("ccaa") or "")
    return ccaa if ccaa in WAVE2_TERRITORIES else ""


def norm_references_for_ticket(root: Path, ticket: dict, backlog: dict) -> tuple[str, str]:
    """(línea con las normas fijadas del ticket, id de la principal).

    Un ticket de la Oleada 2 modela la norma autonómica de su comunidad (la del MANIFEST con ese
    `ccaa`). Uno de las oleadas estatales no tiene comunidad: sus normas son las que el fragmento
    declara en `source_norm`/`norm_ids` (ids de `sources/MANIFEST.json`). Rara vez es una sola —el
    ISD modela la Ley 29/1987 con el Código Civil y la norma de financiación autonómica— y el
    prompt las cita todas, porque todas son texto admisible del ticket.
    """
    ccaa = territory_slug(ticket, backlog)
    if ccaa:
        return norm_references(root, ccaa)
    norms = norms_for_backlog(root, backlog)
    if not norms:
        return "", str(backlog.get("source_norm") or "")
    line = "; ".join(f"{norm_reference_line(norm)} [{norm['id']}]" for norm in norms)
    return line, str(norms[0]["id"])


def prompt_scope(root: Path, ticket: dict, backlog: dict) -> dict:
    """Cómo nombra el prompt al ticket: oleada, sujeto y norma fijada.

    Los prompts son los mismos para las dos clases de ticket: lo único que cambia es cómo se
    nombra al sujeto. Un ticket de la Oleada 2 es de una **comunidad** y su norma es la ley
    autonómica; uno de las oleadas estatales (`docs/wave4_backlog/`, `docs/wave5_backlog/`, …) es
    de una **norma estatal** y su fragmento no tiene `ccaa`.
    """
    ccaa = territory_slug(ticket, backlog)
    norm_line, norm_id = norm_references_for_ticket(root, ticket, backlog)
    if ccaa:
        return {
            "wave": "Oleada 2",
            "wave_detail": "Oleada 2 (capa territorial del IRPF)",
            "subject": f"comunidad `{ccaa}`",
            "auditor_subject": f"territorio `{ccaa}`",
            "norm_label": "Norma fijada de la comunidad",
            "norm_line": norm_line,
            "norm_id": norm_id,
        }
    wave = str(backlog.get("wave") or "")
    tax = str(backlog.get("tax") or "")
    headline = f"Oleada {wave}" if wave else "Oleada"
    subject = f"norma `{norm_id or backlog.get('ccaa') or backlog.get('identifier') or ''}`"
    return {
        "wave": headline,
        "wave_detail": f"{headline} (impuesto `{tax}`)" if tax else headline,
        "subject": subject,
        "auditor_subject": subject,
        "norm_label": "Norma fijada",
        "norm_line": norm_line,
        "norm_id": norm_id,
    }


def foral_pdf_warnings(root: Path, ccaa: str) -> str:
    """Avisos obligatorios del Planner cuando la norma se fijó desde un PDF foral (ADR 008 §3-4)."""
    norm = norm_for_ccaa(root, ccaa)
    if not norm or norm.get("source_kind") != "foral_official_pdf":
        return ""
    as_of = norm.get("consolidated_as_of", "?")
    pdf = norm.get("original_path", "")
    return f"""
## Avisos obligatorios de la fuente (ADR 008)

1. **Vigencia posterior a {as_of}.** El texto consolidado de la Diputación está actualizado a
   {as_of}. Antes de congelar, revisa en el boletín oficial del territorio de 2026 las Normas
   Forales y Decretos Forales Normativos posteriores a esa fecha que modifiquen esta norma con
   efectos en el período 2026. Cada uno que afecte a un precepto que modelas va a `open_doubts`
   con `needs_adr: true` (para `docs/ADR/ADR_2C_navarra_bizkaia.md`) y se fija como norma
   adicional con el procedimiento de ADR 008; nunca lo copies de una fuente no fijada.
2. **Cada tabla contra el PDF.** El `.md` se deriva con `pdftotext -layout`: las palabras son
   exactas, pero una tabla puede salir con las columnas mal partidas. Toda tabla que congeles
   (escala, mínimos, deducciones por discapacidad o dependencia, coeficientes) la contrastas fila a
   fila y columna a columna con `{pdf}`, y anotas en el fragmento qué tablas verificaste.
"""


def adr_paths(root: Path) -> list[str]:
    """Todos los ADR de `docs/ADR/` salvo la plantilla, en orden: los prompts los listan enteros
    para que un ADR nuevo llegue a Planners, Coders y Oracles sin tocar este script.

    Van primero los numerados (`NNN-titulo.md`) y después los de territorio de la Oleada 2C
    (`ADR_2C_<territorios>.md`, uno por máquina y nunca compartido): sus apartados también se
    filtran por ticket y por territorio como los de la 2A/2B.
    """
    directory = root / "docs" / "ADR"
    if not directory.is_dir():
        return []
    numbered = [
        f"docs/ADR/{path.name}"
        for path in sorted(directory.glob("[0-9][0-9][0-9]-*.md"))
        if not path.name.startswith("000-")
    ]
    territorial = [f"docs/ADR/{path.name}" for path in sorted(directory.glob("ADR_2C_*.md"))]
    return numbered + territorial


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
    "- Suelo `$0` en toda deducción **en cuota** (estatal o autonómica) y en **cada sumando de esa\n"
    "  deducción**, y solo donde el precepto lo dice: un gasto, una base, una cuota, una cotización y\n"
    "  cada sumando suyo **conservan su signo** (ADR 003 §4.1 y ADR 023 §2; ADR 028 §0).\n"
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

# Guía de reparación para el Coder y el Oracle (auditoría `docs/RATTLE_PATTERNS_AUDIT.md`, patrones
# P1–P4). Texto genérico y sin nada del módulo de ningún rol: inyectarlo al Oracle no rompe su ceguera.
REPAIR_LOOP = (
    "## Bucle de reparación (cuando `clerk` o una puerta fallan)\n"
    "- Corrige **de uno en uno** y repite el mismo comando: Catala se detiene en el primer error de cada\n"
    "  módulo, así que el siguiente aparece al arreglar este. Un error de sintaxis (`>` inicial, `€`,\n"
    "  paréntesis) manda sobre el resto: arréglalo primero.\n"
    "- Salida larga de `clerk`: filtra con `… 2>&1 | grep -A6 ERROR` y lee primero `fichero:posición` y\n"
    "  la primera frase del mensaje, no la caja entera.\n"
    "- **Copia los nombres, no los adivines**: scopes, campos y sub-scopes salen de la\n"
    "  `catala-metadata` congelada de más abajo y de `docs/SYMBOLS_INDEX.md`.\n"
    "- **Nunca pases una puerta debilitándola**: no borres, comentes ni relajes un caso, un umbral o\n"
    "  una aserción, ni cambies un valor esperado para que cuadre con tu código, ni añadas `not cond`\n"
    "  para callar un `Conflict` (`AGENTS.md` §1.2 y §5.14). Si el BOE no sostiene lo que pide la spec o\n"
    "  un caso, cierra con la duda en `open_doubts` (artículo y qué diverge) en lugar de forzar el verde.\n"
)


# --------------------------------------------------------------------------------------------
# Red de seguridad de la 2B (docs/archive/HANDOFF_2C.md §4)
# --------------------------------------------------------------------------------------------

# Los diez errores que se repitieron en la Oleada 2B, redactados como checklist accionable. Es el
# **único sitio** donde viven: `docs/WAVE2C_SAFETY_NET.md` se genera de aquí
# (`python3 scripts/orchestrate_wave2.py safety-net`, y un test comprueba que no se desfasa), y los
# prompts los toman de aquí. `roles` dice a quién se le inyecta cada regla: el Planner (común y
# foral) y el Auditor reciben las diez; el Coder y el Oracle, solo las que les tocan (redondeo
# único, tests que corren y fronteras). Ninguna lleva nada del módulo del Coder: son reglas
# genéricas con su precedente, así que inyectarlas al Oracle no rompe su ceguera.
SAFETY_NET_RULES: tuple[dict, ...] = (
    {
        "id": 1,
        "title": "Redondeo único",
        "check": (
            "Todo intermedio que no sea un importe legal va en `decimal`; se convierte a `money` una"
            " sola vez, en el último paso. Un `internal … content money` entre dos operaciones"
            " redondea dos veces: el Planner lo congela ya en `decimal` y el Auditor lo rechaza."
        ),
        "precedents": "W2-CV-20, W2-CM-09, W2-CL-05",
        "adr": "ADR 003 §3.d; ADR 004 §10; ADR 007 §16 y §18",
        "roles": ("planner", "coder", "oracle", "auditor"),
    },
    {
        "id": 2,
        "title": "Primero acotar, después prorratear",
        "check": (
            "Cuando el texto reparte «la deducción» entre contribuyentes, el tope se aplica antes del"
            " reparto. Solo cuando lo que se reparte es «el límite máximo» se prorratea el límite"
            " antes de compararlo."
        ),
        "precedents": "W2-AS-17, W2-IB-11",
        "adr": "ADR 007 §6; ADR 006 §18",
        "roles": ("planner", "auditor"),
    },
    {
        "id": 3,
        "title": "Alcance literal de topes y prorrateos",
        "check": (
            "Un tope o un prorrateo alcanza exactamente a los preceptos que el artículo enumera, ni"
            " uno más ni uno menos: art. 4.Dos de la Comunitat Valenciana, solo q).2, q).3, r) y s);"
            " art. 10.3.a) de Castilla y León, arts. 3 a 5 incluido el 4.4. Anota en el ticket la"
            " lista enumerada y compruébala contra el texto."
        ),
        "precedents": "W2-CV-13, W2-CL-05",
        "adr": "ADR 005 §21; ADR 007 §18",
        "roles": ("planner", "auditor"),
    },
    {
        "id": 4,
        "title": "Discapacidad «intelectual o mental permanente ≥ 33 %»",
        "check": (
            "`DisabilityLevel` no distingue el tipo de discapacidad: cuando el texto exige"
            " discapacidad intelectual o mental permanente igual o superior al 33 %, el scope"
            " declara un `boolean` propio para esa circunstancia, además del grado."
        ),
        "precedents": "W2-CV-07, W2-CV-11",
        "adr": "ADR 005 §19 y §20",
        "roles": ("planner", "auditor"),
    },
    {
        "id": 5,
        "title": "Fragmento completo al congelar",
        "check": (
            "Cada `produces[].scope` tiene que estar declarado en la `catala-metadata` del ticket y"
            " cada `zero_divisor_fields` tiene que ser un campo de su interfaz (`input`/`context`"
            " de un scope o `data` de una estructura de esa metadata). Lo comprueban"
            " `scripts/check_repo.py` y `scripts/wire_wave2.py` (también con `--check`)."
        ),
        "precedents": "W2-IB-11 (`produces` sin scope), W2-LR-14 (`zero_divisor_fields` sin campo)",
        "adr": "docs/archive/HANDOFF_2C.md §4.5",
        "roles": ("planner", "auditor"),
    },
    {
        "id": 6,
        "title": "Tests que corren",
        "check": (
            "Cada caso lleva el atributo exacto `#[test]` dentro de un bloque ```catala```:"
            " `##[test]`, `#[Test]` o `# [test]` no ejecutan nada y `clerk test` informa de «0"
            " fallos» sobre cero casos. Lo bloquean `check_repo.py` y `cross_check_wave2.py`."
        ),
        "precedents": "W2-CB-05, W2-CB-09",
        "adr": "ADR 007 §17",
        "roles": ("planner", "coder", "oracle", "auditor"),
    },
    {
        "id": 7,
        "title": "Fronteras con sus tres literales",
        "check": (
            "Cada umbral `u` de `boundary_thresholds` lleva tests con los literales `$u-0.01`, `$u`"
            " y `$u+0.01` (y `$0` en `$0` y `$0.01`); `scripts/check_boundaries.py` tiene que"
            " quedar en verde."
        ),
        "precedents": "13 tickets de la línea Luffy entraron sin ellos",
        "adr": "AGENTS.md §2 (Test & Oracle) y §3",
        "roles": ("planner", "coder", "oracle", "auditor"),
    },
    {
        "id": 8,
        "title": "Contratos de sub-scope sin `from_name`",
        "check": (
            "Un `consumes` con `via: subscope` enlaza el sub-scope entero: va sin `from_name` (o"
            " con `from_name: null`), y el sub-scope tiene que estar declarado en la"
            " `catala-metadata` del ticket."
        ),
        "precedents": "W2-CL-15, W2-AN-12, W2-CA-18",
        "adr": "docs/archive/HANDOFF_2C.md §4.8",
        "roles": ("planner", "auditor"),
    },
    {
        "id": 9,
        "title": "`verify-scope` con `--base`",
        "check": (
            "En una rama que no nace de `main` (integración, rama de otra máquina, rama del Coder"
            " en la auditoría *streaming*), `verify-scope` se corre con `--base <commit del que"
            " arrancaste>`: con la base por defecto da falsos positivos."
        ),
        "precedents": "ramas de Luffy contra `main`",
        "adr": "docs/archive/HANDOFF_2C.md §4.9",
        "roles": ("planner", "auditor"),
    },
    {
        "id": 10,
        "title": "Integrar tras fusionar",
        "check": (
            "Tras fusionar, usa `python3 scripts/integrate_wave2.py <ticket>` para registrar el ticket"
            " en `docs/WAVE2_BACKLOG.json` y actualizar su fila de `docs/COVERAGE.md`. Regenera el"
            " índice de símbolos con `python3 scripts/generate_symbol_index.py` y la sección de progreso"
            " con `python3 scripts/build_coverage.py`."
        ),
        "precedents": "cola de la 2B (f7375d9)",
        "adr": "docs/archive/HANDOFF_2C.md §4.10",
        "roles": ("planner", "auditor"),
    },
)

SAFETY_NET_DOC = "docs/WAVE2C_SAFETY_NET.md"


def safety_net_rules(role: str) -> list[dict]:
    """Las reglas de la red de seguridad que se le inyectan a un rol, en orden."""
    return [rule for rule in SAFETY_NET_RULES if role in rule["roles"]]


def render_safety_net(role: str) -> str:
    """Sección de prompt con la checklist de la red de seguridad de un rol."""
    rules = safety_net_rules(role)
    if not rules:
        return ""
    scope = (
        "las diez reglas"
        if len(rules) == len(SAFETY_NET_RULES)
        else "solo las reglas que tocan a tu rol"
    )
    lines = [
        "## Red de seguridad de la Oleada 2B (checklist obligatoria)",
        "",
        f"El handoff archivado (`docs/archive/HANDOFF_2C.md` §4) recoge los errores de la 2B."
        f" Consulta la lista completa en `{SAFETY_NET_DOC}`.",
        f"{scope}. Marca cada casilla antes de entregar.",
        "",
    ]
    for rule in rules:
        lines.append(f"- [ ] **{rule['id']}. {rule['title']}.** {rule['check']}")
        lines.append(f"  Precedente: {rule['precedents']}. Respaldo: {rule['adr']}.")
    return "\n".join(lines) + "\n"


def render_safety_net_doc() -> str:
    """`docs/WAVE2C_SAFETY_NET.md`, generado desde `SAFETY_NET_RULES` (no se edita a mano)."""
    role_names = {"planner": "Planner", "coder": "Coder", "oracle": "Oracle", "auditor": "Auditor"}
    lines = [
        "# Red de seguridad de la Oleada 2C (lecciones de la 2B)",
        "",
        "<!-- Generado por `python3 scripts/orchestrate_wave2.py safety-net > docs/WAVE2C_SAFETY_NET.md`"
        " desde `SAFETY_NET_RULES`; no se edita a mano. -->",
        "",
        "Los diez errores recurrentes de la Oleada 2B quedaron registrados en el §4 del",
        "[handoff archivado](archive/HANDOFF_2C.md). En los prompts de `scripts/orchestrate_wave2.py`,",
        "el Planner (común y foral) y el",
        "Auditor reciben las diez; el Coder y el Oracle, solo las que les tocan.",
        "",
        "| # | Regla | Roles | Respaldo |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for rule in SAFETY_NET_RULES:
        roles = ", ".join(role_names[role] for role in rule["roles"])
        lines.append(f"| {rule['id']} | {rule['title']} | {roles} | {rule['adr']} |")
    lines.append("")
    for rule in SAFETY_NET_RULES:
        lines.extend(
            [
                f"## {rule['id']}. {rule['title']}",
                "",
                f"- [ ] {rule['check']}",
                f"- Precedente: {rule['precedents']}.",
                f"- Respaldo: {rule['adr']}.",
                "",
            ]
        )
    return "\n".join(lines)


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


def render_boe_excerpts(excerpts: dict, norm_line: str = "", norm_label: str = "Norma fijada de la comunidad") -> str:
    """Sección del prompt con el texto literal del BOE ya resuelto.

    `norm_label` es cómo se nombra la fuente: «de la comunidad» en la Oleada 2 y «Norma fijada» a
    secas en los tickets estatales, que no tienen comunidad.
    """
    norm = f"{norm_label} (el único texto admisible): `{norm_line}`.\n" if norm_line else ""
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
    """(agujas del ticket, agujas de sus artículos, agujas de su comunidad) para filtrar los ADR.

    Un ticket estatal no tiene comunidad (`territory_slug` devuelve `""`): se filtra solo por su
    `id`, que es lo que un ADR cita cuando habla de él.
    """
    ticket_needles: list[str] = []
    ticket_id = str(ticket.get("id") or "")
    if ticket_id:
        ticket_needles.append(_fold(ticket_id))
    article_needles: list[str] = []
    for article in ticket.get("articles") or []:
        article_needles.extend(_article_needles(article))
    ccaa = territory_slug(ticket, backlog)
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
    """Prompt del Planner de un territorio. Los forales tienen su variante (ley propia)."""
    if is_foral(ccaa):
        return build_foral_planner_prompt(root, ccaa)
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

Lee ANTES de escribir nada, enteros: `AGENTS.md` (§2, §3 y §5), `docs/PLAN.md`,
`docs/GLOSSARY.md`, `docs/CATALA_1X_SPEC.md`, `docs/wave2_backlog/schema.json`,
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
- **Obligatorio antes de entregar:** `python3 scripts/wire_wave2.py {ccaa} --typecheck` en verde
  (cablea en un worktree temporal, pasa `clerk typecheck` y lo borra; no toca tu árbol). Catala da
  el primer error de cada módulo: repite hasta que salga OK.
{closing_report}
- Cada `consumes[].name` debe ser un `input`/`context` declarado en el `scope` de tu
  `catala-metadata` y cada `produces[].name` un `output`; lo comprueba `check_repo.py`. Un nombre
  que el scope congelado no declara (consumir `general_tax_base` donde la escala declara
  `general_taxable_base`) deja el repo en rojo al congelar, sin esperar a integrar el ticket.
- Informe final: tickets y artículos de cada uno, umbrales extraídos, clases de entrada, notas
  2027 excluidas, `incompatibilities` y `global_caps` declaradas y dudas abiertas (con `needs_adr`
  cuando la duda pida un ADR).

{render_safety_net("planner")}"""


def build_foral_planner_prompt(root: Path, ccaa: str) -> str:
    """Prompt del Planner de un territorio foral (Oleada 2C): la ley foral completa, no un tramo.

    Comparte con el de régimen común el contrato del fragmento (`docs/wave2_backlog/schema.json`,
    `verify-scope`, cableable por `wire_wave2.py`) y la red de seguridad de la 2B, pero cambia lo
    que el Planner recorre y lo que puede consumir: la norma foral entera (escala, mínimos,
    reducciones y deducciones propios), partida en tickets de 1 a 3 artículos homogéneos, sin
    heredar nada de `src/lirpf/2026/`, y con las dudas dirigidas al ADR de su territorio.
    """
    territory = FORAL_TERRITORIES[ccaa]
    norm_line, norm_id = norm_references(root, ccaa)
    prefix = territory["ticket_prefix"]
    constructor = territory["constructor"]
    adr = territory["adr"]
    siblings = ", ".join(f"`{slug}`" for slug in FORAL_TERRITORIES if slug != ccaa)
    closing_report = (
        f"- Escribe también `{planner_report_path(ccaa)}` con el esquema de\n"
        "  `docs/ticket_reports/schema.json`."
        if planner_report_admitted(ccaa)
        else f"- No escribas `{planner_report_path(ccaa)}`: `verify-scope --role planner`\n"
        "  solo admite el fragmento."
    )
    return f"""Proyecto Quod: Oleada 2C (regímenes forales del IRPF), rol **Legal Planner**.
Territorio foral: `{ccaa}` — {territory['name']} ({territory['regime']}).
Identificador de `Fiscal_types` (ADR 001): `{territory['enumeration']}` `{constructor}`; como
`ForalTerritory`, `{territory['foral_territory']}`. Sigla de ticket: `W2-{prefix}-NN`.

**Este territorio tiene ley propia del IRPF**: no es un tramo autonómico de la LIRPF. El art. 4.2
LIRPF deja fuera de la ley estatal «los regímenes tributarios forales de concierto y convenio
económico en vigor, respectivamente, en los Territorios Históricos del País Vasco y en la
Comunidad Foral de Navarra»: la escala, los mínimos, las reducciones y las deducciones son los de
la norma foral, y nada se hereda de `src/lirpf/2026/` ni de otro territorio ({siblings}).

Lee ANTES de escribir nada, enteros: `AGENTS.md` (§2, §3 y §5), `docs/PLAN.md`,
`docs/GLOSSARY.md` (§ Territorios forales), `docs/CATALA_1X_SPEC.md`,
`docs/wave2_backlog/schema.json`, `sources/README.md`, `{SAFETY_NET_DOC}` y todos los ADR:
{adr_reading_list(root)}.

Texto legal fijado de este territorio (el único admisible):
- `{norm_line}`
- Entrada del MANIFEST: `{norm_id}` (no inventes rutas ni cifras de otra norma).
- Norma matriz prevista: {territory['expected_norm']}. Si la fijada en el MANIFEST es otra, manda
  la del MANIFEST y la discrepancia va a `open_doubts` con `needs_adr: true`.
{foral_pdf_warnings(root, ccaa)}
Tu entrega es UN fichero: `docs/wave2_backlog/{ccaa}.json`. No escribes Catala ni tocas `src/`, y
no escribes el ADR del territorio (lo redacta el Opus de esta máquina con tus dudas).

## Qué cambia frente al Planner de régimen común

1. **La ley completa, no un tramo.** Recorre la norma fijada entera con efectos en la
   liquidación de 2026: hecho imponible y exenciones, contribuyente, período impositivo y
   devengo, rendimientos (trabajo, capital inmobiliario y mobiliario, actividades), ganancias y
   pérdidas, imputaciones de renta, integración y compensación de bases, reducciones de la base,
   mínimos o reducciones personales y familiares (o su forma foral de deducción), escala o
   escalas, cuota íntegra, deducciones, cuota líquida y cuota diferencial. Deja
   `article_coverage` con cada artículo: el ticket que lo cubre o, en `out_of_scope`, el motivo
   por el que no se modela (gestión, obligaciones formales, infracciones, procedimiento).
2. **Sin herencia de la Oleada 1.** Ningún `consumes` sale de un ticket `W1-*` ni de un módulo de
   `src/lirpf/2026/`, y ningún módulo hace `> Using` de ellos: solo `Fiscal_types` y
   `Fiscal_math` (tipos compartidos y `ProgressiveScale`, `AGENTS.md` §1.3). Si el precepto foral
   reproduce el estatal, se modela el foral con su propio texto; si **remite** expresamente a la
   LIRPF o a otra norma, la remisión va a `open_doubts` con `needs_adr: true` en lugar de
   enlazarla con un módulo de la Oleada 1.
3. **Partición en tickets de 1 a 3 artículos homogéneos** (`AGENTS.md` §5.3): un bloque de
   rendimientos, una escala, un bloque de mínimos o de deducciones con la misma estructura.
   Prohibido meter artículos heterogéneos en un ticket. Los `produces`/`consumes` enlazan tickets
   del propio territorio (`from: "W2-{prefix}-NN"`), y `batch_order` respeta esas dependencias:
   primero los rendimientos y las bases, después la escala, los mínimos y las deducciones, y el
   cierre de la cuota al final.
4. **Rutas y nombres.** `target_file` en `src/ccaa/2026/{ccaa}/<modulo>.catala_en.md`, con
   `module_name` `{constructor}_<bloque>` (p. ej. `{constructor}_scale`); `test_file` y
   `oracle_test_file` en `src/ccaa/tests/test_<modulo>.catala_en.md` y
   `src/ccaa/tests/test_<modulo>_oracle.catala_en.md`. Los nombres de los scopes llevan el
   prefijo `{constructor}` y no chocan con los de las 15 comunidades ni con los de los otros
   territorios forales.
5. **El territorio en los scopes.** El módulo ya es del territorio: el territorio no es una
   entrada de cada scope. Si un scope necesita la residencia (el cierre, una regla de
   residencia), toma `Fiscal_types.{territory['enumeration']}` o `Fiscal_types.ForalTerritory`,
   **nunca** `CommonRegimeAutonomousCommunity`.
6. **Las dudas, a su ADR de territorio.** Toda ambigüedad que no resuelva el texto fijado va a
   `open_doubts` del fragmento con `needs_adr: true` y cita `{adr}`, el ADR de este territorio
   (uno por máquina y nunca compartido). El Manual Práctico de Renta de la AEAT no cubre este
   territorio: un tope ambiguo no se «contrasta» con él; se deja como duda.
7. **Redacciones de 2027.** Se transcribe solo la redacción vigente en 2026. Lo que solo aparece
   en una nota con efectos 1 de enero de 2027 se excluye y se anota en `excluded_2027_notes`; si
   la reforma está en el cuerpo, se pide la instantánea `pre2027` al orquestador como duda.

## Qué tiene que llevar el fragmento (`docs/wave2_backlog/schema.json`)

1. `ccaa: "{ccaa}"`, `wave: 2`, `source_norm: "{norm_id}"`, `identifier: "{constructor}"` y
   `regime: "foral"`.
2. `planner_freeze` con la **`catala-metadata` congelada** de todos los módulos del territorio y
   su `catala_metadata_sha256` (SHA-256 del texto, sin normalizar). Sin ella `prompt-coder` y
   `prompt-oracle` se niegan a arrancar.
3. `tickets`, cada uno con `id` (`W2-{prefix}-NN`, único en todos los fragmentos), `module_name`,
   `ccaa`, `articles` (1 a 3), `target_file`, `test_file`, `oracle_test_file`, `scopes`,
   `boundary_thresholds` (solo los límites con los que se compara una entrada; las cuantías fijas
   van en `fixed_amounts`), `edge_classes` (las de `scripts/check_boundaries.py`) con
   `zero_divisor_fields` cuando el módulo divida por una entrada, `edge_classes_strict: true`,
   `produces`, `consumes`, `catala_metadata` y `catala_metadata_sha256`.
4. `incompatibilities` y `global_caps`: **obligatorias, aunque sean `[]`**, con la forma del
   esquema (deducciones como `<scope>.<salida>`, `chooser` «contribuyente» o «modelo», `scope`
   de la lista cerrada que nombra la unidad que agota el tope).
5. `open_doubts` (con `needs_adr` y la cita de `{adr}`), `article_coverage`, `out_of_scope` y
   `excluded_2027_notes`.

## Reglas de modelado que no cambian

- **Texto literal.** Todo párrafo legal que se copie a un módulo existe byte a byte en
  `{norm_id}`; `scripts/check_legal_text.py` lo compara contra `sources/`.
- **Redondeo único (ADR 003 §3.d)**: magnitudes compuestas en `decimal` y una sola conversión a
  `money`; la escala foral con `Fiscal_math.ProgressiveScale`, sin reimplementar la aritmética.
- **Acotaciones (ADR 003 §4.1 y §3.e.2)**: deducciones en cuota con suelo `$0`; cuotas de
  titularidad, porcentajes y fracciones que prorratean, en `[0, 1]`.
- **Excepciones con `label`/`exception`** (`AGENTS.md` §1.2): las incompatibilidades que la ley
  resuelve las resuelve el scope; las que deja elegir, el llamador.
- **El nombre de fichero casa con su `> Module`**, y `mktemp -d`, nunca un `/tmp` fijo.

## Cierre

- Escribe `docs/wave2_backlog/{ccaa}.json` y nada más (lo comprueba
  `python3 scripts/orchestrate_wave2.py verify-scope {ccaa} --role planner`, con `--base` si tu
  rama no nace de `main`).
- Antes de terminar: `python3 scripts/check_boundaries.py` y `python3 scripts/check_repo.py` en
  verde, y `python3 scripts/orchestrate_wave2.py list --ccaa {ccaa}` listando tus tickets con su
  congelación.
- **No ejecutes `python3 scripts/wire_wave2.py {ccaa}`** (escribiría fuera de tu fragmento): el
  cableado es del Integrador. Garantiza que el fragmento sea **cableable y compile**: nombres únicos
  frente a los demás territorios, fichero igual a su `> Module`, ids con la sigla `{prefix}`, cada
  enumeración o estructura que use la metadata declarada en ella, sin nombres repetidos dentro de
  un `scope`, y los `using_modules` que necesite (`Fiscal_math` si usa `Fiscal_math.…`).
- **Obligatorio antes de entregar:** `python3 scripts/wire_wave2.py {ccaa} --typecheck` en verde.
  Cablea tu fragmento en un worktree temporal, pasa `clerk typecheck` y lo borra: no toca tu árbol.
  Catala da el primer error de cada módulo, así que repite hasta que salga OK.
{closing_report}
- Cada `consumes[].name` es un `input`/`context` del `scope` de tu `catala-metadata` y cada
  `produces[].name` un `output`; lo comprueba `check_repo.py`.
- Informe final: tickets y artículos de cada uno, artículos fuera de alcance y por qué, umbrales,
  clases de entrada, `incompatibilities`, `global_caps` y dudas abiertas para `{adr}`.

{render_safety_net("planner")}"""


def build_coder_prompt(root: Path, ticket: dict, backlog: dict) -> str:
    ticket_id = str(ticket["id"])
    problems = require_launchable(ticket, backlog, role="coder")
    if problems:
        raise ValueError(
            f"{ticket_id}: no se emite prompt de Coder: " + "; ".join(problems)
        )
    scope = prompt_scope(root, ticket, backlog)
    metadata = catala_metadata_of(ticket, backlog).strip()
    scopes = "\n".join(f"- {scope_name}" for scope_name in ticket.get("scopes") or []) or "- (los de la spec)"
    thresholds = ", ".join(str(t) for t in ticket.get("boundary_thresholds") or []) or "(no aplica)"
    articles = ", ".join(str(a) for a in ticket.get("articles") or [])
    target_file = str(ticket.get("target_file") or "")
    test_file = str(ticket.get("test_file") or "")
    return f"""Proyecto Quod: {scope['wave_detail']}, rol **Catala Coder**.
Ticket `{ticket_id}` — {scope['subject']} — artículos: {articles}.

{CHEATSHEET}
{REPAIR_LOOP}
{render_safety_net("coder")}
{render_boe_excerpts(extract_boe_excerpts(root, ticket), scope['norm_line'], scope['norm_label'])}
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
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures --skip-coverage && python3 scripts/check_contracts.py && python3 scripts/check_boundaries.py && python3 scripts/orchestrate_wave2.py verify-scope {ticket_id} --role coder`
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
    problems = require_launchable(ticket, backlog, role="oracle")
    if problems:
        raise ValueError(
            f"{ticket_id}: no se emite prompt de Oracle: " + "; ".join(problems)
        )
    scope = prompt_scope(root, ticket, backlog)
    metadata = catala_metadata_of(ticket, backlog).strip()
    articles = ", ".join(str(a) for a in ticket.get("articles") or [])
    thresholds = ", ".join(str(t) for t in ticket.get("boundary_thresholds") or []) or "(no aplica)"
    edges = ", ".join(str(e) for e in ticket.get("edge_classes") or []) or "(no declaradas)"
    oracle_test_file = str(ticket.get("oracle_test_file") or "")
    # La escala autonómica es de la Oleada 2; un ticket estatal tiene la escala de su impuesto.
    scale = "escala autonómica" if scope["subject"].startswith("comunidad") else "escala del impuesto"
    return f"""Proyecto Quod: {scope['wave_detail']}, rol **Test & Oracle**.
Ticket `{ticket_id}` — {scope['subject']} — artículos: {articles} — módulo `{ticket.get('module_name')}`.

Eres el Oracle ciego de este ticket. **No leas ni abras el módulo del Coder ni sus tests**: no
forman parte de tu material y no se te dan sus rutas a propósito. Tu valor es que tus casos se
deduzcan del texto legal y de la spec, no de la implementación: si un caso falla, el hallazgo es
que el módulo o la spec están mal, y se escala con el cierre JSON.

{CHEATSHEET}
{REPAIR_LOOP}
{render_safety_net("oracle")}
{render_boe_excerpts(extract_boe_excerpts(root, ticket), scope['norm_line'], scope['norm_label'])}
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
- Los tramos de la {scale} en sus límites (el límite pertenece al tramo inferior,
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
# Blind Auditor (rol 3 de `AGENTS.md` §2)
# --------------------------------------------------------------------------------------------

# Techo del diff que se incrusta en el prompt del Auditor. Un módulo de la Oleada 2 con su texto
# literal ronda las 300-900 líneas; por encima del techo el prompt corta y da el comando exacto
# para leer el resto, en vez de inflar el prompt o cortar en silencio.
AUDITOR_DIFF_LINE_CEILING = 3000


def ticket_files(ticket: dict) -> list[str]:
    """Los tres ficheros que audita el Blind Auditor: módulo, tests del Coder y del Oracle."""
    files = [str(ticket.get(key) or "").strip() for key in ("target_file", "test_file", "oracle_test_file")]
    return list(dict.fromkeys(path for path in files if path))


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=root, text=True, capture_output=True, check=False)


def ticket_diff(root: Path, ticket: dict, base: str = "main") -> dict:
    """Diff de los ficheros del ticket contra `base`, listo para el prompt del Auditor.

    Se compara el árbol de trabajo con el punto de partida de la rama (`git merge-base base
    HEAD`), así que entra lo commiteado y lo que el agente aún no ha commiteado (la auditoría
    *streaming* lee la rama mientras el agente sigue vivo); un fichero nuevo sin rastrear entra
    entero como alta. Si el diff sale vacío y los ficheros existen, el ticket ya está en la base
    (el *backfill* de los tickets de IB, LR y AS que entraron sin auditor): se audita el
    contenido completo de los ficheros (`mode: "full"`). Devuelve `{base, merge_base, mode,
    files, text, lines, truncated, omitted_lines}`; `mode` es `diff`, `full` o `empty`.

    Lanza `ValueError` si `base` no es un commit de este repo.
    """
    if _git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}").returncode != 0:
        raise ValueError(f"la base '{base}' no es un commit de este repo")
    merge = _git(root, "merge-base", base, "HEAD")
    merge_base = merge.stdout.strip() if merge.returncode == 0 and merge.stdout.strip() else base
    files = ticket_files(ticket)

    chunks: list[str] = []
    if files:
        tracked = _git(root, "diff", "--no-color", "--no-ext-diff", merge_base, "--", *files)
        if tracked.stdout.strip():
            chunks.append(tracked.stdout.rstrip("\n"))
        untracked = _git(root, "ls-files", "--others", "--exclude-standard", "--", *files)
        for rel in (line.strip() for line in untracked.stdout.splitlines() if line.strip()):
            body = (root / rel).read_text(encoding="utf-8").splitlines()
            chunks.append(
                "\n".join(
                    [f"diff --git a/{rel} b/{rel}", "new file (sin rastrear)", "--- /dev/null", f"+++ b/{rel}"]
                    + [f"+{line}" for line in body]
                )
            )

    mode = "diff"
    present = [rel for rel in files if (root / rel).is_file()]
    if not chunks:
        if present:
            mode = "full"
            for rel in present:
                chunks.append(f"=== {rel} (completo) ===\n" + (root / rel).read_text(encoding="utf-8").rstrip("\n"))
        else:
            mode = "empty"

    lines = "\n".join(chunks).splitlines()
    truncated = len(lines) > AUDITOR_DIFF_LINE_CEILING
    kept = lines[:AUDITOR_DIFF_LINE_CEILING]
    return {
        "base": base,
        "merge_base": merge_base,
        "mode": mode,
        "files": files,
        "present": present,
        "text": "\n".join(kept),
        "lines": len(kept),
        "truncated": truncated,
        "omitted_lines": len(lines) - len(kept),
    }


def render_ticket_diff(diff: dict) -> str:
    """Sección del prompt del Auditor con el diff (o el contenido completo) del ticket."""
    files = ", ".join(f"`{path}`" for path in diff["files"]) or "(el ticket no declara ficheros)"
    if diff["mode"] == "empty":
        return (
            f"## Diff del ticket contra `{diff['base']}`\n\n"
            f"Ninguno de los ficheros del ticket ({files}) existe ni cambia: no hay nada que auditar.\n"
        )
    if diff["mode"] == "full":
        # A posteriori los ficheros ya están en el checkout del Auditor: se le dan las rutas, no el
        # contenido (incrustarlo multiplicaba el prompt por cinco).
        return (
            f"## Ficheros del ticket (auditoría a posteriori)\n\n"
            f"El diff contra `{diff['base']}` sale vacío: el ticket ya está en esa base. Lee enteros, en\n"
            f"este checkout, {files} ({diff['lines']} líneas en total) y audita su contenido completo.\n"
        )
    else:
        intro = (
            f"## Diff del ticket contra `{diff['base']}` (desde `{diff['merge_base'][:12]}`)\n\n"
            f"Solo los ficheros del ticket: {files}. Incluye lo no commiteado del árbol de trabajo.\n"
        )
        language = "diff"
    fence = _fence_for(diff["text"])
    tail = ""
    if diff["truncated"]:
        tail = (
            f"\nCortado en {AUDITOR_DIFF_LINE_CEILING} líneas: faltan {diff['omitted_lines']}. Léelas con\n"
            f"`git diff {diff['merge_base'][:12]} -- {' '.join(diff['files'])}` (o el fichero completo si\n"
            "es una auditoría a posteriori) antes de dar el veredicto.\n"
        )
    return f"{intro}\n{fence}{language}\n{diff['text']}\n{fence}\n{tail}"


def build_auditor_prompt(root: Path, ticket_raw: dict, backlog: dict, base: str = "main") -> str:
    """Prompt del Blind Auditor de un ticket (rol 3 de `AGENTS.md` §2).

    Recibe el diff de `target_file`, `test_file` y `oracle_test_file` contra `base`, el texto
    literal de `sources/` de sus artículos y la `catala-metadata` congelada, **sin historial del
    Coder** (ni su hilo, ni sus commits, ni su cierre JSON). Revisa literalidad, hacks
    anti-conflicto, redondeos y devengo, con la red de seguridad de la 2B completa, y cierra con
    `docs/ticket_reports/<ticket>__auditor.json`. Sirve igual para la auditoría *streaming* de una
    rama viva que para auditar a posteriori un ticket que ya está en `main`.
    """
    ticket = ticket_raw
    ticket_id = str(ticket["id"])
    ccaa = str(ticket.get("ccaa") or backlog.get("ccaa") or "")
    scope = prompt_scope(root, ticket, backlog)
    metadata = catala_metadata_of(ticket, backlog).strip()
    sha = ticket.get("catala_metadata_sha256") or backlog.get("freeze", {}).get("catala_metadata_sha256")
    articles = ", ".join(str(a) for a in ticket.get("articles") or [])
    thresholds = ", ".join(str(t) for t in ticket.get("boundary_thresholds") or []) or "(no aplica)"
    edges = ", ".join(str(e) for e in ticket.get("edge_classes") or []) or "(no declaradas)"
    target_file = str(ticket.get("target_file") or "")
    report = report_path(ticket_id, "auditor")
    module = str(ticket.get("module_name") or "")
    if is_foral(ccaa):
        adr_target = f"`{FORAL_TERRITORIES[ccaa]['adr']}` (el ADR de este territorio, nunca el del otro)"
        accrual = (
            "el artículo de devengo y período impositivo de la **norma foral** fijada (no los arts. 12\n"
            "  y 13 LIRPF, que no rigen aquí)"
        )
    elif territory_slug(ticket, backlog):
        adr_target = "un ADR nuevo o una enmienda en `docs/ADR/` (lo redacta el Integrador)"
        accrual = "los arts. 12 y 13 LIRPF (31 de diciembre o fecha de fallecimiento) y el art. 61.3.ª"
    else:
        # Ticket estatal: el devengo es el de su norma fijada, no el de la LIRPF.
        adr_target = "un ADR nuevo o una enmienda en `docs/ADR/` (lo redacta el Integrador)"
        accrual = (
            f"el precepto de devengo y período impositivo de la norma fijada (`{scope['norm_id']}`),"
            " no los arts. 12 y 13 LIRPF"
        )
    diff = ticket_diff(root, ticket, base)
    return f"""Proyecto Quod: {scope['wave']}, rol **Blind Auditor** (rol 3 de `AGENTS.md` §2).
Ticket `{ticket_id}` — {scope['auditor_subject']} — artículos: {articles} — módulo `{module}`.

Eres el auditor ciego de este ticket. Tu material es **solo** lo que va abajo: el diff de los
ficheros del ticket contra `{base}`, el texto literal fijado de sus artículos y la spec congelada.
**Sin historial del Coder**: no leas su hilo ni sus mensajes de commit, ni su cierre
(`{report_path(ticket_id, 'coder')}`) ni el del Oracle (`{report_path(ticket_id, 'oracle')}`), y no
le pidas su razonamiento. Si algo no se entiende desde el código y el BOE, eso ya es un hallazgo.
No corriges nada: rechazas ante cualquier divergencia o atajo prohibido y devuelves hallazgos.

## Qué revisas

1. **Literalidad frente a `sources/`.** Cada párrafo legal del módulo existe byte a byte en el
   extracto de abajo o en la norma fijada: ni resumen, ni paráfrasis, ni la redacción de 2027
   (`AGENTS.md` §1.1 y §5.10). `python3 scripts/check_legal_text.py --file {target_file}`.
2. **Hacks anti-conflicto.** Una condición negativa (`under condition … not (…)`) que silencia un
   `Conflict` en vez de modelar la excepción con `label`/`exception` está prohibida
   (`AGENTS.md` §1.2); también las excepciones hermanas donde el texto encadena una sobre otra.
   `check_legal_text.py` avisa de cada `not`: decide tú si es literal del BOE y cita la frase.
3. **Redondeos.** Ningún producto ni división encadenados sobre `money`, ningún `internal …
   content money` entre dos operaciones (ADR 003 §3.d); truncamientos a céntimos como manda
   ADR 003 §3.e; suelo `$0` en cada sumando de una **deducción en cuota** (ADR 003 §4.1), que no se
   extiende a bases, gastos, cuotas ni cotizaciones (ADR 023 §2 y ADR 028 §0); fracciones que
   prorratean acotadas en `[0, 1]` (ADR 003 §3.e.2).
4. **Devengo.** Las circunstancias personales y familiares se miden a la fecha de devengo:
   {accrual}; la edad, con `CompletedAge` y `reference_date = TaxPeriod.accrual_date`
   (ADR 001). Una fecha de corte del texto lleva su test de frontera (`boundary_dates`).
5. **Spec congelada intacta.** Las declaraciones del módulo son las de la `catala-metadata` de
   abajo (huella `{sha}`): un `input`, `output` o sub-scope cambiado sin pasar por el Planner es un
   rechazo, aunque compile.
6. **Tests.** Umbrales del ticket: {thresholds}. Clases de entrada: {edges}. Los tests del Coder y
   del Oracle cubren cada frontera y cada clase, con `#[test]` real; los esperados del Oracle se
   deducen del BOE, no de la salida del módulo.

{render_safety_net("auditor")}
{render_ticket_diff(diff)}
{render_boe_excerpts(extract_boe_excerpts(root, ticket), scope['norm_line'], scope['norm_label'])}
## Spec congelada por el Planner (no se edita)

```catala-metadata
{metadata}
```

{render_adr_excerpts(relevant_adr_excerpts(root, ticket, backlog), root)}
## Comprobaciones (en este orden)

**Toda** llamada a `clerk` va dentro de `scripts/clerk_slot.sh`.

0. `git rev-parse HEAD` al arrancar: ese commit es tu `--base` de `verify-scope` (regla 9 de la red).
1. `python3 scripts/check_legal_text.py --file {target_file}` (sin `--file` si este checkout aún no
   lo admite).
2. `python3 scripts/check_boundaries.py`.
3. `python3 scripts/check_repo.py --skip-legal-text --skip-symbol-index --skip-wave2-closures`.
4. Opcional, para confirmar que los tests corren:
   `LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk test --backend interpret {' '.join(path for path in ticket_files(ticket) if path != target_file)}'`.
5. `python3 scripts/orchestrate_wave2.py verify-scope {ticket_id} --role auditor --base <commit del paso 0>`:
   solo puedes haber escrito `{report}`.

## Cierre JSON obligatorio

Escribe `{report}` con el esquema de `docs/ticket_reports/schema.json`:

- `ticket_id: "{ticket_id}"`, `role: "auditor"`, `module: "{module}"`.
- `thresholds_verified`: los umbrales cuyas tres fronteras viste en los tests;
  `edge_classes_verified`: las clases con evidencia (solo las cuatro de la lista cerrada).
- `decisions`: lo que comprobaste conforme, con su `article` y el `adr` que lo respalda.
- `open_doubts`: **un hallazgo por entrada**, con fichero, línea y la frase del BOE en `summary`.
  Severidad `alta` para todo lo que cambia un resultado o incumple las reglas (literalidad,
  redondeo, hack anti-conflicto, devengo, spec alterada, tests que no corren); `needs_adr: true`
  si la corrección pide criterio jurídico, para {adr_target}.
- `checks_run`: cada comando con `status` (`ok`, `fail` o `skipped`) y `duration_seconds` medido.

El veredicto es el propio cierre: **apruebas** solo sin dudas `alta`, sin `needs_adr` y sin
`checks_run` en `fail`, porque `python3 scripts/collect_reports.py --strict` es la puerta de la
tanda. Un hallazgo de redondeo o de texto literal vuelve al Coder en el acto (`AGENTS.md` §5.7).

Commits en español en tu worktree, solo con el cierre JSON; sin push ni PR. En el informe final,
el veredicto (aprobado o rechazado) y la lista de hallazgos."""


# --------------------------------------------------------------------------------------------
# Comandos
# --------------------------------------------------------------------------------------------


def cmd_list(args: argparse.Namespace) -> int:
    backlogs = load_wave2(args.root)
    if not backlogs:
        print(
            "No hay backlog: el Planner aún no ha escrito ningún fragmento "
            "(docs/wave2_backlog/<ccaa>.json, docs/wave4_backlog/, …)",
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
        print(f"Sin tickets para '{args.ccaa}'", file=sys.stderr)
        return 1
    return 0


def cmd_prompt_planner(args: argparse.Namespace) -> int:
    ccaa = args.ccaa
    if ccaa not in WAVE2_TERRITORIES:
        print(
            f"Territorio desconocido: '{ccaa}'. Las 15 comunidades de régimen común son: "
            + ", ".join(sorted(COMMON_REGIME_CCAA))
            + "; los 4 territorios forales: "
            + ", ".join(sorted(FORAL_TERRITORIES)),
            file=sys.stderr,
        )
        return 1
    if norm_for_ccaa(args.root, ccaa) is None:
        kind = "la ley foral" if is_foral(ccaa) else "la ley autonómica"
        print(
            f"No hay norma fijada para '{ccaa}' en sources/MANIFEST.json (entrada con "
            f"`ccaa: \"{ccaa}\"`): fija {kind} antes de lanzar al Planner",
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
            f"Ticket no encontrado: {args.ticket_id}. El Planner tiene que escribirlo en su "
            "fragmento de docs/wave2_backlog/<ccaa>.json o de docs/wave4_backlog/, "
            "docs/wave5_backlog/ …",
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
    blocked = require_launchable(ticket, backlog, role=role)
    if blocked:
        print(
            f"ERROR [{args.ticket_id}]: el ticket no se lanza: 'launch' es false o su contrato "
            "está bloqueado (ADR 038 §17.10):",
            file=sys.stderr,
        )
        for problem in blocked:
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


def cmd_prompt_auditor(args: argparse.Namespace) -> int:
    resolved = _resolve(args, role="auditor")
    if resolved is None:
        return 1
    ticket, backlog = resolved
    try:
        diff = ticket_diff(args.root, ticket, args.base)
    except ValueError as error:
        print(f"ERROR [{args.ticket_id}]: {error}", file=sys.stderr)
        return 1
    if diff["mode"] == "empty":
        print(
            f"ERROR [{args.ticket_id}]: nada que auditar: ninguno de sus ficheros "
            f"({', '.join(diff['files']) or 'sin declarar'}) existe ni cambia contra '{args.base}'",
            file=sys.stderr,
        )
        return 1
    print(build_auditor_prompt(args.root, ticket, backlog, base=args.base))
    return 0


def cmd_safety_net(args: argparse.Namespace) -> int:
    del args
    print(render_safety_net_doc(), end="")
    return 0


def cmd_verify_scope(args: argparse.Namespace) -> int:
    role = args.role
    if role not in ROLES:
        print(f"Rol desconocido: '{role}'. Roles: {', '.join(ROLES)}", file=sys.stderr)
        return 1

    if role == "planner" and (
        args.ticket_id in WAVE2_TERRITORIES
        or backlog_fragments.find_fragment(args.root, args.ticket_id) is not None
    ):
        # Un territorio de la Oleada 2 se nombra por su slug (`galicia`, `navarra`) y un fragmento
        # estatal por su nombre (`sociedades`, `isd_donaciones`): en los dos casos el Planner solo
        # puede escribir su fragmento.
        ccaa = args.ticket_id
        backlogs = [backlog for backlog in load_wave2(args.root) if backlog.get("ccaa") == ccaa]
        if not backlogs:
            print(
                f"No hay fragmento para '{ccaa}': el Planner debe escribir "
                f"{backlog_fragments.fragment_rel(args.root, ccaa)}",
                file=sys.stderr,
            )
            return 1
        allowed = [backlog["path"] for backlog in backlogs]
        label = ccaa
    else:
        found = find_ticket(args.root, args.ticket_id)
        if found is None:
            print(f"Ticket no encontrado: {args.ticket_id}", file=sys.stderr)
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

    p_list = sub.add_parser(
        "list", help="Lista los tickets de todos los fragmentos y su estado de congelación"
    )
    p_list.add_argument(
        "--ccaa",
        help="Filtrar por fragmento: comunidad (slug de sources/ccaa/2026/) o nombre de un "
        "fragmento estatal (sociedades, isd_donaciones)",
    )
    p_list.set_defaults(func=cmd_list)

    p_planner = sub.add_parser(
        "prompt-planner", help="Prompt del Planner: lee la norma fijada y escribe el fragmento con la spec congelada"
    )
    p_planner.add_argument(
        "ccaa", help="Slug del territorio: una comunidad de régimen común (galicia) o foral (navarra)"
    )
    p_planner.set_defaults(func=cmd_prompt_planner)

    p_coder = sub.add_parser("prompt-coder", help="Prompt del Coder de un ticket con la spec congelada")
    p_coder.add_argument(
        "ticket_id", help="Ticket del fragmento (p. ej. W2-GA-01, W4-IS-01, W5-ISD-01)"
    )
    p_coder.set_defaults(func=cmd_prompt_coder)

    p_oracle = sub.add_parser("prompt-oracle", help="Prompt del Oracle ciego de un ticket")
    p_oracle.add_argument("ticket_id", help="Ticket del fragmento (p. ej. W2-GA-01)")
    p_oracle.set_defaults(func=cmd_prompt_oracle)

    p_auditor = sub.add_parser(
        "prompt-auditor",
        help="Prompt del Blind Auditor: diff del ticket contra la base, texto fijado y spec congelada",
    )
    p_auditor.add_argument("ticket_id", help="Ticket del fragmento (p. ej. W2-IB-03)")
    p_auditor.add_argument(
        "--base", default="main", help="Rama o commit contra el que se audita el diff (por defecto main)"
    )
    p_auditor.set_defaults(func=cmd_prompt_auditor)

    p_safety = sub.add_parser(
        "safety-net", help=f"Imprime {SAFETY_NET_DOC}, generado desde SAFETY_NET_RULES"
    )
    p_safety.set_defaults(func=cmd_safety_net)

    p_verify = sub.add_parser("verify-scope", help="Verifica que el rol solo tocó sus archivos")
    p_verify.add_argument("ticket_id", help="Ticket del fragmento, o el slug del territorio para el Planner")
    p_verify.add_argument("--role", required=True, choices=ROLES, help="Rol que se verifica")
    p_verify.add_argument("--base", default="main", help="Rama o commit base del worktree (por defecto main)")
    p_verify.set_defaults(func=cmd_verify_scope)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
