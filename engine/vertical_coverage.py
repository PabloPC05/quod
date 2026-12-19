"""Estado de cobertura de un módulo, leído de `docs/COVERAGE.md`.

La ruta vertical no decide en qué estado está un módulo: lo lee. `docs/COVERAGE.md` es la fuente
(AGENTS.md §3) y aquí solo se parsea su tabla para que la evidencia de un término `catala` cite el
estado real y no uno escrito a mano.

El parseo es deliberadamente estricto: una fila sin ruta de módulo o sin estado no produce entrada,
y un módulo que no aparece devuelve `None` —nunca un estado por defecto—, porque «no está en
COVERAGE» y «está audituado» son cosas distintas.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
COVERAGE_PATH = REPO_ROOT / "docs" / "COVERAGE.md"

# Los seis estados de la matriz (AGENTS.md §3 y cabecera de docs/COVERAGE.md).
STATES = ("pendiente", "en_curso", "contrastado", "auditado", "validado_aeat", "no_computacional")

MODULE_CELL = re.compile(r"`?(src/[^`|\s]+\.catala_en\.md)`?")
TICKET_CELL = re.compile(r"^(W[0-9][A-Za-z0-9-]*|B0-[0-9]+)$")


@dataclass(frozen=True)
class CoverageEntry:
    module_path: str
    state: str
    ticket: str = ""
    golden: int | None = None
    row: str = ""

    def as_json(self) -> dict[str, object]:
        return {
            "module_path": self.module_path,
            "state": self.state,
            "ticket": self.ticket,
            "golden": self.golden,
        }


def _cells(line: str) -> list[str]:
    """Celdas de una fila Markdown, sin los pipes de los extremos."""
    stripped = line.strip()
    if not stripped.startswith("|"):
        return []
    parts = stripped.strip("|").split("|")
    return [p.strip() for p in parts]


def load(path: Path = COVERAGE_PATH) -> dict[str, CoverageEntry]:
    """Entradas por ruta de módulo, en el orden en que aparecen en la matriz."""
    entries: dict[str, CoverageEntry] = {}
    if not path.is_file():
        return entries
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = _cells(line)
        if len(cells) < 4:
            continue
        module_match = next((MODULE_CELL.search(c) for c in cells if MODULE_CELL.search(c)), None)
        if module_match is None:
            continue
        module_path = module_match.group(1)
        state = next((c.strip("`") for c in cells if c.strip("`") in STATES), None)
        if state is None:
            continue
        ticket = next((c.strip("`") for c in cells if TICKET_CELL.match(c.strip("`"))), "")
        golden: int | None = None
        if state in cells:
            index = cells.index(state)
            if index + 1 < len(cells) and cells[index + 1].isdigit():
                golden = int(cells[index + 1])
        if module_path not in entries:
            entries[module_path] = CoverageEntry(module_path, state, ticket, golden, line.strip())
    return entries


def state_of(module_path: str, entries: dict[str, CoverageEntry] | None = None) -> str | None:
    """Estado del módulo, o `None` si `docs/COVERAGE.md` no lo declara."""
    table = load() if entries is None else entries
    entry = table.get(module_path)
    return entry.state if entry else None


def entry_of(module_path: str, entries: dict[str, CoverageEntry] | None = None) -> CoverageEntry | None:
    table = load() if entries is None else entries
    return table.get(module_path)
