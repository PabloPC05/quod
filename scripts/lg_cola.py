#!/usr/bin/env python3
"""Cola de impacto normativo de la línea Legalize (LG19): adaptador al scheduler existente.

Este módulo **no** es un motor nuevo. Recibe los eventos que producen los demás módulos de la
línea (`lg_auditoria`, `lg_backlog`, `lg_grafo`, `lg_integracion`, `lg_monitor`, `lg_temporal`…),
decide qué evidencia queda inservible y traduce el impacto a tareas del scheduler que ya existe
(`scripts/wave2c_scheduler.py`: `Task`, `TaskStore`, `task_problems`), sin tocar su cola viva.
El grafo de impacto sale de `scripts/normative_impact.py` (nodo `artículo → módulo/regla/test/ADR`).

Qué hace, en orden, con cada evento:

1. **Valida el sobre y la fuente.** `kind`, `boe_id`, `article`, `tax_year`, `source_commit`,
   `evidence`, `review_required` y `payload` con el contrato común de la línea. `boe_id` tiene que
   resolver a una norma **fijada** en `sources/MANIFEST.json` (commit o huella), el artículo se
   normaliza a la clave del registro (`art-24`, `da-61`, `df-unica`) y toda URL citada tiene que
   ser de un dominio oficial. Lo que no se puede comprobar **bloquea** el evento; no se adivina.
2. **Invalida la evidencia afectada** en un registro propio, separado de la cola de tareas y
   versionado: cada versión de una evidencia es `(norma, commit, artículo, ejercicio)` y guarda de
   qué otras evidencias depende; el texto de las pruebas se acumula en su versión. Una versión
   nueva invalida la anterior y, en cascada, las versiones que dependían de ella
   (`dependencia_invalidada`), con su cadena `via`. La evidencia no se borra nunca: se marca
   `invalidada` y se dice por qué.
3. **Crea tareas** del scheduler por cada evento válido —Planner (F0), revisión jurídica (Auditor,
   F2), corrección (Coder, P4) y regresión (fuzz, F3)— con sus dependencias, y **deduplica** por id
   determinista contra la cola de destino y contra el propio lote.
4. **Filtra por destino y separa revisión de ejecución** (segunda ronda, `docs/lg_cola_r2.md`): el
   destino de una corrección son los módulos que citan el precepto —de la instantánea del registro
   o de lo que declara el propio evento— más `payload.targets`; una regresión exige tests citados.
   Sin destino **no se inventa una tarea de ejecución**: el evento se escala a revisión jurídica
   (`motivo_revision: sin_destino_ejecutable`) y se dice en `payload.filtros`.
5. **Bloquea ante incertidumbre**: sin fuente fijada, con commit que no es el del `MANIFEST`, sin
   evidencia, con un artículo que la fuente no indexa, con URL no oficial, con dos commits
   distintos para la misma clave en el mismo lote o con un cierre que pide revisión, no se crea
   ninguna tarea automática: se emite un evento de bloqueo con sus motivos.

Modo **simulación por defecto**: `run(root, events)` calcula todo, valida las tareas con las
puertas reales del scheduler y **no escribe nada**. Escribir exige `apply=True` (CLI `--apply`) y
solo en la cola propia (`_target/lg_cola/queue.json`) y el registro propio
(`_target/lg_cola/registry.json`): cualquier ruta que apunte a la cola viva
(`_target/wave_state_dev.json`, `_target/wave_2c_dev.json`, …) se rechaza con error.

Uso:
    python3 scripts/lg_cola.py run --events eventos.json             # simulación (no escribe)
    python3 scripts/lg_cola.py run --events eventos.json --apply     # escribe cola + registro
    python3 scripts/lg_cola.py status                                # resumen de cola y registro
    python3 scripts/lg_cola.py audit --sample 3                      # auditoría de calidad de la cola

Código de salida: 0 sin bloqueos, 1 si algún evento queda bloqueado, 2 si los argumentos o la
ruta de escritura no son válidos.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Mapping, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import normative_impact  # noqa: E402  (registro normativo versionado y grafo de impacto)
import wave2c_scheduler as scheduler  # noqa: E402  (interfaz real del scheduler de tareas)

SCHEMA = "quod.lg.cola/1"
REGISTRY_SCHEMA = "quod.lg.cola.registry/1"

WORK_DIR_REL = Path("_target") / "lg_cola"
QUEUE_REL = WORK_DIR_REL / "queue.json"
REGISTRY_REL = WORK_DIR_REL / "registry.json"
MANIFEST_REL = normative_impact.MANIFEST_REL

# Colas que este adaptador no puede abrir en escritura nunca. La suya vive aparte, en `_target/lg_cola/`.
LIVE_QUEUES = (
    Path("_target") / "wave_state_dev.json",
    Path("_target") / "wave_2c_dev.json",
    Path("_target") / "wave_state_status.json",
    Path("_target") / "wave2c_queue_state.json",
    Path("_target") / "wave_state_pool.json",
)

# Dominios oficiales admitidos en las URL que citan los eventos (y sus subdominios). Se comparan
# por sufijo: `sede.agenciatributaria.gob.es` casa con `agenciatributaria.gob.es`. Una URL que no
# casa no se descarta en silencio: bloquea el evento (`fuente_no_oficial`).
OFFICIAL_HOSTS = (
    "boe.es",
    "agenciatributaria.es",
    "agenciatributaria.gob.es",
    "aeat.es",
    "pap.hacienda.gob.es",
    "bizkaia.eus",
    "gipuzkoa.eus",
    "araba.eus",
    "euskadi.eus",
    "dogv.gva.es",
    "boib.caib.es",
    "juntadeandalucia.es",
    "madrid.org",
    "xunta.gal",
    "gencat.cat",
    "asturias.es",
    "cantabria.es",
    "larioja.org",
    "castillalamancha.es",
    "castillayleon.es",
    "extremadura.es",
    "navarra.es",
    "rmurcia.es",
    "aragon.es",
    "ull.es",
)

KIND_RE = re.compile(r"^[a-z][a-z0-9_]*$")
EVIDENCE_KEY_RE = re.compile(r"^[A-Za-z0-9_.-]+#(?:art|da|dt|dd|df)-[a-z0-9]+(?:-[a-z]+)?$")
COMMIT_RE = re.compile(r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")
URL_RE = re.compile(r"https?://[^\s,;)\]]+", re.IGNORECASE)
# Ruta de módulo o de test del corpus al principio de una evidencia (`src/…:42 prosa`).
PATH_EVIDENCE_RE = re.compile(r"^(?:src|tests)/[^\s:,;]+\.catala_en\.md")
# Cabecera de módulo de un `.catala_en.md` (`> Module Andalucia_scale`).
MODULE_HEADER_RE = re.compile(r"(?m)^>\s*Module\s+([A-Za-z][A-Za-z0-9_]*)\s*$")

#: Etiqueta de cada rol en el encargo de la tarea (campo `brief`).
ROLE_LABEL = {
    "planner": "Planner (F0): congela la spec del precepto",
    "auditor": "revisión jurídica (F2): el texto fijado, antes de tocar código",
    "coder": "corrección (Coder, P4): los módulos que citan el precepto",
    "fuzz": "regresión (F3): los tests que citan el precepto",
}

#: Filtros que explican por qué una tarea no se ha creado (`payload.filtros`).
FILTRO_CORRECCION_SIN_DESTINO = "correccion_sin_destino"
FILTRO_REGRESION_SIN_DESTINO = "regresion_sin_destino"
FILTRO_REVISION_POR_DEFECTO = "revision_por_defecto"
FILTRO_DEPENDENCIA_CICLICA = "dependencia_ciclica"
FILTRO_CODIGO_SIN_REVISION = "codigo_fiscal_sin_revision"

#: Prefijo del código fiscal formalizado. Un cambio normativo que lo toca no se ejecuta sin
#: revisión efectiva: es el mismo `src/` que `AGENTS.md` prohíbe alterar sin auditoría.
CODIGO_FISCAL_PREFIX = "src/"

ARTICLE_KINDS = {
    "art": "art",
    "articulo": "art",
    "articulos": "art",
    "da": "da",
    "disposicion adicional": "da",
    "dt": "dt",
    "disposicion transitoria": "dt",
    "dd": "dd",
    "disposicion derogatoria": "dd",
    "df": "df",
    "disposicion final": "df",
}


# ---------------------------------------------------------------------------------------------
# Utilidades de normalización
# ---------------------------------------------------------------------------------------------


def strip_accents(text: str) -> str:
    """Quita tildes y diéresis sin cambiar el resto de la cadena (mismo criterio que el registro)."""
    decomposed = unicodedata.normalize("NFKD", text or "")
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def normalise_article(raw: Any) -> str:
    """`24`, `art. 24`, `art-24`, `DA 61.ª` → clave del registro (`art-24`, `da-61`).

    Acepta la clave ya normalizada (`art-24`, `df-unica`) y la forma del BOE con número arábigo.
    Un ordinal en palabras («sexagésima primera») **no** se interpreta aquí: se devuelve cadena
    vacía y el evento se bloquea con `articulo_no_interpretable`, en vez de arriesgar un 61 mal
    leído. La forma canónica documentada es la clave (`da-61`).
    """
    if not isinstance(raw, str):
        return ""
    text = strip_accents(raw).strip().lower()
    text = re.sub(r"\s+", " ", text).strip(" .:")
    if not text:
        return ""
    direct = re.fullmatch(r"(art|da|dt|dd|df)-([a-z0-9]+(?:-[a-z]+)?)", text)
    if direct:
        return f"{direct.group(1)}-{direct.group(2)}"
    body = text
    match = re.match(
        r"^(art(?:iculo)?s?|da|dt|dd|df|disposicion\s+(?:adicional|transitoria|derogatoria|final))"
        r"\.?\s*(.*)$",
        text,
    )
    if match:
        kind = ARTICLE_KINDS.get(re.sub(r"\s+", " ", match.group(1)).rstrip("s"))
        if kind is None:
            return ""
        body = match.group(2).strip(" .")
    else:
        kind = "art"  # un número suelto (`24`) es un artículo; la forma larga se documenta igual
    if not body:
        return ""
    if body in ("unica", "unico"):
        return f"{kind}-unica" if body == "unica" else f"{kind}-unico"
    # El registro indexa preceptos, no apartados: `art. 24.2`, `art. 24.ª` y `DA 61.ª` dan
    # `art-24` y `da-61`. El apartado se detalla en `payload.apartado` si el emisor lo necesita.
    numbered = re.match(r"(\d+)\s*(bis|ter|quater)?\b", body)
    if not numbered:
        return ""
    qualifier = f"-{numbered.group(2)}" if numbered.group(2) else ""
    return f"{kind}-{numbered.group(1)}{qualifier}"


def normalise_kind(raw: Any) -> str:
    """Nombre del módulo emisor sin el prefijo `lg_` (`lg_grafo` → `grafo`)."""
    if not isinstance(raw, str):
        return ""
    text = raw.strip().lower()
    if text.startswith("lg_"):
        text = text[3:]
    return text if KIND_RE.fullmatch(text) else ""


def envelope(**fields: Any) -> dict[str, Any]:
    """Sobre común de la línea: las ocho claves siempre presentes, `null` cuando falta el dato."""
    return {
        "kind": fields.get("kind"),
        "boe_id": fields.get("boe_id"),
        "article": fields.get("article"),
        "tax_year": fields.get("tax_year"),
        "source_commit": fields.get("source_commit"),
        "evidence": list(fields.get("evidence") or []),
        "review_required": bool(fields.get("review_required")),
        "payload": fields.get("payload") if isinstance(fields.get("payload"), dict) else {},
    }


def version_of(source_id: str, source_commit: str, article: str, tax_year: int | None) -> str:
    """Versión de una evidencia: huella corta de (norma, commit fijado, artículo, ejercicio).

    El texto de la evidencia **no** entra en la versión: dos módulos que citan el mismo precepto
    con commits distintos pruebas distintas del mismo texto no son dos versiones de la norma y no
    deben duplicar tareas. Su evidencia se acumula en la misma versión.

    La **norma sí entra** (segunda ronda): el commit fijado es el del fichero y no identifica la
    norma, así que dos normas distintas que comparten commit y número de artículo producían la
    misma versión —el registro de evidencias se pisaba entre claves y la cascada saltaba la versión
    de la otra norma—. Las versiones anteriores a la segunda ronda no se reutilizan.
    """
    digest = normative_impact.sha256_text(
        json.dumps([source_id, source_commit, article, tax_year], ensure_ascii=False)
    )
    return "v" + digest[:12]


def evidence_key(source_id: str, article: str) -> str:
    return f"{source_id}#{article}"


# ---------------------------------------------------------------------------------------------
# Fuentes fijadas y dominios oficiales
# ---------------------------------------------------------------------------------------------


def read_manifest(root: Path) -> dict[str, Any] | None:
    """`sources/MANIFEST.json` o `None` si no existe o no es JSON: sin él no se valida nada."""
    path = root / MANIFEST_REL
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def manifest_norms(manifest: Mapping[str, Any] | None) -> list[dict[str, Any]]:
    norms = (manifest or {}).get("norms")
    return [norm for norm in norms if isinstance(norm, dict)] if isinstance(norms, list) else []


def source_entry(
    manifest: Mapping[str, Any] | None, boe_id: str, tax_year: int | None
) -> tuple[dict[str, Any] | None, list[str]]:
    """Entrada del `MANIFEST` que fija `boe_id` para ese ejercicio (o el motivo del bloqueo).

    `boe_id` puede ser el identificador del BOE (`BOE-A-2006-20764`) o el `id` interno de la
    entrada (`LIRPF_35_2006`), que es lo que usan los eventos de los módulos forales. Con varias
    entradas del mismo `boe_id` (la principal y su instantánea `pre2027`) gana la que casa el
    ejercicio pedido y, entre iguales, la principal (`snapshot_of` vacío).
    """
    candidates = [
        norm
        for norm in manifest_norms(manifest)
        if boe_id in (str(norm.get("boe_id") or ""), str(norm.get("id") or ""))
    ]
    if not candidates:
        return None, [f"fuente_no_fijada: `{boe_id}` no está en {MANIFEST_REL.as_posix()}"]
    if tax_year is not None:
        matching = [norm for norm in candidates if norm.get("tax_year") == tax_year]
        if matching:
            candidates = matching
        elif any(norm.get("tax_year") is not None for norm in candidates):
            years = sorted({str(norm.get("tax_year")) for norm in candidates})
            return None, [
                f"tax_year_divergente: `{boe_id}` fija {', '.join(years)} y el evento pide {tax_year}"
            ]
    candidates.sort(key=lambda norm: (bool(norm.get("snapshot_of")), str(norm.get("id") or "")))
    return candidates[0], []


def pinned_digests(entry: Mapping[str, Any]) -> set[str]:
    """Huellas admitidas para la fuente: su commit, su SHA-256 y el SHA-1 del original foral."""
    values = {entry.get("commit"), entry.get("sha256"), entry.get("original_sha256")}
    return {str(value).lower() for value in values if isinstance(value, str) and value}


def pinned_for(
    manifest: Mapping[str, Any] | None, boe_id: str, tax_year: int | None
) -> set[str]:
    """Huellas fijadas de **todas** las entradas de esa norma y ejercicio.

    Incluye las instantáneas (`snapshot_of`): un cambio en la redacción `pre2027` del art. 24 se
    fija con el commit de su fichero, y ese commit tiene que valer aunque la entrada elegida para
    la ficha sea la principal.
    """
    digests: set[str] = set()
    for norm in manifest_norms(manifest):
        if boe_id not in (str(norm.get("boe_id") or ""), str(norm.get("id") or "")):
            continue
        if tax_year is not None and norm.get("tax_year") not in (None, tax_year):
            continue
        digests |= pinned_digests(norm)
    return digests


def urls_in(event: Mapping[str, Any]) -> list[str]:
    """URL citadas en `payload.urls`/`payload.url` y en las cadenas de `evidence`, sin repetir."""
    found: list[str] = []
    payload = event.get("payload") if isinstance(event.get("payload"), dict) else {}
    declared = payload.get("urls")
    for item in [declared] if isinstance(declared, str) else (declared or []):
        if isinstance(item, str):
            found.extend(URL_RE.findall(item) or ([item] if item.startswith("http") else []))
    single = payload.get("url")
    if isinstance(single, str):
        found.extend(URL_RE.findall(single) or ([single] if single.startswith("http") else []))
    for item in event.get("evidence") or []:
        if isinstance(item, str):
            found.extend(URL_RE.findall(item))
    unique: list[str] = []
    for url in found:
        cleaned = url.rstrip(".,;)]")
        if cleaned and cleaned not in unique:
            unique.append(cleaned)
    return unique


def host_problems(url: str) -> list[str]:
    """Motivo por el que una URL no es de una fuente oficial (vacío si lo es)."""
    host = re.sub(r"^https?://", "", url, flags=re.IGNORECASE).split("/")[0].split(":")[0].lower()
    if not host:
        return [f"fuente_no_oficial: `{url}` no tiene host"]
    for official in OFFICIAL_HOSTS:
        if host == official or host.endswith("." + official):
            return []
    return [f"fuente_no_oficial: `{host}` no es un dominio oficial ({', '.join(OFFICIAL_HOSTS[:4])}, …)"]


# ---------------------------------------------------------------------------------------------
# Grafo de impacto (`normative_impact`)
# ---------------------------------------------------------------------------------------------


def module_index(root: Path) -> dict[str, str]:
    """`> Module <nombre>` → ruta, leído una sola vez por tanda de `src/**/*.catala_en.md`.

    Los eventos de `lg_grafo` nombran el destino por **módulo** (`payload.destino:
    "module:Andalucia_scale"`) y el fichero solo aparece en su evidencia. Este índice traduce lo
    uno en lo otro sin repetir el trabajo del grafo: es un mapa de nombres, no un impacto.
    """
    index: dict[str, str] = {}
    base = root / "src"
    if not base.is_dir():
        return index
    for path in sorted(base.rglob("*.catala_en.md")):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            continue
        match = MODULE_HEADER_RE.search(text)
        if match:
            index.setdefault(match.group(1), path.relative_to(root).as_posix())
    return index


def _is_test_file(path: str) -> bool:
    """Un test del corpus: bajo `tests/` o con nombre `test_…` (mismo criterio que el grafo)."""
    return "/tests/" in path or path.rsplit("/", 1)[-1].startswith("test_")


def declared_destinations(
    payload: Mapping[str, Any], evidence: Sequence[str], index: Mapping[str, str]
) -> dict[str, list[str]]:
    """Destinos que **declara el propio evento**: `payload.modules/tests/adrs/destino` y evidencia.

    Es la segunda fuente de impacto del adaptador (la primera es la instantánea del registro) y
    existe porque un evento de `lg_grafo` ya trae resuelta su arista `artículo → módulo`: tirarla
    dejaba la corrección sin ningún fichero que tocar aunque el evento lo nombrara. Devuelve rutas
    del repo, nunca nombres sueltos: una corrección necesita un fichero que se pueda abrir.
    """
    modules: dict[str, str] = {}
    tests: dict[str, str] = {}
    adrs: dict[str, None] = {}

    def note_module(name: Any = "", file: Any = "") -> None:
        module = str(name or "").strip()
        path = str(file or "").strip().replace("\\", "/")
        if not path and module:
            path = index.get(module, "")
        if not module and path and path in index.values():
            module = next(key for key, value in index.items() if value == path)
        if path.startswith("src/") and path.endswith(".catala_en.md") and not _is_test_file(path):
            modules.setdefault(path, module)
        elif module and index.get(module):
            modules.setdefault(index[module], module)

    def note_test(name: Any = "", file: Any = "") -> None:
        path = str(file or "").strip().replace("\\", "/")
        if not path:
            candidate = str(name or "").strip()
            path = next(
                (
                    value
                    for key, value in sorted(index.items())
                    if key == candidate and _is_test_file(value)
                ),
                "",
            )
        if (
            path.startswith(("src/", "tests/"))
            and path.endswith(".catala_en.md")
            and _is_test_file(path)
        ):
            tests.setdefault(path, "")

    destino = payload.get("destino")
    if isinstance(destino, str) and ":" in destino:
        kind, _, value = destino.partition(":")
        if kind == "module":
            note_module(name=value)
        elif kind == "test":
            note_test(name=value)
        elif kind == "adr":
            adrs.setdefault(value.strip(), None)

    for item in payload.get("modules") or []:
        if isinstance(item, str):
            note_module(name=item)
        elif isinstance(item, Mapping):
            note_module(name=item.get("module"), file=item.get("file"))
    for item in payload.get("tests") or []:
        if isinstance(item, str):
            note_test(file=item, name=item)
        elif isinstance(item, Mapping):
            note_test(name=item.get("test"), file=item.get("file"))
    for item in payload.get("adrs") or []:
        if isinstance(item, str) and item.strip():
            adrs.setdefault(item.strip(), None)

    for item in evidence:
        if not isinstance(item, str):
            continue
        match = PATH_EVIDENCE_RE.match(item)
        if not match:
            continue
        path = match.group(0)
        if _is_test_file(path):
            note_test(file=path)
        else:
            note_module(file=path)
    return {
        "modules": [{"module": name, "file": path} for path, name in sorted(modules.items())],
        "tests": sorted(tests),
        "adrs": sorted(adrs),
    }


def merge_impact(
    impact: dict[str, Any], declared: Mapping[str, list[str]], article: str
) -> dict[str, Any]:
    """Une la instantánea del registro con lo que declara el evento (la instantánea manda).

    Sin instantánea el impacto pasa a estar **disponible por lo que declara el evento**
    (`motivo: impacto_declarado_en_evento`): la cola deja de decir que no hay impacto cuando el
    evento trae sus propias aristas, y sigue diciéndolo cuando no trae ninguna.
    """
    merged = {**impact}
    modules = {
        (item.get("module") or "", item.get("file") or "")
        for item in impact.get("modules") or []
    }
    tests = set(impact.get("tests") or [])
    adrs = set(impact.get("adrs") or [])
    evidence = list(impact.get("evidencia") or [])
    for item in declared.get("modules") or []:
        key = (item.get("module") or "", item.get("file") or "")
        if key in modules or not key[1]:
            continue
        modules.add(key)
        evidence.append(f"modulo:{key[1]} cita {article} (evento)")
    for path in declared.get("tests") or []:
        if path in tests:
            continue
        tests.add(path)
        evidence.append(f"test:{path} cita {article} (evento)")
    for adr in declared.get("adrs") or []:
        if adr in adrs:
            continue
        adrs.add(adr)
        evidence.append(f"adr:{adr} documenta {article} (evento)")
    merged["modules"] = [{"module": name, "file": path} for name, path in sorted(modules)]
    merged["tests"] = sorted(tests)
    merged["adrs"] = sorted(adrs)
    merged["evidencia"] = evidence
    if not impact.get("disponible") and (modules or tests or adrs):
        merged["disponible"] = True
        merged["instantanea"] = None
        merged["motivo"] = "impacto_declarado_en_evento"
    return merged


def impact_for(
    root: Path,
    source_id: str,
    article: str,
    *,
    snapshot: str = "",
    registry_dir: Path | None = None,
) -> dict[str, Any]:
    """Módulos, tests y ADR que citan `article` de `source_id`, según la última instantánea.

    Sin instantáneas devuelve `disponible: false` con su motivo: el adaptador sigue funcionando
    (el impacto se limita a lo que declare el evento), pero lo dice en vez de fingir un grafo.
    Una instantánea ilegible o con la huella rota tampoco tumba la cola: se reporta igual.
    """
    directory = Path(registry_dir) if registry_dir is not None else root / normative_impact.DEFAULT_REGISTRY_DIRNAME
    result: dict[str, Any] = {
        "disponible": False,
        "instantanea": None,
        "motivo": "",
        "modules": [],
        "rules": [],
        "tests": [],
        "adrs": [],
        "precepto_indexado": None,
        "evidencia": [],
    }
    try:
        registry = normative_impact.Registry(directory)
        labels = registry.labels()
    except OSError as error:  # registro ilegible: se comporta como inexistente
        result["motivo"] = f"registro_ilegible: {error}"
        return result
    if not labels:
        result["motivo"] = "sin_registro_normativo"
        return result
    label = snapshot
    if not label:
        try:
            label = max(labels, key=lambda name: registry.snapshot_path(name).stat().st_mtime)
        except OSError:
            label = labels[-1]
    try:
        payload = registry.load(label)
    except (SystemExit, OSError, json.JSONDecodeError) as error:
        result["motivo"] = f"instantanea_no_cargable: {error}"
        return result

    graph = payload.get("graph") if isinstance(payload.get("graph"), dict) else {}
    modules = graph.get("modules") if isinstance(graph.get("modules"), dict) else {}
    edges = graph.get("edges") if isinstance(graph.get("edges"), list) else []
    node = evidence_key(source_id, article)
    # El grafo resuelve cada cita a la redacción vigente del ejercicio: un cambio en el fichero
    # principal de la LIRPF aparece enlazado bajo su instantánea `pre2027` (regla `use_for` de
    # `docs/NORMATIVE_IMPACT.md`). Sin esta traducción, una reforma del art. 24 diría que no toca
    # ningún módulo, que es falso.
    use_for = payload.get("use_for") if isinstance(payload.get("use_for"), dict) else {}
    nodes = set(normative_impact._related_articles(node, use_for))

    seen_modules: set[tuple[str, str]] = set()
    seen_rules: set[str] = set()
    seen_tests: set[str] = set()
    seen_adrs: set[str] = set()
    evidence: list[str] = []

    def module_file(name: str) -> str:
        info = modules.get(name) if isinstance(modules.get(name), dict) else {}
        file = info.get("file") if isinstance(info.get("file"), str) else ""
        return file or (name if name.endswith(".catala_en.md") else "")

    for edge in edges:
        if not isinstance(edge, dict):
            continue
        source_node, target_node, kind = edge.get("from"), edge.get("to"), edge.get("kind")
        where = edge.get("evidence") if isinstance(edge.get("evidence"), dict) else {}
        where_text = f"{where.get('file', '?')}:{where.get('line', '?')}"
        if kind == "cita" and source_node in nodes and isinstance(target_node, str):
            if target_node.startswith("module:"):
                name = target_node[len("module:"):]
                file = module_file(name)
                if file and (file, name) not in seen_modules:
                    seen_modules.add((file, name))
                    evidence.append(f"modulo:{file} cita {article} ({where_text})")
            elif target_node.startswith("rule:"):
                rule = target_node[len("rule:"):]
                name = rule.split(".", 1)[0]
                if rule not in seen_rules:
                    seen_rules.add(rule)
                    file = module_file(name)
                    evidence.append(f"regla:{rule} cita {article} ({where_text})")
                    if file and (file, name) not in seen_modules:
                        seen_modules.add((file, name))
            elif target_node.startswith("test:"):
                test = target_node[len("test:"):]
                if test not in seen_tests:
                    seen_tests.add(test)
                    evidence.append(f"test:{test} cita {article} ({where_text})")
        elif kind == "documenta" and target_node in nodes and isinstance(source_node, str):
            adr = source_node[len("adr:"):] if source_node.startswith("adr:") else source_node
            if adr not in seen_adrs:
                seen_adrs.add(adr)
                evidence.append(f"adr:{adr} documenta {article} ({where_text})")

    source = payload.get("sources", {}).get(source_id) if isinstance(payload.get("sources"), dict) else None
    indexed: bool | None = None
    if isinstance(source, dict):
        precepts = [item for item in source.get("preceptos") or [] if isinstance(item, dict)]
        keys = {str(item.get("key") or "") for item in precepts}
        if keys:
            indexed = article in keys
            if not indexed:
                evidence.append(
                    f"precepto_no_indexado:{source_id} no tiene `{article}` "
                    f"({len(keys)} preceptos indexados)"
                )

    result.update(
        {
            "disponible": True,
            "instantanea": label,
            "modules": [
                {"module": name, "file": file} for file, name in sorted(seen_modules)
            ],
            "rules": sorted(seen_rules),
            "tests": sorted(seen_tests),
            "adrs": sorted(seen_adrs),
            "precepto_indexado": indexed,
            "evidencia": evidence,
        }
    )
    return result


# ---------------------------------------------------------------------------------------------
# Validación del evento
# ---------------------------------------------------------------------------------------------


def _path_problem(path: Any) -> str:
    """Motivo por el que una ruta de `files_owned` no vale (vacío si vale)."""
    if not isinstance(path, str) or not path.strip():
        return f"ruta_no_valida: `{path!r}` no es una ruta"
    candidate = path.strip().replace("\\", "/")
    if candidate.startswith("/") or ".." in candidate.split("/"):
        return f"ruta_no_valida: `{candidate}` sale del repositorio"
    for forbidden in scheduler.F1_FORBIDDEN_FILES:
        if candidate == forbidden or (forbidden.endswith("/") and candidate.startswith(forbidden)):
            return f"ruta_no_valida: `{candidate}` lo regenera el merge_worker"
    allowed_prefixes = ("src/", "tests/", "docs/ADR/", "docs/glossary_proposals/")
    if not candidate.startswith(allowed_prefixes):
        return f"ruta_no_valida: `{candidate}` no está bajo src/, tests/ ni docs/"
    return ""


def validate_event(
    root: Path,
    raw: Any,
    manifest: Mapping[str, Any] | None,
    *,
    impact_snapshot: str = "",
    impact_registry: Path | None = None,
    index: Mapping[str, str] | None = None,
) -> dict[str, Any]:
    """Evalúa un evento: sobre, fuente fijada, evidencia, URL oficiales e impacto.

    Devuelve `{ok, motivos, spec}`. Con `ok=False` el evento se bloquea y no crea tareas; los
    motivos se listan todos, no el primero, para que un reenvío se pueda arreglar de una vez.
    """
    motivos: list[str] = []
    if not isinstance(raw, Mapping):
        return {"ok": False, "motivos": ["evento_invalido: no es un objeto"], "spec": None}

    kind = normalise_kind(raw.get("kind"))
    if not kind:
        motivos.append(f"kind_invalido: `{raw.get('kind')!r}` (se espera el nombre del módulo sin `lg_`)")

    boe_id = raw.get("boe_id")
    if not isinstance(boe_id, str) or not boe_id.strip():
        motivos.append("fuente_sin_identificar: falta `boe_id`")
        boe_id = ""
    else:
        boe_id = boe_id.strip()

    article = normalise_article(raw.get("article"))
    if not article:
        motivos.append(
            f"articulo_no_interpretable: `{raw.get('article')!r}` "
            "(usa la clave del registro: `art-24`, `da-61`, `df-unica`)"
        )

    tax_year = raw.get("tax_year")
    if tax_year is not None and (isinstance(tax_year, bool) or not isinstance(tax_year, int)):
        motivos.append(f"tax_year_invalido: `{tax_year!r}` (entero o null)")
        tax_year = None

    source_commit = raw.get("source_commit")
    if not isinstance(source_commit, str) or not COMMIT_RE.fullmatch(source_commit.strip().lower()):
        motivos.append(f"commit_invalido: `{source_commit!r}` (40 o 64 hex en minúsculas)")
        source_commit = ""
    else:
        source_commit = source_commit.strip().lower()

    evidence = raw.get("evidence")
    if evidence is None:
        evidence = []
    if not isinstance(evidence, list):
        motivos.append(f"evidencia_invalida: `evidence` no es una lista ({type(evidence).__name__})")
        evidence = []
    else:
        cleaned: list[str] = []
        for item in evidence:
            if not isinstance(item, str) or not item.strip():
                motivos.append(f"evidencia_invalida: `{item!r}` no es una cadena con contenido")
                continue
            cleaned.append(item.strip())
        evidence = cleaned
    if not evidence:
        motivos.append("sin_evidencia: el evento no cita ninguna evidencia")

    review = raw.get("review_required", False)
    if review is None:
        review = False
    if not isinstance(review, bool):
        motivos.append(f"review_requerida_invalida: `{review!r}` (booleano)")
        review = True

    payload = raw.get("payload")
    if payload is None:
        payload = {}
    if not isinstance(payload, dict):
        motivos.append(f"payload_invalido: `payload` no es un objeto ({type(payload).__name__})")
        payload = {}

    targets: list[str] = []
    declared_targets = payload.get("targets")
    if declared_targets is not None and not isinstance(declared_targets, list):
        motivos.append("payload_invalido: `targets` no es una lista")
    elif isinstance(declared_targets, list):
        for item in declared_targets:
            problem = _path_problem(item)
            if problem:
                motivos.append(problem)
            else:
                targets.append(str(item).strip().replace("\\", "/"))

    depends_on: list[str] = []
    declared_deps = payload.get("depends_on")
    if declared_deps is not None and not isinstance(declared_deps, list):
        motivos.append("payload_invalido: `depends_on` no es una lista")
    elif isinstance(declared_deps, list):
        for item in declared_deps:
            if not isinstance(item, str) or not EVIDENCE_KEY_RE.fullmatch(item.strip()):
                motivos.append(f"dependencia_invalida: `{item!r}` no es una clave `NORMA#art-N`")
                continue
            depends_on.append(item.strip())

    for url in urls_in({"payload": payload, "evidence": evidence}):
        motivos.extend(host_problems(url))

    entry: dict[str, Any] | None = None
    source_id = ""
    if manifest is None:
        motivos.append(f"sin_manifest: no se puede leer {MANIFEST_REL.as_posix()}")
    elif boe_id:
        entry, entry_motivos = source_entry(manifest, boe_id, tax_year)
        motivos.extend(entry_motivos)
        if entry is not None:
            source_id = str(entry.get("id") or "")
            if tax_year is None and isinstance(entry.get("tax_year"), int):
                tax_year = entry["tax_year"]
            if tax_year is None:
                motivos.append(f"tax_year_desconocido: `{source_id}` no declara ejercicio")
            allowed = pinned_for(manifest, boe_id, tax_year)
            if allowed and source_commit not in allowed:
                motivos.append(
                    f"commit_no_fijado: `{source_commit}` no es la huella de `{source_id}` en "
                    f"{MANIFEST_REL.as_posix()} ({', '.join(sorted(allowed))})"
                )
            local_path = entry.get("local_path")
            if not isinstance(local_path, str) or not local_path:
                motivos.append(f"fuente_ausente: `{source_id}` no declara `local_path`")
            elif not (root / local_path).is_file():
                motivos.append(f"fuente_ausente: `{local_path}` no existe en el repositorio")

    impact: dict[str, Any] = {
        "disponible": False,
        "instantanea": None,
        "motivo": "sin_fuente",
        "modules": [],
        "rules": [],
        "tests": [],
        "adrs": [],
        "precepto_indexado": None,
        "evidencia": [],
    }
    if source_id and article:
        impact = impact_for(
            root, source_id, article, snapshot=impact_snapshot, registry_dir=impact_registry
        )
        if impact.get("precepto_indexado") is False:
            motivos.append(
                f"precepto_no_indexado: la fuente fijada `{source_id}` no tiene `{article}`"
            )
        impact = merge_impact(
            impact,
            declared_destinations(payload, evidence, index if index is not None else {}),
            article,
        )

    spec = {
        "envelope": envelope(
            kind=kind or raw.get("kind"),
            boe_id=boe_id or None,
            article=article or (raw.get("article") if isinstance(raw.get("article"), str) else None),
            tax_year=tax_year,
            source_commit=source_commit or None,
            evidence=evidence,
            review_required=review,
            payload=payload,
        ),
        "kind": kind,
        "boe_id": boe_id,
        "source_id": source_id,
        "local_path": str((entry or {}).get("local_path") or ""),
        "article": article,
        "tax_year": tax_year,
        "commit": source_commit,
        "evidence": evidence,
        "review": review,
        "payload": payload,
        "targets": targets,
        "depends_on": depends_on,
        "impact": impact,
        "filtros": [],
        "motivo_revision": "revision_pedida" if review else "",
        "dependencias_sin_tarea": [],
        "version": "",
    }
    if not motivos:
        spec["version"] = version_of(source_id, source_commit, article, tax_year)
    return {"ok": not motivos, "motivos": motivos, "spec": spec}


# ---------------------------------------------------------------------------------------------
# Registro de evidencias (por versión y dependencias)
# ---------------------------------------------------------------------------------------------


def load_registry(path: Path) -> dict[str, Any]:
    """Registro de evidencias propio o uno vacío. Un JSON ilegible no se sobrescribe en silencio."""
    if not path.is_file():
        return {"schema": REGISTRY_SCHEMA, "evidencias": {}}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: el registro no es un objeto JSON; no se sobrescribe")
    if data.get("schema") not in (None, REGISTRY_SCHEMA):
        raise ValueError(f"{path}: schema `{data.get('schema')}` desconocido; no se sobrescribe")
    data["schema"] = REGISTRY_SCHEMA
    data.setdefault("evidencias", {})
    return data


def _invalidate_dependents(
    registry: dict[str, Any], origin_key: str, version_id: str, invalidated: list[dict[str, Any]]
) -> None:
    """Invalida en cascada las versiones que dependían de `origin_key` (sin ciclos infinitos)."""
    pending: list[tuple[str, str]] = [(origin_key, "")]
    seen = {origin_key}
    while pending:
        key, via = pending.pop(0)
        for other_key, entry in sorted(registry["evidencias"].items()):
            if other_key in seen or not isinstance(entry, dict):
                continue
            for version in entry.get("versions") or []:
                if version.get("version") == version_id:
                    continue  # la versión nueva no se invalida a sí misma
                if version.get("estado") not in ("vigente", "pendiente_revision"):
                    continue
                if key not in (version.get("depende_de") or []):
                    continue
                version["estado"] = "invalidada"
                version["invalidada_por"] = {"clave": origin_key, "version": version_id}
                version["motivo_invalidacion"] = "dependencia_invalidada"
                if via:
                    version["via"] = via
                invalidated.append(
                    {
                        "clave": other_key,
                        "version": version["version"],
                        "motivo": "dependencia_invalidada",
                        "depende_de": key,
                        "por": version_id,
                    }
                )
                if other_key not in seen:
                    seen.add(other_key)
                    pending.append((other_key, other_key))
                break


def register_evidence(registry: dict[str, Any], spec: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Añade la versión de evidencia del evento y devuelve las versiones que ha invalidado.

    Idempotente: si la versión ya está registrada no invalida nada ni duplica el registro. Una
    versión nueva del mismo `(norma, artículo)` invalida las anteriores vigentes de esa clave y,
    después, las de cualquier otra clave que hubiera declarado depender de ella.
    """
    key = evidence_key(spec["source_id"], spec["article"])
    entry = registry["evidencias"].get(key)
    if not isinstance(entry, dict):
        entry = {
            "boe_id": spec["boe_id"],
            "source_id": spec["source_id"],
            "article": spec["article"],
            "tax_year": spec["tax_year"],
            "versions": [],
        }
        registry["evidencias"][key] = entry
    versions = entry.setdefault("versions", [])
    existing = next((item for item in versions if item.get("version") == spec["version"]), None)
    if existing is not None:
        # La misma versión puede llegar de dos módulos: se acumula su evidencia y sus
        # dependencias sin invalidar nada ni duplicar tareas.
        existing["evidencia"] = list(
            dict.fromkeys(list(existing.get("evidencia") or []) + list(spec["evidence"]))
        )
        existing["depende_de"] = list(
            dict.fromkeys(list(existing.get("depende_de") or []) + list(spec["depends_on"]))
        )
        if spec["review"]:
            existing["estado"] = "pendiente_revision"
        return []

    invalidated: list[dict[str, Any]] = []
    for previous in versions:
        if previous.get("estado") not in ("vigente", "pendiente_revision"):
            continue
        previous["estado"] = "invalidada"
        previous["invalidada_por"] = {
            "clave": key,
            "version": spec["version"],
            "source_commit": spec["commit"],
        }
        previous["motivo_invalidacion"] = "sustituida"
        invalidated.append(
            {
                "clave": key,
                "version": previous.get("version"),
                "motivo": "sustituida",
                "por": spec["version"],
            }
        )

    record = {
        "version": spec["version"],
        "source_commit": spec["commit"],
        "tax_year": spec["tax_year"],
        "kind": spec["kind"],
        "estado": "pendiente_revision" if spec["review"] else "vigente",
        "evidencia": list(spec["evidence"]),
        "depende_de": list(spec["depends_on"]),
        "instantanea": spec["impact"].get("instantanea"),
        "creado": normative_impact.now_iso(),
        "tareas": [],
    }
    versions.append(record)
    _invalidate_dependents(registry, key, spec["version"], invalidated)
    return invalidated


