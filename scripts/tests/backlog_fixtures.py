"""Fixtures autocontenidos de backlog sintético para los tests de `scripts/`.

Extraídos en Q1 de `test_run_wave2_queue.py` (y las rutas de `run_wave2_queue.py`) para que los
tests de dominio e integración no dependan del *scheduler* (`docs/MIGRATION_PLAN.md` de
`quod-pipeline`, `P5`). Este módulo no importa `run_wave2_queue` ni `test_run_wave2_queue`: solo
escribe un repo temporal con MANIFEST, fragmentos del Planner, la fusión y los módulos.
"""

from __future__ import annotations

import json
from pathlib import Path


CCAA = "galicia"
CODER_SENTINEL = "# CODIGO_DEL_CODER_QUE_EL_ORACLE_NO_PUEDE_VER"
# Rutas del backlog con los mismos valores que `run_wave2_queue.py` (`BACKLOG_FRAGMENT_DIR` y
# `AGGREGATED_BACKLOG`), copiadas para no importar el scheduler desde los fixtures.
BACKLOG_FRAGMENT_DIR = Path("docs") / "wave2_backlog"
AGGREGATED_BACKLOG = Path("docs") / "WAVE2_BACKLOG.json"


def frozen_metadata(module: str) -> str:
    """`catala-metadata` congelada mínima, con la forma que exige `freeze_problems`."""
    return (
        f"declaration scope {module}:\n"
        "  input general_taxable_base content money\n"
        "  output regional_gross_tax content money\n"
    )


def ticket_payload(
    ticket_id: str,
    module: str,
    ccaa: str = CCAA,
    *,
    depends_on: list[str] | None = None,
    needs_adr: bool = False,
) -> dict:
    """Ticket del Planner con los campos que la cola lee y la congelación obligatoria."""
    metadata = frozen_metadata(module)
    stem = module.lower()
    payload = {
        "id": ticket_id,
        "ccaa": ccaa,
        "batch": "W2-A",
        "module_name": module,
        "articles": [f"{ccaa} art. 1"],
        "target_file": f"src/ccaa/2026/{ccaa}/{stem}.catala_en.md",
        "test_file": f"src/ccaa/tests/test_{stem}.catala_en.md",
        "oracle_test_file": f"src/ccaa/tests/test_{stem}_oracle.catala_en.md",
        "scopes": [module],
        "boundary_thresholds": ["$0", "$12,450.00"],
        "edge_classes": [
            "negative_money",
            "zero_divisor",
            "empty_and_singleton_list",
            "boundary_dates",
        ],
        "edge_classes_strict": True,
        "depends_on": depends_on or [],
        "catala_metadata": metadata,
        "catala_metadata_sha256": _digest(metadata),
    }
    if needs_adr:
        payload["needs_adr"] = True
    return payload


def _digest(text: str) -> str:
    import hashlib

    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def fragment_payload(ccaa: str, tickets: list[dict], *, closing: str = "") -> dict:
    """Fragmento del Planner con su `closing_interface` apuntando al cierre de la comunidad."""
    payload = {
        "wave": 2,
        "ccaa": ccaa,
        "source_norm": f"CCAA_{ccaa.upper()}",
        "planner_freeze": {},
        "incompatibilities": [],
        "global_caps": [],
        "tickets": tickets,
    }
    if closing:
        payload["closing_interface"] = {"ticket": closing}
    return payload


def state_ticket_payload(
    ticket_id: str,
    module: str,
    fragment: str,
    *,
    area: str = "lis",
    depends_on: list[str] | None = None,
    wave: str = "4",
) -> dict:
    """Ticket de una oleada estatal: sin `ccaa`, con su `target_file` bajo `src/<área>/`."""
    metadata = frozen_metadata(module)
    stem = module.lower()
    payload = ticket_payload(ticket_id, module, fragment, depends_on=depends_on)
    payload.update(
        {
            "wave": wave,
            "batch": f"W{wave}-A",
            "target_file": f"src/{area}/2026/{stem}.catala_en.md",
            "test_file": f"src/{area}/tests/test_{stem}.catala_en.md",
            "oracle_test_file": f"src/{area}/tests/test_{stem}_oracle.catala_en.md",
            "catala_metadata": metadata,
            "catala_metadata_sha256": _digest(metadata),
            "edge_classes_strict": True,
        }
    )
    payload.pop("ccaa", None)
    return payload


