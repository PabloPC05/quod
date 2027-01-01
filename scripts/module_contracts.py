#!/usr/bin/env python3
"""Contratos de los módulos Catala (`contracts/*.json`) y registro de auditoría.

Es la única fuente de verdad sobre **dónde** están los contratos y los cierres de rol, para que las
puertas no repitan cada una su propio `glob`.

- `contracts/<área>.json` declara, por ticket, el módulo, sus tests, los artículos que transcribe,
  los umbrales y clases de entrada que sus tests deben cubrir y su interfaz (`produces`,
  `consumes`). La cabecera lleva `wave`, `source_norm` y, en los autonómicos y forales, `ccaa`.
- `docs/AUDIT_REGISTRY.json` resume el cierre de cada rol (`planner`, `coder`, `oracle`,
  `auditor`): comprobaciones, dudas abiertas y la huella SHA-256 del cierre íntegro, que se conserva
  en el tag que cita su clave `archive`.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTRACTS_DIR = Path("contracts")
CONTRACTS_GLOB = "contracts/*.json"
REGISTRY_REL = Path("docs") / "AUDIT_REGISTRY.json"


def contract_paths(root: Path = ROOT) -> list[Path]:
    """Todos los ficheros de contratos, en orden estable."""
    directory = root / CONTRACTS_DIR
    return sorted(path for path in directory.glob("*.json") if path.is_file())


def find_contract(root: Path, slug: str) -> Path | None:
    """Ruta de `contracts/<slug>.json`, o `None` si no existe."""
    return next((path for path in contract_paths(root) if path.stem == slug), None)


def load_registry(root: Path = ROOT) -> dict[str, dict[str, dict]]:
    """`{ticket: {rol: cierre}}`; vacío si el registro no existe."""
    path = root / REGISTRY_REL
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    tickets = data.get("tickets") if isinstance(data, dict) else None
    if not isinstance(tickets, dict):
        raise ValueError(f"{REGISTRY_REL.as_posix()} no declara el objeto 'tickets'")
    return tickets


ROLES = ("planner", "coder", "oracle", "auditor")
SHA256_RE = re.compile(r"[0-9a-f]{64}")
COUNTERS = ("checks", "failed_checks", "skipped_checks", "open_doubts", "blocking_doubts")


def registry_problems(root: Path = ROOT) -> list[str]:
    """Cierres mal formados o que impiden cerrar el ticket.

    Una comprobación en rojo (`failed_checks`) o una duda de severidad alta o que exige ADR
    (`blocking_doubts`) bloquea, igual que un cierre sin módulo, contadores o huella válidos.
    """
    where = REGISTRY_REL.as_posix()
    try:
        registry = load_registry(root)
    except (json.JSONDecodeError, ValueError) as exc:
        return [f"{where} no es válido: {exc}"]
    if not registry:
        return [f"falta {where} o no declara ningún cierre"]
    problems: list[str] = []
    for ticket, roles in registry.items():
        if not isinstance(roles, dict) or not roles:
            problems.append(f"{where}: {ticket} no declara ningún rol")
            continue
        for role, closure in roles.items():
            label = f"{where}: {ticket}/{role}"
            if role not in ROLES:
                problems.append(f"{label}: rol desconocido (admitidos: {', '.join(ROLES)})")
            if not isinstance(closure, dict):
                problems.append(f"{label}: el cierre no es un objeto JSON")
                continue
            if not isinstance(closure.get("module"), str) or not closure["module"]:
                problems.append(f"{label}: falta 'module'")
            if not SHA256_RE.fullmatch(str(closure.get("sha256") or "")):
                problems.append(f"{label}: 'sha256' debe ser la huella del cierre íntegro")
            bad = [key for key in COUNTERS if type(closure.get(key)) is not int or closure[key] < 0]
            if bad:
                problems.append(f"{label}: contadores no válidos: {', '.join(bad)}")
                continue
            if closure["failed_checks"]:
                problems.append(f"{label}: {closure['failed_checks']} comprobación(es) en rojo")
            if closure["blocking_doubts"]:
                problems.append(f"{label}: {closure['blocking_doubts']} duda(s) que bloquean el cierre")
    return problems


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