# ---------------------------------------------------------------------------------------------
# Tareas del scheduler
# ---------------------------------------------------------------------------------------------


def ticket_of(spec: Mapping[str, Any]) -> str:
    """Ticket sintético de la tarea: `LG19-<norma>-<artículo>-<ejercicio>` (sin espacios)."""
    year = spec["tax_year"] if spec["tax_year"] is not None else "na"
    return f"LG19-{spec['source_id']}-{spec['article']}-{year}"


#: Cuántas pruebas caben en el `brief`. El resto cuenta pero no se copia: pegar la evidencia entera
#: convierte cada tarea en un fichero de decenas de líneas (medido en la pasada de 1971 tareas).
BRIEF_EVIDENCE_LIMIT = 8


def brief_of(spec: Mapping[str, Any], role: str) -> str:
    """Encargo de la tarea (campo `brief`, el que el scheduler inyecta como `## Encargo`).

    Lleva la fuente fijada, el precepto, la evidencia (recortada, con el total dicho) y, para la
    corrección y la regresión, los ficheros que se pueden tocar. Va en `brief` y **no** en
    `feedback`: `build_prompt` usa `brief` como encargo y `feedback` como «reintento», y lo vacía en
    cada relanzamiento, así que el encargo se perdía en el primer reintento.
    """
    impact = spec["impact"]
    evidence = list(spec["evidence"])
    shown = evidence[:BRIEF_EVIDENCE_LIMIT]
    rest = len(evidence) - len(shown)
    parts = [
        f"LG19 — {ROLE_LABEL.get(role, role)}.",
        f"Fuente fijada: {spec['source_id']} ({spec['boe_id']}) {spec['article']}, "
        f"ejercicio {spec['tax_year']}, commit {spec['commit']}.",
        f"Evento de `lg_{spec['kind']}`; evidencia ({len(evidence)}): "
        + " | ".join(shown)
        + (f" | … y {rest} más" if rest > 0 else ""),
    ]
    modules = [item for item in impact.get("modules") or [] if item.get("file")]
    if modules:
        parts.append(
            "Módulos que citan el precepto: " + ", ".join(str(item["file"]) for item in modules)
        )
    if impact.get("tests"):
        parts.append("Tests que lo citan: " + ", ".join(impact["tests"]))
    if impact.get("adrs"):
        parts.append("ADR relacionados: " + ", ".join(impact["adrs"]))
    if role in ("coder", "fuzz"):
        owned = list(spec.get("targets") or []) + [str(item["file"]) for item in modules]
        if role == "coder":
            if owned:
                parts.append("Ficheros que puedes tocar: " + ", ".join(sorted(dict.fromkeys(owned))))
        elif impact.get("tests"):
            parts.append("Tests que puedes tocar: " + ", ".join(impact["tests"]))
    if not impact.get("disponible"):
        parts.append(f"Sin grafo de impacto: {impact.get('motivo') or 'sin_instantanea'}.")
    elif impact.get("motivo") == "impacto_declarado_en_evento":
        parts.append("Impacto declarado por el propio evento (no hay instantánea del registro).")
    if spec.get("filtros"):
        parts.append("Filtros aplicados: " + ", ".join(spec["filtros"]) + ".")
    if spec.get("motivo_revision") and role != "auditor":
        parts.append(f"Motivo de la revisión previa: {spec['motivo_revision']}.")
    if role == "auditor":
        parts.append("Cierra en tu informe y no toques módulos: la ejecución no es tuya.")
    parts.append(
        "Revisa el texto fijado antes de tocar código; si el BOE no sostiene la spec, abre la "
        "duda en el cierre JSON en vez de ajustar el caso."
    )
    return " ".join(parts)


