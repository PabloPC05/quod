#!/usr/bin/env python3
"""CLI de la ruta vertical: ejecuta el caso sintético y publica el informe o la matriz de huecos.

Uso:

    python3 engine/vertical_cli.py run            # informe JSON del caso sintético
    python3 engine/vertical_cli.py summary        # resumen legible por actor y ejercicio
    python3 engine/vertical_cli.py gaps           # matriz de huecos (JSON)
    python3 engine/vertical_cli.py gaps --markdown  # matriz de huecos (Markdown)
    python3 engine/vertical_cli.py docs --write  # regenera la documentación generada
    python3 engine/vertical_cli.py schema         # ruta del esquema del informe
    python3 engine/vertical_cli.py gate           # qué impide publicarlo como carga total

Códigos de salida: `0` informe construido y válido; `1` el informe incumple una regla de
publicación; `2` la cadena de Catala no se pudo ejecutar (falta `clerk build`), en cuyo caso el
informe se publica igualmente con los términos `unavailable` y el comando que falta.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))

import vertical_facts as facts  # noqa: E402
import vertical_gaps as gaps  # noqa: E402
import vertical_ports as ports  # noqa: E402
import vertical_report as report_module  # noqa: E402
import vertical_total_burden as adapter  # noqa: E402

SCHEMA_PATH = ENGINE_DIR / "schema" / "vertical_route_report.schema.json"
REPO_ROOT = ENGINE_DIR.parent


def _money(cents: int) -> str:
    return f"{cents / 100:,.2f}"


def _summary(report: report_module.Report) -> str:
    lines = [
        f"Ruta vertical · caso sintético `{report.case.person.id}` / `{report.case.company.id}` · "
        f"ejercicio {report.case.exercise}",
        "",
        "| Actor | Ejercicio | Impuesto | Estado | Importe | Fuente |",
        "| :--- | :---: | :--- | :--- | ---: | :--- |",
    ]
    for term in sorted(report.terms, key=lambda t: (t.actor, t.exercise, t.tax)):
        source = ""
        if term.evidence:
            first = term.evidence[0]
            source = f"{first.reference} ({first.coverage_state or first.kind})"
        amount = "—" if term.amount_cents is None else _money(term.amount_cents)
        lines.append(
            f"| {term.actor} | {term.exercise} | {term.tax} | {term.state.value} | {amount} | {source} |"
        )
    lines += ["", "**Flujos que no son carga**", ""]
    for flow in report.flows:
        lines.append(
            f"- {flow.concept} de {flow.actor} en {flow.exercise}: {_money(flow.amount_cents)} "
            f"(sumado a la carga: {flow.counted_in_burden})"
        )
    lines += ["", "**Delta marginal del socio (dos ejecuciones de la cadena)**", ""]
    for point in report.marginal:
        rate = point.total_rate()
        lines.append(
            f"- {point.component} +{_money(point.increment_cents)}: "
            + ("sin tasa" if rate is None else f"{float(rate):.4%} de cuota del socio")
        )
        for item in point.points:
            delta = "—" if item.delta_cents is None else _money(item.delta_cents)
            lines.append(f"    - {item.tax}: Δ {delta} ({item.state.value})")
    lines += ["", "**Comparaciones**", ""]
    for comparison in report.comparisons:
        lines.append(
            f"- {comparison.baseline} frente a {comparison.candidate}: "
            f"equivalente={comparison.equivalent}"
        )
        for reason in comparison.reasons:
            lines.append(f"    - {reason}")
        for point in comparison.points:
            if point.delta_cents is None:
                continue
            lines.append(
                f"    - Δ {point.tax} ({point.actor}, {point.exercise}): {_money(point.delta_cents)}"
            )
    lines += ["", "**Orden**", ""]
    if report.ordering.allowed:
        lines.append(f"- permitido: {report.ordering.best}")
    else:
        lines.append("- **no procede**: el total está incompleto")
        for reason in report.ordering.reasons:
            lines.append(f"    - {reason}")
    budget = report.trust_budget()
    lines += ["", "**Presupuesto de supuestos (`trusted`)**", ""]
    lines.append(
        f"- fully_validated_aeat: {str(budget.fully_validated_aeat).lower()} · "
        f"{budget.assumption_count} supuesto(s), {budget.blocking_count} bloqueante(s) · "
        + ", ".join(f"{name} {count}" for name, count in budget.by_category().items() if count)
    )
    for assumption in budget.assumptions:
        marker = "bloquea" if assumption.blocks_validation else "no bloquea"
        lines.append(
            f"    - {assumption.tax} de {assumption.actor} en {assumption.exercise} "
            f"[{assumption.category.value}, {marker}]: {assumption.reason} ({assumption.source})"
        )
    lines += ["", "**Límites**", ""]
    for limit in report.limits:
        lines.append(f"- {limit}")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print(__doc__ or "", file=sys.stderr)
        return 2
    command, rest = args[0], args[1:]

    if command == "gaps":
        if "--markdown" in rest:
            print(gaps.render_markdown(), end="")
        else:
            print(json.dumps(gaps.as_json(), indent=2, ensure_ascii=False))
        return 0

    if command == "contracts":
        for contract in ports.contracts():
            print(ports.render_contract(contract))
        return 0

    if command == "docs":
        generated = [(str(REPO_ROOT / str(c["document"])), ports.render_contract(c)) for c in ports.contracts()]
        generated.append((str(REPO_ROOT / "docs" / "vertical" / "GAP_MATRIX.md"), gaps.render_markdown()))
        if "--write" in rest:
            for path, content in generated:
                target = Path(path)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(content, encoding="utf-8")
                print(f"escrito {target.relative_to(REPO_ROOT)}")
        else:
            for path, content in generated:
                print(f"--- {Path(path).relative_to(REPO_ROOT)}")
                print(content, end="")
        return 0

    if command == "schema":
        print(SCHEMA_PATH)
        return 0

    report = report_module.build(facts.synthetic_case())

    if command == "run":
        print(json.dumps(report.as_json(), indent=2, ensure_ascii=False))
    elif command == "summary":
        print(_summary(report), end="")
    elif command == "gate":
        blockers = adapter.gate_report(report)
        if blockers:
            print("no publicable como informe de carga total:")
            for blocker in blockers:
                print(f"- {blocker}")
        else:
            print("publicable como informe de carga total")
        print("")
        print("recomendación: no emitible")
        for blocker in adapter.recommendation_blockers(report):
            print(f"- {blocker}")
    else:
        print(f"comando desconocido: {command}", file=sys.stderr)
        return 2

    check = report_module.validate(report)
    for error in check.errors:
        print(f"ERROR: {error}", file=sys.stderr)
    return 0 if check.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
