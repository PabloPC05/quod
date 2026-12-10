#!/usr/bin/env python3
"""Colector y validador de los informes de cierre de ticket (`docs/PLAN.md` §3.E, punto 10).

Cada rol del flujo de `AGENTS.md` §2 deposita un JSON en `docs/ticket_reports/` con el
esquema de `docs/ticket_reports/schema.json`. Este script:

1. Valida cada informe contra ese esquema con un validador propio (subconjunto de JSON
   Schema 2020-12): el repo no depende de `jsonschema` ni de ninguna otra biblioteca.
2. Comprueba el protocolo de nombres `<ticket_id>__<role>.json` y que no haya dos informes
   del mismo rol para el mismo ticket (dos agentes escribiendo el mismo fichero).
3. Agrega las dudas abiertas y las decisiones de todos los informes.

`--strict` convierte en error de cierre lo que de otro modo solo se informa: dudas que
exigen ADR (`needs_adr`), dudas de severidad `alta` y comprobaciones con estado `fail`.
Es el modo que la puerta de tanda (Wave Gate) usa para exigir un cierre limpio.

Uso:
    python3 scripts/collect_reports.py            # valida y agrega, informando dudas
    python3 scripts/collect_reports.py --strict   # falla si queda algo que bloquea el cierre
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS_DIR_NAME = Path("docs") / "ticket_reports"
SCHEMA_FILE_NAME = "schema.json"
DEFAULT_SCHEMA_PATH = ROOT / REPORTS_DIR_NAME / SCHEMA_FILE_NAME

JSON_TYPES = ("object", "array", "string", "integer", "number", "boolean", "null")
SEVERITY_ORDER = {"alta": 0, "media": 1, "baja": 2}


def json_type(value: object) -> str:
    """Nombre del tipo JSON de un valor ya cargado con `json`."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return "array"
    if isinstance(value, dict):
        return "object"
    return type(value).__name__


def matches_type(value: object, expected: str) -> bool:
    if expected == "number":
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if expected == "integer":
        return isinstance(value, int) and not isinstance(value, bool)
    return json_type(value) == expected


def validate(instance: object, schema: dict, path: str = "$") -> list[str]:
    """Valida `instance` contra el subconjunto de JSON Schema que usa `schema.json`.

    Devuelve la lista de incidencias; cada una nombra la ruta JSON del valor culpable.
    """
    errors: list[str] = []
    if not isinstance(schema, dict):
        return errors

    expected_types = schema.get("type")
    if expected_types is not None:
        allowed = [expected_types] if isinstance(expected_types, str) else list(expected_types)
        if not any(matches_type(instance, allowed_type) for allowed_type in allowed):
            errors.append(
                f"{path}: se esperaba {' o '.join(allowed)} y llegó {json_type(instance)}"
            )
            return errors

    if "const" in schema and instance != schema["const"]:
        errors.append(f"{path}: se esperaba el valor fijo {schema['const']!r}")
    if "enum" in schema and instance not in schema["enum"]:
        formatted = ", ".join(json.dumps(value, ensure_ascii=False) for value in schema["enum"])
        errors.append(f"{path}: {instance!r} no está entre los valores permitidos ({formatted})")

    if isinstance(instance, str):
        if "minLength" in schema and len(instance) < int(schema["minLength"]):
            errors.append(f"{path}: cadena demasiado corta ({len(instance)} < {schema['minLength']})")
        pattern = schema.get("pattern")
        if pattern is not None and re.search(pattern, instance) is None:
            errors.append(f"{path}: {instance!r} no cumple el patrón {pattern!r}")

    if isinstance(instance, list):
        if "minItems" in schema and len(instance) < int(schema["minItems"]):
            errors.append(f"{path}: faltan elementos ({len(instance)} < {schema['minItems']})")
        if "maxItems" in schema and len(instance) > int(schema["maxItems"]):
            errors.append(f"{path}: sobran elementos ({len(instance)} > {schema['maxItems']})")
        if schema.get("uniqueItems") and len({json.dumps(item, sort_keys=True) for item in instance}) != len(instance):
            errors.append(f"{path}: hay elementos repetidos y el esquema exige valores únicos")
        item_schema = schema.get("items")
        if isinstance(item_schema, dict):
            for index, item in enumerate(instance):
                errors.extend(validate(item, item_schema, f"{path}[{index}]"))

    if isinstance(instance, dict):
        for name in schema.get("required", []):
            if name not in instance:
                errors.append(f"{path}: falta el campo obligatorio '{name}'")
        properties = schema.get("properties", {})
        for name, value in instance.items():
            if name in properties:
                errors.extend(validate(value, properties[name], f"{path}.{name}"))
                continue
            additional = schema.get("additionalProperties", True)
            if additional is False:
                errors.append(f"{path}: campo no admitido por el esquema: '{name}'")
            elif isinstance(additional, dict):
                errors.extend(validate(value, additional, f"{path}.{name}"))

    for option in schema.get("anyOf", []):
        if not validate(instance, option, path):
            break
    else:
        if schema.get("anyOf"):
            errors.append(f"{path}: no encaja en ninguna de las alternativas de 'anyOf'")

    return errors