def dependency_tasks(
    spec: Mapping[str, Any], queue_tasks: Sequence[scheduler.Task]
) -> tuple[list[str], list[str]]:
    """Tareas de las que depende este evento por `payload.depends_on`, y las claves sin tarea.

    Una corrección no puede adelantar a la corrección de la evidencia de la que depende: si el
    texto del que depende ya tiene trabajo en la cola, se enlaza por id. Sin tarea en la cola la
    dependencia **no se inventa** (un id colgante rompería el lanzamiento): la clave se informa en
    `dependencias_sin_tarea` y el evento se sigue creando.
    """
    ids: list[str] = []
    missing: list[str] = []
    own = ticket_of(spec)
    for key in spec.get("depends_on") or []:
        source_id, _, article = key.partition("#")
        prefix = f"LG19-{source_id}-{article}-"
        if own.startswith(prefix):
            continue  # una evidencia no depende de sí misma
        candidates = [task for task in queue_tasks if task.ticket.startswith(prefix)]
        chosen = next((task for task in candidates if task.role == "coder"), None) or next(
            (task for task in candidates if task.role == "planner"), None
        )
        if chosen is None:
            missing.append(key)
        elif chosen.id not in ids:
            ids.append(chosen.id)
    return ids, missing


def break_cycles(planned: Sequence[tuple[dict[str, Any], list[scheduler.Task]]]) -> list[str]:
    """Rompe ciclos de dependencia entre las tareas del lote, diciendo qué arista se ha quitado.

    Dos evidencias pueden declararse dependientes la una de la otra (`payload.depends_on`): el
    registro ya protege su cascada con `seen`, y la cola tiene que hacer lo mismo o el motor se
    queda con dos tareas que se esperan eternamente. Se quita la arista que cierra el ciclo y el
    filtro queda en el `spec` afectado; ninguna otra dependencia se toca.
    """
    edges: dict[str, list[str]] = {}
    for spec, tasks in planned:
        for task in tasks:
            edges[task.id] = list(task.depends_on)
    removed: list[str] = []

    def reaches(start: str, goal: str, seen: set[str]) -> bool:
        for dep in edges.get(start, []):
            if dep == goal:
                return True
            if dep not in seen:
                seen.add(dep)
                if reaches(dep, goal, seen):
                    return True
        return False

    for spec, tasks in planned:
        for task in tasks:
            for dep in list(task.depends_on):
                if dep in edges and reaches(dep, task.id, set()):
                    task.depends_on = [item for item in task.depends_on if item != dep]
                    edges[task.id] = list(task.depends_on)
                    removed.append(f"{task.id} -/-> {dep}")
                    filtros = spec.setdefault("filtros", [])
                    if FILTRO_DEPENDENCIA_CICLICA not in filtros:
                        filtros.append(FILTRO_DEPENDENCIA_CICLICA)
    return removed


