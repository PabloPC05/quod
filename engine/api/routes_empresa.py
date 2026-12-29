"""Adaptadores HTTP sin persistencia para los motores de empresa de 2026."""

from contextlib import contextmanager
from dataclasses import astuple
from datetime import date

from fastapi import APIRouter, HTTPException

# El exportador prepara las importaciones por nombre corto de las verticales.
from engine import modelos_otros_export as export
import vertical_autonomos as autonomos
import vertical_catala as vc
import vertical_facts as facts
import vertical_irpf
import vertical_ports as ports
import vertical_report
import vertical_socios_sl as socios
import vertical_total_burden

from . import schemas_empresa as schema

router = APIRouter(prefix="/v1", tags=["Empresa, Autónomos e IVA"])
_CLOSING = date(2026, 12, 31)


@contextmanager
def _calculation(*packages: str):
    """El runtime se carga bajo demanda para poder publicar OpenAPI sin un build local."""
    try:
        for package in ("lirpf_2026", *packages):
            vc.ensure(package)
        from catala_runtime import CatalaError

        try:
            yield
        except (ValueError, ports.PortIncoherent, vertical_irpf.FactsIncomplete) as exc:
            raise HTTPException(422, detail=str(exc)) from exc
        except CatalaError as exc:
            raise HTTPException(422, detail=f"Catala {type(exc).__name__}: {exc.message}") from exc
    except vc.BridgeUnavailable as exc:
        raise HTTPException(503, detail=str(exc)) from exc


@router.post("/iva/303/liquidar", response_model=schema.Iva303Response)
def liquidar_iva303(request: schema.Iva303Request):
    """Liquida el trimestre y permite obtener el mismo borrador parcial que la CLI."""
    data = request.model_dump(exclude_none=True, exclude={"confirmar_exportacion"})
    with _calculation("iva_2026"):
        draft = export.draft("iva303", data)
    return {**draft, "borrador": draft if request.confirmar_exportacion else None}


@router.post("/autonomos/130/liquidar", response_model=schema.Autonomos130Response)
def liquidar_autonomos130(request: schema.Autonomos130Request):
    """Calcula el rendimiento, la cotización RETA y el pago fraccionado de estimación directa."""
    with _calculation("lgss_2026", "iva_2026"):
        return export.draft("autonomos", request.model_dump(exclude_none=True))


def _case(request: schema.SociosSlRequest | schema.CargaTotalRequest, **extra) -> facts.Case:
    birth = date.fromisoformat(request.birth_date)
    if birth > _CLOSING:
        raise ValueError("Nacimiento posterior al ejercicio")
    return facts.Case(
        exercise=2026, accrual_date=_CLOSING,
        person=facts.Person("socio", birth, request.residence, "declarada por el solicitante", 2026),
        company=facts.Company("sl", True, "comun", request.net_turnover_previous_period_cents),
        **extra,
    )


@router.post("/sociedades/socios-sl/liquidar", response_model=schema.SociosSlResponse)
def liquidar_socios_sl(request: schema.SociosSlRequest):
    """Compara sueldos y dividendos con las tablas RETA 2026 en el laboratorio de socios."""
    with _calculation("lis_2026", "lsc_2026", "lgss_2026", "ccaa_2026"):
        case = socios.SocioSLCase(
            irpf_case=_case(request),
            **request.model_dump(exclude={"birth_date", "residence", "salary_grid_cents"}),
            reta_general_table=tuple(map(astuple, autonomos.OFFICIAL_RETA_2026_GENERAL_TABLE)),
            reta_reduced_table=tuple(map(astuple, autonomos.OFFICIAL_RETA_2026_REDUCED_TABLE)),
            general_regime_minimum_base_cents=autonomos.AutonomousCase.general_regime_minimum_base_cents,
            reta_contingency_rates=tuple(map(astuple, autonomos.OFFICIAL_RETA_2026_RATES)),
        )
        with export._record_scopes() as calls:
            result = socios.optimize_salary_vs_dividend(case, request.salary_grid_cents)

    # La vertical usa el reparto total en la caja del socio y no aplica siempre el
    # veto de I+D. Nunca publicar como óptimo un resultado afectado por esos límites.
    rows = []
    warning = result.warning
    for original in result.rows:
        row = dict(original)
        if not row["lsc_distribution_permitted"]:
            row["lsc_blocked"] = True
        if row["partner_dividend"] != row["dividend_cents"] or not row["lsc_distribution_permitted"]:
            row["partner_net_cash_cents"] = None
        rows.append(row)
    comparable = all(row["partner_net_cash_cents"] is not None for row in rows)
    if not comparable:
        warning += " Sin óptimo por reparto parcial al socio o restricción de reservas de I+D."
    return {
        "rows": rows, "warning": warning, "trace": export._trace(calls),
        "optimum_salary_cents": result.optimum_salary_cents if comparable else None,
        "optimum_net_cash_cents": result.optimum_net_cash_cents if comparable else None,
    }


