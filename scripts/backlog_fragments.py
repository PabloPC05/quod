#!/usr/bin/env python3
"""Fragmentos del Planner de todas las oleadas con spec congelada (ADR 013).

Hasta la Oleada 2 había un solo directorio de fragmentos (`docs/wave2_backlog/<ccaa>.json`). Desde
el ADR 010 y el ADR 013 las specs estatales viven en `docs/wave4_backlog/`, `docs/wave5_backlog/` y
`docs/wave6_backlog/`, con la misma forma por ticket (`id`, `module_name`, `target_file`,
`test_file`, `oracle_test_file`, `catala_metadata`, …) y la misma `planner_freeze`. Este módulo es
la única fuente de verdad sobre **dónde** están los fragmentos y **cómo** se llama cada uno, para
que la cola, los controles y el cableado no repitan cada uno su propio `glob`.

- `fragment_paths(root)`: todos los fragmentos, en orden estable (oleada, nombre), sin esquemas.
- `fragment_slug(data, path)`: el nombre del fragmento: `ccaa` (Oleada 2), si no `identifier`,
  si no el nombre del fichero. Es lo que la cola llama `ccaa` por herencia de la Oleada 2.
- `fragment_wave(data, path)`: la oleada como texto (`"2"`, `"4"`, …).
- `find_fragment(root, slug)`: la ruta del fragmento con ese nombre, o `None`.
- `clerk_target_for(target_file)`: el target de `clerk.toml` de un módulo, por su área
  (`src/ccaa/…` → `ccaa_2026`, `src/lis/2026/…` → `lis_2026`, `src/lirpf/…` → `lirpf_2026`).
- `backlog_paths(root)`: las fusiones de oleada (`docs/WAVE*_BACKLOG.json`).
- `bloque0_path(root)`: `docs/bloque0_backlog.json`, que no es un fragmento de oleada (enmienda
  un módulo de la Oleada 1) pero declara tickets y por eso entra en los controles de tickets.
- `ticket_source_paths(root)`: todo fichero que declara tickets —fusiones, fragmentos de todas
  las oleadas y bloque 0—, en el orden en que los recorren los controles.
- `digest(text)`: el SHA-256 con el que se declara una spec congelada.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Directorios de fragmentos, en el orden en que se recorren. `docs/wave2_backlog` primero para que
# todo lo que ya dependía de su orden siga igual.
FRAGMENT_DIRS = (
    Path("docs") / "wave2_backlog",
    Path("docs") / "wave4_backlog",
    Path("docs") / "wave5_backlog",
    Path("docs") / "wave6_backlog",
    Path("docs") / "wave7_backlog",
    Path("docs") / "wave8_backlog",
)
SCHEMA_NAMES = frozenset({"schema.json"})
# Fusiones de oleada y el bloque 0, que no vive en un directorio de fragmentos.
BACKLOG_GLOB = "WAVE*_BACKLOG.json"
BLOQUE0_FILE = Path("docs") / "bloque0_backlog.json"


def fragment_dirs(root: Path = ROOT) -> list[Path]:
    """Directorios de fragmentos que existen en `root`."""
    return [root / rel for rel in FRAGMENT_DIRS if (root / rel).is_dir()]


def fragment_paths(root: Path = ROOT, *, waves: set[str] | None = None) -> list[Path]:
    """Todos los fragmentos del Planner (sin los esquemas), en orden estable de oleada y nombre."""
    paths: list[Path] = []
    for directory in fragment_dirs(root):
        for path in sorted(directory.glob("*.json")):
            if not path.is_file() or path.name in SCHEMA_NAMES:
                continue
            if waves is not None and wave_of_dir(path) not in waves:
                continue
            paths.append(path)
    return paths


def wave_of_dir(path: Path) -> str:
    """Oleada que indica el directorio del fragmento (`wave4_backlog` → `"4"`)."""
    name = path.parent.name
    if name.startswith("wave") and name.endswith("_backlog"):
        return name[len("wave") : -len("_backlog")]
    return ""


def backlog_paths(root: Path = ROOT) -> list[Path]:
    """Fusiones de oleada del repo (`docs/WAVE*_BACKLOG.json`), en orden estable."""
    docs = root / "docs"
    if not docs.is_dir():
        return []
    return sorted(path for path in docs.glob(BACKLOG_GLOB) if path.is_file())


def bloque0_path(root: Path = ROOT) -> Path | None:
    """Ruta de `docs/bloque0_backlog.json`, o `None` si el repo no lo tiene.

    No es un fragmento de oleada: enmienda el módulo de un ticket de la Oleada 1 (lo dice su
    campo `note`), así que no lo recorre `fragment_paths` pero sí declara tickets.
    """
    path = root / BLOQUE0_FILE
    return path if path.is_file() else None


def ticket_source_paths(root: Path = ROOT) -> list[Path]:
    """Todo fichero que declara tickets: fusiones, fragmentos de todas las oleadas y bloque 0.

    Las fusiones van primero y el bloque 0 al final: cuando un ticket vive a la vez en su fusión
    y en su fragmento, la primera declaración es la que manda en un índice por `id`.
    """
    paths = backlog_paths(root) + fragment_paths(root)
    bloque0 = bloque0_path(root)
    if bloque0 is not None:
        paths.append(bloque0)
    return paths


def digest(text: str) -> str:
    """SHA-256 de un texto congelado, con la forma en que se declara en el backlog."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fragment_slug(data: dict, path: Path) -> str:
    """Nombre del fragmento: `ccaa`, si no `identifier`, si no el nombre del fichero."""
    for key in ("ccaa", "identifier"):
        value = data.get(key)
        if isinstance(value, str) and value:
            return value
    return path.stem