def plan_tasks(
    spec: dict[str, Any], *, queue_tasks: Sequence[scheduler.Task] = ()
) -> list[scheduler.Task]:
    """Tareas del scheduler para un evento válido, filtradas por destino y con revisión aparte.

    Fases y roles son los del motor real (`PHASES`, `ROLES`): F0 planner, F2 auditor, F3 fuzz y P4
    para la corrección del Coder. Las correcciones y la regresión nacen `BLOCKED` con sus
    dependencias, igual que la expansión de un Planner. Los ids son deterministas e incluyen la
    versión de la evidencia, que es lo que deduplica el lote y lo que hace que un commit nuevo
    (versión nueva) sí genere trabajo nuevo.

    Filtros y separación de la segunda ronda (el motivo queda en `spec["filtros"]`):

    - La corrección solo existe con **destino**: módulos que citan el precepto, `payload.targets`
      o ambos. Sin destino no se crea —antes se creaba sin `files_owned`: 1665 tareas así en la
      pasada de 1971— y el evento se escala a revisión jurídica (`revision_por_defecto`).
    - La regresión solo existe con tests citados y con corrección previa
      (`regresion_sin_destino` en el resto): una tarea mecánica sin tests que pueda ejecutar no es
      verificable.
    - La revisión no toca código y la ejecución no toca el informe de la revisión.
    - La prioridad de la corrección depende del impacto: un módulo es `PRIORITY_FIX`, solo
      documentación (`docs/ADR/`, `docs/glossary_proposals/`) es `PRIORITY_BACKFILL`, para no
      adelantar un glosario a un cálculo.
    """
    ticket = ticket_of(spec)
    version = spec["version"]
    base = scheduler.rq.BASE_BRANCH
    planner_id = f"{ticket}:planner:{version}"
    auditor_id = f"{ticket}:auditor:{version}"
    coder_id = f"{ticket}:coder:{version}"
    fuzz_id = f"{ticket}:fuzz:{version}"

    targets = list(spec["targets"])
    impact = spec["impact"]
    module_files = [item["file"] for item in impact.get("modules") or [] if item.get("file")]
    test_files = [item for item in impact.get("tests") or [] if item]
    owned = sorted(dict.fromkeys(targets + module_files))
    filtros: list[str] = []

    planner = scheduler.Task(
        id=planner_id,
        kind="agent",
        role="planner",
        ticket=ticket,
        phase="F0",
        priority=scheduler.PRIORITY_FIX,
        files_owned=[],
        target_branch=base,
        state="READY",
        branch=f"lg19/{ticket}/planner/{version}",
        brief=brief_of(spec, "planner"),
    )

    review = bool(spec["review"])
    motivo = spec.get("motivo_revision") or ("revision_pedida" if review else "")
    if not owned:
        filtros.append(FILTRO_CORRECCION_SIN_DESTINO)
        if not review:
            review = True
            motivo = "sin_destino_ejecutable"
            filtros.append(FILTRO_REVISION_POR_DEFECTO)
    if owned and not test_files:
        filtros.append(FILTRO_REGRESION_SIN_DESTINO)
    # Un cambio normativo que toca código fiscal (`src/`) no se ejecuta sin revisión efectiva. Si el
    # evento no la pedía, se pide aquí: la corrección nace `BLOCKED` con el auditor entre sus
    # dependencias, y `unblock()` solo la pone `READY` cuando esa revisión está `MERGED`. Antes de
    # esto la cola encolaba correcciones sobre `src/` que el evento no mandaba revisar.
    if any(path.startswith(CODIGO_FISCAL_PREFIX) for path in owned) and not review:
        review = True
        motivo = FILTRO_CODIGO_SIN_REVISION
        filtros.append(FILTRO_CODIGO_SIN_REVISION)

    # Los filtros y el motivo se publican antes de construir las tareas: el encargo (`brief`) de
    # una corrección sin tests de regresión tiene que poder decirlo.
    spec["filtros"] = filtros
    spec["motivo_revision"] = motivo

    created = [planner]
    review_deps: list[str] = []
    if review:
        auditor = scheduler.Task(
            id=auditor_id,
            kind="agent",
            role="auditor",
            ticket=ticket,
            phase="F2",
            priority=scheduler.PRIORITY_AUDIT,
            depends_on=[planner_id],
            files_owned=[f"docs/ticket_reports/{ticket}__auditor.json"],
            target_branch=base,
            state="BLOCKED",
            branch=f"lg19/{ticket}/auditor/{version}",
            brief=brief_of(spec, "auditor"),
        )
        created.append(auditor)
        review_deps = [auditor_id]

    if owned:
        extra_deps, missing = dependency_tasks(spec, queue_tasks)
        spec["dependencias_sin_tarea"] = missing
        priority = (
            scheduler.PRIORITY_FIX
            if any(path.startswith("src/") for path in owned)
            else scheduler.PRIORITY_BACKFILL
        )
        coder = scheduler.Task(
            id=coder_id,
            kind="agent",
            role="coder",
            ticket=ticket,
            phase="P4",
            priority=priority,
            depends_on=[planner_id] + review_deps + extra_deps,
            files_owned=owned,
            target_branch=base,
            state="BLOCKED",
            branch=f"lg19/{ticket}/coder/{version}",
            brief=brief_of(spec, "coder"),
        )
        created.append(coder)
        if test_files:
            created.append(
                scheduler.Task(
                    id=fuzz_id,
                    kind="mechanical",
                    role="fuzz",
                    ticket=ticket,
                    phase="F3",
                    priority=scheduler.PRIORITY_AUDIT,
                    depends_on=[coder_id],
                    files_owned=sorted(dict.fromkeys(test_files)),
                    target_branch=base,
                    state="BLOCKED",
                    branch="",
                    brief=brief_of(spec, "fuzz"),
                )
            )
    return created


