"""Transporte HTTP de IRPF. El motor y el cortafuegos son los de CLI y MCP."""

import secrets
import shutil
import tempfile
from contextlib import contextmanager
from dataclasses import asdict
from datetime import date
from pathlib import Path
from typing import Annotated

from pydantic import BaseModel
from fastapi import APIRouter, Body, HTTPException, Path as PathParam, Request

import foral_irpf
import justification_report
import mcp_server
import particulares_optimizer_2025
import rectification_auditor
import vertical_catala
import vertical_facts as facts
import vertical_irpf
from vertical_irpf_2025 import evaluate_irpf_2025

from . import schemas_irpf as s

router = APIRouter(prefix="/irpf", tags=["IRPF"])
SESSIONS = "/2025/sesiones"
# Muestra de módulos para descubrir el alcance. Una traza depende de los hechos.
REFERENCE_MODULES = {
    "/v1/irpf/2025/liquidar": ("State_gross_tax_2025", "Real_estate_income_2025",
                               "Imputed_income_2025", "Filing_obligation_and_modelo100_2025"),
    "/v1/irpf/2025/optimizar": particulares_optimizer_2025.VALIDATED_MODULES,
    "/v1/irpf/2026/liquidar": ("State_gross_tax", "Filing_obligation_and_modelo100"),
    "/v1/irpf/foral/liquidar": ("Navarre_tax_liability", "Bizkaia_settlement", "Alava_settlement"),
    "/v1/irpf/rectificativas/auditar": ("Lgt_prescription_periods", "Lgt_prescription_computation"),
    **{f"/v1/irpf{SESSIONS}/{{session_id}}/{operation}": ("Employment_net_2025", "Filing_obligation_and_modelo100_2025")
       for operation in ("confirmar", "calcular", "xml", "justificante")},
}
SessionId = Annotated[str, PathParam(description="Identificador opaco del borrador local (art. 106.1 LGT).")]


@contextmanager
def _operation():
    try:
        yield
    except mcp_server.Rejection as exc:
        code = exc.payload["codigo"]
        status = 409 if code in {"datos_bloqueados", "confirmacion_requerida"} else 422
        raise HTTPException(status, exc.payload) from None
    except foral_irpf.UnsupportedForalTerritory as exc:
        raise HTTPException(501, str(exc)) from None
    except (ValueError, vertical_irpf.FactsIncomplete):
        raise HTTPException(422, "Datos incompatibles con el perfil o formato solicitado") from None
    except OSError:
        raise HTTPException(422, "No se ha podido leer o escribir el archivo local") from None


@router.post(SESSIONS + "/leer", summary="Verificar documentos y propuestas sin liquidar",
             description=f"{s.WORK_ROOT_DESCRIPTION}\n\n`declarante` · {s.DECLARANTE_DESCRIPTION}")
def read(request: Request, body: s.ReadSession) -> s.Draft:
    state = request.app.state
    args = body.model_dump(mode="json", exclude_none=True)
    proposals = args.pop("propuestas", None)
    with _operation(), state.session_lock:
        session, _ = mcp_server.read_session(state.work_root, args, proposals=proposals)
        sid = secrets.token_urlsafe(24)
        summary = session.summary()
        state.mcp.sessions[sid] = session
        return {"session_id": sid, "ejercicio": 2025, "ccaa": session.case.region, **summary}


@contextmanager
def _session(request, session_id):
    # La revisión revoca el paquete anterior. No intercalar una exportación con ese cambio.
    state = request.app.state
    with _operation(), state.session_lock:
        session = state.mcp.sessions.get(session_id)
        if session is None:
            raise HTTPException(404, "Sesión inexistente")
        yield session


@router.post(SESSIONS + "/{session_id}/confirmar", response_model_exclude_none=True,
             responses={409: {"description": "Dudas pendientes o datos bloqueados."}},
             summary="Resolver dudas, revisar efectos y confirmar expresamente")
def confirm(request: Request, session_id: SessionId, body: s.Confirm) -> s.Confirmation:
    args = body.model_dump()
    args["respuestas"] = {key: "no_lo_se" if value.casefold() == "no lo sé" else value
                          for key, value in body.respuestas.items()}
    with _session(request, session_id) as session:
        return session.confirm(args)


@router.post(SESSIONS + "/{session_id}/calcular", summary="Liquidar el expediente confirmado y comparar palancas")
def calculate(request: Request, session_id: SessionId, body: s.Confirmed) -> s.Calculation:
    with _session(request, session_id) as session:
        return session.deliver("calcular_y_optimizar", body.model_dump(), request.app.state.work_root)


@router.post(SESSIONS + "/{session_id}/xml", summary="Guardar Modelo 100 validado contra Renta2025.xsd sin presentar")
def export(request: Request, session_id: SessionId, body: s.Confirmed) -> s.XmlFile:
    with _session(request, session_id) as session:
        return session.deliver("generar_xml", body.model_dump(), request.app.state.work_root)


@router.post(SESSIONS + "/{session_id}/justificante", summary="Guardar LaTeX, Markdown y PDF del paquete confirmado")
def report(request: Request, session_id: SessionId, body: s.Report) -> s.ReportFiles:
    root = request.app.state.work_root
    with _session(request, session_id) as session:
        if not (session.package and session.token and body.confirmation_token.isascii()
                and secrets.compare_digest(body.confirmation_token, session.token)):
            raise mcp_server.Rejection("confirmacion_requerida", "Se requiere la confirmación vigente.")
        directory = Path(tempfile.mkdtemp(dir=root, prefix="justificante-"))
        try:
            result = justification_report.generate_justification_report(
                session.package, directory, generated_on=body.generated_on, confirmed=True)
            return {"archivos": {path.suffix[1:]: str(path.relative_to(root))
                                 for path in (result.tex_path, result.md_path, result.pdf_path)},
                    "pdf_engine": result.pdf_engine, "package_sha256": result.package_sha256,
                    "coverage_state": result.coverage_state}
        except Exception:
            shutil.rmtree(directory, ignore_errors=True)
            raise