@dataclass
class OpenDoubt:
    ticket_id: str
    role: str
    module: str
    article: str
    summary: str
    severity: str
    needs_adr: bool


@dataclass
class Decision:
    ticket_id: str
    role: str
    module: str
    article: str
    summary: str
    adr: str


@dataclass
class ReportSummary:
    path: str
    ticket_id: str
    role: str
    module: str
    decisions: int
    open_doubts: int
    checks_ok: int
    checks_failed: int


@dataclass
class Collection:
    reports: list[ReportSummary] = field(default_factory=list)
    decisions: list[Decision] = field(default_factory=list)
    doubts: list[OpenDoubt] = field(default_factory=list)


def load_schema(path: Path = DEFAULT_SCHEMA_PATH) -> dict:
    """Carga el esquema obligatorio de cierre."""
    return json.loads(path.read_text(encoding="utf-8"))


def report_files(root: Path = ROOT) -> list[Path]:
    """Informes de cierre presentes en el repo, ordenados por nombre; el esquema no cuenta."""
    directory = root / REPORTS_DIR_NAME
    if not directory.is_dir():
        return []
    return sorted(
        path for path in directory.glob("*.json") if path.is_file() and path.name != SCHEMA_FILE_NAME
    )


def check_protocol(report: dict, file_name: str) -> list[str]:
    """El nombre del fichero debe ser `<ticket_id>__<role>.json` (dos agentes no se pisan)."""
    ticket_id = report.get("ticket_id")
    role = report.get("role")
    if not isinstance(ticket_id, str) or not isinstance(role, str):
        return []
    expected = f"{ticket_id}__{role}.json"
    if file_name == expected:
        return []
    return [f"{file_name}: el nombre debe ser '{expected}' (<ticket_id>__<role>.json)"]


def summarize(report: dict, file_name: str) -> ReportSummary:
    checks = report.get("checks_run") or []
    return ReportSummary(
        path=file_name,
        ticket_id=str(report.get("ticket_id", "?")),
        role=str(report.get("role", "?")),
        module=str(report.get("module", "?")),
        decisions=len(report.get("decisions") or []),
        open_doubts=len(report.get("open_doubts") or []),
        checks_ok=sum(1 for check in checks if isinstance(check, dict) and check.get("status") == "ok"),
        checks_failed=sum(1 for check in checks if isinstance(check, dict) and check.get("status") == "fail"),
    )