def _task_payload(task: scheduler.Task) -> dict[str, Any]:
    """Tarea serializable para el evento de salida (misma forma que `tasks add --json`)."""
    data = task.to_dict()
    return data


def read_queue(path: Path) -> list[scheduler.Task]:
    """Lee la cola propia sin `flock` ni crear directorios: la simulación no escribe nada.

    `scheduler.TaskStore.load` abre un fichero `.lock` y crea el directorio de la cola, y una
    simulación no puede dejar ni eso. Las tareas se reconstruyen con `Task.from_dict`, el mismo
    lector que usa el scheduler.
    """
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    raw = data.get("tasks") if isinstance(data, dict) else data
    if not isinstance(raw, list):
        raise ValueError("no es una lista de tareas")
    return [scheduler.Task.from_dict(item) for item in raw if isinstance(item, dict)]


# ---------------------------------------------------------------------------------------------
# Guardas de escritura
# ---------------------------------------------------------------------------------------------


def own_path(root: Path, path: Path | None, default: Path) -> Path:
    """Ruta de escritura propia y nunca la cola viva (ValueError con el motivo si no lo es)."""
    candidate = Path(path) if path is not None else root / default
    resolved = candidate if candidate.is_absolute() else (root / candidate)
    resolved = resolved.resolve()
    root_resolved = root.resolve()
    work = (root_resolved / WORK_DIR_REL).resolve()
    for live in LIVE_QUEUES:
        if resolved == (root_resolved / live).resolve():
            raise ValueError(
                f"`{resolved}` es una cola viva ({live.as_posix()}): este adaptador no la toca"
            )
    if resolved.name in {live.name for live in LIVE_QUEUES}:
        raise ValueError(f"`{resolved}` se llama como una cola viva: este adaptador no la toca")
    if work not in resolved.parents and resolved != work:
        raise ValueError(
            f"`{resolved}` queda fuera de {WORK_DIR_REL.as_posix()}: la cola y el registro propios "
            "viven ahí y en ningún otro sitio"
        )
    return resolved


