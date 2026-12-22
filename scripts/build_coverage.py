#!/usr/bin/env python3
"""Construye y verifica la fuente de la verdad de cobertura normativa de Quod.

Cruza determinísticamente:

1. `sources/MANIFEST.json` y los ficheros fijados en `sources/` (reutilizando el extractor de
   preceptos de `scripts/normative_impact.py`, sin duplicar parsers).
2. `docs/NORMATIVE_COVERAGE_MAP.json` (fuente canónica mínima: alias de normas, módulos no
   declarados en backlogs y clasificación explícita de preceptos `no_computacional`).
3. Todos los backlogs del repo (`docs/WAVE1_BACKLOG.json`, `docs/wave*_backlog/*.json` y
   `docs/bloque0_backlog.json`, vía `scripts/backlog_fragments.py`).
4. Los estados declarados en `docs/COVERAGE.md` y los cierres de rol en `docs/ticket_reports/`.

Genera y verifica dos artefactos sincronizados (idempotentes byte a byte, sin marcas de tiempo):

- `docs/NORMATIVE_COVERAGE.json`: resumen global, progreso por norma, oleada y CCAA, inventario
  de módulos de `src/` e **índice inverso determinista** (`legalize_path` → precepto → módulos y
  tickets Catala) preparado para el futuro CI de `git diff` sobre `legalize-es`.
- Sección sincronizada en `docs/COVERAGE.md` delimitada por los marcadores
  `<!-- BEGIN:NORMATIVE_COVERAGE_PROGRESS -->` y `<!-- END:NORMATIVE_COVERAGE_PROGRESS -->`,
  con barras de progreso fijas sobre preceptos computacionales y sobre universo total, sin
  alterar ni perder ninguna tabla o nota existente.

Uso:
    python3 scripts/build_coverage.py            # actualiza docs/NORMATIVE_COVERAGE.json y docs/COVERAGE.md
    python3 scripts/build_coverage.py --check    # verifica sin escribir (falla si falta vínculo o hay desfase)
    python3 scripts/build_coverage.py --json     # imprime el informe JSON canónico por stdout sin escribir
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))

import backlog_fragments  # noqa: E402
import generate_symbol_index  # noqa: E402
import normative_impact  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

SCHEMA = "quod.normative.coverage/1"
MAP_REL = Path("docs") / "NORMATIVE_COVERAGE_MAP.json"
REPORT_REL = Path("docs") / "NORMATIVE_COVERAGE.json"
COVERAGE_MD_REL = Path("docs") / "COVERAGE.md"
MANIFEST_REL = Path("sources") / "MANIFEST.json"
REPORTS_DIR_REL = Path("docs") / "ticket_reports"

BEGIN_MARKER = "<!-- BEGIN:NORMATIVE_COVERAGE_PROGRESS -->"
END_MARKER = "<!-- END:NORMATIVE_COVERAGE_PROGRESS -->"

COVERAGE_STATES = (
    "pendiente",
    "en_curso",
    "contrastado",
    "auditado",
    "validado_aeat",
    "no_computacional",
)
STATE_RANK: dict[str, int] = {
    "pendiente": 0,
    "en_curso": 1,
    "contrastado": 2,
    "auditado": 3,
    "validado_aeat": 4,
}
RANK_TO_STATE: dict[int, str] = {rank: state for state, rank in STATE_RANK.items()}
VERIFIED_STATES = frozenset({"contrastado", "auditado", "validado_aeat"})

WAVE_LABELS: dict[str, str] = {
    "fiscal": "Piloto fiscal aislado (`src/pilot/`)",
    "aux": "Ámbito auxiliar — Código Civil (`src/aux/`)",
    "0": "Oleada 0 — Núcleo base (`src/core/`)",
    "1": "Oleada 1 — LIRPF / RIRPF estatal y Modelo 100",
    "2": "Oleada 2 — Capa autonómica y foral (17 CCAA)",
    "4": "Oleada 4 — LIS, IVA, LSC, LGSS y pagos a cuenta",
    "5": "Oleada 5 — ISD donaciones, IP e ITSGF",
    "6": "Oleada 6 — LGT deuda y sanciones",
}

FENCED_BLOCK_RE = re.compile(
    r"^```(?P<lang>[^\s`]*)[ \t]*\n(?P<body>.*?)^```[ \t]*$", re.MULTILINE | re.DOTALL
)
MODULE_PATH_CELL_RE = re.compile(r"`?(src/[^`|\s]+\.catala_en\.md)`?")
TICKET_CELL_RE = re.compile(r"^(W[0-9][A-Za-z0-9-]*|B0-[0-9A-Za-z]+)$")

DISP_PREFIX_RE = re.compile(
    r"^(?:disposicion\s+(adicional|transitoria|derogatoria|final)|(da|dt|dd|df))\s*(.*)$"
)
ARTICLE_NUM_RE = re.compile(
    rf"^(?P<num>\d{{1,4}}(?:-\d{{1,3}})?)(?:[\s-]+(?P<qual>{normative_impact.LATIN_QUALIFIER_ALT}))?\b"
)
QUALIFIER_ONLY_RE = re.compile(rf"^(?P<qual>{normative_impact.LATIN_QUALIFIER_ALT})\b")

DISP_KIND_MAP = {
    "adicional": "da",
    "transitoria": "dt",
    "derogatoria": "dd",
    "final": "df",
}


# ------------------------------------------------------------------ helpers


def has_effective_catala(text: str) -> bool:
    """True si el `.catala_en.md` contiene código Catala efectivo (no solo `catala-metadata`)."""
    for match in FENCED_BLOCK_RE.finditer(text):
        if match.group("lang") != "catala":
            continue
        for line in match.group("body").splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                return True
    return False


def weaker_state(a: str, b: str) -> str:
    """Devuelve el estado más conservador entre dos estados de `COVERAGE.md`."""
    if a == "no_computacional":
        return b
    if b == "no_computacional":
        return a
    return a if STATE_RANK.get(a, -1) <= STATE_RANK.get(b, -1) else b


def pct(numerator: int, denominator: int) -> float | None:
    """Porcentaje redondeado a 1 decimal, o `None` si el denominador es 0."""
    if denominator <= 0:
        return None
    return round((numerator * 100.0) / denominator, 1)


def progress_bar(verified: int, in_progress: int, total: int, *, width: int = 20) -> str:
    """Barra fija determinista: `█` verificados, `▓` en curso / con código, `░` pendiente."""
    if total <= 0:
        return "·" * width
    verified_clamped = max(0, min(verified, total))
    in_progress_clamped = max(0, min(in_progress, total - verified_clamped))
    filled = int(round((verified_clamped * width) / total))
    filled = min(filled, width)
    if verified_clamped > 0 and filled == 0:
        filled = 1
    combined = int(round(((verified_clamped + in_progress_clamped) * width) / total))
    combined = max(filled, min(combined, width))
    partial = combined - filled
    if in_progress_clamped > 0 and partial == 0 and filled < width:
        partial = 1
    empty = max(0, width - filled - partial)
    return ("█" * filled) + ("▓" * partial) + ("░" * empty)


def format_pct(value: float | None) -> str:
    return "n/d" if value is None else f"{value:.1f}%"


def strip_progress_section(text: str) -> str:
    """Elimina la sección generada antes de leer los estados de las tablas de `docs/COVERAGE.md`."""
    start = text.find(BEGIN_MARKER)
    end = text.find(END_MARKER)
    if start != -1 and end != -1 and end > start:
        return text[:start] + text[end + len(END_MARKER) :]
    return text


def parse_coverage_md_states(root: Path) -> tuple[dict[str, str], dict[str, str]]:
    """Lee los estados reales de `docs/COVERAGE.md`: `(por_ruta_modulo, por_ticket_id)`."""
    path = root / COVERAGE_MD_REL
    by_module: dict[str, str] = {}
    by_ticket: dict[str, str] = {}
    if not path.is_file():
        return by_module, by_ticket
    raw = strip_progress_section(path.read_text(encoding="utf-8"))
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 4:
            continue
        state = next((c.strip("`*_ ") for c in cells if c.strip("`*_ ") in COVERAGE_STATES), None)
        if state is None:
            continue
        ticket_match = next(
            (c.strip("`*_ ") for c in cells if TICKET_CELL_RE.match(c.strip("`*_ "))),
            None,
        )
        if ticket_match:
            prev_t = by_ticket.get(ticket_match)
            by_ticket[ticket_match] = state if prev_t is None else weaker_state(prev_t, state)
        mod_match = next((MODULE_PATH_CELL_RE.search(c) for c in cells if MODULE_PATH_CELL_RE.search(c)), None)
        if mod_match:
            mod_path = mod_match.group(1)
            prev_m = by_module.get(mod_path)
            by_module[mod_path] = state if prev_m is None else weaker_state(prev_m, state)
    return by_module, by_ticket


def load_ticket_reports(root: Path) -> dict[str, list[str]]:
    """Roles con cierre JSON en `docs/ticket_reports/` para cada `ticket_id`."""
    reports_dir = root / REPORTS_DIR_REL
    by_ticket: dict[str, set[str]] = {}
    if not reports_dir.is_dir():
        return {}
    for path in sorted(reports_dir.glob("*__*.json")):
        if not path.is_file():
            continue
        ticket_id, _, role = path.stem.rpartition("__")
        if ticket_id and role:
            by_ticket.setdefault(ticket_id, set()).add(role)
    return {tid: sorted(roles) for tid, roles in sorted(by_ticket.items())}


def normalise_wave(raw_wave: Any, backlog_path: Path) -> str:
    """Normaliza la etiqueta de oleada a su dígito canónico (`'0'`, `'1'`, `'2'`, `'4'`, `'5'`, `'6'`)."""
    if raw_wave is not None:
        text = str(raw_wave).strip()
        if text in WAVE_LABELS:
            return text
        match = re.search(r"oleada\s*(\d+)", text, re.IGNORECASE)
        if match:
            return match.group(1)
    from_dir = backlog_fragments.wave_of_dir(backlog_path)
    if from_dir:
        return from_dir
    match = re.search(r"WAVE(\d+)_BACKLOG", backlog_path.name, re.IGNORECASE)
    if match:
        return match.group(1)
    return "1"


# ------------------------------------------------------- extracción fuentes


def load_manifest_universe(root: Path, errors: list[str]) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Extrae el universo real de preceptos de `sources/MANIFEST.json` vía `normative_impact`.

    Devuelve `(primary_norms, all_norms)`:
    - `primary_norms`: las normas primarias (sin `snapshot_of`/`historical_of`), con sus
      instantáneas vinculadas y el mapeo `use_for` precepto → instantánea.
    - `all_norms`: todas las entradas del `MANIFEST` indexadas por `id`.
    """
    manifest_path = root / MANIFEST_REL
    if not manifest_path.is_file():
        errors.append(f"Falta {MANIFEST_REL.as_posix()}: imposible construir el universo normativo")
        return {}, {}
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{MANIFEST_REL.as_posix()} no es JSON válido: {exc}")
        return {}, {}

    entries = manifest.get("norms")
    if not isinstance(entries, list) or not entries:
        errors.append(f"{MANIFEST_REL.as_posix()} no declara entradas en 'norms'")
        return {}, {}

    all_norms: dict[str, dict[str, Any]] = {}
    primary_norms: dict[str, dict[str, Any]] = {}

    for entry in entries:
        norm_id = str(entry.get("id") or "").strip()
        if not norm_id:
            errors.append(f"{MANIFEST_REL.as_posix()}: entrada sin 'id'")
            continue
        local_path = str(entry.get("local_path") or "").strip()
        file_path = root / local_path if local_path else None
        if not local_path or file_path is None or not file_path.is_file():
            errors.append(f"{norm_id}: falta el fichero fijado '{local_path}'")
            continue

        extraction = normative_impact.extract_source(file_path)
        precept_map: dict[str, dict[str, Any]] = {}
        for precept in extraction.precepts:
            precept_map[precept["key"]] = {
                "key": precept["key"],
                "kind": precept["kind"],
                "number": precept.get("number"),
                "qualifier": precept.get("qualifier", ""),
                "label": normative_impact.precept_citation_label(precept),
                "title": precept.get("title", ""),
                "line": precept["line"],
                "end_line": precept["end_line"],
                "sha256": precept["sha256"],
                "derogated": bool(precept.get("derogated", False)),
                "duplicate_of": precept.get("duplicate_of"),
            }

        source_kind = entry.get("source_kind") or "legalize_es_markdown"
        indexed = extraction.structure == "con_encabezados"
        record: dict[str, Any] = {
            "id": norm_id,
            "boe_id": entry.get("boe_id"),
            "legalize_path": entry.get("legalize_path"),
            "local_path": local_path,
            "commit": entry.get("commit"),
            "sha256": entry.get("sha256") or extraction.sha256,
            "file_sha256": extraction.sha256,
            "sha256_declared": bool(entry.get("sha256")),
            "tax_year": entry.get("tax_year"),
            "ccaa": entry.get("ccaa"),
            "title": entry.get("title") or extraction.frontmatter.get("title") or norm_id,
            "source_kind": source_kind,
            "original_path": entry.get("original_path"),
            "original_sha256": entry.get("original_sha256"),
            "snapshot_of": entry.get("snapshot_of"),
            "historical_of": entry.get("historical_of"),
            "use_for": list(entry.get("use_for") or []),
            "structure": extraction.structure,
            "indexed": indexed,
            "precepts": precept_map,
            "precept_order": [precept["key"] for precept in extraction.precepts],
            "snapshots": [],
            "use_for_map": {},
        }
        all_norms[norm_id] = record
        if not record["snapshot_of"] and not record["historical_of"]:
            primary_norms[norm_id] = record

    # Enlazar instantáneas (`snapshot_of` / `historical_of`) a su norma primaria sin duplicar el universo.
    for norm_id, record in all_norms.items():
        parent_id = record["snapshot_of"] or record["historical_of"]
        if not parent_id:
            continue
        parent = primary_norms.get(parent_id)
        if parent is None:
            errors.append(
                f"{norm_id}: declara snapshot_of/historical_of='{parent_id}', que no es una norma primaria del MANIFEST"
            )
            continue
        snap_info = {
            "id": norm_id,
            "relation": "snapshot_of" if record["snapshot_of"] else "historical_of",
            "local_path": record["local_path"],
            "commit": record["commit"],
            "sha256": record["sha256"],
            "use_for": record["use_for"],
        }
        parent["snapshots"].append(snap_info)
        for spec in record["use_for"]:
            for citation in normative_impact.parse_citations(spec, 0):
                if citation.key and citation.key in parent["precepts"]:
                    parent["use_for_map"][citation.key] = {
                        "norm_id": norm_id,
                        "relation": snap_info["relation"],
                        "commit": record["commit"],
                        "sha256": record["sha256"],
                        "local_path": record["local_path"],
                    }

    for parent in primary_norms.values():
        parent["snapshots"].sort(key=lambda item: item["id"])

    return primary_norms, all_norms