def fragment_wave(data: dict, path: Path) -> str:
    """Oleada del fragmento como texto; si no la declara, la de su directorio."""
    value = data.get("wave")
    if value is None or value == "":
        return wave_of_dir(path)
    return str(value)


def load_fragments(root: Path = ROOT) -> list[tuple[Path, dict]]:
    """(ruta, contenido) de cada fragmento."""
    return [(path, json.loads(path.read_text(encoding="utf-8"))) for path in fragment_paths(root)]


def find_fragment(root: Path, slug: str) -> Path | None:
    """Ruta del fragmento cuyo nombre es `slug`, o `None`."""
    for path, data in load_fragments(root):
        if fragment_slug(data, path) == slug:
            return path
    return None


def fragment_rel(root: Path, slug: str) -> str:
    """Ruta relativa (posix) del fragmento `slug`; por defecto, la de la Oleada 2."""
    path = find_fragment(root, slug)
    if path is None:
        return f"docs/wave2_backlog/{slug}.json"
    return path.relative_to(root).as_posix()


def find_ticket(root: Path, ticket_id: str) -> tuple[dict, dict, Path] | None:
    """(ticket, fragmento, ruta) del ticket `ticket_id` en cualquier fragmento, o `None`."""
    for path, data in load_fragments(root):
        for ticket in data.get("tickets") or []:
            if isinstance(ticket, dict) and str(ticket.get("id")) == ticket_id:
                return ticket, data, path
    return None


# Área de `src/` → target de `clerk.toml`. `ccaa` es el único que no sigue `<área>_2026`.
_AREA_TARGETS = {"ccaa": "ccaa_2026"}


def clerk_target_for(target_file: str) -> str:
    """Target de `clerk.toml` donde se registra el módulo de `target_file`."""
    parts = Path(target_file).parts
    if len(parts) < 2 or parts[0] != "src":
        raise ValueError(f"{target_file}: el módulo tiene que vivir bajo src/<área>/")
    area = parts[1]
    return _AREA_TARGETS.get(area, f"{area}_2026")


def tests_dir_for(target_file: str) -> str:
    """Directorio de tests del área de un módulo (`src/<área>/tests/`)."""
    parts = Path(target_file).parts
    return f"src/{parts[1]}/tests/"