# ---------------------------------------------------------------------------------------------
# `run`: el contrato de la línea
# ---------------------------------------------------------------------------------------------


def run(
    root: Path,
    events: Sequence[Mapping[str, Any]],
    *,
    apply: bool = False,
    queue_path: Path | None = None,
    registry_path: Path | None = None,
    impact_snapshot: str = "",
    impact_registry: Path | None = None,
) -> list[dict[str, Any]]:
    """Procesa `events` y devuelve los eventos de salida de la cola (offline, sin red ni procesos).

    Por defecto es **simulación**: valida las tareas con `scheduler.task_problems` y deduplica
    contra la cola de destino en lectura, pero no escribe ni la cola ni el registro. Con
    `apply=True` escribe solo en las rutas propias (`_target/lg_cola/…`): primero la cola con la
    interfaz real (`scheduler.TaskStore`), después el registro de evidencias.

    Eventos de salida (`payload.accion`): `tarea` (una por tarea creada, con su `tarea`
    serializada), `sin_cambios` (tarea ya presente, deduplicada), `invalidacion` (versión de
    evidencia que deja de valer) y `bloqueo` (no se ha creado nada, con `motivos`).
    """
    root = Path(root).resolve()
    if isinstance(events, Mapping):  # un evento suelto también vale
        events = [events]
    queue = own_path(root, queue_path, QUEUE_REL)
    registry_file = own_path(root, registry_path, REGISTRY_REL)
    manifest = read_manifest(root)
    index = module_index(root)
    store = scheduler.TaskStore(queue)
    try:
        existing = read_queue(queue)
    except (ValueError, json.JSONDecodeError) as error:
        raise ValueError(f"{queue}: la cola de destino no se puede leer ({error})") from error
    existing_ids = {task.id for task in existing}
    registry = load_registry(registry_file)
    registry_before = json.dumps(registry, ensure_ascii=False, sort_keys=True)

    evaluations = [
        validate_event(
            root,
            raw,
            manifest,
            impact_snapshot=impact_snapshot,
            impact_registry=impact_registry,
            index=index,
        )
        for raw in events
    ]

    # Dos eventos del mismo lote para la misma clave con commits distintos son una duda, no una
    # carrera: ninguno se aplica y los dos se bloquean.
    by_key: dict[tuple[str, str, int | None], set[str]] = {}
    for evaluation in evaluations:
        spec = evaluation.get("spec")
        if not evaluation["ok"] or not isinstance(spec, dict):
            continue
        by_key.setdefault((spec["source_id"], spec["article"], spec["tax_year"]), set()).add(
            spec["commit"]
        )
    conflicted = {key for key, commits in by_key.items() if len(commits) > 1}

    outputs: list[dict[str, Any]] = []
    planned: list[tuple[dict[str, Any], list[scheduler.Task]]] = []
    batch_ids: set[str] = set()
    batch_tasks: list[scheduler.Task] = []

    def emit(spec: Mapping[str, Any], action: str, **payload: Any) -> None:
        body = {
            "accion": action,
            "simulado": not apply,
            "origen": spec["kind"] or None,
            "fuente": {
                "source_id": spec["source_id"] or None,
                "boe_id": spec["boe_id"] or None,
                "source_commit": spec["commit"] or None,
                "local_path": spec.get("local_path") or None,
            },
            "impacto": {
                "disponible": spec["impact"].get("disponible"),
                "instantanea": spec["impact"].get("instantanea"),
                "motivo": spec["impact"].get("motivo") or None,
                "modules": [
                    item.get("module") or item.get("file")
                    for item in spec["impact"].get("modules") or []
                ],
                "tests": list(spec["impact"].get("tests") or []),
                "adrs": list(spec["impact"].get("adrs") or []),
            },
            "filtros": list(spec.get("filtros") or []),
            "motivo_revision": spec.get("motivo_revision") or None,
            "version": spec["version"] or None,
        }
        body.update(payload)
        outputs.append(
            envelope(
                kind="cola",
                boe_id=spec["boe_id"] or None,
                article=spec["article"] or None,
                tax_year=spec["tax_year"],
                source_commit=spec["commit"] or None,
                evidence=list(spec["evidence"]) + list(spec["impact"].get("evidencia") or []),
                review_required=spec["review"],
                payload=body,
            )
        )

    for evaluation in evaluations:
        spec = evaluation.get("spec")
        if not evaluation["ok"] or not isinstance(spec, dict):
            sink = spec if isinstance(spec, dict) else {}
            sink = {
                **{
                    "kind": "", "source_id": "", "boe_id": "", "article": "", "tax_year": None,
                    "commit": "", "evidence": [], "review": False, "payload": {}, "targets": [],
                    "depends_on": [], "version": "", "local_path": "",
                    "impact": {"disponible": False, "motivo": "sin_fuente"},
                },
                **sink,
            }
            emit(sink, "bloqueo", motivos=list(evaluation["motivos"]))
            continue

        key = (spec["source_id"], spec["article"], spec["tax_year"])
        if key in conflicted:
            emit(
                spec,
                "bloqueo",
                motivos=[
                    "eventos_en_conflicto: dos eventos del lote fijan commits distintos para "
                    f"`{spec['source_id']}#{spec['article']}` ({', '.join(sorted(by_key[key]))})"
                ],
            )
            continue

        try:
            tasks = plan_tasks(spec, queue_tasks=[*existing, *batch_tasks])
        except (ValueError, TypeError) as error:
            emit(spec, "bloqueo", motivos=[f"tarea_invalida: {error}"])
            continue
        problems: list[str] = []
        for task in tasks:
            problems.extend(f"{task.id}: {item}" for item in scheduler.task_problems(task, ()))
        if problems:
            emit(spec, "bloqueo", motivos=[f"tarea_invalida: {item}" for item in problems])
            continue

        invalidated = register_evidence(registry, spec)
        for record in invalidated:
            outputs.append(
                envelope(
                    kind="cola",
                    boe_id=spec["boe_id"],
                    article=spec["article"],
                    tax_year=spec["tax_year"],
                    source_commit=spec["commit"],
                    evidence=list(spec["evidence"]) + list(spec["impact"].get("evidencia") or []),
                    review_required=spec["review"],
                    payload={
                        "accion": "invalidacion",
                        "simulado": not apply,
                        "origen": spec["kind"] or None,
                        "version": spec["version"],
                        **record,
                    },
                )
            )
        planned.append((spec, tasks))
        batch_tasks.extend(tasks)

    # Dos evidencias pueden declararse dependientes la una de la otra: el motor no puede arrancar
    # dos tareas que se esperan. Se quita la arista que cierra el ciclo y el filtro lo dice.
    break_cycles(planned)

    # Cola: una sola edición bajo `flock` en `apply`; en simulación solo se compara.
    added: set[str] = set()
    if apply and planned:
        with store.edit() as stored:
            for spec, tasks in planned:
                for task in tasks:
                    if stored.get(task.id) is not None or task.id in batch_ids:
                        continue
                    stored.add(task)
                    batch_ids.add(task.id)
                    added.add(task.id)
    else:
        for spec, tasks in planned:
            for task in tasks:
                if task.id not in existing_ids:
                    batch_ids.add(task.id)

    for spec, tasks in planned:
        for task in tasks:
            if task.id in added or (not apply and task.id in batch_ids):
                emit(
                    spec,
                    "tarea",
                    tarea=_task_payload(task),
                    depende_de=list(task.depends_on),
                    dependencias_sin_tarea=list(spec.get("dependencias_sin_tarea") or []),
                )
            else:
                emit(
                    spec,
                    "sin_cambios",
                    motivo="duplicada: la tarea ya está en la cola",
                    tarea_id=task.id,
                )
        entry = registry["evidencias"].get(evidence_key(spec["source_id"], spec["article"]))
        if isinstance(entry, dict):
            for version in entry.get("versions") or []:
                if version.get("version") == spec["version"]:
                    version["tareas"] = sorted(
                        {task.id for task in tasks}
                        | {item for item in version.get("tareas") or []}
                    )

    # El registro solo se toca si de verdad ha cambiado: una tanda bloqueada no deja artefactos.
    if apply and json.dumps(registry, ensure_ascii=False, sort_keys=True) != registry_before:
        normative_impact.write_json(registry_file, registry)

    return outputs


