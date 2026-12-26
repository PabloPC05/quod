"""API local para la interfaz de particulares de Quod (solo biblioteca estándar)."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))

import bridge  # noqa: E402
import irpf_ccaa  # noqa: E402
import modelo100_import  # noqa: E402
import particulares_optimizer  # noqa: E402
import past_returns  # noqa: E402
import solver  # noqa: E402
import vertical_coverage  # noqa: E402
import vertical_facts as facts  # noqa: E402
import vertical_irpf  # noqa: E402
import vertical_irpf_historical  # noqa: E402
import vertical_autonomos  # noqa: E402
import vertical_iva_303  # noqa: E402
import vertical_socios_sl  # noqa: E402
import vertical_patrimonio_isd  # noqa: E402

INDEX = Path(__file__).with_name("index.html")
EURO = 100
LEGAL_CITATIONS = [
    "LIRPF, arts. 17–20 (rendimientos del trabajo)",
    "LIRPF, arts. 22–24 (capital inmobiliario)",
    "LIRPF, arts. 25–26 (capital mobiliario)",
    "LIRPF, arts. 50–70 y 73–79 (bases y cuotas estatal/autonómica)",
    "LIRPF, art. 51 (previsión social)",
    "LIRPF, arts. 68.3 y 69 (donativos)",
    "LIRPF, DT 18.ª (vivienda habitual adquirida antes de 2013)",
]


def _integer(payload: dict[str, Any], name: str, *, default: int = 0) -> int:
    value = payload.get(name, default)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or int(value) != value or value < 0:
        raise ValueError(f"{name}: indique un importe entero de euros igual o superior a cero")
    return int(value)


def _case(payload: dict[str, Any], *, actor: str = "declarante") -> facts.Case:
    territory = payload.get("territory")
    if not isinstance(territory, str) or territory.strip().upper() not in facts.SUPPORTED_IRPF_RESIDENCES:
        raise ValueError("territorio no soportado; elija una de las 15 comunidades disponibles")
    try:
        birth = date.fromisoformat(payload.get("birth_date", ""))
    except (TypeError, ValueError) as exc:
        raise ValueError("birth_date debe ser una fecha válida con formato AAAA-MM-DD") from exc
    if birth > date(2026, 12, 31):
        raise ValueError("la fecha de nacimiento debe ser anterior al cierre de 2026")

    salary = _integer(payload, "salary")
    social_security = _integer(payload, "social_security")
    movable = _integer(payload, "movable_income")
    rent = _integer(payload, "rental_income")
    pension = _integer(payload, "pension_contribution")
    mortgage = _integer(payload, "mortgage_pre2013")
    donations = _integer(payload, "donations")
    gain = _integer(payload, "capital_gains")
    if gain:
        raise ValueError(
            "la ruta no acepta una ganancia global: para calcular una transmisión hacen falta "
            "sus fechas, valor de adquisición/transmisión y, si aplica, la prueba del art. 37.1.b)"
        )
    compensation = facts.Compensation(
        contract_kind="laboral", functions="trabajo por cuenta ajena", exclusive=True,
        work_performed=True, accrual_date=date(2026, 12, 31), exigibility_date=date(2026, 12, 31),
        payment_date=date(2026, 12, 31), gross_cents=salary * EURO,
        withholding_cents=0, social_security_cents=social_security * EURO,
    )
    base = facts.Case(
        exercise=2026, accrual_date=date(2026, 12, 31),
        person=facts.Person(actor, birth, territory.strip().upper(), "residencia declarada por el usuario", 2026),
        company=facts.Company("fuera_del_perimetro", False, "comun", None),
        compensation=compensation, movable_capital_income_cents=movable * EURO,
        rental_gross_cents=rent * EURO, rental_is_dwelling=True,
        prevision_social_reduction_cents=pension * EURO,
        primary_residence_transitional_amount_cents=mortgage * EURO,
        primary_residence_transitional_rate="0.15" if mortgage else "0",
        transitional_home_eligible=bool(mortgage),
        transitional_deduction_practiced_before_2013=bool(mortgage),
        donations_base_cents=donations * EURO,
    )
    return base


def _backend(*packages: str) -> tuple[str, Any]:
    try:
        bridge.ensure("lirpf_2026")
        bridge.ensure("ccaa_2026")
        for package in packages:
            bridge.ensure(package)
        return "c", bridge
    except (bridge.BridgeUnavailable, OSError):
        return "python", "python"


def _coverage(code: str) -> dict[str, str | None]:
    route = irpf_ccaa.ROUTES[code]
    module = route.module
    path = None
    for candidate in (ROOT / "src" / "ccaa").rglob("*.catala_en.md"):
        if candidate.stem.lower() == module.lower():
            path = str(candidate.relative_to(ROOT))
            break
    state = vertical_coverage.state_of(path) if path else None
    return {
        "coverage_state": state,
        "auditado": state in ("auditado", "validado_aeat"),
        "validado_aeat": state == "validado_aeat",
    }


def _euros(cents: int | None) -> str | None:
    if cents is None:
        return None
    sign = "-" if cents < 0 else ""
    absolute = abs(cents)
    return f"{sign}{absolute // EURO}.{absolute % EURO:02d}"


VALIDATION_NOTICE = "Simulación de laboratorio: validado_aeat = 0. No constituye validación oficial ni asesoramiento fiscal."


def _coverage_validated() -> list[str]:
    text = (ROOT / "docs" / "COVERAGE.md").read_text(encoding="utf-8")
    modules = []
    for line in text.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[0].startswith("IR") and cells[-1] == "`validado_aeat`":
            modules.append(cells[2].strip("`").removesuffix(".catala_en.md"))
    return modules


def _backend_for(*packages: str) -> tuple[str, Any]:
    try:
        for package in packages:
            bridge.ensure(package)
        return "c", bridge
    except (bridge.BridgeUnavailable, OSError):
        return "python", "python"


def _assessment_json(value: Any) -> dict[str, Any]:
    if hasattr(value, "__dataclass_fields__"):
        from dataclasses import asdict
        return asdict(value)
    return dict(value) if isinstance(value, dict) else value


def historical_irpf(payload: dict[str, Any]) -> dict[str, Any]:
    year = payload.get("tax_year", payload.get("exercise", 2022))
    if isinstance(year, bool) or year not in range(2022, 2026):
        raise ValueError("tax_year debe estar entre 2022 y 2025")
    case = {k: v for k, v in payload.items() if k not in {"tax_year", "exercise"}}
    region = str(case.get("region", case.get("residence", "STATE"))).upper()
    packages = [f"lirpf_{year}"]
    if region in {"MD", "MA", "MADRID"}: packages.append(f"ccaa_{year}")
    if region in {"GA", "GALICIA"}: packages.append(f"ccaa_{year}")
    requested_years = payload.get("years", [2022, 2023, 2024, 2025])
    if not isinstance(requested_years, list) or not requested_years or any(
        isinstance(y, bool) or not isinstance(y, int) or y not in range(2022, 2026) for y in requested_years
    ):
        raise ValueError("years debe ser una lista no vacía de ejercicios entre 2022 y 2025")
    for selected_year in requested_years:
        packages.append(f"lirpf_{selected_year}")
        if region in {"MD", "MA", "MADRID", "GA", "GALICIA"}:
            packages.append(f"ccaa_{selected_year}")
    backend_name, _ = _backend_for(*dict.fromkeys(packages))
    result = vertical_irpf_historical.evaluate_historical_irpf(year, case, backend=backend_name)
    comparison = vertical_irpf_historical.compare_historical_years(case, tuple(requested_years), backend=backend_name)
    return {"backend": backend_name, "result": result, "years": comparison,
            "validado_aeat": False, "validation_notice": VALIDATION_NOTICE}


def autonomos(payload: dict[str, Any]) -> dict[str, Any]:
    from dataclasses import fields
    allowed = {f.name for f in fields(vertical_autonomos.AutonomousCase)}
    data = {k: v for k, v in payload.items() if k in allowed}
    data.setdefault("case_id", "web")
    for key in ("general_table", "reduced_table"):
        if key in data: data[key] = tuple(vertical_autonomos.RetaBracket(*row) for row in data[key])
    if "contribution_rates" in data:
        data["contribution_rates"] = tuple(vertical_autonomos.ContributionRate(*row) for row in data["contribution_rates"])
    case = vertical_autonomos.AutonomousCase(**data)
    backend_name, _ = _backend_for(vertical_autonomos.LGSS)
    assessment = vertical_autonomos.evaluate_autonomo(case, backend=backend_name)
    return {"backend": backend_name, "assessment": _assessment_json(assessment), "comparison": vertical_autonomos.compare_reta_base_min_vs_max(case, backend=backend_name), "validado_aeat": False, "validation_notice": VALIDATION_NOTICE}


def iva303(payload: dict[str, Any]) -> dict[str, Any]:
    backend_name, backend = _backend_for(vertical_iva_303.PACKAGE)
    row = payload.get("row", payload)
    if "row" not in row:
        row = {"row": row}
    result = vertical_iva_303.assess(row, backend=backend)
    return {"backend": backend_name, "result": _assessment_json(result), "validado_aeat": False, "validation_notice": VALIDATION_NOTICE}


def socios_sl(payload: dict[str, Any]) -> dict[str, Any]:
    case_data = dict(payload.get("case", payload))
    salary = int(case_data.pop("salary_cents", payload.get("salary_cents", 0)))
    irpf_data = case_data.pop("irpf_case", payload.get("irpf", {}))
    if not isinstance(irpf_data, dict): raise ValueError("irpf debe ser un objeto")
    irpf_case = _case({"territory": irpf_data.get("territory", "MD"), "birth_date": irpf_data.get("birth_date", "1985-06-15"), "salary": 0, "social_security": 0})
    case_data["irpf_case"] = irpf_case
    case = vertical_socios_sl.SocioSLCase(**case_data)
    backend_name, _ = _backend("lirpf_2026", "ccaa_2026", "lgss_2026", "lis_2026", "lsc_2026")
    result = vertical_socios_sl.assess(case, salary, backend=backend_name)
    return {"backend": backend_name, "result": _assessment_json(result), "validado_aeat": False, "validation_notice": VALIDATION_NOTICE}


def patrimonio(payload: dict[str, Any]) -> dict[str, Any]:
    from dataclasses import fields
    allowed = {f.name for f in fields(vertical_patrimonio_isd.WealthCase)}
    data = {k: v for k, v in payload.items() if k in allowed}
    data.setdefault("assets_cents", 0)
    backend_name, backend = _backend_for("ip_2026")
    result = vertical_patrimonio_isd.evaluate_wealth_and_itsgf(vertical_patrimonio_isd.WealthCase(**data), backend=backend)
    return {"backend": backend_name, "result": _assessment_json(result), "validado_aeat": False, "validation_notice": VALIDATION_NOTICE}


def donaciones(payload: dict[str, Any]) -> dict[str, Any]:
    from dataclasses import fields
    allowed = {f.name for f in fields(vertical_patrimonio_isd.DonationCase)}
    data = {k: v for k, v in payload.items() if k in allowed}
    data.setdefault("amount_cents", 0)
    backend_name, backend = _backend_for("ccaa_2026" if data.get("region") in {"galicia", "madrid"} else "isd_2026",
                                         "isd_2026")
    result = vertical_patrimonio_isd.evaluate_donation_isd(vertical_patrimonio_isd.DonationCase(**data), backend=backend)
    return {"backend": backend_name, "result": _assessment_json(result), "validado_aeat": False, "validation_notice": VALIDATION_NOTICE}


def compare_filing(payload: dict[str, Any]) -> dict[str, Any]:
    left = payload.get("spouse_a", payload.get("taxpayer_a"))
    right = payload.get("spouse_b", payload.get("taxpayer_b"))
    if not isinstance(left, dict) or not isinstance(right, dict):
        raise ValueError("se requieren spouse_a y spouse_b como objetos con territorio y rentas")
    case_a, case_b = _case(left, actor="conyuge_a"), _case(right, actor="conyuge_b")
    backend_name, backend = _backend()
    result = vertical_irpf.compare_filing_options(case_a, case_b, backend=backend)
    return {
        "backend": backend_name,
        "individual_total_cents": result.individual_total_cents,
        "individual_total_euros": _euros(result.individual_total_cents),
        "joint_total_cents": result.joint_total_cents,
        "joint_total_euros": _euros(result.joint_total_cents),
        "recommended_modality": result.recommended_modality,
        "savings_cents": result.savings_cents,
        "savings_euros": _euros(result.savings_cents),
        "coverage": {case_a.person.residence: _coverage(case_a.person.residence),
                     case_b.person.residence: _coverage(case_b.person.residence)},
        "validado_aeat": False,
    }


def import_modelo100(payload: dict[str, Any]) -> dict[str, Any]:
    required = ("territory", "exercise", "birth_date")
    missing_input = [name for name in required if name not in payload]
    if missing_input:
        raise ValueError("faltan datos de identificación: " + ", ".join(missing_input))
    try:
        birth = date.fromisoformat(payload["birth_date"])
        exercise = payload["exercise"]
        if isinstance(exercise, bool) or not isinstance(exercise, int) or exercise < 1900 or exercise > 9998:
            raise ValueError("exercise debe ser un año válido")
        territory = payload["territory"]
        if not isinstance(territory, str) or territory.upper() not in facts.SUPPORTED_IRPF_RESIDENCES:
            raise ValueError("territorio no soportado; elija una de las 15 comunidades disponibles")
        questionnaire_flags = {}
        for field in ("transitional_home_eligible", "transitional_deduction_practiced_before_2013"):
            value = payload.get(field, False)
            if not isinstance(value, bool):
                raise ValueError(f"{field} debe ser booleano")
            questionnaire_flags[field] = value
        if "text" in payload:
            parsed = modelo100_import.parse_modelo100_text(payload["text"])
        else:
            parsed = modelo100_import.parse_modelo100_json(payload)
        imported = modelo100_import.import_to_case(
            parsed, residence_code=territory.upper(), exercise=exercise, birth_date=birth,
            withholding_cents=_integer(payload, "withholding", default=0) * EURO,
            **questionnaire_flags,
        )
    except (TypeError, ValueError) as exc:
        raise ValueError(str(exc)) from exc
    assessment = None
    backend_name = None
    if imported.case.compensation is not None:
        backend_name, backend = _backend()
        assessment = bridge.evaluate(imported.case) if backend_name == "c" else vertical_irpf.assess(imported.case)
    values = {} if assessment is None else {
        "0003": assessment.value("gross_employment_income"),
        "0670": assessment.value("modelo100_final_tax_due"),
        "0570": assessment.value("modelo100_total_net_tax_liability"),
    }
    comparison = []
    for code, declared in sorted(parsed.items()):
        recalculated = values.get(code)
        comparison.append({"box": code, "declared_cents": declared,
                           "recalculated_cents": recalculated,
                           "difference_cents": None if recalculated is None else recalculated - declared,
                           "comparable": recalculated is not None,
                           "out_of_scope": code in imported.out_of_scope_boxes})
    absent = list(imported.missing_questionnaire_fields)
    if imported.case.compensation is None:
        absent.insert(0, "casilla 0003 (retribución dineraria necesaria para ejecutar la ruta)")
    return {
        "backend": backend_name, "evaluated": assessment is not None,
        "comparison": comparison, "missing_fields": absent,
        "out_of_scope_boxes": list(imported.out_of_scope_boxes),
        "declared_boxes": dict(imported.declared_boxes),
        "validado_aeat": False,
    }


def review_return(payload: dict[str, Any]) -> dict[str, Any]:
    def as_date(name: str) -> date:
        try:
            return date.fromisoformat(payload.get(name, ""))
        except (TypeError, ValueError) as exc:
            raise ValueError(f"{name} debe usar una fecha válida con formato AAAA-MM-DD") from exc
    year = payload.get("exercise")
    if isinstance(year, bool) or not isinstance(year, int) or year not in range(2022, 2026):
        raise ValueError("exercise debe estar entre 2022 y 2025")
    deadline, review_date = as_date("voluntary_deadline"), as_date("review_date")
    declared = _integer(payload, "declared_tax_cents")
    recomputed = _integer(payload, "recomputed_tax_cents")
    rate = payload.get("interest_rate", "0.040625")
    if not isinstance(rate, str) or not rate.replace(".", "", 1).isdigit():
        raise ValueError("interest_rate debe ser una tasa decimal positiva, por ejemplo 0.040625")
    flags = {}
    for field in ("surcharge_paid_within_voluntary_period", "tax_paid_within_voluntary_period",
                  "instalment_granted_with_guarantee", "prior_administrative_requirement",
                  "changes_filing_modality"):
        value = payload.get(field, False)
        if not isinstance(value, bool):
            raise ValueError(f"{field} debe ser booleano")
        flags[field] = value
    backend_name, _ = _backend(past_returns.LGT_PACKAGE)
    result = past_returns.review_past_return(past_returns.PastReturnInput(
        tax_year=year, voluntary_deadline=deadline, review_date=review_date,
        declared_tax_cents=declared, recomputed_tax_cents=recomputed,
        default_interest_rate=rate, **flags,
    ), backend=backend_name)
    cutoff = deadline + timedelta(days=1)
    try:
        cutoff = cutoff.replace(year=cutoff.year + 4)
    except ValueError:
        cutoff = cutoff.replace(year=cutoff.year + 4, day=28)
    return {
        "backend": backend_name, "verdict": result.verdict.value,
        "exercise": year,
        "prescribed": result.verdict is past_returns.PRESCRIBED,
        "prescription_deadline": cutoff.isoformat(),
        "delta_cents": result.delta_cents, "surcharge_cents": result.surcharge_cents,
        "surcharge_euros": _euros(result.surcharge_cents),
        "surcharge_reduction_25_percent_applied": (
            flags["surcharge_paid_within_voluntary_period"]
            and (flags["tax_paid_within_voluntary_period"] or flags["instalment_granted_with_guarantee"])
            and result.surcharge_cents > 0
        ),
        "interest_cents": result.interest_cents, "interest_euros": _euros(result.interest_cents),
        "total_cost_cents": result.total_cost_cents, "total_cost_euros": _euros(result.total_cost_cents),
        "legal_references": list(result.legal_references), "scope_runs": [run.scope for run in result.scope_runs],
        "notes": list(result.notes), "validado_aeat": False,
    }


def review_returns(payload: dict[str, Any]) -> dict[str, Any]:
    rows = payload.get("returns")
    if not isinstance(rows, list) or not rows:
        raise ValueError("returns debe ser una lista no vacía de declaraciones 2022–2025")
    results = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("cada elemento de returns debe ser un objeto")
        results.append(review_return(row))
    refunds = sum(max(0, -item["delta_cents"]) for item in results
                  if item["verdict"] == past_returns.RECTIFICATION_REFUND.value)
    regularization_cost = sum(item["total_cost_cents"] for item in results
                              if item["verdict"] == past_returns.REGULARIZATION_EXTEMPORANEOUS.value)
    return {"returns": results, "potential_refund_cents": refunds,
            "regularization_cost_cents": regularization_cost, "validado_aeat": False}


def territories() -> list[dict[str, Any]]:
    return [dict(code=code, name=irpf_ccaa.ROUTES[code].name, **_coverage(code))
            for code in facts.SUPPORTED_IRPF_RESIDENCES]


def _terms(assessment: vertical_irpf.Assessment) -> list[dict[str, Any]]:
    out = []
    for term in assessment.terms:
        out.append({
            "tax": term.tax, "label": term.label, "state": term.state.value,
            "amount_cents": term.amount_cents,
            "articles": [e.detail or e.reference for e in term.evidence],
        })
    return out


def _box_traceability(assessment: vertical_irpf.Assessment) -> list[dict[str, Any]]:
    """Expose only box mappings backed by an explicit vertical assessment output."""
    mapping = (
        ("0505", "Base liquidable general sometida a gravamen", "general_taxable_base", None),
        ("0545", "Cuota íntegra estatal", "state_gross_tax", None),
        ("0546", "Cuota íntegra autonómica", "regional_general_gross_tax", "regional_savings_gross_tax"),
        ("0570", "Cuota líquida estatal incrementada", "state_net_tax_liability", None),
        ("0571", "Cuota líquida autonómica incrementada", "regional_net_tax_liability", None),
        ("0595", "Cuota resultante de la autoliquidación", "modelo100_self_assessment_result", None),
        ("0670", "Resultado de la declaración", "modelo100_final_tax_due", None),
    )
    rows = []
    for box, label, name, addend in mapping:
        value = assessment.value(name)
        if addend is not None:
            other = assessment.value(addend)
            value = None if value is None or other is None else value + other
        rows.append({"box": box, "label": label, "term": name, "amount_cents": value,
                     "source": f"vertical_irpf.Assessment.{name}"})
    return rows


def evaluate_profile(payload: dict[str, Any]) -> dict[str, Any]:
    case = _case(payload)
    backend_name, backend = _backend()
    primary = (bridge.evaluate(case) if backend_name == "c" else vertical_irpf.assess(case))
    total = primary.value("modelo100_total_net_tax_liability")
    comparison = None
    spouse_payload = payload.get("spouse")
    if spouse_payload is not None:
        if not isinstance(spouse_payload, dict):
            raise ValueError("spouse debe ser un objeto con los datos del cónyuge")
        spouse_data = {**payload, **spouse_payload, "territory": case.person.residence}
        spouse = _case(spouse_data, actor="conyuge")
        options = vertical_irpf.compare_filing_options(case, spouse, backend=backend)
        comparison = {
            "individual_total_cents": options.individual_total_cents,
            "joint_total_cents": options.joint_total_cents,
            "recommended_modality": options.recommended_modality,
            "savings_cents": options.savings_cents,
        }
    return {
        "backend": backend_name,
        "territory": case.person.residence,
        "state_tax_cents": primary.value("state_net_tax_liability"),
        "regional_tax_cents": primary.value("regional_net_tax_liability"),
        "total_tax_cents": total,
        "terms": _terms(primary), "citations": LEGAL_CITATIONS,
        "box_traceability": _box_traceability(primary),
        "filing_options": comparison,
        "coverage": _coverage(case.person.residence),
        "validado_aeat": False,
    }


def optimize_profile(payload: dict[str, Any]) -> dict[str, Any]:
    case = _case(payload)
    liquidity = _integer(payload, "liquidity")
    backend_name, _ = _backend()
    names = payload.get("enabled_levers", ["pension_plan_contribution"])
    if not isinstance(names, list) or any(not isinstance(name, str) for name in names):
        raise ValueError("enabled_levers debe ser una lista de nombres de palancas")
    unknown = set(names) - set(particulares_optimizer.SUPPORTED_LEVERS)
    if unknown:
        raise ValueError("palancas desconocidas: " + ", ".join(sorted(unknown)))
    result = particulares_optimizer.optimize_particular(
        case, liquidity_cents=liquidity * EURO,
        enabled_levers=tuple(names), backend=backend_name,
    )
    verified = isinstance(result.outcome, solver.VerifiedRecommendation)
    baseline = result.baseline_by_tax_cents
    optimum = result.optimum_by_tax_cents
    return {
        "backend": backend_name,
        "verified_recommendation": verified,
        "baseline_cents": sum(baseline.values()) if baseline is not None else None,
        "optimum_cents": sum(optimum.values()) if optimum is not None else None,
        "saving_cents": result.saving_cents,
        "cash_cost_cents": result.cash_cost_cents,
        "levers": list(result.active_levers),
        "requested_levers": names,
        "box_traceability": [
            {"box": "0570", "label": "Cuota líquida estatal incrementada",
             "baseline_cents": baseline.get(particulares_optimizer.tb.Tax.IRPF_ESTATAL),
             "optimum_cents": optimum.get(particulares_optimizer.tb.Tax.IRPF_ESTATAL)}
            if baseline is not None and optimum is not None else
            {"box": "0570", "label": "Cuota líquida estatal incrementada", "baseline_cents": None, "optimum_cents": None},
            {"box": "0571", "label": "Cuota líquida autonómica incrementada",
             "baseline_cents": baseline.get(particulares_optimizer.tb.Tax.IRPF_AUTONOMICO),
             "optimum_cents": optimum.get(particulares_optimizer.tb.Tax.IRPF_AUTONOMICO)}
            if baseline is not None and optimum is not None else
            {"box": "0571", "label": "Cuota líquida autonómica incrementada", "baseline_cents": None, "optimum_cents": None},
        ],
        "citations": list(result.legal_citations),
        "validado_aeat": False,
        "validation_notice": (
            "Simulación de laboratorio: validado_aeat = 0. No constituye validación oficial ni asesoramiento fiscal."
        ),
        "outcome_codes": list(getattr(result.outcome, "codes", ())),
    }


class Handler(BaseHTTPRequestHandler):
    server_version = "QuodParticulares/0.1"

    def _json(self, status: int, value: Any) -> None:
        data = json.dumps(value, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path == "/":
            data = INDEX.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        elif path == "/api/territories":
            self._json(200, {"territories": territories(), "out_of_scope": ["territorios forales"]})
        elif path == "/api/health":
            validated = _coverage_validated()
            self._json(200, {"status": "ok", "territories": territories(), "validado_aeat": False,
                             "validado_aeat_count": len(validated), "validado_aeat_modules": validated,
                             "solve_in_production_blocked": True})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        routes = {"/api/evaluate": evaluate_profile, "/api/optimize": optimize_profile,
                  "/api/compare-filing": compare_filing, "/api/import-modelo100": import_modelo100,
                  "/api/review-past-return": review_return, "/api/historical-irpf": historical_irpf,
                  "/api/review-past-returns": review_returns,
                  "/api/autonomos": autonomos, "/api/iva303": iva303, "/api/socios-sl": socios_sl,
                  "/api/patrimonio": patrimonio, "/api/donaciones": donaciones}
        if path not in routes:
            self._json(404, {"error": "ruta no encontrada"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 64_000:
                raise ValueError("cuerpo JSON vacío o demasiado grande")
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError("el cuerpo debe ser un objeto JSON")
            self._json(200, routes[path](payload))
        except (ValueError, TypeError, json.JSONDecodeError) as exc:
            self._json(400, {"error": str(exc)})
        except Exception as exc:  # el error se devuelve sin ocultar el mensaje de interfaz
            self._json(422, {"error": str(exc)})

    def log_message(self, fmt: str, *args: object) -> None:
        return


def make_server(host: str = "127.0.0.1", port: int = 8765) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), Handler)


def main() -> None:
    parser = argparse.ArgumentParser(description="Interfaz web local de Quod para particulares")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = make_server(args.host, args.port)
    print(f"Quod disponible en http://{args.host}:{server.server_port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