def collect(root: Path = ROOT, *, strict: bool = False, stats: dict | None = None) -> tuple[list[str], list[str], Collection]:
    """Valida y agrega los informes. Devuelve (errores, avisos, colección agregada)."""
    started = time.perf_counter()
    errors: list[str] = []
    warnings: list[str] = []
    collection = Collection()

    schema_path = root / REPORTS_DIR_NAME / SCHEMA_FILE_NAME
    if not schema_path.is_file():
        errors.append(f"falta {schema_path.relative_to(root).as_posix()}: no hay esquema de cierre")
        return errors, warnings, collection
    try:
        schema = load_schema(schema_path)
    except json.JSONDecodeError as exc:
        errors.append(f"{schema_path.relative_to(root).as_posix()} no es JSON válido: {exc}")
        return errors, warnings, collection

    seen: dict[tuple[str, str], str] = {}
    for path in report_files(root):
        relative = path.relative_to(root).as_posix()
        try:
            report = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{relative}: JSON no válido: {exc}")
            continue
        if not isinstance(report, dict):
            errors.append(f"{relative}: el informe debe ser un objeto JSON")
            continue

        issues = validate(report, schema)
        errors.extend(f"{relative}: {issue}" for issue in issues)
        errors.extend(f"{relative}: {issue}" for issue in check_protocol(report, path.name))
        if issues:
            continue

        key = (str(report["ticket_id"]), str(report["role"]))
        if key in seen:
            errors.append(
                f"{relative}: ya hay un informe de '{key[1]}' para el ticket '{key[0]}' "
                f"({seen[key]}); dos agentes no pueden cerrar el mismo rol"
            )
            continue
        seen[key] = relative

        summary = summarize(report, path.name)
        collection.reports.append(summary)

        for decision in report.get("decisions") or []:
            collection.decisions.append(
                Decision(
                    ticket_id=summary.ticket_id,
                    role=summary.role,
                    module=summary.module,
                    article=str(decision.get("article") or "—"),
                    summary=str(decision.get("summary", "")),
                    adr=str(decision.get("adr") or "—"),
                )
            )
        for doubt in report.get("open_doubts") or []:
            collection.doubts.append(
                OpenDoubt(
                    ticket_id=summary.ticket_id,
                    role=summary.role,
                    module=summary.module,
                    article=str(doubt.get("article", "")),
                    summary=str(doubt.get("summary", "")),
                    severity=str(doubt.get("severity", "")),
                    needs_adr=bool(doubt.get("needs_adr")),
                )
            )
        if summary.checks_failed:
            message = (
                f"{relative}: declara {summary.checks_failed} comprobación(es) con estado 'fail'; "
                "un cierre no puede llevar una comprobación en rojo"
            )
            (errors if strict else warnings).append(message)

    collection.doubts.sort(
        key=lambda doubt: (
            SEVERITY_ORDER.get(doubt.severity, len(SEVERITY_ORDER)),
            doubt.ticket_id,
            doubt.module,
            doubt.article,
        )
    )
    collection.decisions.sort(key=lambda decision: (decision.ticket_id, decision.role, decision.article))
    collection.reports.sort(key=lambda report: (report.ticket_id, report.role))

    if strict:
        for doubt in collection.doubts:
            if doubt.needs_adr:
                errors.append(
                    f"{doubt.ticket_id}/{doubt.role} ({doubt.module}) art. {doubt.article}: "
                    f"la duda exige ADR antes del cierre — {doubt.summary}"
                )
            elif doubt.severity == "alta":
                errors.append(
                    f"{doubt.ticket_id}/{doubt.role} ({doubt.module}) art. {doubt.article}: "
                    f"duda abierta de severidad alta — {doubt.summary}"
                )
    else:
        for doubt in collection.doubts:
            if doubt.needs_adr or doubt.severity == "alta":
                warnings.append(
                    f"{doubt.ticket_id}/{doubt.role} ({doubt.module}) art. {doubt.article}: "
                    f"duda {'que exige ADR' if doubt.needs_adr else 'de severidad alta'} "
                    f"pendiente al cierre — {doubt.summary}"
                )

    if stats is not None:
        stats["informes"] = len(collection.reports)
        stats["decisiones"] = len(collection.decisions)
        stats["dudas"] = len(collection.doubts)
        stats["dudas_por_severidad"] = {
            severity: sum(1 for doubt in collection.doubts if doubt.severity == severity)
            for severity in ("alta", "media", "baja")
        }
        stats["dudas_que_exigen_adr"] = sum(1 for doubt in collection.doubts if doubt.needs_adr)
        stats["segundos_informes"] = time.perf_counter() - started
    return errors, warnings, collection


def render_collection(collection: Collection) -> list[str]:
    """Líneas del informe agregado, deterministas."""
    lines: list[str] = []
    if not collection.reports:
        lines.append("Sin informes de cierre en docs/ticket_reports/ (solo el esquema).")
        return lines

    lines.append(f"Informes de cierre ({len(collection.reports)}):")
    for report in collection.reports:
        lines.append(
            f"  - {report.ticket_id} | {report.role} | {report.module} | "
            f"{report.decisions} decisiones | {report.open_doubts} dudas | "
            f"{report.checks_ok} checks ok, {report.checks_failed} fallidos | {report.path}"
        )

    lines.append(f"Decisiones ({len(collection.decisions)}):")
    for decision in collection.decisions:
        lines.append(
            f"  - {decision.ticket_id}/{decision.role} ({decision.module}) art. {decision.article}"
            f" [ADR {decision.adr}]: {decision.summary}"
        )

    lines.append(f"Dudas abiertas ({len(collection.doubts)}):")
    for doubt in collection.doubts:
        needs_adr = "exige ADR" if doubt.needs_adr else "no exige ADR"
        lines.append(
            f"  - {doubt.severity} / {needs_adr} | {doubt.ticket_id}/{doubt.role} "
            f"({doubt.module}) art. {doubt.article}: {doubt.summary}"
        )
    return lines


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=ROOT, help="raíz del repo (por defecto, este checkout)")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="falla si queda una duda que exige ADR, una duda de severidad alta o un check en 'fail'",
    )
    args = parser.parse_args(argv)

    stats: dict = {}
    errors, warnings, collection = collect(args.root, strict=args.strict, stats=stats)
    for line in render_collection(collection):
        print(line)
    for warning in warnings:
        print(f"WARNING - {warning}")
    for error in errors:
        print(f"ERROR - {error}", file=sys.stderr)

    severities = stats.get("dudas_por_severidad", {})
    modo = "estricto" if args.strict else "informativo"
    print(
        f"collect_reports.py {('ERRORES' if errors else 'OK')} ({modo}): "
        f"{stats.get('informes', 0)} informes, {stats.get('decisiones', 0)} decisiones, "
        f"{stats.get('dudas', 0)} dudas abiertas "
        f"(alta {severities.get('alta', 0)}, media {severities.get('media', 0)}, "
        f"baja {severities.get('baja', 0)}; {stats.get('dudas_que_exigen_adr', 0)} exigen ADR), "
        f"{len(errors)} errores y {len(warnings)} avisos "
        f"({stats.get('segundos_informes', 0.0):.2f}s)."
    )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