# ---------------------------------------------------------------------------------------------
# Auditoría de calidad de la cola (`audit`)
# ---------------------------------------------------------------------------------------------

#: Roles que ejecutan (tocan ficheros del corpus) frente al que revisa.
EXECUTION_ROLES = ("coder", "fuzz")
#: Marcas de que el `brief` de una tarea cita algo comprobable.
BRIEF_EVIDENCE_MARKS = ("sources/", "src/", "tests/", "modulo:", "test:", "adr:", "docs/ADR/")


def _counters(values: Sequence[str]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return dict(sorted(counts.items()))


def _evidence_index(registry: Mapping[str, Any]) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """`tarea → versión de evidencia` y las versiones que comparten clave dos evidencias."""
    by_task: dict[str, dict[str, Any]] = {}
    shared: list[str] = []
    owners: dict[str, set[str]] = {}
    for key, entry in sorted((registry.get("evidencias") or {}).items()):
        if not isinstance(entry, dict):
            continue
        for version in entry.get("versions") or []:
            if not isinstance(version, dict):
                continue
            owners.setdefault(str(version.get("version") or ""), set()).add(key)
            record = {
                "clave": key,
                "version": version.get("version"),
                "kind": version.get("kind"),
                "estado": version.get("estado"),
                "tareas": list(version.get("tareas") or []),
                "instantanea": version.get("instantanea"),
            }
            for task_id in version.get("tareas") or []:
                by_task[str(task_id)] = record
    for version, keys in owners.items():
        if len(keys) > 1:
            shared.append(version)
    return by_task, sorted(shared)


def launchability(root: Path | None, tasks: Sequence[scheduler.Task]) -> dict[str, Any]:
    """Si esta cola se puede **arrancar** con el *scheduler* real, con la prueba que lo decide.

    El arranque pasa por `wave2c_scheduler.build_prompt`, que para `coder`, `oracle` y `auditor`
    pide el ticket a `wave2c_scheduler.find_ticket`: los fragmentos `docs/wave*_backlog/*.json`.
    Este módulo no escribe esos fragmentos y sus tickets se llaman `LG19-…`, así que la pregunta hay
    que hacerla, no suponerla.

    La comprobación es **una** llamada de lectura con un ticket de la cola: no arranca agentes, no
    escribe nada y no toca ninguna cola viva. Si el ticket no se localiza, la puerta de lanzamiento
    del *scheduler* se cierra (`launch_gate`) y **ninguna** tarea con ticket de esta cola puede
    ejecutarse, por mucho que esté en `READY`: la cola se mide, se encola y se revisa, pero no se
    declara ejecutable.
    """
    order = ["coder", "fuzz", "auditor", "planner"]
    con_ticket = [task for task in tasks if task.ticket]
    con_ticket.sort(key=lambda task: (order.index(task.role) if task.role in order else 99, task.id))
    informe: dict[str, Any] = {
        "veredicto": "sin_comprobar",
        "motivo": "sin `root` ni tareas con ticket: no hay nada que probar",
        "ticket_probado": None,
        "tareas_con_ticket": len(con_ticket),
        "ejecutables": None,
        "prueba": "wave2c_scheduler.find_ticket",
    }
    if root is None:
        informe["motivo"] = "sin `root`: no se ha podido probar el arranque"
        return informe
    if not con_ticket:
        informe.update(
            veredicto="no",
            motivo="la cola no tiene ninguna tarea con ticket: no hay nada que arrancar",
        )
        return informe
    muestra = con_ticket[0]
    try:
        scheduler.find_ticket(Path(root), muestra.ticket)
    except RuntimeError as error:
        informe.update(
            veredicto="no",
            motivo=(
                f"el *scheduler* no localiza `{muestra.ticket}` en sus fragmentos: "
                f"{error}. La puerta de lanzamiento se cierra para todo ticket LG19, así que la "
                "cola no es ejecutable aunque haya tareas en `READY`."
            ),
            ticket_probado=muestra.ticket,
            ejecutables=0,
        )
        return informe
    arrancables = [task for task in con_ticket if task.state in ("READY", "BLOCKED")]
    informe.update(
        veredicto="si",
        motivo="el *scheduler* localiza el ticket: la cola puede arrancar",
        ticket_probado=muestra.ticket,
        ejecutables=len(arrancables),
    )
    return informe


def audit_queue(
    tasks: Sequence[scheduler.Task],
    registry: Mapping[str, Any],
    *,
    sample: int = 3,
    root: Path | None = None,
) -> dict[str, Any]:
    """Audita la calidad de una cola LG19 sin ejecutar nada (offline, solo lectura).

    Mide lo que la cola no dice de sí misma: **de qué causa viene cada tarea**, si hay
    duplicados, cuántas tareas **no tienen evidencia** (sin ficheros, sin encargo o con un encargo
    que no cita nada comprobable), cuánto trabajo es **irrelevante** (ejecución sin destino,
    regresión sin tests), cómo quedan las **dependencias** y si la **revisión está separada de la
    ejecución**. El muestreo es **estratificado por (rol, causa)** y reproducible: dentro de cada
    estrato se ordena por `sha256(id)` y se toman los primeros `sample`, así que la misma cola da
    siempre la misma muestra, sin depender del orden del fichero ni de la máquina.
    """
    by_task, shared_versions = _evidence_index(registry)
    roles = [task.role for task in tasks]
    causas: dict[str, str] = {}
    estados: dict[str, str] = {}
    for task in tasks:
        record = by_task.get(task.id)
        causas[task.id] = str((record or {}).get("kind") or "sin_registro")
        estados[task.id] = str((record or {}).get("estado") or "sin_registro")

    tickets: dict[str, set[str]] = {}
    for task in tasks:
        version = task.id.rsplit(":", 1)[-1]
        tickets.setdefault(task.ticket, set()).add(version)

    briefs = {task.id: (task.brief or "") for task in tasks}
    execution = [task for task in tasks if task.role in EXECUTION_ROLES]
    revisados = {
        task.ticket for task in tasks if task.role == "auditor"
    }

    ids = [task.id for task in tasks]
    duplicates = _counters(ids)
    dependencias = [dep for task in tasks for dep in task.depends_on]
    known = set(ids)
    intra = sum(
        1
        for task in tasks
        for dep in task.depends_on
        if dep.startswith(f"{task.ticket}:")
    )
    auditores: dict[str, int] = {}
    for task in tasks:
        if task.role == "auditor":
            auditores[task.ticket] = auditores.get(task.ticket, 0) + 1
    return {
        "schema": "quod.lg.cola.audit/1",
        "total": len(tasks),
        "por_rol": _counters(roles),
        "por_fase": _counters([task.phase for task in tasks]),
        "por_estado": _counters([task.state for task in tasks]),
        "por_prioridad": _counters([str(task.priority) for task in tasks]),
        "por_causa": {
            "origen": _counters([causas[task.id] for task in tasks]),
            "origen_por_rol": {
                kind: _counters([task.role for task in tasks if causas[task.id] == kind])
                for kind in sorted({causas[task.id] for task in tasks})
            },
            "estado_evidencia": _counters([estados[task.id] for task in tasks]),
            "sin_registro": sum(1 for task in tasks if causas[task.id] == "sin_registro"),
        },
        "duplicados": {
            "ids_repetidos": sum(1 for _, count in duplicates.items() if count > 1),
            "tickets_con_varias_versiones": sum(1 for _, versions in tickets.items() if len(versions) > 1),
            "versiones_compartidas_por_varias_claves": len(shared_versions),
            "versiones_compartidas": shared_versions[:10],
        },
        "sin_evidencia": {
            "sin_ficheros": _counters([task.role for task in tasks if not task.files_owned]),
            "sin_encargo": _counters([task.role for task in tasks if not briefs[task.id].strip()]),
            "encargo_sin_cita": _counters(
                [
                    task.role
                    for task in tasks
                    if briefs[task.id].strip()
                    and not any(mark in briefs[task.id] for mark in BRIEF_EVIDENCE_MARKS)
                ]
            ),
            "agente_sin_rama": _counters(
                [task.role for task in tasks if task.kind == "agent" and not task.branch]
            ),
            "total": sum(
                1
                for task in tasks
                if not briefs[task.id].strip()
                or (task.role != "planner" and not task.files_owned)
            ),
        },
        "irrelevantes": {
            "ejecucion_sin_destino": _counters(
                [task.role for task in execution if not task.files_owned]
            ),
            "regresion_sin_tests": sum(
                1
                for task in tasks
                if task.role == "fuzz"
                and not any(
                    path.endswith(".catala_en.md")
                    and _is_test_file(path)
                    for path in task.files_owned
                )
            ),
            "revision_duplicada": sum(
                1
                for ticket, versions in tickets.items()
                if auditores.get(ticket, 0) > len(versions)
            ),
        },
        "dependencias": {
            "declaradas": len(dependencias),
            "dentro_del_ticket": intra,
            "entre_tickets": len(dependencias) - intra,
            "colgantes": sum(1 for dep in dependencias if dep not in known),
            "sin_dependencias": sum(1 for task in tasks if not task.depends_on),
        },
        "separacion": {
            "ejecucion_toca_src_sin_revision": sum(
                1
                for task in execution
                if any(path.startswith("src/") for path in task.files_owned)
                and task.ticket not in revisados
            ),
            "revision_toca_codigo": _counters(
                [
                    task.id
                    for task in tasks
                    if task.role == "auditor"
                    and any(
                        not path.startswith("docs/ticket_reports/") for path in task.files_owned
                    )
                ]
            ),
            "ejecucion_toca_informe": _counters(
                [
                    task.id
                    for task in execution
                    if any(path.startswith("docs/ticket_reports/") for path in task.files_owned)
                ]
            ),
        },
        "lanzable": launchability(root, tasks),
        "muestreo": _stratified_sample(tasks, causas, sample=sample),
    }


def _stratified_sample(
    tasks: Sequence[scheduler.Task], causas: Mapping[str, str], *, sample: int
) -> dict[str, Any]:
    """Muestra reproducible por estrato `(rol, causa)`: orden por `sha256(id)`, primeros `sample`."""
    strata: dict[str, list[scheduler.Task]] = {}
    for task in tasks:
        strata.setdefault(f"{task.role}|{causas.get(task.id, 'sin_registro')}", []).append(task)
    footprint = {stratum: len(members) for stratum, members in sorted(strata.items())}
    sample = max(0, int(sample))
    picked: dict[str, list[dict[str, Any]]] = {}
    for stratum, members in sorted(strata.items()):
        ordered = sorted(members, key=lambda task: normative_impact.sha256_text(task.id))
        picked[stratum] = [
            {
                "id": task.id,
                "estado": task.state,
                "prioridad": task.priority,
                "ficheros": len(task.files_owned),
                "brief": (task.brief or "")[:160],
            }
            for task in ordered[:sample]
        ]
    return {
        "estratos": footprint,
        "estratos_distintos": len(footprint),
        "por_estrato": sample,
        "metodo": "sha256(id) ascendente dentro del estrato (rol|causa)",
        "muestra": picked,
    }


def format_audit(payload: Mapping[str, Any]) -> str:
    lines = [
        f"cola LG19 auditada: {payload['total']} tarea(s)",
        "  roles: " + (", ".join(f"{k}={v}" for k, v in payload["por_rol"].items()) or "—"),
        "  causa: " + (", ".join(f"{k}={v}" for k, v in payload["por_causa"]["origen"].items()) or "—"),
        "  prioridad: " + (", ".join(f"P{k}={v}" for k, v in payload["por_prioridad"].items()) or "—"),
        f"  duplicados: ids={payload['duplicados']['ids_repetidos']} "
        f"tickets_multiversión={payload['duplicados']['tickets_con_varias_versiones']} "
        f"versiones_compartidas={payload['duplicados']['versiones_compartidas_por_varias_claves']}",
        f"  sin evidencia: {payload['sin_evidencia']['total']} "
        f"(sin ficheros={sum(payload['sin_evidencia']['sin_ficheros'].values())}, "
        f"sin encargo={sum(payload['sin_evidencia']['sin_encargo'].values())})",
        f"  irrelevantes: ejecución sin destino="
        f"{sum(payload['irrelevantes']['ejecucion_sin_destino'].values())}, "
        f"regresión sin tests={payload['irrelevantes']['regresion_sin_tests']}",
        f"  dependencias: {payload['dependencias']['declaradas']} declarada(s), "
        f"colgantes={payload['dependencias']['colgantes']}",
        f"  separación: ejecución toca src sin revisión="
        f"{payload['separacion']['ejecucion_toca_src_sin_revision']}, "
        f"revisión toca código={len(payload['separacion']['revision_toca_codigo'])}",
        f"  lanzable: {payload['lanzable']['veredicto']} — {payload['lanzable']['motivo']}",
        f"  muestreo: {payload['muestreo']['estratos_distintos']} estrato(s), "
        f"{payload['muestreo']['por_estrato']} por estrato ({payload['muestreo']['metodo']})",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------------------------


def read_events(paths: Sequence[str]) -> list[dict[str, Any]]:
    """Eventos de ficheros JSON (lista u objeto) o JSONL; `-` lee la entrada estándar."""
    events: list[dict[str, Any]] = []
    for name in paths:
        if name == "-":
            text = sys.stdin.read()
            origin = "<stdin>"
        else:
            origin = name
            text = Path(name).read_text(encoding="utf-8")
        stripped = text.strip()
        if not stripped:
            continue
        try:
            data = json.loads(stripped)
        except json.JSONDecodeError:
            data = []
            for line in stripped.splitlines():
                if not line.strip():
                    continue
                try:
                    data.append(json.loads(line))
                except json.JSONDecodeError as error:
                    raise ValueError(f"{origin}: no es JSON ni JSONL ({error})") from error
        if isinstance(data, dict):
            events.append(data)
        elif isinstance(data, list):
            event_objects = [item for item in data if isinstance(item, dict)]
            if len(event_objects) != len(data):
                raise ValueError(f"{origin}: la lista de eventos tiene entradas que no son objetos")
            events.extend(event_objects)
        else:
            raise ValueError(f"{origin}: se espera un objeto, una lista o JSONL")
    return events


def status_payload(root: Path, queue_path: Path | None, registry_path: Path | None) -> dict[str, Any]:
    """Resumen de la cola y del registro propios (no lee ni escribe la cola viva)."""
    root = Path(root).resolve()
    queue = own_path(root, queue_path, QUEUE_REL)
    registry_file = own_path(root, registry_path, REGISTRY_REL)
    tasks = read_queue(queue)
    states: dict[str, int] = {}
    roles: dict[str, int] = {}
    for task in tasks:
        states[task.state] = states.get(task.state, 0) + 1
        roles[task.role] = roles.get(task.role, 0) + 1
    registry = load_registry(registry_file) if registry_file.is_file() else {"evidencias": {}}
    versions: list[dict[str, Any]] = []
    for key, entry in sorted((registry.get("evidencias") or {}).items()):
        if not isinstance(entry, dict):
            continue
        for version in entry.get("versions") or []:
            versions.append({"clave": key, **{k: version.get(k) for k in ("version", "estado", "source_commit", "tax_year")}})
    by_state: dict[str, int] = {}
    for version in versions:
        state = str(version.get("estado") or "?")
        by_state[state] = by_state.get(state, 0) + 1
    return {
        "schema": SCHEMA,
        "root": str(root),
        "cola": {"path": str(queue), "tareas": len(tasks), "estados": states, "roles": roles},
        "registro": {
            "path": str(registry_file),
            "evidencias": len(registry.get("evidencias") or {}),
            "versiones": len(versions),
            "estados": by_state,
        },
        "versiones": versions,
    }


def format_status(payload: Mapping[str, Any]) -> str:
    lines = [
        f"cola LG19: {payload['cola']['tareas']} tarea(s) en {payload['cola']['path']}",
        "  estados: " + (", ".join(f"{k}={v}" for k, v in sorted(payload['cola']['estados'].items())) or "—"),
        "  roles: " + (", ".join(f"{k}={v}" for k, v in sorted(payload['cola']['roles'].items())) or "—"),
        f"registro: {payload['registro']['versiones']} versión(es) de "
        f"{payload['registro']['evidencias']} evidencia(s) en {payload['registro']['path']}",
        "  estados: " + (", ".join(f"{k}={v}" for k, v in sorted(payload['registro']['estados'].items())) or "—"),
    ]
    return "\n".join(lines)


def format_outputs(outputs: Sequence[Mapping[str, Any]]) -> str:
    lines: list[str] = []
    for event in outputs:
        payload = event.get("payload") or {}
        action = payload.get("accion")
        label = f"{event.get('boe_id')} {event.get('article')} ({event.get('tax_year')})"
        if action == "tarea":
            task = payload.get("tarea") or {}
            lines.append(
                f"tarea      {task.get('id')} [{task.get('role')}/{task.get('phase')}] {task.get('state')}"
            )
        elif action == "sin_cambios":
            lines.append(f"duplicada  {payload.get('tarea_id')}")
        elif action == "invalidacion":
            lines.append(
                f"invalidada {payload.get('clave')} {payload.get('version')} ({payload.get('motivo')})"
            )
        elif action == "bloqueo":
            lines.append(f"bloqueo    {label}: " + "; ".join(payload.get("motivos") or []))
    lines.append(
        f"{len(outputs)} evento(s); "
        f"{sum(1 for e in outputs if (e.get('payload') or {}).get('accion') == 'bloqueo')} bloqueo(s)"
    )
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_cola.py",
        description=(
            "Cola de impacto normativo LG19: adapta eventos al scheduler existente y versiona la "
            "evidencia invalidada. Simula por defecto; escribe solo con --apply y solo en "
            "_target/lg_cola/."
        ),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_run = subparsers.add_parser("run", help="procesa eventos (simulación salvo --apply)")
    p_run.add_argument("--root", default=".", help="raíz del repositorio (por defecto: el cwd)")
    p_run.add_argument(
        "--events", nargs="+", default=["-"],
        help="fichero(s) de eventos (JSON, JSONL) o `-` para leer la entrada estándar",
    )
    p_run.add_argument("--apply", action="store_true", help="escribe cola y registro propios")
    p_run.add_argument("--queue", default=None, help=f"cola propia (por defecto {QUEUE_REL.as_posix()})")
    p_run.add_argument("--registry", default=None, help=f"registro propio (por defecto {REGISTRY_REL.as_posix()})")
    p_run.add_argument("--impact-snapshot", default="", help="instantánea del registro normativo")
    p_run.add_argument("--impact-registry", default=None, help="directorio del registro normativo")
    p_run.add_argument("--format", choices=("json", "text"), default="json")

    p_status = subparsers.add_parser("status", help="resumen de la cola y del registro propios")
    p_status.add_argument("--root", default=".")
    p_status.add_argument("--queue", default=None)
    p_status.add_argument("--registry", default=None)
    p_status.add_argument("--format", choices=("json", "text"), default="json")

    p_audit = subparsers.add_parser(
        "audit", help="auditoría de calidad de la cola (causas, duplicados, evidencia, muestreo)"
    )
    p_audit.add_argument("--root", default=".")
    p_audit.add_argument("--queue", default=None)
    p_audit.add_argument("--registry", default=None)
    p_audit.add_argument(
        "--sample", type=int, default=3, help="tareas por estrato en el muestreo (0 = sin muestra)"
    )
    p_audit.add_argument("--format", choices=("json", "text"), default="json")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = Path(args.root)
    try:
        if args.command == "run":
            events = read_events(args.events)
            outputs = run(
                root,
                events,
                apply=args.apply,
                queue_path=Path(args.queue) if args.queue else None,
                registry_path=Path(args.registry) if args.registry else None,
                impact_snapshot=args.impact_snapshot,
                impact_registry=Path(args.impact_registry) if args.impact_registry else None,
            )
            if args.format == "text":
                print(format_outputs(outputs))
            else:
                print(json.dumps(outputs, ensure_ascii=False, indent=2))
            blocked = any((event.get("payload") or {}).get("accion") == "bloqueo" for event in outputs)
            return 1 if blocked else 0
        if args.command == "audit":
            queue = own_path(root.resolve(), Path(args.queue) if args.queue else None, QUEUE_REL)
            registry_file = own_path(
                root.resolve(), Path(args.registry) if args.registry else None, REGISTRY_REL
            )
            tasks = read_queue(queue)
            registry = load_registry(registry_file) if registry_file.is_file() else {"evidencias": {}}
            payload = audit_queue(tasks, registry, sample=args.sample, root=root.resolve())
            print(
                json.dumps(payload, ensure_ascii=False, indent=2)
                if args.format == "json"
                else format_audit(payload)
            )
            return 0
        payload = status_payload(
            root,
            Path(args.queue) if args.queue else None,
            Path(args.registry) if args.registry else None,
        )
        print(json.dumps(payload, ensure_ascii=False, indent=2) if args.format == "json" else format_status(payload))
        return 0
    except (ValueError, OSError, json.JSONDecodeError) as error:
        print(f"lg_cola: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
