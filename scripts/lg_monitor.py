#!/usr/bin/env python3
"""Monitor de cambios normativos de legalize-es frente al `MANIFEST` (LG19).

Qué hace
--------
Vigila la línea de fuentes de Quod sin tocar `sources/` ni `src/`:

1. **Cambios frente al `MANIFEST`**, por BOE ID y por commit: qué entrada cambió de commit, de
   huella o de vigencia, y —cuando el texto cambia— **qué artículo** cambió, con el mismo índice
   de preceptos y la misma clasificación que `scripts/normative_impact.py`.
2. **Deriva local**: el SHA-256 del fichero fijado no coincide con el que declara el `MANIFEST`
   (corpus editado a mano, descarga truncada).
3. **Descubrimiento de normas nuevas** mediante un catálogo del repositorio de legalize-es, con
   filtros (prefijo de BOE ID, jurisdicción, expresión regular sobre la ruta y tope de entradas).
4. **Candidatos**: descarga opcional del texto nuevo a un área de candidatos dentro del estado
   derivado, con verificación de huellas. Nunca se escribe en `sources/`.
5. **Instantáneas y fuentes forales**: cada pasada puede archivar una instantánea inmutable del
   corpus fijado (con huella de su propio contenido) y las fuentes forales —sin BOE ID y sin
   índice de preceptos— se conservan y se informan a nivel de fichero, nunca fingiendo un índice
   vacío ni desapareciendo del estado.

Contrato con el resto de la línea LG
------------------------------------
`run(root, events)` es **offline**: solo lee del repositorio y del estado derivado, no abre red, no
escribe nada y no muta `events`. Devuelve la lista de eventos nuevos (los que ya están en `events`
con la misma identidad no se repiten). La CLI emite el mismo JSON y es la que escribe estado.

Cada evento es un objeto con exactamente estas claves:

| Clave | Tipo | Contenido |
| :--- | :--- | :--- |
| `kind` | `str` | `"monitor"` (nombre del módulo sin `lg_`) |
| `boe_id` | `str \\| None` | BOE ID de la norma (`BOE-A-…`, `BON-n-…`); `null` si no lo tiene (foral) |
| `article` | `str \\| None` | clave del precepto (`art-24`, `da-61`); `null` fuera de un artículo |
| `tax_year` | `int \\| None` | ejercicio del `MANIFEST`; `null` si falta |
| `source_commit` | `str \\| None` | commit de legalize-es fijado para la norma; `null` si falta |
| `evidence` | `list[str]` | evidencia legible: fichero, huellas, commits, clasificación |
| `review_required` | `bool` | si alguien tiene que leerlo antes de fusionar |
| `payload` | `dict` | detalle estructurado (claves documentadas en `docs/lg_monitor.md`) |

La clase de cambio viaja en `payload.cambio` (`alta`, `modificacion`, `baja`), que es la clave
canónica de la línea. `payload.change` es el nombre anterior: se sigue leyendo (los eventos ya
guardados solo lo traen), se sigue emitiendo con el mismo valor para no romper a un consumidor
antiguo, y si las dos claves vienen y no coinciden el evento se rechaza con `MonitorError` en vez de
quedarse con una de las dos. `cambio_de_payload()` es el lector único de esa regla.

Estado derivado (nunca versionado)
----------------------------------
Todo vive en `_target/lg_monitor/` (ya excluido por `.gitignore`):

| Fichero | Contenido |
| :--- | :--- |
| `baseline.json` | la última foto del corpus fijado, con preceptos, notas y huellas |
| `snapshots/<etiqueta>.json` | instantáneas archivadas, inmutables salvo `--force` |
| `catalog.json` | catálogo de legalize-es con su commit, sus páginas y los filtros usados |
| `candidates/index.json` + `candidates/<boe>/` | textos descargados, con su SHA-256 y blob de git |
| `events.json` | eventos ya emitidos, para no repetirlos en cada pasada |
| `http_cache/` | caché HTTP por URL (cuerpo exacto en base64) |
| `config.json` | opcional: filtros del catálogo y ajustes de red |

CLI
---
```bash
python3 scripts/lg_monitor.py scan                      # detección offline; escribe baseline y log
python3 scripts/lg_monitor.py scan --no-write --all     # solo mira, sin memoria
python3 scripts/lg_monitor.py scan --label 2026-12-19   # además archiva una instantánea
python3 scripts/lg_monitor.py scan --fail-on-review     # sale 1 si hay algo que revisar
python3 scripts/lg_monitor.py catalog --limit 50        # refresca el catálogo (red, con caché)
python3 scripts/lg_monitor.py download --max 10         # baja candidatos al estado derivado
python3 scripts/lg_monitor.py snapshots --verify        # lista y verifica instantáneas
python3 scripts/lg_monitor.py cron                      # imprime la línea de cron local
```

Códigos de salida: `0` correcto; `1` hay eventos con `review_required` y se pidió
`--fail-on-review`, o una instantánea no coincide con su huella en `snapshots --verify`; `2` error
de uso, de lectura o de red (incluido el modo offline sin caché).

Límites conocidos
-----------------
- El monitor **detecta y evidencia**, no decide: no cambia el `MANIFEST`, no reemplaza fuentes y
  no declara un precepto «validado». Un evento con `review_required: true` sigue siendo una tarea
  del rol 3 (`AGENTS.md` §2).
- La comparación por artículo usa el índice de `normative_impact.py`, así que reconoce los
  encabezados de legalize-es. Una fuente sin encabezados (PDF foral) se informa a nivel de fichero.
- El catálogo se lee de la API de contenidos de GitHub y se pagina; un repositorio con más
  directorios que `max_pages` se marca `truncated: true` en vez de fingir que está completo.
- El `blob_sha` del catálogo es un SHA-1 de blob de git, no el SHA-256 del `MANIFEST`: sirve para
  detectar que el contenido cambió sin descargarlo, y se documenta así en la evidencia.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))

import normative_impact as ni  # noqa: E402  (hermano del script, no un paquete)

SCHEMA = "quod.lg.monitor/1"
KIND = "monitor"
STATE_DIRNAME = Path("_target") / "lg_monitor"
MANIFEST_REL = Path("sources") / "MANIFEST.json"
API = "https://api.github.com"
RAW = "https://raw.githubusercontent.com"
DEFAULT_REPO = "legalize-dev/legalize-es"
DEFAULT_REF = "main"
USER_AGENT = "quod-lg-monitor/1 (+scripts/lg_monitor.py)"
RETRY_STATUS = frozenset({429, 500, 502, 503, 504})
EVENT_KEYS = (
    "kind",
    "boe_id",
    "article",
    "tax_year",
    "source_commit",
    "evidence",
    "review_required",
    "payload",
)

# Códigos de evento. `docs/lg_monitor.md` documenta el payload de cada uno.
CODES = (
    "alta_fuente",
    "ambiguedad_fuente",
    "baja_fuente",
    "cambio_articulo",
    "cambio_commit",
    "cambio_fichero",
    "cambio_publicacion",
    "cambio_vigencia",
    "catalogo_commit",
    "catalogo_contenido",
    "cobertura",
    "deriva_local",
    "descubrimiento",
    "manifiesto_sin_pin",
    "nota_efectos",
)

# Clase de cambio de un precepto o de una fuente. `cambio` es la clave canónica y `change` el nombre
# anterior: se lee el que venga (los eventos ya guardados en `events.json` solo traen `change`), se
# emiten los dos con el mismo valor (un consumidor antiguo sigue leyendo el suyo) y, si los dos
# vienen y no coinciden, se rechaza el evento: una contradicción no se resuelve eligiendo una de las
# dos en silencio.
CAMBIO_KEY = "cambio"
CAMBIO_ANTERIOR_KEY = "change"
CAMBIOS = ("alta", "modificacion", "baja")

#: Códigos cuyo payload declara la clase de cambio.
CODIGOS_CON_CAMBIO = ("alta_fuente", "baja_fuente", "cambio_articulo", "cambio_fichero")

DEFAULT_CONFIG: dict[str, Any] = {
    "catalog": {
        "repo": DEFAULT_REPO,
        "ref": DEFAULT_REF,
        "prefixes": [],
        "page_size": 100,
        "max_pages": 50,
        "limit": None,
        "with_file_commits": False,
    },
    "filters": {
        "boe_id_prefixes": [],
        "include_regex": None,
        "exclude_regex": None,
        "prefixes": [],
    },
    "http": {"timeout": 20.0, "retries": 3, "backoff": 1.5, "cache_ttl": 86400.0},
    "download": {"max_items": 20},
}


class MonitorError(RuntimeError):
    """Error de uso, de lectura o de estado del monitor."""


class OfflineError(MonitorError):
    """Se pidió red en modo offline y no hay caché que sirva la respuesta."""


class CatalogError(MonitorError):
    """El catálogo o una descarga no se pudo completar."""


# ---------------------------------------------------------------- utilidades


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def git_blob_sha(data: bytes) -> str:
    """SHA-1 del blob de git del contenido: el `sha` que da la API para un fichero.

    No es el SHA-256 del `MANIFEST`: sirve para comparar el contenido fijado con el del catálogo
    sin descargarlo, y así se etiqueta en la evidencia.
    """
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def canonical_json(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_bytes_atomic(path: Path, data: bytes) -> None:
    """Escritura atómica: temporal en el mismo directorio, `fsync` y `os.replace`."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(handle, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    except BaseException:
        Path(temporary).unlink(missing_ok=True)
        raise


def default_label(now: float | None = None) -> str:
    stamp = time.gmtime(now if now is not None else time.time())
    return time.strftime("%Y-%m-%dT%H%M%SZ", stamp)


def tax_year_of(entry: dict[str, Any]) -> int | None:
    value = entry.get("tax_year")
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and value.strip().isdigit():
        return int(value.strip())
    return None


def is_main(entry: dict[str, Any]) -> bool:
    return not entry.get("snapshot_of") and not entry.get("historical_of")