def _instalment(request: schema.LisInstalmentRequest) -> dict:
    module = "Lis_instalment_payment"
    package = "lis_2026"
    obligation = vc.run(
        module, "LisInstalmentPaymentObligation", package,
        entity_under_article_29_4_or_5=vc.boolean(request.entity_under_article_29_4_or_5),
        net_turnover_previous_twelve_months=vc.money(request.net_turnover_previous_twelve_months_cents),
        period_instalment_option_exercised=vc.boolean(request.period_instalment_option_exercised),
    )
    required = obligation.instalment_payment_required.value
    current = obligation.period_instalment_modality_applies.value
    result = {
        "instalment_payment_required": required,
        "period_instalment_modality_compulsory": obligation.period_instalment_modality_compulsory.value,
        "period_instalment_modality_applies": current,
        "instalment_payment_amount_cents": None,
        "boxes": {},
    }
    inputs = request.model_dump(exclude_none=True, exclude={
        "entity_under_article_29_4_or_5", "net_turnover_previous_twelve_months_cents",
        "period_instalment_option_exercised",
    })
    if not required:
        if inputs:
            raise ValueError("Entidad excluida del art. 40.1 LIS con datos de pago")
        return result

    # Mismo perímetro que vertical_ports._lis_payments, sin recrear la fórmula del pago.
    if current and request.net_turnover_previous_twelve_months_cents >= 1_000_000_000:
        raise ValueError("La DA 14.ª LIS queda fuera del módulo ordinario del modelo 202")
    scope = "LisPeriodInstalmentPayment" if current else "LisPriorPeriodInstalmentPayment"
    args = {
        key.removesuffix("_cents"): vc.decimal(value) if key == "applicable_tax_rate" else vc.money(value)
        for key, value in inputs.items()
    }
    try:
        payment = vc.run(module, scope, package, **args)
    except vc.ScopeError as exc:
        raise ValueError(f"Datos incompatibles con la modalidad del modelo 202. {exc}") from exc
    amount = int(payment.instalment_payment_amount)
    result["instalment_payment_amount_cents"] = amount
    if current:
        # La casilla 18 es la salida del mismo scope antes de minoraciones.
        gross = vc.run(
            module, scope, package,
            partial_period_taxable_base=args["partial_period_taxable_base"],
            applicable_tax_rate=args["applicable_tax_rate"], period_bonuses=vc.money(0),
            withholdings_and_payments_on_account=vc.money(0), prior_instalments_of_the_period=vc.money(0),
        )
        result["boxes"] = {"18": int(gross.instalment_payment_amount), "32": amount, "34": amount}
    else:
        # La base de la 01 es interna a Catala, no se reconstruye desde la 03.
        result["boxes"] = {"03": amount}
    return result


@router.post("/sociedades/pago-fraccionado-202/liquidar", response_model=schema.LisInstalmentResponse)
def liquidar_pago_fraccionado_202(request: schema.LisInstalmentRequest):
    """Determina obligación y modalidad en Catala antes de exigir los datos de esa modalidad."""
    with _calculation("lis_2026"), export._record_scopes() as calls:
        result = _instalment(request)
    return {**result, "trace": export._trace(calls)}


@router.post("/carga-total/evaluar", response_model=schema.CargaTotalResponse)
def evaluar_carga_total(request: schema.CargaTotalRequest):
    """Desglosa la carga del socio y su SL sin convertir un subtotal en un total cerrado."""
    with _calculation("ccaa_2026", "lis_2026"):
        compensation = facts.Compensation(
            contract_kind="administrador" if request.is_director else "laboral",
            functions="administración" if request.is_director else "trabajo por cuenta ajena",
            exclusive=None, work_performed=True, accrual_date=_CLOSING,
            exigibility_date=_CLOSING, payment_date=_CLOSING,
            gross_cents=request.salary_cents, withholding_cents=request.withholding_cents,
            social_security_cents=request.social_security_cents,
        )
        company = ports.CompanyTaxFacts(
            tax_period_start_date=date(2026, 1, 1), tax_period_end_date=_CLOSING,
            positive_base_period_ordinal_as_new_entity=request.positive_base_period_ordinal,
            **request.model_dump(exclude={
                "birth_date", "residence", "salary_cents", "dividend_cents", "social_security_cents",
                "withholding_cents", "is_director", "positive_base_period_ordinal",
            }),
        )
        case = _case(request, compensation=compensation, company_tax_facts=company,
                     movable_capital_income_cents=request.dividend_cents)
        with export._record_scopes() as calls:
            report = vertical_report.build(case)
    return {
        "trace": export._trace(calls),
        "terms": [
            {"tax": term.tax, "actor": term.actor, "exercise": term.exercise,
             "state": term.state.value, "amount_cents": term.amount_cents,
             "reason": term.reason, "condition": term.condition}
            for term in report.terms
        ],
        "subtotal_cents": report.subtotal_cents(), "total_cents": report.total_or_none(),
        "recommendation_blockers": vertical_total_burden.recommendation_blockers(report),
    }
