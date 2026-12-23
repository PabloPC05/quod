"""API local para la interfaz de particulares de Quod (solo biblioteca estándar)."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine"))

import bridge  # noqa: E402
import irpf_ccaa  # noqa: E402
import particulares_optimizer  # noqa: E402
import solver  # noqa: E402
import vertical_coverage  # noqa: E402
import vertical_facts as facts  # noqa: E402
import vertical_irpf  # noqa: E402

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
        raise ValueError("territorio no soportado; elija una de las 13 comunidades disponibles")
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


def _backend() -> tuple[str, Any]:
    try:
        bridge.ensure("lirpf_2026")
        bridge.ensure("ccaa_2026")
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
        "filing_options": comparison,
        "coverage": _coverage(case.person.residence),
        "validado_aeat": False,
    }


def optimize_profile(payload: dict[str, Any]) -> dict[str, Any]:
    case = _case(payload)
    liquidity = _integer(payload, "liquidity")
    backend_name, _ = _backend()
    result = particulares_optimizer.optimize_particular(
        case, liquidity_cents=liquidity * EURO,
        enabled_levers=("pension_plan_contribution",), backend=backend_name,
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
            self._json(200, {"territories": territories(), "out_of_scope": ["territorios forales", "La Rioja", "Illes Balears"]})
        else:
            self._json(404, {"error": "ruta no encontrada"})

    def do_POST(self) -> None:  # noqa: N802
        path = urlparse(self.path).path
        if path not in ("/api/evaluate", "/api/optimize"):
            self._json(404, {"error": "ruta no encontrada"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0 or length > 64_000:
                raise ValueError("cuerpo JSON vacío o demasiado grande")
            payload = json.loads(self.rfile.read(length))
            if not isinstance(payload, dict):
                raise ValueError("el cuerpo debe ser un objeto JSON")
            self._json(200, evaluate_profile(payload) if path.endswith("evaluate") else optimize_profile(payload))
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