def is_foral(entry: dict[str, Any]) -> bool:
    """Fuente foral: PDF oficial fijado o entrada sin BOE ID. Nunca se descarta ni se inventa."""
    return entry.get("source_kind") == "foral_official_pdf" or not entry.get("boe_id")


# ------------------------------------------------------------------ configuración


def _deep_merge(base: dict[str, Any], overlay: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


@dataclass(frozen=True)
class Paths:
    """Rutas del estado derivado, siempre relativas a `root` si vienen relativas."""

    root: Path
    state: Path

    @property
    def baseline(self) -> Path:
        return self.state / "baseline.json"

    @property
    def snapshots(self) -> Path:
        return self.state / "snapshots"

    @property
    def catalog(self) -> Path:
        return self.state / "catalog.json"

    @property
    def candidates(self) -> Path:
        return self.state / "candidates"

    @property
    def candidates_index(self) -> Path:
        return self.candidates / "index.json"

    @property
    def events(self) -> Path:
        return self.state / "events.json"

    @property
    def config(self) -> Path:
        return self.state / "config.json"

    @property
    def http_cache(self) -> Path:
        return self.state / "http_cache"


def resolve_paths(root: Path | str, state_dir: Path | str = STATE_DIRNAME) -> Paths:
    root_path = Path(root).resolve()
    state = Path(state_dir)
    if not state.is_absolute():
        state = root_path / state
    return Paths(root=root_path, state=state)


def load_config(paths: Paths) -> dict[str, Any]:
    if not paths.config.is_file():
        return _deep_merge(DEFAULT_CONFIG, {})
    try:
        overlay = read_json(paths.config)
    except (OSError, json.JSONDecodeError) as exc:
        raise MonitorError(f"config.json ilegible en {paths.config}: {exc}") from exc
    if not isinstance(overlay, dict):
        raise MonitorError(f"config.json no es un objeto en {paths.config}")
    return _deep_merge(DEFAULT_CONFIG, overlay)


@dataclass(frozen=True)
class CatalogFilters:
    """Filtros del descubrimiento: BOE ID, jurisdicción y expresión regular sobre la ruta."""

    boe_id_prefixes: tuple[str, ...] = ()
    include_regex: str | None = None
    exclude_regex: str | None = None
    prefixes: tuple[str, ...] = ()

    @classmethod
    def from_config(cls, config: dict[str, Any]) -> "CatalogFilters":
        raw = config.get("filters", {}) if isinstance(config, dict) else {}
        prefixes = tuple(str(item) for item in raw.get("boe_id_prefixes") or ())
        include = raw.get("include_regex") or None
        exclude = raw.get("exclude_regex") or None
        for pattern in (include, exclude):
            if pattern:
                try:
                    re.compile(pattern)
                except re.error as exc:
                    raise MonitorError(
                        f"expresión regular inválida en filters: {pattern!r} ({exc})"
                    ) from exc
        return cls(
            boe_id_prefixes=prefixes,
            include_regex=include,
            exclude_regex=exclude,
            prefixes=tuple(str(item) for item in raw.get("prefixes") or ()),
        )

    def matches(self, entry: dict[str, Any]) -> bool:
        boe_id = str(entry.get("boe_id") or "")
        path = str(entry.get("path") or "")
        if self.boe_id_prefixes and not any(boe_id.startswith(item) for item in self.boe_id_prefixes):
            return False
        if self.prefixes and str(entry.get("prefix") or "") not in self.prefixes:
            return False
        if self.include_regex and not re.search(self.include_regex, path):
            return False
        if self.exclude_regex and re.search(self.exclude_regex, path):
            return False
        return True

    def as_dict(self) -> dict[str, Any]:
        return {
            "boe_id_prefixes": list(self.boe_id_prefixes),
            "include_regex": self.include_regex,
            "exclude_regex": self.exclude_regex,
            "prefixes": list(self.prefixes),
        }


def filter_catalog(
    entries: Iterable[dict[str, Any]], filters: CatalogFilters
) -> list[dict[str, Any]]:
    return [entry for entry in entries if filters.matches(entry)]


# -------------------------------------------------------------------- manifest


@dataclass(frozen=True)
class ManifestView:
    """Vista del `MANIFEST` por `id`, por BOE ID y con su fuente principal declarada."""

    entries: dict[str, dict[str, Any]]
    by_boe: dict[str, list[str]]
    mains: dict[str, str]
    order: tuple[str, ...]
    forales: tuple[str, ...]

    @classmethod
    def of(cls, manifest: dict[str, Any]) -> "ManifestView":
        entries: dict[str, dict[str, Any]] = {}
        for entry in manifest.get("norms", []):
            if not isinstance(entry, dict) or not entry.get("id"):
                raise MonitorError("sources/MANIFEST.json: entrada de norma sin `id`")
            entries[str(entry["id"])] = entry
        by_boe: dict[str, list[str]] = {}
        for entry_id, entry in entries.items():
            boe_id = entry.get("boe_id")
            if boe_id:
                by_boe.setdefault(str(boe_id), []).append(entry_id)
        mains: dict[str, str] = {}
        for boe_id, ids in by_boe.items():
            for entry_id in ids:
                if is_main(entries[entry_id]):
                    mains[boe_id] = entry_id
                    break
        forales = tuple(entry_id for entry_id, entry in entries.items() if is_foral(entry))
        return cls(
            entries=entries,
            by_boe={boe: sorted(ids) for boe, ids in by_boe.items()},
            mains=mains,
            order=tuple(entries),
            forales=forales,
        )


def load_manifest(root: Path) -> dict[str, Any]:
    path = Path(root) / MANIFEST_REL
    if not path.is_file():
        raise MonitorError(f"no existe {MANIFEST_REL.as_posix()} bajo {root}")
    try:
        payload = read_json(path)
    except (OSError, json.JSONDecodeError) as exc:
        raise MonitorError(f"{MANIFEST_REL.as_posix()} ilegible: {exc}") from exc
    if not isinstance(payload, dict) or not isinstance(payload.get("norms"), list):
        raise MonitorError(f"{MANIFEST_REL.as_posix()}: falta la lista `norms`")
    return payload


def manifest_evidence(entry: dict[str, Any]) -> list[str]:
    """Evidencia de la entrada del `MANIFEST`: identidad, BOE ID y commit, sin adornos."""
    boe_id = entry.get("boe_id") or "sin BOE ID"
    commit = entry.get("commit")
    commit_text = f"commit {str(commit)[:12]}" if commit else "sin commit"
    digest = entry.get("sha256")
    digest_text = f"sha256 {str(digest)[:12]}…" if digest else "sin sha256"
    return [
        f"sources/MANIFEST.json: {entry.get('id')} → {boe_id} ({commit_text}, {digest_text})",
        f"fuente fijada: {entry.get('local_path') or 'sin local_path'}"
        + (f" (kind {entry['source_kind']})" if entry.get("source_kind") else ""),
    ]


# ------------------------------------------------------- extracción de fuentes


def _doc_from_path(
    root: Path, entry: dict[str, Any], path: Path, cache: dict[str, Any]
) -> tuple[dict[str, Any], str]:
    """Ficha de una fuente con el índice de preceptos de `normative_impact.py`.

    La extracción se cachea por SHA-256 dentro de la pasada: el candidato y la fuente fijada con el
    mismo contenido se analizan una sola vez.
    """
    raw = path.read_bytes()
    digest = sha256_bytes(raw)
    extraction = cache.get(digest)
    if extraction is None:
        extraction = ni.extract_source(path)
        cache[digest] = extraction
    return ni.describe_source(entry, extraction, ni.rel(path, root), digest), digest


def _source_path(root: Path, entry: dict[str, Any]) -> Path | None:
    local = entry.get("local_path")
    if not local:
        return None
    path = Path(root) / str(local)
    return path if path.is_file() else None


def build_view(
    root: Path,
    manifest: dict[str, Any],
    label: str | None,
    *,
    previous: dict[str, Any] | None = None,
    kind: str = "baseline",
) -> dict[str, Any]:
    """Foto del corpus fijado: fuentes con sus preceptos, notas, huellas y commits.

    Incremental como `normative_impact.py`: una fuente cuyo SHA-256 y cuyos datos del `MANIFEST` no
    han cambiado reutiliza la ficha anterior en vez de volver a analizarse.
    """
    view = ManifestView.of(manifest)
    previous_sources = (previous or {}).get("sources", {}) if previous else {}
    cache: dict[str, Any] = {}
    sources: dict[str, Any] = {}
    missing: list[dict[str, Any]] = []
    reused = 0
    extracted = 0

    for entry_id in view.order:
        entry = view.entries[entry_id]
        path = _source_path(root, entry)
        if path is None:
            missing.append(
                {
                    "id": entry_id,
                    "motivo": "sin_local_path" if not entry.get("local_path") else "fichero_ausente",
                    "local_path": entry.get("local_path"),
                }
            )
            continue
        digest = sha256_bytes(path.read_bytes())
        prior = previous_sources.get(entry_id)
        if prior is not None and _reusable(prior, entry, digest):
            sources[entry_id] = prior
            reused += 1
            continue
        doc, _ = _doc_from_path(root, entry, path, cache)
        sources[entry_id] = doc
        extracted += 1

    document: dict[str, Any] = {
        "schema": SCHEMA,
        "kind": kind,
        "label": label,
        "created_at": ni.now_iso(),
        "manifest": {
            "source_repo": manifest.get("source_repo"),
            "pinned_commit": manifest.get("pinned_commit"),
            "normas": len(view.order),
            "forales": list(view.forales),
            "boe_ids": {boe: ids for boe, ids in view.by_boe.items()},
        },
        "incremental": {"fuentes_reutilizadas": reused, "fuentes_extraidas": extracted},
        "sources": sources,
        "missing": missing,
    }
    document["content_sha256"] = ni.snapshot_digest(document)
    return document


def _reusable(prior: dict[str, Any], entry: dict[str, Any], digest: str) -> bool:
    """La ficha anterior sigue valiendo: mismo contenido y mismos datos de `MANIFEST`.

    `title` es el único campo que la ficha deriva (del `MANIFEST` o del frontmatter): si el
    `MANIFEST` no lo declara, se acepta el de la ficha anterior, que salió del mismo contenido.
    """
    if prior.get("sha256") != digest:
        return False
    if entry.get("title") and prior.get("title") != entry.get("title"):
        return False
    for key, default in (
        ("boe_id", None),
        ("tax_year", None),
        ("ccaa", None),
        ("local_path", None),
        ("commit", None),
        ("source_kind", None),
        ("snapshot_of", None),
        ("historical_of", None),
        ("use_for", []),
    ):
        if prior.get(key, default) != entry.get(key, default):
            return False
    return True


def load_baseline(paths: Paths) -> dict[str, Any] | None:
    if not paths.baseline.is_file():
        return None
    try:
        document = read_json(paths.baseline)
    except (OSError, json.JSONDecodeError) as exc:
        raise MonitorError(f"baseline ilegible en {paths.baseline}: {exc}") from exc
    stored = document.get("content_sha256")
    if stored is not None and stored != ni.snapshot_digest(document):
        raise MonitorError(
            f"baseline en {paths.baseline} no coincide con su huella `content_sha256`: "
            "el fichero se editó o quedó truncado"
        )
    return document


def write_baseline(paths: Paths, document: dict[str, Any]) -> Path:
    ni.write_json(paths.baseline, document)
    return paths.baseline


def write_snapshot(
    paths: Paths, label: str, document: dict[str, Any], *, force: bool = False
) -> Path:
    """Archiva una instantánea inmutable. Una etiqueta existente no se pisa sin `force`."""
    ni.validate_label(label)
    document = _deep_merge(document, {"kind": "snapshot", "label": label, "created_at": ni.now_iso()})
    document["content_sha256"] = ni.snapshot_digest(document)
    path = paths.snapshots / f"{label}.json"
    if path.exists() and not force:
        raise MonitorError(f"la instantánea `{label}` ya existe en {paths.snapshots}; usa --force")
    ni.write_json(path, document)
    return path


def list_snapshots(paths: Paths) -> list[dict[str, Any]]:
    """Instantáneas archivadas con su integridad: se verifican, no se dan por buenas."""
    if not paths.snapshots.is_dir():
        return []
    rows = []
    for path in sorted(paths.snapshots.glob("*.json")):
        try:
            document = read_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            rows.append(
                {
                    "label": path.stem,
                    "path": path.as_posix(),
                    "integro": False,
                    "motivo": str(exc),
                }
            )
            continue
        stored = document.get("content_sha256")
        integro = stored is not None and stored == ni.snapshot_digest(document)
        rows.append(
            {
                "label": path.stem,
                "path": path.as_posix(),
                "created_at": document.get("created_at"),
                "kind": document.get("kind"),
                "normas": (document.get("manifest") or {}).get("normas"),
                "integro": integro,
            }
        )
    return rows


# ------------------------------------------------------------------ diferencias


def _diff(base_doc: dict[str, Any], head_doc: dict[str, Any]) -> dict[str, Any]:
    """Diff por artículo con `normative_impact.diff_snapshots`, sobre una fuente cada vez.

    Se le pasan las dos fichas mínimas (`sources`) y sin grafo: el informe resultante trae los
    preceptos con su clasificación (`publicacion`, `vigencia`, `efectos`) y las notas de efectos, que
    es justo lo que necesita un evento. No se reimplementa el índice ni la comparación.
    """
    base = {"sources": {base_doc["id"]: base_doc}, "graph": {}, "use_for": {}}
    head = {"sources": {head_doc["id"]: head_doc}, "graph": {}, "use_for": {}}
    return ni.diff_snapshots(base, head)


def _precept_index(doc: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {precept["key"]: precept for precept in doc.get("preceptos", [])}


def _effect_evidence(row: dict[str, Any]) -> list[str]:
    lines = []
    if row.get("clasificaciones"):
        lines.append(f"clasificaciones: {', '.join(row['clasificaciones'])}")
    if row.get("efectos_con_fecha"):
        lines.append(f"efectos con fecha: {', '.join(row['efectos_con_fecha'])}")
    if row.get("notas_sin_fecha"):
        lines.append(
            "notas de efectos sin fecha (no se fechan a ojo): "
            + " | ".join(text[:120] for text in row["notas_sin_fecha"])
        )
    return lines


def _compare_block(
    base_doc: dict[str, Any], head_doc: dict[str, Any], base_label: str, head_label: str
) -> dict[str, Any]:
    return {
        "baseline": {
            "label": base_label,
            "sha256": base_doc.get("sha256"),
            "commit": base_doc.get("commit"),
            "path": base_doc.get("local_path"),
        },
        "head": {
            "label": head_label,
            "sha256": head_doc.get("sha256"),
            "commit": head_doc.get("commit"),
            "path": head_doc.get("local_path"),
        },
    }


def _article_events(
    *,
    scope: str,
    entry_id: str,
    entry: dict[str, Any],
    base_doc: dict[str, Any],
    head_doc: dict[str, Any],
    base_label: str,
    head_label: str,
    extra_evidence: Sequence[str] = (),
) -> list[dict[str, Any]]:
    """Un evento por artículo añadido, modificado o eliminado entre las dos fichas."""
    report = _diff(base_doc, head_doc)
    base_precepts = _precept_index(base_doc)
    head_precepts = _precept_index(head_doc)
    events: list[dict[str, Any]] = []

    for row in report["preceptos"]:
        article = row["precepto"]
        label = row.get("label") or article
        before = base_precepts.get(article, {}).get("sha256")
        after = head_precepts.get(article, {}).get("sha256")
        evidence = [*manifest_evidence(entry), *extra_evidence]
        evidence.append(
            f"{base_label} ({str(base_doc.get('sha256'))[:12]}…) → "
            f"{head_label} ({str(head_doc.get('sha256'))[:12]}…)"
        )
        if row["cambio"] == "modificacion":
            evidence.append(
                f"{label} ({article}) cambia de texto: "
                f"{row.get('lineas_antes')} → {row.get('lineas_despues')} líneas; "
                f"sha256 del precepto {str(before)[:12]}… → {str(after)[:12]}…"
            )
        elif row["cambio"] == "alta":
            evidence.append(f"{label} ({article}) aparece en {head_label} y no estaba en {base_label}")
        else:
            evidence.append(f"{label} ({article}) desaparece de {head_label}; estaba en {base_label}")
        evidence.extend(_effect_evidence(row))
        events.append(
            _make_event(
                "cambio_articulo",
                boe_id=entry.get("boe_id"),
                article=article,
                tax_year=tax_year_of(entry),
                source_commit=entry.get("commit"),
                evidence=evidence,
                review_required=True,
                payload={
                    "scope": scope,
                    "entry_id": entry_id,
                    "source_id": entry.get("id"),
                    "source_path": head_doc.get("local_path"),
                    "article_label": label,
                    CAMBIO_KEY: row["cambio"],
                    "clasificaciones": row.get("clasificaciones", []),
                    "lineas_antes": row.get("lineas_antes"),
                    "lineas_despues": row.get("lineas_despues"),
                    "article_sha256": {"baseline": before, "head": after},
                    "efectos_con_fecha": row.get("efectos_con_fecha", []),
                    "notas_sin_fecha": row.get("notas_sin_fecha", []),
                    "compare": _compare_block(base_doc, head_doc, base_label, head_label),
                    "fingerprint": (
                        f"{str(base_doc.get('sha256'))[:16]}:{str(head_doc.get('sha256'))[:16]}:"
                        f"{str(before)[:16]}:{str(after)[:16]}:{row['cambio']}"
                    ),
                },
            )
        )
    return events


def _file_event(
    code: str,
    *,
    scope: str,
    entry_id: str,
    entry: dict[str, Any],
    base_doc: dict[str, Any] | None,
    head_doc: dict[str, Any] | None,
    base_label: str,
    head_label: str,
    detail: str,
    extra_evidence: Sequence[str] = (),
    review_required: bool = True,
    payload_extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Evento a nivel de fuente (sin artículo): foral, commit, vigencia, deriva o cobertura."""
    evidence = [*manifest_evidence(entry), *extra_evidence, detail]
    baseline_sha = (base_doc or {}).get("sha256")
    head_sha = (head_doc or {}).get("sha256")
    payload: dict[str, Any] = {
        "scope": scope,
        "entry_id": entry_id,
        "source_id": entry.get("id"),
        "structure": (head_doc or base_doc or {}).get("estructura"),
        "fingerprint": f"{str(baseline_sha)[:16]}:{str(head_sha)[:16]}:{detail[:60]}",
    }
    if base_doc is not None or head_doc is not None:
        payload["compare"] = _compare_block(
            base_doc or {"sha256": None, "commit": None, "local_path": None},
            head_doc or {"sha256": None, "commit": None, "local_path": None},
            base_label,
            head_label,
        )
    if payload_extra:
        payload.update(payload_extra)
    return _make_event(
        code,
        boe_id=entry.get("boe_id"),
        article=None,
        tax_year=tax_year_of(entry),
        source_commit=entry.get("commit"),
        evidence=evidence,
        review_required=review_required,
        payload=payload,
    )


# ------------------------------------------------------------------ eventos


def cambio_de_payload(payload: Any, *, origen: str = "payload") -> str | None:
    """Clase de cambio del payload: `cambio` canónico, con lectura del `change` anterior.

    Devuelve `alta`, `modificacion` o `baja`, o `None` si el payload no declara clase de cambio.
    Un valor fuera de esas tres clases o dos claves que se contradicen levantan `MonitorError`:
    el evento se rechaza y se dice por qué, en vez de quedarse con una de las dos versiones.
    """
    if not isinstance(payload, Mapping):
        raise MonitorError(f"{origen}: el payload no es un objeto")
    canonico = payload.get(CAMBIO_KEY)
    anterior = payload.get(CAMBIO_ANTERIOR_KEY)
    for clave, valor in ((CAMBIO_KEY, canonico), (CAMBIO_ANTERIOR_KEY, anterior)):
        if valor is not None and valor not in CAMBIOS:
            raise MonitorError(
                f"{origen}: {clave}={valor!r} no es una clase de cambio ({'/'.join(CAMBIOS)})"
            )
    if canonico is not None and anterior is not None and canonico != anterior:
        raise MonitorError(
            f"{origen}: {CAMBIO_KEY}={canonico!r} y {CAMBIO_ANTERIOR_KEY}={anterior!r} se "
            "contradicen; el evento se rechaza y no se elige una de las dos"
        )
    return canonico if canonico is not None else anterior


def _make_event(
    code: str,
    *,
    boe_id: str | None,
    article: str | None,
    tax_year: int | None,
    source_commit: str | None,
    evidence: Sequence[str],
    payload: dict[str, Any],
    review_required: bool,
) -> dict[str, Any]:
    """Compone un evento con las ocho claves del contrato y su clave de identidad."""
    body = dict(payload)
    body["code"] = code
    clasificacion = cambio_de_payload(body, origen=f"evento {code}")
    if clasificacion is not None:
        # Las dos claves con el mismo valor: `cambio` es la canónica y `change` la que ya leen los
        # consumidores anteriores. Así el evento se puede encadenar sin renegociar el formato.
        body[CAMBIO_KEY] = clasificacion
        body[CAMBIO_ANTERIOR_KEY] = clasificacion
    identity = {
        "code": code,
        "scope": body.get("scope", "manifiesto"),
        "boe_id": boe_id,
        "article": article,
        "source_commit": source_commit,
        "fingerprint": body.get("fingerprint"),
    }
    body["key"] = sha256_text(canonical_json(identity))
    return {
        "kind": KIND,
        "boe_id": boe_id,
        "article": article,
        "tax_year": tax_year,
        "source_commit": source_commit,
        "evidence": [str(line) for line in evidence],
        "review_required": bool(review_required),
        "payload": body,
    }


def event_key(event: dict[str, Any]) -> str | None:
    payload = event.get("payload")
    if not isinstance(payload, dict):
        return None
    key = payload.get("key")
    return key if isinstance(key, str) else None


def validate_event(event: dict[str, Any]) -> list[str]:
    """Comprueba el contrato del evento y devuelve la lista de incumplimientos."""
    problems: list[str] = []
    for key in EVENT_KEYS:
        if key not in event:
            problems.append(f"falta la clave {key}")
    if event.get("kind") != KIND:
        problems.append(f"kind {event.get('kind')!r} != {KIND!r}")
    for key in ("boe_id", "article", "source_commit"):
        value = event.get(key)
        if value is not None and not isinstance(value, str):
            problems.append(f"{key} debe ser str o null")
    if event.get("tax_year") is not None and not isinstance(event.get("tax_year"), int):
        problems.append("tax_year debe ser int o null")
    evidence = event.get("evidence")
    if not isinstance(evidence, list) or not all(isinstance(item, str) for item in evidence):
        problems.append("evidence debe ser list[str]")
    if not isinstance(event.get("review_required"), bool):
        problems.append("review_required debe ser bool")
    payload = event.get("payload")
    if not isinstance(payload, dict):
        problems.append("payload debe ser un objeto")
    else:
        problems.extend(_payload_problems(event, payload))
    return problems


def _payload_problems(event: dict[str, Any], payload: dict[str, Any]) -> list[str]:
    """Incumplimientos del payload: clase de cambio y identificación del precepto."""
    problems: list[str] = []
    code = payload.get("code")
    try:
        clasificacion = cambio_de_payload(payload, origen=f"evento {code}")
    except MonitorError as exc:
        problems.append(str(exc))
        clasificacion = None
    if code in CODIGOS_CON_CAMBIO and clasificacion is None:
        problems.append(f"el código {code} declara cambio y no trae payload.{CAMBIO_KEY}")
    if clasificacion is not None and payload.get(CAMBIO_KEY) is None:
        problems.append(f"el evento solo trae el payload.{CAMBIO_ANTERIOR_KEY} anterior")
    if code == "cambio_articulo":
        # El precepto se identifica con su clave (`art-24`, no `art. 24`) y con la fuente de la que
        # sale; el ejercicio y el BOE son los del `MANIFEST` y van en el evento, no en la evidencia.
        article = event.get("article")
        if not isinstance(article, str) or not article.strip() or article != article.strip():
            problems.append("cambio_articulo sin la clave del precepto en `article`")
        elif any(char.isspace() for char in article):
            problems.append(f"article {article!r} no es una clave de precepto")
        if not isinstance(payload.get("source_id"), str):
            problems.append("cambio_articulo sin payload.source_id: no se sabe de qué fuente es")
    return problems


# ---------------------------------------------------- comparación con el baseline


def _digests(view: ManifestView, root: Path) -> dict[str, str | None]:
    digests: dict[str, str | None] = {}
    for entry_id, entry in view.entries.items():
        path = _source_path(root, entry)
        digests[entry_id] = sha256_bytes(path.read_bytes()) if path is not None else None
    return digests


def _coverage_event(code: str, *, detail: str, review_required: bool = False) -> dict[str, Any]:
    return _make_event(
        "cobertura",
        boe_id=None,
        article=None,
        tax_year=None,
        source_commit=None,
        evidence=[detail],
        review_required=review_required,
        payload={"scope": "cobertura", "coverage": code, "fingerprint": code},
    )


def _ambiguities(view: ManifestView) -> list[dict[str, Any]]:
    """Fuentes que comparten BOE ID sin declarar quién es la principal (o al contrario)."""
    rows: list[dict[str, Any]] = []
    for boe_id, ids in view.by_boe.items():
        mains = [entry_id for entry_id in ids if is_main(view.entries[entry_id])]
        if len(mains) > 1:
            for extra in mains[1:]:
                rows.append(
                    {
                        "boe_id": boe_id,
                        "entry_id": extra,
                        "principales": mains,
                        "motivo": "varias_fuentes_principales",
                    }
                )
        elif not mains:
            rows.append(
                {
                    "boe_id": boe_id,
                    "entry_id": ids[0],
                    "principales": [],
                    "motivo": "sin_fuente_principal",
                }
            )
        for entry_id in ids:
            entry = view.entries[entry_id]
            target = entry.get("snapshot_of") or entry.get("historical_of")
            if target and target not in view.entries:
                rows.append(
                    {
                        "boe_id": boe_id,
                        "entry_id": entry_id,
                        "principales": mains,
                        "motivo": "instantanea_sin_principal",
                        "declara": target,
                    }
                )
    return rows


def _integrity_events(view: ManifestView, manifest: dict[str, Any]) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    if not manifest.get("pinned_commit"):
        events.append(
            _make_event(
                "manifiesto_sin_pin",
                boe_id=None,
                article=None,
                tax_year=None,
                source_commit=None,
                evidence=[
                    "sources/MANIFEST.json: `pinned_commit` es null",
                    "cada norma se vigila por su propio commit y su BOE ID; no hay un pin global "
                    "que permita afirmar que el corpus entero es de un único commit",
                ],
                review_required=False,
                payload={"scope": "integridad", "fingerprint": "pinned_commit:null"},
            )
        )
    for row in _ambiguities(view):
        entry = view.entries[row["entry_id"]]
        evidence = [
            *manifest_evidence(entry),
            f"BOE ID {row['boe_id']} compartido por: {', '.join(view.by_boe[row['boe_id']])}",
            f"motivo: {row['motivo']}"
            + (
                f" (declara {row['declara']}, que no está en el MANIFEST)"
                if row.get("declara")
                else ""
            ),
        ]
        events.append(
            _make_event(
                "ambiguedad_fuente",
                boe_id=row["boe_id"],
                article=None,
                tax_year=tax_year_of(entry),
                source_commit=entry.get("commit"),
                evidence=evidence,
                review_required=True,
                payload={
                    "scope": "integridad",
                    "entry_id": row["entry_id"],
                    "boe_id": row["boe_id"],
                    "reason": row["motivo"],
                    "sources": view.by_boe[row["boe_id"]],
                    "fingerprint": f"{row['motivo']}:{row['entry_id']}",
                },
            )
        )
    return events


def _baseline_events(
    root: Path,
    view: ManifestView,
    baseline: dict[str, Any] | None,
    digests: dict[str, str | None],
) -> list[dict[str, Any]]:
    """Cambios del corpus fijado frente al baseline, artículo a artículo."""
    events: list[dict[str, Any]] = []
    baseline_sources: dict[str, Any] = (baseline or {}).get("sources", {}) if baseline else {}
    base_label = str((baseline or {}).get("label") or "baseline")
    head_label = "MANIFEST actual"
    cache: dict[str, Any] = {}

    # Deriva local: el fichero fijado ya no da la huella que declara el MANIFEST.
    for entry_id in view.order:
        entry = view.entries[entry_id]
        digest = digests.get(entry_id)
        declared = entry.get("sha256")
        if digest is None or not declared or digest == declared:
            continue
        events.append(
            _file_event(
                "deriva_local",
                scope="manifiesto",
                entry_id=entry_id,
                entry=entry,
                base_doc=None,
                head_doc=None,
                base_label=base_label,
                head_label="fichero actual",
                detail=(
                    f"el MANIFEST declara sha256 {str(declared)[:12]}… y el fichero da "
                    f"{digest[:12]}…: el corpus fijado se editó o la descarga quedó mal"
                ),
                extra_evidence=[f"huella real: {digest}"],
                payload_extra={"declared_sha256": declared, "local_sha256": digest},
            )
        )

    if baseline is None:
        return events

    for entry_id in view.order:
        entry = view.entries[entry_id]
        prior = baseline_sources.get(entry_id)
        if prior is None:
            events.append(
                _file_event(
                    "alta_fuente",
                    scope="manifiesto",
                    entry_id=entry_id,
                    entry=entry,
                    base_doc=None,
                    head_doc=None,
                    base_label=base_label,
                    head_label=head_label,
                    detail=f"{entry_id} aparece en el MANIFEST y no estaba en el baseline",
                    extra_evidence=[f"commit fijado: {entry.get('commit') or 'sin commit'}"],
                    payload_extra={CAMBIO_KEY: "alta"},
                )
            )
            continue

        path = _source_path(root, entry)
        if path is None:
            continue
        head_doc, head_digest = _doc_from_path(root, entry, path, cache)
        content_changed = prior.get("sha256") != head_digest
        article_events: list[dict[str, Any]] = []

        if content_changed:
            article_events = _article_events(
                scope="manifiesto",
                entry_id=entry_id,
                entry=entry,
                base_doc=prior,
                head_doc=head_doc,
                base_label=base_label,
                head_label=head_label,
            )
            events.extend(article_events)
            if not article_events:
                events.append(
                    _file_event(
                        "cambio_fichero",
                        scope="manifiesto",
                        entry_id=entry_id,
                        entry=entry,
                        base_doc=prior,
                        head_doc=head_doc,
                        base_label=base_label,
                        head_label=head_label,
                        detail=(
                            "el fichero cambia de huella"
                            + (
                                " y no trae encabezados de precepto (extracción de PDF foral): "
                                "el cambio solo se ve a nivel de fichero"
                                if head_doc.get("estructura") == "sin_encabezados"
                                else " pero no se identifica ningún precepto cambiado"
                            )
                        ),
                        extra_evidence=[f"structure: {head_doc.get('estructura')}"],
                        payload_extra={CAMBIO_KEY: "modificacion"},
                    )
                )

        report = _diff(prior, head_doc)
        commit_before = prior.get("commit")
        commit_after = entry.get("commit")
        if (commit_before or None) != (commit_after or None) and not article_events:
            events.append(
                _file_event(
                    "cambio_commit",
                    scope="manifiesto",
                    entry_id=entry_id,
                    entry=entry,
                    base_doc=prior,
                    head_doc=head_doc,
                    base_label=base_label,
                    head_label=head_label,
                    detail=(
                        f"el commit fijado cambia de {commit_before or 'ninguno'} a "
                        f"{commit_after or 'ninguno'} sin cambio de texto detectable"
                    ),
                    payload_extra={"commit_before": commit_before, "commit_after": commit_after},
                )
            )

        if report["vigencia"]:
            events.append(
                _file_event(
                    "cambio_vigencia",
                    scope="manifiesto",
                    entry_id=entry_id,
                    entry=entry,
                    base_doc=prior,
                    head_doc=head_doc,
                    base_label=base_label,
                    head_label=head_label,
                    detail="cambia la evidencia de vigencia (no se deduce: se lee de donde está escrita)",
                    extra_evidence=[
                        f"{row['campo']}: {row.get('antes')} → {row.get('despues')} "
                        f"(evidencia {row.get('evidencia')})"
                        for row in report["vigencia"]
                    ],
                    payload_extra={"fields": report["vigencia"]},
                )
            )
        # `publicacion.commit` y `publicacion.source_updated_at` no son fecha de publicación: el
        # primero lo cubre `cambio_commit` y el segundo es la consolidación en el origen.
        publication_rows = [
            row
            for row in report["publicacion"]
            if row.get("campo") not in ("publicacion.commit", "publicacion.source_updated_at")
        ]
        if publication_rows:
            events.append(
                _file_event(
                    "cambio_publicacion",
                    scope="manifiesto",
                    entry_id=entry_id,
                    entry=entry,
                    base_doc=prior,
                    head_doc=head_doc,
                    base_label=base_label,
                    head_label=head_label,
                    detail="cambia la fecha o el medio de publicación que declara la fuente",
                    extra_evidence=[
                        f"{row['campo']}: {row.get('antes')} → {row.get('despues')}"
                        for row in publication_rows
                    ],
                    payload_extra={"fields": publication_rows},
                )
            )

        loose_notes = [row for row in report["efectos"] if not row.get("precepto")]
        if loose_notes:
            events.append(
                _file_event(
                    "nota_efectos",
                    scope="manifiesto",
                    entry_id=entry_id,
                    entry=entry,
                    base_doc=prior,
                    head_doc=head_doc,
                    base_label=base_label,
                    head_label=head_label,
                    detail="nota de efectos fuera de todo precepto (preámbulo o texto introductorio)",
                    extra_evidence=[
                        f"{row['cambio']} [{row.get('clase')}] fecha {row.get('fecha') or 'sin fecha'}: "
                        f"{str(row.get('nota'))[:160]}"
                        for row in loose_notes
                    ],
                    payload_extra={"notes": loose_notes},
                )
            )

    for entry_id in sorted(baseline_sources):
        if entry_id in view.entries:
            continue
        prior = baseline_sources[entry_id]
        events.append(
            _make_event(
                "baja_fuente",
                boe_id=prior.get("boe_id"),
                article=None,
                tax_year=prior.get("tax_year"),
                source_commit=prior.get("commit"),
                evidence=[
                    f"el baseline conserva {entry_id} y el MANIFEST ya no la declara",
                    f"fuente fijada: {prior.get('local_path')} "
                    f"(sha256 {str(prior.get('sha256'))[:12]}…)",
                    "retirar una fuente del MANIFEST no la borra del disco: lo decide el rol 3",
                ],
                review_required=True,
                payload={
                    "scope": "manifiesto",
                    "entry_id": entry_id,
                    "source_id": prior.get("id"),
                    CAMBIO_KEY: "baja",
                    "fingerprint": str(prior.get("sha256"))[:16],
                },
            )
        )
    return events


# ----------------------------------------------------------------- catálogo


def _prefixes(config: dict[str, Any], manifest: dict[str, Any]) -> list[str]:
    """Jurisdicciones del repositorio: las de `config` o las que usan las fuentes fijadas."""
    configured = [str(item) for item in (config.get("catalog", {}).get("prefixes") or [])]
    if configured:
        return configured
    derived = {
        str(entry.get("legalize_path")).split("/", 1)[0]
        for entry in manifest.get("norms", [])
        if entry.get("legalize_path")
    }
    return sorted(derived) or ["es"]


def _api_url(repo: str, path: str) -> str:
    return f"{API}/repos/{repo}/contents/{urllib.parse.quote(path.strip('/'))}"


def _raw_url(repo: str, ref: str, path: str) -> str:
    return f"{RAW}/{repo}/{ref}/{path.lstrip('/')}"


def resolve_head_commit(client: "HttpClient", repo: str, ref: str) -> str | None:
    try:
        payload = client.get_json(f"{API}/repos/{repo}/commits/{urllib.parse.quote(ref, safe='')}")
    except MonitorError:
        return None
    sha = payload.get("sha") if isinstance(payload, dict) else None
    return sha if isinstance(sha, str) else None


def list_directory(
    client: "HttpClient",
    repo: str,
    path: str,
    ref: str,
    *,
    page_size: int,
    max_pages: int,
) -> tuple[list[dict[str, Any]], int, bool]:
    """Lista un directorio paginando la API de contenidos. Devuelve entradas, páginas y truncado."""
    entries: list[dict[str, Any]] = []
    pages = 0
    base = _api_url(repo, path)
    for page in range(1, max_pages + 1):
        url = f"{base}?ref={urllib.parse.quote(ref, safe='')}&per_page={page_size}&page={page}"
        payload = client.get_json(url)
        pages += 1
        if isinstance(payload, dict):
            raise CatalogError(f"la API devolvió un objeto donde se esperaba un listado: {url}")
        if not isinstance(payload, list):
            raise CatalogError(f"listado inesperado en {url}")
        if not payload:
            return entries, pages, False
        entries.extend(item for item in payload if isinstance(item, dict))
        if len(payload) < page_size:
            return entries, pages, False
    return entries, pages, True


def _boe_id_of(name: str) -> str | None:
    stem = name.split(".", 1)[0].strip()
    return stem or None


def _catalog_record(
    entry: dict[str, Any], prefix: str, repo: str, ref: str
) -> dict[str, Any] | None:
    if entry.get("type") != "file":
        return None
    name = str(entry.get("name") or "")
    if not name.endswith(".md") or name.startswith("."):
        return None
    path = str(entry.get("path") or "")
    boe_id = _boe_id_of(name)
    if not path or not boe_id:
        return None
    return {
        "boe_id": boe_id,
        "path": path,
        "prefix": prefix,
        "blob_sha": entry.get("sha"),
        "size": entry.get("size"),
        "raw_url": _raw_url(repo, ref, path),
    }


def fetch_catalog(
    root: Path,
    paths: Paths,
    config: dict[str, Any],
    client: "HttpClient",
    *,
    repo: str | None = None,
    ref: str | None = None,
    limit: int | None = None,
    with_file_commits: bool = False,
) -> dict[str, Any]:
    """Cataloga legalize-es: por jurisdicción, directorio y fichero, con commit y blob de cada uno."""
    catalog_config = config.get("catalog", {})
    repo = repo or str(catalog_config.get("repo") or DEFAULT_REPO)
    ref = ref or str(catalog_config.get("ref") or DEFAULT_REF)
    page_size = int(catalog_config.get("page_size") or 100)
    max_pages = int(catalog_config.get("max_pages") or 50)
    filters = CatalogFilters.from_config(config)
    manifest = load_manifest(root)
    prefixes = _prefixes(config, manifest)

    source_commit = resolve_head_commit(client, repo, ref)
    pinned = source_commit or ref
    records: list[dict[str, Any]] = []
    pages = 0
    requests = 0
    truncated = False

    for prefix in prefixes:
        listing, used, cut = list_directory(
            client, repo, prefix, ref, page_size=page_size, max_pages=max_pages
        )
        pages += used
        requests += used
        truncated = truncated or cut
        directories = sorted(
            (item for item in listing if item.get("type") == "dir"),
            key=lambda item: str(item.get("path")),
        )
        for directory in directories:
            files, used, cut = list_directory(
                client,
                repo,
                str(directory.get("path")),
                ref,
                page_size=page_size,
                max_pages=max_pages,
            )
            pages += used
            requests += used
            truncated = truncated or cut
            for item in files:
                record = _catalog_record(item, prefix, repo, pinned)
                if record is not None:
                    records.append(record)

    records = filter_catalog(records, filters)
    records.sort(key=lambda item: (item["boe_id"], item["path"]))
    if limit is not None and len(records) > limit:
        records = records[:limit]
        truncated = True

    if with_file_commits:
        for record in records:
            url = (
                f"{API}/repos/{repo}/commits?path={urllib.parse.quote(record['path'])}"
                f"&per_page=1&ref={urllib.parse.quote(ref, safe='')}"
            )
            try:
                payload = client.get_json(url)
            except MonitorError:
                continue
            requests += 1
            if isinstance(payload, list) and payload and isinstance(payload[0], dict):
                record["commit"] = payload[0].get("sha")
                record["commit_date"] = ((payload[0].get("commit") or {}).get("committer") or {}).get(
                    "date"
                )

    return {
        "schema": SCHEMA,
        "kind": "catalog",
        "repo": repo,
        "ref": ref,
        "source_commit": source_commit,
        "fetched_at": ni.now_iso(),
        "prefixes": prefixes,
        "filters": filters.as_dict(),
        "page_size": page_size,
        "max_pages": max_pages,
        "pages": pages,
        "requests": requests,
        "truncated": truncated,
        "entries": records,
    }


def load_catalog(paths: Paths) -> dict[str, Any] | None:
    if not paths.catalog.is_file():
        return None
    try:
        payload = read_json(paths.catalog)
    except (OSError, json.JSONDecodeError) as exc:
        raise MonitorError(f"catálogo ilegible en {paths.catalog}: {exc}") from exc
    return payload if isinstance(payload, dict) else None


def write_catalog(paths: Paths, catalog: dict[str, Any]) -> Path:
    ni.write_json(paths.catalog, catalog)
    return paths.catalog


def _catalog_events(
    root: Path, view: ManifestView, catalog: dict[str, Any] | None, config: dict[str, Any]
) -> list[dict[str, Any]]:
    """Descubrimiento y deriva frente a legalize-es, sin descargar: BOE ID, commit y blob."""
    if catalog is None:
        return [
            _coverage_event(
                "sin_catalogo",
                detail=(
                    "no hay catálogo en caché: el descubrimiento de normas nuevas no se ha ejecutado "
                    "(python3 scripts/lg_monitor.py catalog lo refresca)"
                ),
            )
        ]
    filters = CatalogFilters.from_config(config)
    entries = filter_catalog(catalog.get("entries", []), filters)
    repo = catalog.get("repo") or DEFAULT_REPO
    ref = catalog.get("ref") or DEFAULT_REF
    commit = catalog.get("source_commit") or ref
    events: list[dict[str, Any]] = []

    for entry in entries:
        boe_id = str(entry.get("boe_id") or "")
        if not boe_id:
            continue
        if boe_id not in view.by_boe:
            events.append(
                _make_event(
                    "descubrimiento",
                    boe_id=boe_id,
                    article=None,
                    tax_year=None,
                    source_commit=commit,
                    evidence=[
                        f"catálogo {repo}@{commit}: {entry.get('path')} "
                        f"(blob {str(entry.get('blob_sha'))[:12]}…)",
                        f"el BOE ID {boe_id} no está en sources/MANIFEST.json: norma nueva o no fijada",
                        "no se fija ni se descarga sola: decidir qué hacer es del rol 3 (AGENTS.md §2)",
                    ],
                    review_required=True,
                    payload={
                        "scope": "catalogo",
                        "catalog_path": entry.get("path"),
                        "prefix": entry.get("prefix"),
                        "blob_sha": entry.get("blob_sha"),
                        "size": entry.get("size"),
                        "raw_url": entry.get("raw_url"),
                        "catalog_commit": commit,
                        "fingerprint": f"{commit}:{entry.get('path')}",
                    },
                )
            )
            continue

        main_id = view.mains.get(boe_id)
        manifest_entry = view.entries.get(main_id) if main_id else None
        if manifest_entry is None:
            continue

        catalog_commit = entry.get("commit")
        manifest_commit = manifest_entry.get("commit")
        if catalog_commit and manifest_commit and catalog_commit != manifest_commit:
            events.append(
                _make_event(
                    "catalogo_commit",
                    boe_id=boe_id,
                    article=None,
                    tax_year=tax_year_of(manifest_entry),
                    source_commit=manifest_commit,
                    evidence=[
                        *manifest_evidence(manifest_entry),
                        f"catálogo {repo}: {entry.get('path')} en commit {str(catalog_commit)[:12]}",
                        "el commit fijado y el último del origen no coinciden",
                    ],
                    review_required=True,
                    payload={
                        "scope": "catalogo",
                        "entry_id": main_id,
                        "catalog_path": entry.get("path"),
                        "manifest_commit": manifest_commit,
                        "catalog_commit": catalog_commit,
                        "commit_date": entry.get("commit_date"),
                        "fingerprint": f"{manifest_commit}:{catalog_commit}",
                    },
                )
            )

        blob = entry.get("blob_sha")
        path = _source_path(root, manifest_entry)
        if not blob or path is None:
            continue
        local_blob = git_blob_sha(path.read_bytes())
        if local_blob == blob:
            continue
        events.append(
            _make_event(
                "catalogo_contenido",
                boe_id=boe_id,
                article=None,
                tax_year=tax_year_of(manifest_entry),
                source_commit=manifest_commit,
                evidence=[
                    *manifest_evidence(manifest_entry),
                    f"catálogo {repo}@{commit}: blob de git {str(blob)[:12]}… en {entry.get('path')}",
                    f"fichero fijado: blob de git {local_blob[:12]}… "
                    "(SHA-1 de blob, no el SHA-256 del MANIFEST)",
                    "el contenido del origen ya no coincide con el fijado; aquí no se descarga nada",
                ],
                review_required=True,
                payload={
                    "scope": "catalogo",
                    "entry_id": main_id,
                    "catalog_path": entry.get("path"),
                    "catalog_blob_sha": blob,
                    "local_blob_sha": local_blob,
                    "catalog_commit": commit,
                    "fingerprint": f"{blob}:{local_blob}",
                },
            )
        )
    return events


# ---------------------------------------------------------------- candidatos


def _safe_component(value: str, fallback: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", value or "").strip("._")
    return cleaned or fallback


def _state_path(paths: Paths, relative: str | None) -> Path | None:
    """Ruta relativa al estado, sin traversal: un índice manipulado no saca la lectura de ahí."""
    if not relative:
        return None
    candidate = Path(relative)
    if candidate.is_absolute() or ".." in candidate.parts:
        return None
    return paths.state / candidate


def load_candidates(paths: Paths) -> dict[str, Any]:
    if not paths.candidates_index.is_file():
        return {"schema": SCHEMA, "entries": {}}
    try:
        payload = read_json(paths.candidates_index)
    except (OSError, json.JSONDecodeError) as exc:
        raise MonitorError(
            f"índice de candidatos ilegible en {paths.candidates_index}: {exc}"
        ) from exc
    if not isinstance(payload, dict) or not isinstance(payload.get("entries"), dict):
        return {"schema": SCHEMA, "entries": {}}
    return payload


def _candidate_events(
    root: Path, paths: Paths, view: ManifestView, index: dict[str, Any]
) -> list[dict[str, Any]]:
    """Diff por artículo entre el texto fijado y el candidato descargado."""
    events: list[dict[str, Any]] = []
    cache: dict[str, Any] = {}
    for boe_id, record in sorted(index.get("entries", {}).items()):
        path = _state_path(paths, record.get("path"))
        if path is None or not path.is_file():
            continue
        main_id = view.mains.get(boe_id)
        if main_id is None:
            continue
        entry = view.entries[main_id]
        base_path = _source_path(root, entry)
        if base_path is None:
            continue
        base_doc, _ = _doc_from_path(root, entry, base_path, cache)
        head_entry = {
            **entry,
            "sha256": record.get("sha256"),
            "commit": record.get("commit") or entry.get("commit"),
        }
        head_doc, head_digest = _doc_from_path(root, head_entry, path, cache)
        if head_digest == base_doc.get("sha256"):
            continue
        extra = [
            f"candidato {ni.rel(path, root)}: sha256 {head_digest[:12]}…, "
            f"descargado {record.get('fetched_at') or 'sin fecha'} de "
            f"{record.get('url') or 'origen desconocido'}"
        ]
        article_events = _article_events(
            scope="candidato",
            entry_id=main_id,
            entry=entry,
            base_doc=base_doc,
            head_doc=head_doc,
            base_label="MANIFEST",
            head_label="candidato",
            extra_evidence=extra,
        )
        events.extend(article_events)
        if not article_events and not head_doc.get("preceptos"):
            events.append(
                _file_event(
                    "cambio_fichero",
                    scope="candidato",
                    entry_id=main_id,
                    entry=entry,
                    base_doc=base_doc,
                    head_doc=head_doc,
                    base_label="MANIFEST",
                    head_label="candidato",
                    detail=(
                        "el candidato difiere y no hay índice de preceptos en la versión fijada: "
                        "el cambio solo se ve a nivel de fichero"
                    ),
                    extra_evidence=extra,
                    payload_extra={CAMBIO_KEY: "modificacion"},
                )
            )
    return events


# ------------------------------------------------------------------------ run


def run(
    root: Path | str,
    events: list[dict[str, Any]] | None = None,
    *,
    state_dir: Path | str = STATE_DIRNAME,
    config: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Eventos nuevos del monitor. Offline: solo lee el repo y el estado derivado.

    `events` es la memoria de lo ya emitido (lo que la CLI guarda en `events.json`): un evento con
    la misma identidad no se repite y la lista de entrada no se modifica. `config` permite inyectar
    los filtros del catálogo sin leer `config.json` (tests y llamadas programáticas).
    """
    paths = resolve_paths(root, state_dir)
    effective_config = _deep_merge(DEFAULT_CONFIG, config or load_config(paths))
    manifest = load_manifest(paths.root)
    view = ManifestView.of(manifest)
    baseline = load_baseline(paths)
    previous = list(events or [])
    previous_keys = {
        key for key in (event_key(item) for item in previous if isinstance(item, dict)) if key
    }

    emitted: list[dict[str, Any]] = []
    emitted.extend(_integrity_events(view, manifest))
    emitted.extend(_baseline_events(paths.root, view, baseline, _digests(view, paths.root)))
    if baseline is None:
        emitted.append(
            _coverage_event(
                "sin_baseline",
                detail=(
                    "no hay baseline en el estado derivado: esta pasada solo sirve de foto inicial "
                    "(python3 scripts/lg_monitor.py scan la escribe sin tocar sources/)"
                ),
            )
        )
    emitted.extend(_catalog_events(paths.root, view, load_catalog(paths), effective_config))
    emitted.extend(_candidate_events(paths.root, paths, view, load_candidates(paths)))

    fresh: list[dict[str, Any]] = []
    seen: set[str] = set()
    for event in emitted:
        key = event_key(event)
        if key is None or key in previous_keys or key in seen:
            continue
        seen.add(key)
        fresh.append(event)
    return sorted(fresh, key=_event_sort_key)


def _event_sort_key(event: dict[str, Any]) -> tuple[str, str, str, str]:
    payload = event.get("payload") or {}
    return (
        str(payload.get("code") or ""),
        str(event.get("boe_id") or ""),
        str(event.get("article") or ""),
        str(payload.get("key") or ""),
    )


def summarise(events: Sequence[dict[str, Any]]) -> dict[str, Any]:
    by_code: dict[str, int] = {}
    for event in events:
        code = str((event.get("payload") or {}).get("code") or "desconocido")
        by_code[code] = by_code.get(code, 0) + 1
    return {
        "total": len(events),
        "review_required": sum(1 for event in events if event.get("review_required")),
        "por_code": dict(sorted(by_code.items())),
    }


# ------------------------------------------------------------------------- red


def default_transport(url: str, headers: dict[str, str], timeout: float) -> tuple[int, bytes]:
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310
            return int(response.status), response.read()
    except urllib.error.HTTPError as exc:
        return int(exc.code), exc.read() or b""


@dataclass
class HttpClient:
    """HTTP con caché por URL, reintentos y modo offline.

    `transport` se inyecta en los tests: la función recibe `(url, headers, timeout)` y devuelve
    `(status, body)`. La caché guarda el cuerpo exacto en base64, así que un SHA-256 calculado sobre
    la respuesta cacheada es el mismo que el de la respuesta original.
    """

    cache_dir: Path
    offline: bool = False
    timeout: float = 20.0
    retries: int = 3
    backoff: float = 1.5
    cache_ttl: float | None = 86400.0
    transport: Callable[[str, dict[str, str], float], tuple[int, bytes]] | None = None
    sleep: Callable[[float], None] = time.sleep
    now: Callable[[], float] = time.time

    def __post_init__(self) -> None:
        if self.transport is None:
            self.transport = default_transport

    def _cache_path(self, url: str) -> Path:
        return self.cache_dir / f"{sha256_text(url)[:32]}.json"

    def _read_cache(self, url: str, *, allow_stale: bool) -> bytes | None:
        path = self._cache_path(url)
        if not path.is_file():
            return None
        try:
            payload = read_json(path)
        except (OSError, json.JSONDecodeError):
            return None
        if payload.get("url") != url:
            return None
        if not allow_stale and self.cache_ttl is not None:
            fetched = payload.get("fetched_at")
            if not isinstance(fetched, (int, float)) or self.now() - float(fetched) > self.cache_ttl:
                return None
        body = payload.get("body_b64")
        if not isinstance(body, str):
            return None
        try:
            return base64.b64decode(body.encode("ascii"))
        except ValueError:
            return None

    def _write_cache(self, url: str, body: bytes) -> None:
        ni.write_json(
            self._cache_path(url),
            {
                "url": url,
                "fetched_at": self.now(),
                "sha256": sha256_bytes(body),
                "body_b64": base64.b64encode(body).decode("ascii"),
            },
        )

    def get_bytes(self, url: str, *, accept: str = "application/json") -> bytes:
        cached = self._read_cache(url, allow_stale=self.offline)
        if cached is not None:
            return cached
        if self.offline:
            raise OfflineError(f"sin caché para {url} y modo offline")
        attempts = 0
        last: Exception | None = None
        while attempts <= self.retries:
            if attempts:
                self.sleep(self.backoff * (2 ** (attempts - 1)))
            attempts += 1
            try:
                assert self.transport is not None
                status, body = self.transport(
                    url, {"Accept": accept, "User-Agent": USER_AGENT}, self.timeout
                )
            except (OSError, MonitorError) as exc:
                last = exc
                continue
            if status in RETRY_STATUS:
                last = MonitorError(f"HTTP {status}")
                continue
            if status == 404:
                raise CatalogError(f"no encontrado (404): {url}")
            if status >= 400:
                raise CatalogError(f"HTTP {status}: {url}")
            self._write_cache(url, body)
            return body
        raise CatalogError(f"sin respuesta tras {attempts} intento(s): {url} ({last})")

    def get_json(self, url: str) -> Any:
        raw = self.get_bytes(url)
        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise CatalogError(f"respuesta no es JSON en {url}: {exc}") from exc


def make_client(paths: Paths, config: dict[str, Any], *, offline: bool) -> HttpClient:
    http = config.get("http", {})
    return HttpClient(
        cache_dir=paths.http_cache,
        offline=offline or bool(http.get("offline")),
        timeout=float(http.get("timeout") or 20.0),
        retries=int(http.get("retries") or 0),
        backoff=float(http.get("backoff") or 1.5),
        cache_ttl=http.get("cache_ttl", 86400.0),
    )


# ------------------------------------------------------------- descarga


def download_candidates(
    root: Path,
    paths: Paths,
    config: dict[str, Any],
    client: HttpClient,
    *,
    only: Sequence[str] = (),
    max_items: int | None = None,
    dry_run: bool = False,
    catalog: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Descarga a `candidates/` los textos nuevos o cambiados, verificando el blob del catálogo.

    Nunca escribe en `sources/`: el área de candidatos vive en el estado derivado y el fichero
    fijado sigue siendo el del `MANIFEST` hasta que el rol 3 decida otra cosa.
    """
    manifest = load_manifest(root)
    view = ManifestView.of(manifest)
    catalog = catalog if catalog is not None else load_catalog(paths)
    if catalog is None:
        raise CatalogError("no hay catálogo en caché; ejecuta `catalog` antes de `download`")
    filters = CatalogFilters.from_config(config)
    entries = filter_catalog(catalog.get("entries", []), filters)
    by_boe: dict[str, dict[str, Any]] = {}
    for entry in entries:
        boe_id = entry.get("boe_id")
        if boe_id and boe_id not in by_boe:
            by_boe[boe_id] = entry

    wanted: list[dict[str, Any]] = []
    errors: list[dict[str, Any]] = []
    if only:
        for boe_id in only:
            entry = by_boe.get(boe_id)
            if entry is None:
                errors.append({"boe_id": boe_id, "motivo": "no_esta_en_el_catalogo"})
                continue
            wanted.append(entry)
    else:
        for entry in entries:
            boe_id = entry.get("boe_id")
            if not boe_id:
                continue
            if boe_id not in view.by_boe:
                wanted.append(entry)
                continue
            main_id = view.mains.get(boe_id)
            path = _source_path(root, view.entries[main_id]) if main_id else None
            if path is None:
                continue
            blob = entry.get("blob_sha")
            if blob and git_blob_sha(path.read_bytes()) != blob:
                wanted.append(entry)

    cap = int(
        max_items if max_items is not None else config.get("download", {}).get("max_items", 20)
    )
    truncated = len(wanted) > cap
    selected = wanted[:cap]

    index = load_candidates(paths)
    index.setdefault("entries", {})
    index["schema"] = SCHEMA
    written: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []

    for entry in selected:
        boe_id = str(entry["boe_id"])
        url = entry.get("raw_url")
        if not url:
            errors.append({"boe_id": boe_id, "motivo": "sin_url_de_descarga"})
            continue
        try:
            body = client.get_bytes(url, accept="text/plain")
        except MonitorError as exc:
            errors.append({"boe_id": boe_id, "motivo": "descarga_fallida", "detalle": str(exc)})
            continue
        digest = sha256_bytes(body)
        blob = git_blob_sha(body)
        expected = entry.get("blob_sha")
        if expected and expected != blob:
            errors.append(
                {
                    "boe_id": boe_id,
                    "motivo": "blob_sha_divergente",
                    "detalle": f"catálogo {str(expected)[:12]}… y descarga {blob[:12]}…",
                }
            )
            continue

        main_id = view.mains.get(boe_id)
        if main_id is not None:
            current = _source_path(root, view.entries[main_id])
            if current is not None and sha256_bytes(current.read_bytes()) == digest:
                skipped.append({"boe_id": boe_id, "motivo": "sin_cambios", "sha256": digest})
                continue
        if dry_run:
            skipped.append(
                {"boe_id": boe_id, "motivo": "se_descargaria", "sha256": digest, "url": url}
            )
            continue

        folder = _safe_component(boe_id, f"id-{digest[:8]}")
        target = paths.candidates / folder / f"{digest[:12]}.md"
        write_bytes_atomic(target, body)
        index["entries"][boe_id] = {
            "boe_id": boe_id,
            "path": target.relative_to(paths.state).as_posix(),
            "sha256": digest,
            "bytes": len(body),
            "blob_sha": blob,
            "url": url,
            "catalog_path": entry.get("path"),
            "catalog_commit": catalog.get("source_commit") or catalog.get("ref"),
            "commit": entry.get("commit"),
            "fetched_at": ni.now_iso(),
        }
        written.append(
            {
                "boe_id": boe_id,
                "path": target.relative_to(paths.state).as_posix(),
                "sha256": digest,
                "bytes": len(body),
            }
        )

    # El índice solo se crea si hay algo que recordar: un `download` que no baja nada no debe
    # dejar un directorio de candidatos vacío como si hubiera pasado algo.
    if not dry_run and (written or paths.candidates_index.is_file()):
        index["updated_at"] = ni.now_iso()
        ni.write_json(paths.candidates_index, index)

    return {
        "selected": len(selected),
        "written": written,
        "skipped": skipped,
        "errors": errors,
        "truncated": truncated,
        "dry_run": dry_run,
        "state_dir": paths.state.as_posix(),
    }


# ----------------------------------------------------------------- eventos CLI


def load_events(paths: Paths) -> list[dict[str, Any]]:
    if not paths.events.is_file():
        return []
    try:
        payload = read_json(paths.events)
    except (OSError, json.JSONDecodeError) as exc:
        raise MonitorError(f"events.json ilegible en {paths.events}: {exc}") from exc
    events = payload.get("events") if isinstance(payload, dict) else None
    return [item for item in events or [] if isinstance(item, dict)]


def record_events(paths: Paths, events: Sequence[dict[str, Any]]) -> Path:
    merged: dict[str, dict[str, Any]] = {}
    for event in [*load_events(paths), *events]:
        key = event_key(event)
        if key:
            merged[key] = event
    ni.write_json(
        paths.events,
        {"schema": SCHEMA, "updated_at": ni.now_iso(), "events": [merged[key] for key in sorted(merged)]},
    )
    return paths.events


# ----------------------------------------------------------------------- CLI


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lg_monitor.py",
        description="Monitor de cambios normativos de legalize-es frente al MANIFEST (LG19).",
    )
    parser.add_argument(
        "--root", default=str(Path(__file__).resolve().parents[1]), help="raíz del repo"
    )
    parser.add_argument(
        "--state-dir",
        default=str(STATE_DIRNAME),
        help="estado derivado (por defecto _target/lg_monitor)",
    )
    parser.add_argument("--offline", action="store_true", help="no abre red: solo caché local")
    subparsers = parser.add_subparsers(dest="command", required=True)

    scan = subparsers.add_parser(
        "scan", help="detecta cambios y (si no se pide lo contrario) escribe estado"
    )
    scan.add_argument("--label", help="archiva también una instantánea con esta etiqueta")
    scan.add_argument("--force", action="store_true", help="pisa una instantánea existente")
    scan.add_argument(
        "--no-write", action="store_true", help="no escribe baseline, instantánea ni log"
    )
    scan.add_argument("--all", action="store_true", help="ignora el log de eventos previos")
    scan.add_argument(
        "--fail-on-review", action="store_true", help="sale 1 si algo exige revisión"
    )

    catalog = subparsers.add_parser(
        "catalog", help="refresca el catálogo de legalize-es (red o caché)"
    )
    catalog.add_argument("--repo", help="propietario/nombre del repositorio")
    catalog.add_argument("--ref", help="rama o commit a catalogar")
    catalog.add_argument("--limit", type=int, help="tope de entradas del catálogo")
    catalog.add_argument(
        "--with-file-commits",
        action="store_true",
        help="pide el último commit de cada fichero (caro)",
    )

    download = subparsers.add_parser("download", help="descarga candidatos al estado derivado")
    download.add_argument(
        "--boe-id", action="append", default=[], help="BOE ID concreto (repetible)"
    )
    download.add_argument("--max", type=int, help="tope de descargas")
    download.add_argument("--dry-run", action="store_true", help="dice qué descargaría y no escribe")

    snapshots = subparsers.add_parser("snapshots", help="lista las instantáneas archivadas")
    snapshots.add_argument(
        "--verify", action="store_true", help="sale 1 si alguna no coincide con su huella"
    )

    subparsers.add_parser("cron", help="imprime la línea de cron local documentada")
    return parser


def _print_json(payload: Any) -> None:
    json.dump(payload, sys.stdout, ensure_ascii=False, indent=2, sort_keys=True)
    sys.stdout.write("\n")


def cmd_scan(args: argparse.Namespace, paths: Paths, config: dict[str, Any]) -> int:
    previous = [] if args.all else load_events(paths)
    events = run(paths.root, previous, state_dir=paths.state, config=config)
    written: dict[str, Any] = {"baseline": None, "snapshot": None, "events": None}
    if not args.no_write:
        baseline = build_view(
            paths.root,
            load_manifest(paths.root),
            args.label or default_label(),
            previous=load_baseline(paths),
        )
        written["baseline"] = write_baseline(paths, baseline).as_posix()
        if args.label:
            archived = write_snapshot(paths, args.label, baseline, force=args.force)
            written["snapshot"] = archived.as_posix()
        if events:
            written["events"] = record_events(paths, events).as_posix()
    _print_json(
        {
            "schema": SCHEMA,
            "kind": "scan",
            "root": paths.root.as_posix(),
            "state_dir": paths.state.as_posix(),
            "offline": True,
            "written": written,
            "events": events,
            "summary": summarise(events),
        }
    )
    if args.fail_on_review and any(event.get("review_required") for event in events):
        return 1
    return 0


def cmd_catalog(args: argparse.Namespace, paths: Paths, config: dict[str, Any], offline: bool) -> int:
    client = make_client(paths, config, offline=offline)
    catalog = fetch_catalog(
        paths.root,
        paths,
        config,
        client,
        repo=args.repo,
        ref=args.ref,
        limit=args.limit,
        with_file_commits=args.with_file_commits,
    )
    write_catalog(paths, catalog)
    view = ManifestView.of(load_manifest(paths.root))
    filters = CatalogFilters.from_config(config)
    discovered = sorted(
        {entry["boe_id"] for entry in filter_catalog(catalog["entries"], filters)} - set(view.by_boe)
    )
    _print_json(
        {
            "schema": SCHEMA,
            "kind": "catalog",
            "repo": catalog["repo"],
            "ref": catalog["ref"],
            "source_commit": catalog["source_commit"],
            "fetched_at": catalog["fetched_at"],
            "pages": catalog["pages"],
            "requests": catalog["requests"],
            "truncated": catalog["truncated"],
            "entries": len(catalog["entries"]),
            "descubiertas": discovered,
            "filters": catalog["filters"],
            "path": paths.catalog.as_posix(),
        }
    )
    return 0


def cmd_download(args: argparse.Namespace, paths: Paths, config: dict[str, Any], offline: bool) -> int:
    client = make_client(paths, config, offline=offline)
    summary = download_candidates(
        paths.root,
        paths,
        config,
        client,
        only=args.boe_id,
        max_items=args.max,
        dry_run=args.dry_run,
    )
    summary.update({"schema": SCHEMA, "kind": "download", "offline": offline})
    _print_json(summary)
    return 0 if not summary["errors"] else 1


def cmd_snapshots(args: argparse.Namespace, paths: Paths) -> int:
    rows = list_snapshots(paths)
    _print_json(
        {
            "schema": SCHEMA,
            "kind": "snapshots",
            "state_dir": paths.state.as_posix(),
            "snapshots": rows,
            "total": len(rows),
            "rotas": [row["label"] for row in rows if not row["integro"]],
        }
    )
    if args.verify and any(not row["integro"] for row in rows):
        return 1
    return 0


CRON_LINES = (
    "# cron local del monitor (no lo instala el script: se copia a mano, sin tocar nada compartido)",
    "# 03:15: catálogo; 03:30: candidatos; 03:45: detección. El log vive en el estado derivado.",
    "15 3 * * * cd /ruta/a/quod && flock -n .lg-monitor.lock "
    "python3 scripts/lg_monitor.py catalog --limit 200 >> _target/lg_monitor/cron.log 2>&1",
    "30 3 * * * cd /ruta/a/quod && flock -n .lg-monitor.lock "
    "python3 scripts/lg_monitor.py download --max 20 >> _target/lg_monitor/cron.log 2>&1",
    "45 3 * * * cd /ruta/a/quod && flock -n .lg-monitor.lock "
    "python3 scripts/lg_monitor.py scan >> _target/lg_monitor/cron.log 2>&1",
)


def cmd_cron() -> int:
    for line in CRON_LINES:
        sys.stdout.write(line + "\n")
    return 0


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(list(argv) if argv is not None else None)
    paths = resolve_paths(args.root, args.state_dir)
    try:
        config = load_config(paths)
        if args.command == "scan":
            return cmd_scan(args, paths, config)
        if args.command == "catalog":
            return cmd_catalog(args, paths, config, args.offline)
        if args.command == "download":
            return cmd_download(args, paths, config, args.offline)
        if args.command == "snapshots":
            return cmd_snapshots(args, paths)
        if args.command == "cron":
            return cmd_cron()
        parser.error(f"comando desconocido: {args.command}")
        return 2
    except MonitorError as exc:
        sys.stderr.write(f"lg_monitor: {exc}\n")
        return 2
    except SystemExit as exc:
        code = exc.code if isinstance(exc.code, int) else 2
        return code


if __name__ == "__main__":
    sys.exit(main())