# ---------------------------------------------- resolución artículo → clave


def resolve_article_reference(
    raw_article: str,
    norm_aliases: dict[str, str],
    non_norm_references: dict[str, str],
    primary_norms: dict[str, dict[str, Any]],
) -> tuple[str | None, list[str], str | None]:
    """Resuelve una cadena de artículo de un backlog (p. ej. `'LIRPF 56'`, `'RIRPF 1-7'`).

    Devuelve `(norm_id, [precept_keys], error_message)`.
    Si la referencia está en `non_norm_references`, devuelve `(None, [], None)`.
    """
    spec = raw_article.strip()
    if not spec:
        return None, [], "referencia de artículo vacía"
    if spec in non_norm_references:
        return None, [], None

    norm_id: str | None = None
    rest = ""
    for alias in sorted(norm_aliases, key=len, reverse=True):
        if spec == alias:
            norm_id = norm_aliases[alias]
            rest = ""
            break
        if spec.startswith(alias + " "):
            norm_id = norm_aliases[alias]
            rest = spec[len(alias) :].strip()
            break

    if norm_id is None:
        return None, [], f"prefijo normativo no reconocido en '{raw_article}' (añádelo a norm_aliases o non_norm_references)"

    norm = primary_norms.get(norm_id)
    if norm is None:
        return None, [], f"la norma '{norm_id}' (desde '{raw_article}') no existe como norma primaria en sources/MANIFEST.json"

    if not norm["indexed"]:
        # Norma sin índice Markdown (p. ej. CCAA_BIZKAIA foral_official_pdf): se conserva la cita normalizada sin inventar índice.
        normalized_ref = re.sub(r"\s+", " ", rest).strip()
        if not normalized_ref:
            return norm_id, [], f"referencia sin precepto para norma no indexada '{norm_id}' en '{raw_article}'"
        return norm_id, [f"unindexed:{normalized_ref}"], None

    universe: dict[str, dict[str, Any]] = norm["precepts"]
    low = normative_impact.strip_accents(rest)

    # Quitar prefijo opcional «art.» / «artículo»
    low = re.sub(r"^(?:articulos?|arts?\.)\s+", "", low).strip()

    kind = "art"
    disp_match = DISP_PREFIX_RE.match(low)
    if disp_match:
        if disp_match.group(1):
            kind = DISP_KIND_MAP[disp_match.group(1)]
        else:
            kind = disp_match.group(2)
        low = disp_match.group(3).strip()

    # 1. Numérico (entero, compuesto con guion o rango A-B), con posible multiplicador latino
    num_match = ARTICLE_NUM_RE.match(low)
    if num_match:
        num_str = num_match.group("num")
        qual = (num_match.group("qual") or "").lower()
        candidate = f"{kind}-{num_str}" + (f"-{qual}" if qual else "")
        if candidate in universe:
            return norm_id, [candidate], None
        if "-" in num_str and not qual and kind == "art":
            first_str, last_str = num_str.split("-", 1)
            first, last = int(first_str), int(last_str)
            if first < last:
                missing_in_range = [
                    f"art-{number}" for number in range(first, last + 1) if f"art-{number}" not in universe
                ]
                if not missing_in_range:
                    return norm_id, [f"art-{number}" for number in range(first, last + 1)], None
                return (
                    norm_id,
                    [],
                    f"rango '{raw_article}' contiene preceptos inexistentes en {norm_id}: {', '.join(missing_in_range)}",
                )
        return norm_id, [], f"precepto '{candidate}' (desde '{raw_article}') no existe en {norm_id}"

    # 2. Ordinales escritos en letra (p. ej. «DT única», «disposición adicional vigesimocuarta»)
    first_clause = low.split(".", 1)[0].strip()
    tokens = first_clause.split()
    words: list[str] = []
    idx = 0
    while idx < len(tokens) and normative_impact._ordinal_word(tokens[idx]) is not None:
        words.append(tokens[idx])
        idx += 1
    number = normative_impact.parse_ordinal_words(words) if words else None
    if number is not None:
        qual = ""
        if idx < len(tokens):
            qmatch = QUALIFIER_ONLY_RE.match(tokens[idx].strip(".,;:()"))
            if qmatch:
                qual = qmatch.group("qual").lower()
        base_key = f"{kind}-unico" if words[0].startswith("unic") else f"{kind}-{number}"
        candidate = f"{base_key}-{qual}" if qual else base_key
        if candidate in universe:
            return norm_id, [candidate], None
        return norm_id, [], f"precepto '{candidate}' (desde '{raw_article}') no existe en {norm_id}"

    # 3. Cardinales en letra (Ley 16/1985)
    cardinal = normative_impact.parse_cardinal_words(tokens[:3]) or normative_impact.parse_cardinal_words(tokens[:1])
    if cardinal is not None:
        candidate = f"{kind}-{cardinal}"
        if candidate in universe:
            return norm_id, [candidate], None
        return norm_id, [], f"precepto '{candidate}' (desde '{raw_article}') no existe en {norm_id}"

    return norm_id, [], f"no se pudo interpretar el precepto '{raw_article}' para {norm_id}"