def state_fragment_payload(
    identifier: str, tickets: list[dict], *, wave: str = "4", closing: str = ""
) -> dict:
    """Fragmento de una oleada estatal: su nombre es el `identifier`, no la `ccaa`."""
    payload = fragment_payload(identifier, tickets, closing=closing)
    payload["wave"] = wave
    payload["identifier"] = identifier
    payload.pop("ccaa", None)
    payload["planner_freeze"] = {}
    return payload


def build_repo(
    root: Path,
    fragments: dict[str, dict],
    *,
    integrated: set[str] | None = None,
    skeletons: set[str] | None = None,
    fragment_dir: str = str(BACKLOG_FRAGMENT_DIR),
) -> None:
    """Repo sintético: MANIFEST, fragmentos, fusión y módulos (integrados o esqueletos)."""
    (root / "sources" / "ccaa" / "2026").mkdir(parents=True, exist_ok=True)
    norms = []
    for ccaa in fragments:
        norm_path = f"sources/ccaa/2026/{ccaa}/BOE-A-2026-0001.md"
        (root / norm_path).parent.mkdir(parents=True, exist_ok=True)
        (root / norm_path).write_text("# Ley autonómica\n", encoding="utf-8")
        norms.append(
            {
                "id": f"CCAA_{ccaa.upper()}",
                "ccaa": ccaa,
                "boe_id": "BOE-A-2026-0001",
                "commit": "0" * 40,
                "local_path": norm_path,
            }
        )
    (root / "sources" / "MANIFEST.json").write_text(
        json.dumps({"norms": norms}, ensure_ascii=False), encoding="utf-8"
    )
    (root / fragment_dir).mkdir(parents=True, exist_ok=True)
    aggregated: list[dict] = []
    for ccaa, fragment in fragments.items():
        (root / fragment_dir / f"{ccaa}.json").write_text(
            json.dumps(fragment, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        aggregated.extend(
            ticket
            for ticket in fragment["tickets"]
            if ticket["id"] in (integrated or set())
        )
    (root / AGGREGATED_BACKLOG).write_text(
        json.dumps({"wave": 2, "tickets": aggregated}, ensure_ascii=False), encoding="utf-8"
    )
    for fragment in fragments.values():
        for ticket in fragment["tickets"]:
            _write_module(root, ticket, implemented=ticket["id"] in (integrated or set()))
            _write_test(root, ticket)


def _write_module(root: Path, ticket: dict, *, implemented: bool) -> None:
    """Módulo del ticket: código efectivo si está integrado, esqueleto con la spec si no."""
    path = root / ticket["target_file"]
    path.parent.mkdir(parents=True, exist_ok=True)
    if not implemented:
        body = f"# {ticket['module_name']}\n\n```catala-metadata\n{frozen_metadata(ticket['module_name'])}\n```\n"
    else:
        body = f"# {ticket['module_name']}\n{CODER_SENTINEL}\n\n```catala\ndeclaration scope Item:\n  output x content money\n```\n"
    path.write_text(body, encoding="utf-8")
    (root / ticket["test_file"]).parent.mkdir(parents=True, exist_ok=True)
    (root / ticket["test_file"]).write_text(f"# tests de {ticket['id']}\n", encoding="utf-8")
    (root / ticket["oracle_test_file"]).write_text(f"# oracle de {ticket['id']}\n", encoding="utf-8")


def _write_test(root: Path, ticket: dict) -> None:
    (root / ticket["test_file"]).parent.mkdir(parents=True, exist_ok=True)
    if not (root / ticket["test_file"]).exists():
        (root / ticket["test_file"]).write_text(f"# tests de {ticket['id']}\n", encoding="utf-8")
    if not (root / ticket["oracle_test_file"]).exists():
        (root / ticket["oracle_test_file"]).write_text(f"# oracle de {ticket['id']}\n", encoding="utf-8")