@router.post("/2025/liquidar", summary="IRPF 2025 de Madrid o Galicia, casillas Catala en céntimos")
def settle_2025(body: s.Irpf2025) -> dict[str, int | str]:
    with _operation():
        return evaluate_irpf_2025(body.model_dump(exclude_none=True), backend="python")


@router.post("/2025/optimizar", summary="Evaluar opciones verificables de trabajo y ahorro en Madrid o Galicia")
def optimize(body: s.Optimize2025) -> s.Recommendation | s.NoRecommendation:
    with _operation():
        result = particulares_optimizer_2025.optimize_irpf_2025_full_chain_in_production(
            body.model_dump(exclude={"levers"}), levers=body.levers, backend="python")
        if not result.ok:
            return {"ok": False, "codes": result.codes, "messages": result.messages}
        return {"ok": True, "actions": [asdict(action) for action in result.actions], "saving_cents": result.saving_cents,
                "cash_cost_cents": result.cash_cost_cents, "baseline_total_cents": result.baseline_total_cents,
                "candidate_total_cents": result.candidate_total_cents, "verification": result.verification.ok,
                "report": result.report}


class Assessment2026(BaseModel):
    region: str
    resultado_centimos: int | None
    values: dict[str, vertical_catala.ScopeRun]
    notes: list[str]


@router.post("/2026/liquidar", summary="IRPF 2026 de asalariado en las 15 comunidades de régimen común")
def settle_2026(body: s.Irpf2026) -> Assessment2026:
    end = date(2026, 12, 31)
    # Nómina anual exigible en el ejercicio, sin operación societaria.
    case = facts.Case(
        exercise=2026, accrual_date=end,
        person=facts.Person("titular", body.birth_date, body.region, "declarada", 2026),
        company=facts.Company("pagador", False, "comun", None),
        compensation=facts.Compensation("laboral", "trabajo", None, True, end, end, end,
                                        body.gross_employment_cents, body.withholdings_cents,
                                        body.social_security_cents),
        movable_capital_income_cents=body.savings_income_cents,
        prevision_social_reduction_cents=body.prevision_social_reduction_cents,
        donations_to_foundations_cents=body.donations_to_foundations_cents,
        filing_mode=body.filing_mode, family_unit_modality=body.family_unit_modality,
        lives_with_parent_of_a_member_child=body.lives_with_parent_of_a_member_child,
        disability_level=body.disability_level,
        disability_requires_assistance_or_reduced_mobility=body.disability_requires_assistance_or_reduced_mobility,
        imputed_estate_is_urban=body.imputed_estate_is_urban,
        imputed_estate_is_habitual_dwelling=body.imputed_estate_is_habitual_dwelling,
        imputed_estate_cadastral_value_cents=body.imputed_estate_cadastral_value_cents,
        imputed_estate_cadastral_value_notified=body.imputed_estate_cadastral_value_notified,
        imputed_estate_days=body.imputed_estate_days,
        imputed_estate_periods_since_collective_valuation_in_force=body.imputed_estate_periods_since_collective_valuation_in_force,
        descendants=tuple(facts.DescendantFacts(**row.model_dump()) for row in body.descendants),
        ascendants=tuple(facts.AscendantFacts(**row.model_dump()) for row in body.ascendants),
    )
    with _operation():
        assessment = vertical_irpf.assess_with_savings(
            case, vertical_catala, savings_withholding_cents=body.savings_withholding_cents,
            custody_expenses_cents=body.custody_expenses_cents, dividend_cents=body.dividend_cents)
        return {"region": body.region, "resultado_centimos": assessment.value("modelo100_self_assessment_result"),
                "values": assessment.values, "notes": assessment.notes}


@router.post("/foral/liquidar", summary="IRPF foral individual 2026",
             responses={501: {"description": "Gipuzkoa carece de cadena conectada en foral_irpf."}})
def settle_foral(body: Annotated[s.Navarra | s.Bizkaia | s.Alava | s.Gipuzkoa, Body(discriminator="territory")]
                 ) -> foral_irpf.ForalIrpfResult:
    data = body.model_dump(exclude={"territory"})
    with _operation():
        if isinstance(body, s.Navarra):
            data["descendants"] = tuple(foral_irpf.NavarraDescendant(**row) for row in data["descendants"])
            case = foral_irpf.NavarraIrpfFacts(**data)
        elif isinstance(body, s.Alava):
            case = foral_irpf.AlavaIrpfFacts(**data)
        elif isinstance(body, s.Bizkaia):
            case = foral_irpf.BizkaiaIrpfFacts(**data)
        else:
            raise foral_irpf.UnsupportedForalTerritory("IRPF foral 2026 no disponible para SS (Gipuzkoa)")
        return foral_irpf.assess_foral_irpf(body.territory, case)


@router.post("/rectificativas/auditar", summary="Revisar declaraciones de 2022 a 2025 a fecha fija")
def audit(body: s.Audit) -> rectification_auditor.RectificationReport:
    with _operation():
        returns = [rectification_auditor.HistoricalReturnInput(**row.model_dump(exclude_none=True))
                   for row in body.returns]
        return rectification_auditor.audit_historical_returns(returns, as_of_date=body.as_of_date)