# -------------------------------------------- carga del mapa y los backlogs


def load_coverage_map(root: Path, primary_norms: dict[str, dict[str, Any]], errors: list[str]) -> dict[str, Any]:
    """Carga y valida la forma básica de `docs/NORMATIVE_COVERAGE_MAP.json`."""
    map_path = root / MAP_REL
    if not map_path.is_file():
        errors.append(f"Falta el mapa canónico {MAP_REL.as_posix()}")
        return {}
    try:
        data = json.loads(map_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{MAP_REL.as_posix()} no es JSON válido: {exc}")
        return {}
    if not isinstance(data, dict):
        errors.append(f"{MAP_REL.as_posix()} debe ser un objeto JSON")
        return {}

    norm_aliases = data.get("norm_aliases") or {}
    if not isinstance(norm_aliases, dict):
        errors.append(f"{MAP_REL.as_posix()}: 'norm_aliases' debe ser un objeto")
        norm_aliases = {}
    for alias, norm_id in sorted(norm_aliases.items()):
        if norm_id not in primary_norms:
            errors.append(
                f"{MAP_REL.as_posix()}: norm_aliases[{alias!r}] apunta a '{norm_id}', que no existe en sources/MANIFEST.json"
            )

    for section in ("non_computational", "non_computational_exceptions"):
        block = data.get(section) or {}
        if not isinstance(block, dict):
            errors.append(f"{MAP_REL.as_posix()}: '{section}' debe ser un objeto por norm_id")
            continue
        for norm_id in sorted(block):
            if norm_id not in primary_norms:
                errors.append(
                    f"{MAP_REL.as_posix()}: {section}.{norm_id} apunta a una norma inexistente en sources/MANIFEST.json"
                )

    return data


def collect_backlog_tickets(root: Path, errors: list[str]) -> list[dict[str, Any]]:
    """Recoge todos los tickets de backlogs y fragmentos, deduplicados por `id`.

    Cuando un ticket aparece tanto en `docs/WAVE2_BACKLOG.json` (fusión) como en su fragmento
    `docs/wave2_backlog/<ccaa>.json`, se prefiere el fragmento porque conserva `source_norm` y
    `ccaa`.
    """
    paths = backlog_fragments.ticket_source_paths(root)
    fragment_set = set(backlog_fragments.fragment_paths(root))
    # Ordenar: fragmentos primero, luego fusiones, luego bloque 0
    ordered_paths = [p for p in paths if p in fragment_set] + [p for p in paths if p not in fragment_set]

    tickets_by_id: dict[str, dict[str, Any]] = {}
    for path in ordered_paths:
        rel = path.relative_to(root).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: JSON no válido al calcular cobertura: {exc}")
            continue
        if not isinstance(data, dict) or not isinstance(data.get("tickets"), list):
            continue
        wave = normalise_wave(data.get("wave"), path)
        ccaa = data.get("ccaa") if isinstance(data.get("ccaa"), str) and data.get("ccaa") else None
        source_norm = data.get("source_norm") if isinstance(data.get("source_norm"), str) else None

        for ticket in data["tickets"]:
            if not isinstance(ticket, dict):
                continue
            tid = str(ticket.get("id") or "").strip()
            if not tid or tid in tickets_by_id:
                continue
            target_file = str(ticket.get("target_file") or "").strip()
            if not target_file.endswith(".catala_en.md"):
                continue
            tickets_by_id[tid] = {
                "id": tid,
                "target_file": target_file,
                "module_name": str(ticket.get("module_name") or "").strip(),
                "wave": normalise_wave(ticket.get("wave"), path) if ticket.get("wave") is not None else wave,
                "ccaa": ccaa or _infer_ccaa_from_path(target_file),
                "source_norm": ticket.get("source_norm") or source_norm,
                "articles": list(ticket.get("articles") or []),
                "backlog": rel,
            }
    return [tickets_by_id[tid] for tid in sorted(tickets_by_id)]


def _infer_ccaa_from_path(module_path: str) -> str | None:
    parts = Path(module_path).parts
    if len(parts) >= 4 and parts[0] == "src" and parts[1] == "ccaa":
        return parts[3]
    return None


def _validate_explicit_norms_block(
    where: str,
    norms_block: Any,
    primary_norms: dict[str, dict[str, Any]],
    errors: list[str],
) -> dict[str, list[str]]:
    """Valida `{norm_id: [precept_key, ...]}` contra el universo extraído de `sources/`."""
    resolved: dict[str, list[str]] = {}
    if not isinstance(norms_block, dict) or not norms_block:
        errors.append(f"{where}: debe declarar un objeto 'norms' no vacío con norm_id → [preceptos]")
        return resolved
    for norm_id, precept_list in sorted(norms_block.items()):
        norm = primary_norms.get(norm_id)
        if norm is None:
            errors.append(f"{where}: norm_id '{norm_id}' no existe en sources/MANIFEST.json")
            continue
        if not isinstance(precept_list, list) or not precept_list:
            errors.append(f"{where}: norms.{norm_id} debe ser una lista no vacía de preceptos")
            continue
        valid_keys: list[str] = []
        for raw_key in precept_list:
            key = str(raw_key).strip()
            if not key:
                errors.append(f"{where}: norms.{norm_id} contiene un precepto vacío")
                continue
            if norm["indexed"] and key not in norm["precepts"]:
                errors.append(f"{where}: precepto '{key}' no existe en {norm_id} ({norm['local_path']})")
                continue
            if key not in valid_keys:
                valid_keys.append(key)
        if valid_keys:
            resolved[norm_id] = sorted(valid_keys)
    return resolved


# ---------------------------------------------- clasificación no_computacional


def resolve_non_computational(
    primary_norms: dict[str, dict[str, Any]],
    coverage_map: dict[str, Any],
    errors: list[str],
) -> dict[str, dict[str, dict[str, str]]]:
    """Construye `norm_id → precept_key → {category, reason, source}` para todos los preceptos `no_computacional`."""
    auto_cfg = coverage_map.get("auto_non_computational") or {}
    exceptions_cfg = coverage_map.get("non_computational_exceptions") or {}
    explicit_cfg = coverage_map.get("non_computational") or {}

    result: dict[str, dict[str, dict[str, str]]] = {norm_id: {} for norm_id in primary_norms}

    # 1. Reglas automáticas objetivas basadas en la estructura del fichero fijado en sources/
    for norm_id, norm in sorted(primary_norms.items()):
        if not norm["indexed"]:
            continue
        exempt = set(exceptions_cfg.get(norm_id) or [])
        for key in exempt:
            if key not in norm["precepts"]:
                errors.append(
                    f"{MAP_REL.as_posix()}: non_computational_exceptions.{norm_id} cita '{key}', que no existe en {norm_id}"
                )
        for key, precept in norm["precepts"].items():
            if key in exempt:
                continue
            if precept.get("duplicate_of") and _auto_enabled(auto_cfg, "approving_decree_precepts"):
                cfg = auto_cfg["approving_decree_precepts"]
                result[norm_id][key] = {
                    "category": str(cfg.get("category") or "norma_aprobatoria"),
                    "reason": str(cfg.get("reason") or "Precepto de norma aprobatoria o cabecera duplicada"),
                    "source": "auto:approving_decree_precepts",
                }
            elif precept.get("derogated") and _auto_enabled(auto_cfg, "derogated_body"):
                cfg = auto_cfg["derogated_body"]
                result[norm_id][key] = {
                    "category": str(cfg.get("category") or "derogado"),
                    "reason": str(cfg.get("reason") or "Precepto derogado o suprimido"),
                    "source": "auto:derogated_body",
                }
            elif precept["kind"] == "dd" and _auto_enabled(auto_cfg, "disposicion_derogatoria"):
                cfg = auto_cfg["disposicion_derogatoria"]
                result[norm_id][key] = {
                    "category": str(cfg.get("category") or "disposicion_derogatoria"),
                    "reason": str(cfg.get("reason") or "Disposición derogatoria"),
                    "source": "auto:disposicion_derogatoria",
                }
            elif precept["kind"] == "df" and _auto_enabled(auto_cfg, "disposicion_final"):
                cfg = auto_cfg["disposicion_final"]
                result[norm_id][key] = {
                    "category": str(cfg.get("category") or "disposicion_final"),
                    "reason": str(cfg.get("reason") or "Disposición final"),
                    "source": "auto:disposicion_final",
                }

    # 2. Entradas explícitas por norma (validadas estrictamente contra sources/)
    for norm_id, items in sorted(explicit_cfg.items()):
        norm = primary_norms.get(norm_id)
        if norm is None:
            continue  # ya diagnosticado en load_coverage_map
        if not isinstance(items, list):
            errors.append(f"{MAP_REL.as_posix()}: non_computational.{norm_id} debe ser una lista")
            continue
        if not norm["indexed"] and items:
            errors.append(
                f"{MAP_REL.as_posix()}: non_computational.{norm_id} clasifica preceptos sobre una norma sin índice Markdown ({norm['source_kind']})"
            )
            continue
        seen_explicit: set[str] = set()
        for idx, item in enumerate(items):
            where = f"{MAP_REL.as_posix()}: non_computational.{norm_id}[{idx}]"
            if not isinstance(item, dict):
                errors.append(f"{where} debe ser un objeto con 'precept' y 'reason'")
                continue
            key = str(item.get("precept") or "").strip()
            reason = str(item.get("reason") or "").strip()
            category = str(item.get("category") or "no_computacional").strip()
            if not key:
                errors.append(f"{where}: falta 'precept'")
                continue
            if not reason:
                errors.append(f"{where} ({key}): falta 'reason' no vacío")
                continue
            if key not in norm["precepts"]:
                errors.append(f"{where}: el precepto '{key}' no existe en {norm_id} ({norm['local_path']})")
                continue
            if key in seen_explicit:
                errors.append(f"{where}: precepto '{key}' duplicado en non_computational.{norm_id}")
                continue
            seen_explicit.add(key)
            result[norm_id][key] = {
                "category": category,
                "reason": reason,
                "source": "explicit",
            }

    return result


def _auto_enabled(auto_cfg: dict[str, Any], rule_name: str) -> bool:
    entry = auto_cfg.get(rule_name)
    if isinstance(entry, bool):
        return entry
    if isinstance(entry, dict):
        return bool(entry.get("enabled", False))
    return False


# ----------------------------------------------------------- cálculo global


def section_anchors(path: Path, precepts: dict[str, dict[str, Any]]) -> dict[int, str]:
    """Agrupa por el último encabezado estructural de la fuente efectiva."""
    positions = {item["line"] for item in precepts.values()}
    anchors = {}
    anchor = 0
    for line, text in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line in positions:
            anchors[line] = f"{path.name}:{anchor}"
        elif re.match(r"^#{1,6}\s+", text):
            anchor = line
    return anchors


def compute_coverage(
    root: Path = ROOT, *, inventory: dict[str, Any] | None = None,
) -> tuple[dict[str, Any], list[str]]:
    """Construye el informe completo de cobertura determinista y la lista de errores de verificación."""
    errors: list[str] = []
    primary_norms, all_norms = load_manifest_universe(root, errors)
    coverage_map = load_coverage_map(root, primary_norms, errors)
    if not primary_norms or not coverage_map:
        return {}, errors

    norm_aliases: dict[str, str] = dict(coverage_map.get("norm_aliases") or {})
    non_norm_refs: dict[str, str] = dict(coverage_map.get("non_norm_references") or {})
    module_mappings: dict[str, Any] = dict(coverage_map.get("module_mappings") or {})
    module_overrides: dict[str, Any] = dict(coverage_map.get("module_overrides") or {})

    non_comp_by_norm = resolve_non_computational(primary_norms, coverage_map, errors)
    coverage_by_module, coverage_by_ticket = parse_coverage_md_states(root)
    reports_by_ticket = load_ticket_reports(root)

    # 1. Descubrir todos los módulos reales en src/ (excluyendo tests/)
    src_paths = generate_symbol_index.source_files(root)
    src_module_paths = [p.relative_to(root).as_posix() for p in src_paths]
    src_module_set = set(src_module_paths)

    for section_name, section_map in (("module_mappings", module_mappings), ("module_overrides", module_overrides)):
        for rel_path in sorted(section_map):
            if rel_path not in src_module_set:
                errors.append(
                    f"{MAP_REL.as_posix()}: {section_name}[{rel_path!r}] no existe como módulo en src/"
                )

    # 2. Recoger todos los tickets de backlogs y resolver sus preceptos
    all_tickets = collect_backlog_tickets(root, errors)
    tickets_by_file: dict[str, list[dict[str, Any]]] = {}
    planned_only_tickets: list[dict[str, Any]] = []

    for ticket in all_tickets:
        resolved_norms: dict[str, set[str]] = {}
        for raw_article in ticket["articles"]:
            nid, keys, err = resolve_article_reference(raw_article, norm_aliases, non_norm_refs, primary_norms)
            if err is not None:
                errors.append(f"{ticket['backlog']} ({ticket['id']}): {err}")
                continue
            if nid is not None and keys:
                resolved_norms.setdefault(nid, set()).update(keys)
        ticket["resolved_norms"] = {nid: sorted(keys) for nid, keys in sorted(resolved_norms.items())}

        if ticket["target_file"] in src_module_set:
            tickets_by_file.setdefault(ticket["target_file"], []).append(ticket)
        else:
            planned_only_tickets.append(ticket)

    # 3. Construir registro canónico de cada módulo de src/
    modules_out: list[dict[str, Any]] = []
    # precept_modules[norm_id][precept_key] -> lista de módulos de src/
    precept_modules: dict[str, dict[str, list[dict[str, Any]]]] = {nid: {} for nid in primary_norms}
    # precept_planned[norm_id][precept_key] -> lista de tickets planificados (sin fichero en src/)
    precept_planned: dict[str, dict[str, list[dict[str, Any]]]] = {nid: {} for nid in primary_norms}

    for ticket in planned_only_tickets:
        t_state = coverage_by_ticket.get(ticket["id"], "pendiente")
        entry = {
            "ticket_id": ticket["id"],
            "target_file": ticket["target_file"],
            "module_name": ticket["module_name"],
            "wave": ticket["wave"],
            "ccaa": ticket["ccaa"],
            "coverage_state": t_state,
            "reports_present": reports_by_ticket.get(ticket["id"], []),
        }
        for nid, keys in ticket["resolved_norms"].items():
            for key in keys:
                precept_planned[nid].setdefault(key, []).append(entry)

    for rel_path in src_module_paths:
        full_path = root / rel_path
        text = full_path.read_text(encoding="utf-8")
        mod_name = generate_symbol_index.module_name(text, full_path)
        effective_code = has_effective_catala(text)
        mod_tickets = tickets_by_file.get(rel_path, [])
        ticket_ids = [t["id"] for t in mod_tickets]

        norms_map: dict[str, list[str]] = {}
        mapping_source = ""
        wave = ""
        ccaa: str | None = _infer_ccaa_from_path(rel_path)
        composes_only = False

        if rel_path in module_overrides:
            override = module_overrides[rel_path]
            norms_map = _validate_explicit_norms_block(
                f"{MAP_REL.as_posix()} module_overrides[{rel_path!r}]",
                override.get("norms"),
                primary_norms,
                errors,
            )
            mapping_source = "module_overrides"
            wave = str(override.get("wave") or (mod_tickets[0]["wave"] if mod_tickets else "0"))
            ccaa = override.get("ccaa") or ccaa
            composes_only = bool(override.get("composes_only", False))
        elif mod_tickets:
            merged: dict[str, set[str]] = {}
            for ticket in mod_tickets:
                for nid, keys in ticket["resolved_norms"].items():
                    merged.setdefault(nid, set()).update(keys)
            norms_map = {nid: sorted(keys) for nid, keys in sorted(merged.items())}
            mapping_source = "backlog"
            wave = mod_tickets[0]["wave"]
            ccaa = mod_tickets[0]["ccaa"] or ccaa
            # Si además existiera en module_mappings por error, avisar para evitar duplicidad.
            if rel_path in module_mappings:
                errors.append(
                    f"{MAP_REL.as_posix()}: module_mappings[{rel_path!r}] duplica un módulo que ya declara su backlog ({', '.join(ticket_ids)}); usa module_overrides solo si necesitas sobrescribirlo"
                )
        elif rel_path in module_mappings:
            mapping = module_mappings[rel_path]
            norms_map = _validate_explicit_norms_block(
                f"{MAP_REL.as_posix()} module_mappings[{rel_path!r}]",
                mapping.get("norms"),
                primary_norms,
                errors,
            )
            mapping_source = "module_mappings"
            wave = str(mapping.get("wave") or "0")
            ccaa = mapping.get("ccaa") or ccaa
            composes_only = bool(mapping.get("composes_only", False))
        else:
            errors.append(
                f"Módulo sin asociación normativa explícita: {rel_path} (`{mod_name}`) no figura en ningún backlog ni en {MAP_REL.as_posix()}"
            )
            continue

        if not norms_map:
            errors.append(
                f"Módulo sin preceptos asociados: {rel_path} (`{mod_name}`) no resuelve ningún norm_id + precepto"
            )
            continue

        cov_state = coverage_by_module.get(rel_path)
        if cov_state is None:
            for tid in ticket_ids:
                if tid in coverage_by_ticket:
                    cov_state = coverage_by_ticket[tid]
                    break
        if cov_state is None:
            errors.append(
                f"Módulo sin estado en {COVERAGE_MD_REL.as_posix()}: {rel_path} (`{mod_name}`)"
            )
            cov_state = "pendiente"

        roles_set: set[str] = set()
        for tid in ticket_ids:
            roles_set.update(reports_by_ticket.get(tid, []))
        reports_present = sorted(roles_set)
        auditor_present = "auditor" in roles_set

        norm_refs: list[dict[str, Any]] = []
        for nid, keys in sorted(norms_map.items()):
            norm = primary_norms[nid]
            norm_refs.append(
                {
                    "norm_id": nid,
                    "boe_id": norm["boe_id"],
                    "legalize_path": norm["legalize_path"],
                    "commit": norm["commit"],
                    "sha256": norm["sha256"],
                    "precepts": keys,
                }
            )

        mod_record = {
            "module_path": rel_path,
            "module_name": mod_name,
            "ticket_ids": ticket_ids,
            "wave": wave,
            "ccaa": ccaa,
            "mapping_source": mapping_source,
            "composes_only": composes_only,
            "coverage_state": cov_state,
            "has_effective_catala": effective_code,
            "reports_present": reports_present,
            "auditor_report_present": auditor_present,
            "norms": norm_refs,
        }
        modules_out.append(mod_record)

        mod_summary = {
            "module_path": rel_path,
            "module_name": mod_name,
            "ticket_ids": ticket_ids,
            "wave": wave,
            "ccaa": ccaa,
            "composes_only": composes_only,
            "coverage_state": cov_state,
            "has_effective_catala": effective_code,
            "reports_present": reports_present,
            "auditor_report_present": auditor_present,
        }
        for nid, keys in sorted(norms_map.items()):
            for key in keys:
                if key in non_comp_by_norm.get(nid, {}):
                    nc = non_comp_by_norm[nid][key]
                    errors.append(
                        f"Conflicto de clasificación en {nid}#{key}: {rel_path} formaliza un precepto marcado como no_computacional ({nc['source']}: {nc['reason']})"
                    )
                precept_modules[nid].setdefault(key, []).append(mod_summary)

    # 4. Calcular progreso por norma y construir índice inverso determinista
    by_norm_out: dict[str, dict[str, Any]] = {}
    inverse_index: dict[str, dict[str, Any]] = {}

    global_counts = _empty_precept_counts()
    indexed_norm_count = 0
    unindexed_norms: list[str] = []

    sections: dict[str, dict[int, str]] = {}
    for norm_id in sorted(primary_norms):
        norm = primary_norms[norm_id]
        inventory_rows = [] if inventory is not None else None
        if inventory is not None:
            inventory[norm_id] = {
                "tax_year": norm["tax_year"],
                "jurisdiction": norm["ccaa"] or "estatal",
                "indexed": norm["indexed"],
                "precepts": inventory_rows,
            }
        if not norm["indexed"]:
            unindexed_norms.append(norm_id)
            planned_here = sorted(
                {
                    item["ticket_id"]
                    for entries in precept_planned[norm_id].values()
                    for item in entries
                }
            )
            modules_here = sorted(
                {
                    item["module_path"]
                    for entries in precept_modules[norm_id].values()
                    for item in entries
                }
            )
            by_norm_out[norm_id] = {
                "norm_id": norm_id,
                "title": norm["title"],
                "boe_id": norm["boe_id"],
                "legalize_path": norm["legalize_path"],
                "local_path": norm["local_path"],
                "commit": norm["commit"],
                "sha256": norm["sha256"],
                "source_kind": norm["source_kind"],
                "original_path": norm["original_path"],
                "original_sha256": norm["original_sha256"],
                "ccaa": norm["ccaa"],
                "structure": norm["structure"],
                "indexed": False,
                "unindexed_reason": (
                    "Fuente sin encabezados Markdown reconocibles "
                    f"({norm['source_kind']}): el universo exacto de preceptos no es extraíble "
                    "desde legalize-es y no se finge un índice vacío."
                ),
                "snapshots": norm["snapshots"],
                "counts": None,
                "percentages": None,
                "progress_bar_computational": None,
                "progress_bar_total": None,
                "modules_count": len(modules_here),
                "planned_tickets_count": len(planned_here),
            }
            continue

        indexed_norm_count += 1
        counts = _empty_precept_counts()
        legalize_path = norm["legalize_path"] or norm["local_path"]
        norm_inverse: dict[str, Any] = {}

        for key in norm["precept_order"]:
            precept = norm["precepts"][key]
            counts["total"] += 1
            nc_info = non_comp_by_norm[norm_id].get(key)
            mods = sorted(precept_modules[norm_id].get(key, []), key=lambda m: m["module_path"])
            planned = sorted(precept_planned[norm_id].get(key, []), key=lambda t: t["ticket_id"])

            if nc_info is not None:
                status = "no_computacional"
                counts["no_computacional"] += 1
                if nc_info["source"] == "explicit":
                    counts["no_computacional_explicit"] += 1
                else:
                    counts["no_computacional_auto"] += 1
            else:
                counts["computational"] += 1
                status = _aggregate_precept_status(mods)
                counts[status] += 1
                if mods:
                    counts["with_module"] += 1
                    if any(m["has_effective_catala"] for m in mods):
                        counts["with_effective_catala"] += 1
                    if status == "pendiente":
                        counts["pendiente_with_module"] += 1
                        if any(m["has_effective_catala"] for m in mods):
                            counts["pendiente_with_code"] += 1
                    primary_mods = [m for m in mods if not m.get("composes_only")] or mods
                    if status == "auditado" and all(m["auditor_report_present"] for m in primary_mods):
                        counts["auditado_with_auditor_report"] += 1
                else:
                    counts["pendiente_without_module"] += 1
                    if planned:
                        counts["planned_only"] += 1

            if inventory_rows is not None:
                effective = norm["use_for_map"].get(key)
                source = all_norms[effective["norm_id"]] if effective else norm
                source_precept = source["precepts"].get(key)
                primary_modules = {m["module_path"] for m in mods if not m["composes_only"]}
                ticket_ids = {t["ticket_id"] for t in planned}
                ticket_ids.update(ticket for module in mods for ticket in module["ticket_ids"])
                path = source["local_path"]
                if path not in sections:
                    sections[path] = section_anchors(root / path, source["precepts"])
                inventory_rows.append({
                    "section_anchor": sections[path][source_precept["line"]] if source_precept else None,
                    "source_line": source_precept["line"] if source_precept else None,
                    "inherited_status": status if status in VERIFIED_STATES else None,
                    "precept_id": key,
                    "source_path": source["local_path"],
                    "source_sha256": source["sha256"],
                    "source_verified": (
                        source_precept is not None and source["sha256_declared"]
                        and source["file_sha256"] == source["sha256"]
                    ),
                    "derogated": bool(source_precept and source_precept["derogated"]),
                    "computability": "no_computable" if nc_info is not None else "computable",
                    "module_ref": next(iter(primary_modules)) if len(primary_modules) == 1 else None,
                    "ticket_id": next(iter(ticket_ids)) if len(ticket_ids) == 1 else None,
                    "legacy_linked": bool(ticket_ids),
                })

            # Índice inverso: todo precepto vinculado a módulos/tickets
            if mods or planned:
                norm_inverse[key] = {
                    "effective_snapshot": norm["use_for_map"].get(key),
                    "kind": precept["kind"],
                    "label": precept["label"],
                    "title": precept["title"],
                    "line": precept["line"],
                    "end_line": precept["end_line"],
                    "precept_sha256": precept["sha256"],
                    "status": status,
                    "modules": [
                        {
                            "module_path": m["module_path"],
                            "module_name": m["module_name"],
                            "ticket_ids": m["ticket_ids"],
                            "coverage_state": m["coverage_state"],
                            "composes_only": m["composes_only"],
                        }
                        for m in mods
                    ],
                    "planned_tickets": [
                        {
                            "ticket_id": t["ticket_id"],
                            "target_file": t["target_file"],
                            "wave": t["wave"],
                        }
                        for t in planned
                    ],
                }

        _add_counts(global_counts, counts)
        if norm_inverse:
            inverse_index[legalize_path] = {
                "norm_id": norm_id,
                "boe_id": norm["boe_id"],
                "commit": norm["commit"],
                "sha256": norm["sha256"],
                "local_path": norm["local_path"],
                "precepts": {k: norm_inverse[k] for k in sorted(norm_inverse)},
            }

        verified = counts["validado_aeat"] + counts["auditado"] + counts["contrastado"]
        in_prog = counts["en_curso"] + counts["pendiente_with_code"]
        modules_here = sorted(
            {item["module_path"] for entries in precept_modules[norm_id].values() for item in entries}
        )
        planned_here = sorted(
            {item["ticket_id"] for entries in precept_planned[norm_id].values() for item in entries}
        )
        by_norm_out[norm_id] = {
            "norm_id": norm_id,
            "title": norm["title"],
            "boe_id": norm["boe_id"],
            "legalize_path": norm["legalize_path"],
            "local_path": norm["local_path"],
            "commit": norm["commit"],
            "sha256": norm["sha256"],
            "source_kind": norm["source_kind"],
            "ccaa": norm["ccaa"],
            "structure": norm["structure"],
            "indexed": True,
            "snapshots": norm["snapshots"],
            "counts": counts,
            "percentages": {
                "verified_of_computational": pct(verified, counts["computational"]),
                "with_module_of_computational": pct(counts["with_module"], counts["computational"]),
                "verified_of_total": pct(verified, counts["total"]),
                "with_module_of_total": pct(counts["with_module"], counts["total"]),
                "non_computational_of_total": pct(counts["no_computacional"], counts["total"]),
            },
            "progress_bar_computational": progress_bar(verified, in_prog, counts["computational"]),
            "progress_bar_total": progress_bar(verified, in_prog, counts["total"]),
            "modules_count": len(modules_here),
            "planned_tickets_count": len(planned_here),
        }

    # 5. Progreso por oleada y por CCAA
    by_wave_out = _build_wave_breakdown(modules_out, planned_only_tickets, primary_norms, precept_modules, non_comp_by_norm)
    by_ccaa_out = _build_ccaa_breakdown(modules_out, planned_only_tickets, primary_norms, by_norm_out)

    # 6. Resumen global de módulos y evidencia de ticket_reports
    mod_states = {state: 0 for state in COVERAGE_STATES}
    mod_effective = 0
    mod_skeleton = 0
    mod_audited_with_report = 0
    mod_audited_legacy = 0
    for mod in modules_out:
        mod_states[mod["coverage_state"]] = mod_states.get(mod["coverage_state"], 0) + 1
        if mod["has_effective_catala"]:
            mod_effective += 1
        else:
            mod_skeleton += 1
        if mod["coverage_state"] == "auditado":
            if mod["auditor_report_present"]:
                mod_audited_with_report += 1
            else:
                mod_audited_legacy += 1

    global_verified = global_counts["validado_aeat"] + global_counts["auditado"] + global_counts["contrastado"]
    global_in_prog = global_counts["en_curso"] + global_counts["pendiente_with_code"]

    summary = {
        "manifest_norms_total": len(all_norms),
        "primary_norms_total": len(primary_norms),
        "snapshot_norms_total": len(all_norms) - len(primary_norms),
        "indexed_primary_norms": indexed_norm_count,
        "unindexed_primary_norms": sorted(unindexed_norms),
        "precepts": global_counts,
        "percentages": {
            "verified_of_computational": pct(global_verified, global_counts["computational"]),
            "with_module_of_computational": pct(global_counts["with_module"], global_counts["computational"]),
            "verified_of_total": pct(global_verified, global_counts["total"]),
            "with_module_of_total": pct(global_counts["with_module"], global_counts["total"]),
            "non_computational_of_total": pct(global_counts["no_computacional"], global_counts["total"]),
        },
        "progress_bar_computational": progress_bar(global_verified, global_in_prog, global_counts["computational"]),
        "progress_bar_total": progress_bar(global_verified, global_in_prog, global_counts["total"]),
        "modules": {
            "total_in_src": len(modules_out),
            "with_effective_catala": mod_effective,
            "skeletons_only": mod_skeleton,
            "planned_without_src_file": len(planned_only_tickets),
            "by_state": mod_states,
            "auditado_with_auditor_json": mod_audited_with_report,
            "auditado_without_auditor_json": mod_audited_legacy,
        },
        "inverse_index_stats": {
            "legalize_files_indexed": len(inverse_index),
            "precepts_linked": sum(len(entry["precepts"]) for entry in inverse_index.values()),
        },
    }

    report = {
        "schema": SCHEMA,
        "source_of_truth": {
            "manifest": MANIFEST_REL.as_posix(),
            "coverage_map": MAP_REL.as_posix(),
            "coverage_matrix": COVERAGE_MD_REL.as_posix(),
            "ticket_reports_dir": REPORTS_DIR_REL.as_posix(),
        },
        "summary": summary,
        "by_wave": by_wave_out,
        "by_ccaa": by_ccaa_out,
        "by_norm": by_norm_out,
        "modules": modules_out,
        "inverse_index": {k: inverse_index[k] for k in sorted(inverse_index)},
    }
    return report, errors


def _empty_precept_counts() -> dict[str, int]:
    return {
        "total": 0,
        "computational": 0,
        "no_computacional": 0,
        "no_computacional_auto": 0,
        "no_computacional_explicit": 0,
        "validado_aeat": 0,
        "auditado": 0,
        "auditado_with_auditor_report": 0,
        "contrastado": 0,
        "en_curso": 0,
        "pendiente": 0,
        "pendiente_with_module": 0,
        "pendiente_with_code": 0,
        "pendiente_without_module": 0,
        "with_module": 0,
        "with_effective_catala": 0,
        "planned_only": 0,
    }


def _add_counts(target: dict[str, int], delta: dict[str, int]) -> None:
    for key, value in delta.items():
        target[key] = target.get(key, 0) + value


def _aggregate_precept_status(mods: list[dict[str, Any]]) -> str:
    """Agrega conservadoramente el estado de un precepto cubierto por uno o varios módulos en `src/`.

    Los adaptadores de pura composición (`composes_only: true`, que no transcriben preceptos nuevos)
    siguen enlazados en el índice inverso para impacto normativo, pero no rebajan el estado ya
    verificado de los módulos primarios que componen.
    """
    if not mods:
        return "pendiente"
    primary = [m for m in mods if not m.get("composes_only")]
    effective = primary if primary else mods
    ranks = [STATE_RANK.get(m["coverage_state"], 0) for m in effective]
    min_rank = min(ranks)
    max_rank = max(ranks)
    if min_rank == 0 and max_rank > 0:
        return "en_curso"
    return RANK_TO_STATE.get(min_rank, "pendiente")


def _build_wave_breakdown(
    modules: list[dict[str, Any]],
    planned_only: list[dict[str, Any]],
    primary_norms: dict[str, dict[str, Any]],
    precept_modules: dict[str, dict[str, list[dict[str, Any]]]],
    non_comp_by_norm: dict[str, dict[str, dict[str, str]]],
) -> dict[str, dict[str, Any]]:
    waves = sorted(
        {m["wave"] for m in modules} | {t["wave"] for t in planned_only},
        key=lambda w: (int(w) if w.isdigit() else 99, w),
    )
    out: dict[str, dict[str, Any]] = {}
    for wave in waves:
        w_mods = [m for m in modules if m["wave"] == wave]
        w_planned = [t for t in planned_only if t["wave"] == wave]
        mod_states = {state: 0 for state in COVERAGE_STATES}
        with_code = 0
        for m in w_mods:
            mod_states[m["coverage_state"]] = mod_states.get(m["coverage_state"], 0) + 1
            if m["has_effective_catala"]:
                with_code += 1

        # Preceptos tocados por esta oleada (en normas indexadas)
        touched: dict[tuple[str, str], list[dict[str, Any]]] = {}
        for m in w_mods:
            for ref in m["norms"]:
                nid = ref["norm_id"]
                if not primary_norms[nid]["indexed"]:
                    continue
                for key in ref["precepts"]:
                    touched.setdefault((nid, key), []).append(m)

        planned_precepts: set[tuple[str, str]] = set()
        for t in w_planned:
            for nid, keys in t["resolved_norms"].items():
                if not primary_norms[nid]["indexed"]:
                    continue
                for key in keys:
                    if (nid, key) not in touched and key not in non_comp_by_norm.get(nid, {}):
                        planned_precepts.add((nid, key))

        precept_states = {state: 0 for state in ("validado_aeat", "auditado", "contrastado", "en_curso", "pendiente")}
        p_with_code = 0
        for (_nid, _key), mods in touched.items():
            st = _aggregate_precept_status(mods)
            precept_states[st] = precept_states.get(st, 0) + 1
            if st == "pendiente" and any(m["has_effective_catala"] for m in mods):
                p_with_code += 1
        precept_states["pendiente"] += len(planned_precepts)

        total_planned_mods = len(w_mods) + len(w_planned)
        verified_mods = mod_states["validado_aeat"] + mod_states["auditado"] + mod_states["contrastado"]
        in_prog_mods = mod_states["en_curso"] + sum(
            1 for m in w_mods if m["coverage_state"] == "pendiente" and m["has_effective_catala"]
        )

        total_wave_precepts = sum(precept_states.values())
        verified_precepts = precept_states["validado_aeat"] + precept_states["auditado"] + precept_states["contrastado"]
        in_prog_precepts = precept_states["en_curso"] + p_with_code

        out[wave] = {
            "wave": wave,
            "label": WAVE_LABELS.get(wave, f"Oleada {wave}"),
            "modules_in_src": len(w_mods),
            "modules_with_effective_catala": with_code,
            "planned_without_src_file": len(w_planned),
            "modules_total_scope": total_planned_mods,
            "modules_by_state": mod_states,
            "modules_verified_pct": pct(verified_mods, total_planned_mods),
            "modules_progress_bar": progress_bar(verified_mods, in_prog_mods, total_planned_mods),
            "precepts_in_wave_scope": total_wave_precepts,
            "precepts_by_state": precept_states,
            "precepts_verified_pct": pct(verified_precepts, total_wave_precepts),
            "precepts_progress_bar": progress_bar(verified_precepts, in_prog_precepts, total_wave_precepts),
        }
    return out


def _build_ccaa_breakdown(
    modules: list[dict[str, Any]],
    planned_only: list[dict[str, Any]],
    primary_norms: dict[str, dict[str, Any]],
    by_norm_out: dict[str, dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    ccaa_norms: dict[str, str] = {}
    for norm_id, norm in primary_norms.items():
        if norm.get("ccaa"):
            ccaa_norms[norm["ccaa"]] = norm_id

    all_ccaas = sorted(
        set(ccaa_norms) | {m["ccaa"] for m in modules if m.get("ccaa")} | {t["ccaa"] for t in planned_only if t.get("ccaa")}
    )
    out: dict[str, dict[str, Any]] = {}
    for ccaa in all_ccaas:
        norm_id = ccaa_norms.get(ccaa)
        c_mods = [m for m in modules if m.get("ccaa") == ccaa]
        c_planned = [t for t in planned_only if t.get("ccaa") == ccaa]
        mod_states = {state: 0 for state in COVERAGE_STATES}
        for m in c_mods:
            mod_states[m["coverage_state"]] = mod_states.get(m["coverage_state"], 0) + 1
        total_mods = len(c_mods) + len(c_planned)
        verified_mods = mod_states["validado_aeat"] + mod_states["auditado"] + mod_states["contrastado"]
        in_prog_mods = mod_states["en_curso"] + sum(
            1 for m in c_mods if m["coverage_state"] == "pendiente" and m["has_effective_catala"]
        )
        norm_summary = by_norm_out.get(norm_id) if norm_id else None
        out[ccaa] = {
            "ccaa": ccaa,
            "norm_id": norm_id,
            "boe_id": norm_summary["boe_id"] if norm_summary else None,
            "legalize_path": norm_summary["legalize_path"] if norm_summary else None,
            "indexed": norm_summary["indexed"] if norm_summary else False,
            "source_kind": norm_summary["source_kind"] if norm_summary else None,
            "modules_in_src": len(c_mods),
            "planned_without_src_file": len(c_planned),
            "modules_total_scope": total_mods,
            "modules_by_state": mod_states,
            "modules_verified_pct": pct(verified_mods, total_mods),
            "modules_progress_bar": progress_bar(verified_mods, in_prog_mods, total_mods),
            "norm_precepts": norm_summary["counts"] if norm_summary else None,
            "norm_percentages": norm_summary["percentages"] if norm_summary else None,
            "norm_progress_bar_computational": norm_summary["progress_bar_computational"] if norm_summary else None,
        }
    return out


# --------------------------------------------------------- render Markdown


def render_progress_markdown(report: dict[str, Any]) -> str:
    """Renderiza la sección determinista de progreso normativo para `docs/COVERAGE.md`."""
    summary = report["summary"]
    p = summary["precepts"]
    pcts = summary["percentages"]
    mods = summary["modules"]
    inv = summary["inverse_index_stats"]
    verified_p = p["validado_aeat"] + p["auditado"] + p["contrastado"]
    verified_m = mods["by_state"]["validado_aeat"] + mods["by_state"]["auditado"] + mods["by_state"]["contrastado"]
    in_prog_m = mods["by_state"]["en_curso"] + (
        mods["with_effective_catala"] - verified_m if mods["with_effective_catala"] > verified_m else 0
    )
    total_planned_mods = mods["total_in_src"] + mods["planned_without_src_file"]

    lines: list[str] = [
        BEGIN_MARKER,
        "## Progreso normativo verificable (`legalize-es` → Catala)",
        "",
        "Sección generada de forma determinista por `scripts/build_coverage.py` a partir de "
        "`sources/MANIFEST.json`, `docs/NORMATIVE_COVERAGE_MAP.json`, los backlogs, `docs/ticket_reports/` "
        "y las tablas de este documento. **No editar a mano:** regenerar con "
        "`python3 scripts/build_coverage.py` y verificar con `python3 scripts/build_coverage.py --check`. "
        "Artefacto máquina-legible e índice inverso (`legalize_path` + precepto → módulos Catala): "
        "`docs/NORMATIVE_COVERAGE.json`.",
        "",
        "Leyenda de barras (ancho fijo 20): `█` verificados (`validado_aeat` + `auditado` + `contrastado`), "
        "`▓` en progreso (`en_curso` + `pendiente` con código Catala efectivo en `src/`), `░` pendiente sin formalizar. "
        f"Las {summary['snapshot_norms_total']} instantáneas (`snapshot_of`/`historical_of`) se enlazan a su norma primaria sin duplicar el denominador; "
        f"las normas sin índice Markdown ({', '.join(f'`{n}`' for n in summary['unindexed_primary_norms']) or 'ninguna'}) se reportan explícitamente sin fingir un índice vacío.",
        "",
        "### Resumen global",
        "",
        "| Dimensión | Barra | Verificados | Con módulo en `src/` | Denominador | Desglose por estado |",
        "| :--- | :--- | ---: | ---: | ---: | :--- |",
        (
            f"| Preceptos **computacionales** ({summary['indexed_primary_norms']} normas indexadas) "
            f"| `{summary['progress_bar_computational']}` "
            f"| {verified_p}/{p['computational']} ({format_pct(pcts['verified_of_computational'])}) "
            f"| {p['with_module']}/{p['computational']} ({format_pct(pcts['with_module_of_computational'])}) "
            f"| {p['computational']} "
            f"| `validado_aeat`: {p['validado_aeat']} · `auditado`: {p['auditado']} · `contrastado`: {p['contrastado']} · `en_curso`: {p['en_curso']} · `pendiente`: {p['pendiente']} ({p['pendiente_with_module']} en `src/`, {p['planned_only']} planif.) |"
        ),
        (
            f"| Universo **total** `legalize-es` ({summary['indexed_primary_norms']} normas indexadas) "
            f"| `{summary['progress_bar_total']}` "
            f"| {verified_p}/{p['total']} ({format_pct(pcts['verified_of_total'])}) "
            f"| {p['with_module']}/{p['total']} ({format_pct(pcts['with_module_of_total'])}) "
            f"| {p['total']} "
            f"| `computacionales`: {p['computational']} · `no_computacional`: {p['no_computacional']} ({format_pct(pcts['non_computational_of_total'])}; {p['no_computacional_auto']} auto, {p['no_computacional_explicit']} expl.) |"
        ),
        (
            f"| Módulos Catala (`src/` + backlog planificado) "
            f"| `{progress_bar(verified_m, in_prog_m, total_planned_mods)}` "
            f"| {verified_m}/{total_planned_mods} ({format_pct(pct(verified_m, total_planned_mods))}) "
            f"| {mods['total_in_src']}/{total_planned_mods} ({format_pct(pct(mods['total_in_src'], total_planned_mods))}) "
            f"| {total_planned_mods} "
            f"| `validado_aeat`: {mods['by_state']['validado_aeat']} · `auditado`: {mods['by_state']['auditado']} ({mods['auditado_with_auditor_json']} con `__auditor.json`, {mods['auditado_without_auditor_json']} heredados) · `pendiente`: {mods['by_state']['pendiente']} ({mods['with_effective_catala'] - verified_m} con código, {mods['skeletons_only']} esqueletos) · planif. sin `src/`: {mods['planned_without_src_file']} |"
        ),
        "",
        f"Índice inverso determinista: **{inv['precepts_linked']} preceptos** vinculados a módulos/tickets en **{inv['legalize_files_indexed']} ficheros `legalize-es`**.",
        "",
        "### Progreso por oleada",
        "",
        "| Oleada | Módulos (barra) | Verificados / Alcance | Preceptos del alcance (barra) | Verificados / Alcance | Desglose preceptos |",
        "| :--- | :--- | ---: | :--- | ---: | :--- |",
    ]

    for wave_id, w in report["by_wave"].items():
        ws = w["modules_by_state"]
        wm_ver = ws["validado_aeat"] + ws["auditado"] + ws["contrastado"]
        ps = w["precepts_by_state"]
        wp_ver = ps["validado_aeat"] + ps["auditado"] + ps["contrastado"]
        lines.append(
            f"| {w['label']} "
            f"| `{w['modules_progress_bar']}` "
            f"| {wm_ver}/{w['modules_total_scope']} ({format_pct(w['modules_verified_pct'])}) "
            f"| `{w['precepts_progress_bar']}` "
            f"| {wp_ver}/{w['precepts_in_wave_scope']} ({format_pct(w['precepts_verified_pct'])}) "
            f"| `val`: {ps['validado_aeat']} · `aud`: {ps['auditado']} · `con`: {ps['contrastado']} · `cur`: {ps['en_curso']} · `pen`: {ps['pendiente']} |"
        )

    lines.extend(
        [
            "",
            "### Progreso por norma / ley (`sources/MANIFEST.json`)",
            "",
            "| Norma (`norm_id`) | `legalize_path` / fuente | Total | `no_comp` | Comp. | Barra (computacionales) | Verif. / Comp. | Verif. / Total | Desglose (`val`/`aud`/`con`/`cur`/`pen`) |",
            "| :--- | :--- | ---: | ---: | ---: | :--- | ---: | ---: | :--- |",
        ]
    )

    for norm_id, n in report["by_norm"].items():
        src_ref = f"`{n['legalize_path']}`" if n["legalize_path"] else f"`{n['source_kind']}` (`{n['local_path']}`)"
        if not n["indexed"]:
            lines.append(
                f"| `{norm_id}` | {src_ref} | n/d | n/d | n/d | *sin índice Markdown* | n/d | n/d "
                f"| {n['modules_count']} en `src/`, {n['planned_tickets_count']} tickets planificados |"
            )
            continue
        c = n["counts"]
        npct = n["percentages"]
        ver = c["validado_aeat"] + c["auditado"] + c["contrastado"]
        lines.append(
            f"| `{norm_id}` | {src_ref} | {c['total']} | {c['no_computacional']} | {c['computational']} "
            f"| `{n['progress_bar_computational']}` "
            f"| {ver}/{c['computational']} ({format_pct(npct['verified_of_computational'])}) "
            f"| {ver}/{c['total']} ({format_pct(npct['verified_of_total'])}) "
            f"| {c['validado_aeat']}/{c['auditado']}/{c['contrastado']}/{c['en_curso']}/{c['pendiente']} |"
        )

    lines.extend(
        [
            "",
            "### Progreso por comunidad autónoma (CCAA)",
            "",
            "| CCAA | Norma | Módulos (barra) | Módulos verif. / total | Preceptos norma (barra comp.) | Verif. / Comp. |",
            "| :--- | :--- | :--- | ---: | :--- | ---: |",
        ]
    )

    for ccaa, c in report["by_ccaa"].items():
        ms = c["modules_by_state"]
        cm_ver = ms["validado_aeat"] + ms["auditado"] + ms["contrastado"]
        if c["indexed"] and c["norm_precepts"]:
            nc = c["norm_precepts"]
            npct = c["norm_percentages"]
            nver = nc["validado_aeat"] + nc["auditado"] + nc["contrastado"]
            norm_bar = f"`{c['norm_progress_bar_computational']}`"
            norm_ratio = f"{nver}/{nc['computational']} ({format_pct(npct['verified_of_computational'])})"
        else:
            norm_bar = "*sin índice Markdown (`foral_official_pdf`)*"
            norm_ratio = "n/d"
        lines.append(
            f"| `{ccaa}` | `{c['norm_id']}` | `{c['modules_progress_bar']}` "
            f"| {cm_ver}/{c['modules_total_scope']} ({format_pct(c['modules_verified_pct'])}) "
            f"| {norm_bar} | {norm_ratio} |"
        )

    lines.append(END_MARKER)
    return "\n".join(lines)


def sync_coverage_markdown(existing_text: str, progress_section: str) -> str:
    """Inserta o actualiza la sección sincronizada en `docs/COVERAGE.md` sin alterar tablas ni notas."""
    start = existing_text.find(BEGIN_MARKER)
    end = existing_text.find(END_MARKER)
    if start != -1 and end != -1 and end > start:
        return existing_text[:start] + progress_section + existing_text[end + len(END_MARKER) :]

    # Primera inserción: justo antes de la primera tabla Markdown del documento.
    lines = existing_text.splitlines(keepends=True)
    insert_at = len(lines)
    for idx, line in enumerate(lines):
        if line.lstrip().startswith("|"):
            insert_at = idx
            break
    prefix = "".join(lines[:insert_at])
    suffix = "".join(lines[insert_at:])
    if prefix and not prefix.endswith("\n\n"):
        prefix = prefix.rstrip("\n") + "\n\n"
    return prefix + progress_section + "\n\n" + suffix.lstrip("\n")


def canonical_json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


# ----------------------------------------------------------- ejecución / CLI


def run(root: Path = ROOT, *, check: bool = False, write: bool = True) -> tuple[dict[str, Any], list[str]]:
    """Calcula y, según el modo, escribe o verifica los artefactos sincronizados."""
    report, errors = compute_coverage(root)
    if errors:
        return report, errors

    rendered_json = canonical_json(report)
    rendered_md_section = render_progress_markdown(report)

    report_path = root / REPORT_REL
    coverage_md_path = root / COVERAGE_MD_REL
    if not coverage_md_path.is_file():
        errors.append(f"Falta {COVERAGE_MD_REL.as_posix()}")
        return report, errors

    current_md = coverage_md_path.read_text(encoding="utf-8")
    expected_md = sync_coverage_markdown(current_md, rendered_md_section)

    if check:
        if not report_path.is_file():
            errors.append(
                f"Falta {REPORT_REL.as_posix()}; ejecuta `python3 scripts/build_coverage.py`"
            )
        elif report_path.read_text(encoding="utf-8") != rendered_json:
            errors.append(
                f"{REPORT_REL.as_posix()} está desactualizado; ejecuta `python3 scripts/build_coverage.py`"
            )

        if BEGIN_MARKER not in current_md or END_MARKER not in current_md:
            errors.append(
                f"{COVERAGE_MD_REL.as_posix()} no contiene la sección sincronizada ({BEGIN_MARKER}); "
                "ejecuta `python3 scripts/build_coverage.py`"
            )
        elif current_md != expected_md:
            errors.append(
                f"La sección de progreso de {COVERAGE_MD_REL.as_posix()} está desactualizada; "
                "ejecuta `python3 scripts/build_coverage.py`"
            )
        return report, errors

    if write:
        report_path.parent.mkdir(parents=True, exist_ok=True)
        report_path.write_text(rendered_json, encoding="utf-8", newline="\n")
        coverage_md_path.write_text(expected_md, encoding="utf-8", newline="\n")

    return report, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="no escribe: falla si algún módulo carece de vínculo, si un precepto no existe o si el progreso está desactualizado",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="imprime el JSON canónico por stdout (sin escribir archivos salvo que se pase --write)",
    )
    parser.add_argument(
        "--write",
        action="store_true",
        help="escribe los artefactos incluso en combinación con --json",
    )
    args = parser.parse_args(argv)

    write = args.write or (not args.check and not args.json)
    report, errors = run(args.root, check=args.check, write=write)

    for error in errors:
        print(f"ERROR - {error}", file=sys.stderr)
    if errors:
        return 1

    if args.json:
        sys.stdout.write(canonical_json(report))
        return 0

    summary = report["summary"]
    p = summary["precepts"]
    pcts = summary["percentages"]
    verified = p["validado_aeat"] + p["auditado"] + p["contrastado"]
    accion = "verificada" if args.check else "generada"
    print(
        f"build_coverage.py OK: cobertura {accion} — "
        f"{summary['modules']['total_in_src']} módulos en src/, "
        f"{verified}/{p['computational']} preceptos computacionales verificados "
        f"({format_pct(pcts['verified_of_computational'])}), "
        f"{verified}/{p['total']} sobre universo total ({format_pct(pcts['verified_of_total'])}), "
        f"{summary['inverse_index_stats']['precepts_linked']} preceptos en índice inverso."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
