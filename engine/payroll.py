"""Nómina ordinaria mensual de 2026, Modelo 111 y comunicaciones iniciales CRA."""

from __future__ import annotations

import os
import re
from datetime import datetime
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

if __package__:
    from . import modelos_otros_export as export
else:
    import modelos_otros_export as export

import vertical_catala as vc

LGSS = "lgss_2026"
LIRPF = "lirpf_2026"
BASE = "Ss_general_regime_contribution_base"
QUOTA = "Ss_contribution_quota"

# Orden PJC/297/2026, arts. 1-4, 16, 17 y 33. Modalidad mensual exclusivamente.
MINIMUM_CC = {1: 198_930, 2: 164_970, 3: 143_520}
MINIMUM_AT_EP = 142_440
MAXIMUM_BASE = 510_120
# Límite inferior, amplitud, tipos empresa/trabajador en puntos básicos.
SOLIDARITY = (
    (0, MAXIMUM_BASE, 0, 0),
    (MAXIMUM_BASE, 51_012, 96, 19),
    (561_132, 204_048, 104, 21),
    (765_180, None, 122, 24),
)

Cents = Annotated[int, Field(ge=0)]
Bps = Annotated[int, Field(ge=0, le=10_000)]
Period = Annotated[str, Field(pattern=r"^2026(0[1-9]|1[0-2])$")]
Naf = Annotated[str, Field(pattern=r"^(0[1-9]|[1-4][0-9]|5[0-6])[0-9]{10}$")]
Ccc = Annotated[str, Field(pattern=r"^(0[1-9]|[1-4][0-9]|5[0-6])[0-9]{9}$")]


class StrictModel(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")


class WithholdingEstimate(StrictModel):
    """Datos anuales ya determinados por el pagador para los arts. 81 a 86 RIRPF."""

    total_remuneration_cents: int = Field(gt=0)
    withholding_rate_base_cents: Cents
    personal_and_family_allowance_for_withholding_rate_cents: Cents
    taxpayer_situation: Literal[
        "SingleWidowedDivorcedOrLegallySeparated", "SpouseIncomeUpTo1500Euros", "OtherSituations"
    ] = "OtherSituations"
    descendants_entitled_to_allowance: int = Field(default=0, ge=0)
    contract_under_one_year: bool = False


class PayrollInput(StrictModel):
    base_salary_cents: int = Field(gt=0)
    supplements_cents: Cents = 0
    annual_extra_pay_cents: Cents = 0
    prorated_extra_pay: bool = False
    extra_pay_paid_cents: Cents = 0
    contribution_group: int = Field(ge=1, le=11)
    contract_type: Literal["indefinido", "temporal"]
    professional_rate_bps: int = Field(gt=0, le=10_000, description="Prima AT/EP aplicable, en pb.")
    irpf_rate_bps: Bps | None = None
    irpf_estimate: WithholdingEstimate | None = None
    employee_naf: Naf | None = None
    period_yyyymm: Period | None = None

    @model_validator(mode="after")
    def consistent(self):
        if self.prorated_extra_pay and self.extra_pay_paid_cents:
            raise ValueError("No acumular pago separado y prorrata mensual")
        if self.extra_pay_paid_cents > self.annual_extra_pay_cents:
            raise ValueError("El pago separado supera las extras del año")
        estimate = self.irpf_estimate
        if (self.irpf_rate_bps is None) == (estimate is None):
            raise ValueError("Indique un tipo de IRPF o una estimación anual")
        if estimate:
            if estimate.withholding_rate_base_cents > estimate.total_remuneration_cents:
                raise ValueError("La base de retención supera la remuneración anual")
            if estimate.contract_under_one_year and self.contract_type != "temporal":
                raise ValueError("Contrato indefinido incompatible con duración inferior al año")
        return self


def _rate(bps: int):
    return vc.decimal(f"{bps}/10000")


def _scale(package, amount, brackets):
    module = vc.module("Fiscal_math", package)
    rows = [module.ScaleBracket(
        bracket_floor=vc.money(floor), bracket_width=vc.option(None if width is None else vc.money(width)),
        applicable_rate=_rate(rate),
    ) for floor, width, rate in brackets]
    result = vc.run("Fiscal_math", "ProgressiveScale", package,
                    base_amount=amount, scale_brackets=vc.array(rows))
    return int(result.scale_gross_tax)


def _estimated_rate(annual: WithholdingEstimate) -> int:
    module = vc.module("Withholdings", LIRPF)
    # El art. 81.3 excluye del límite a los contratos con tipo mínimo.
    if annual.contract_under_one_year:
        kind = "ContractUnderOneYearOrArtisticSpecialRelation"
        limit = vc.option(None)
    else:
        kind = "NoMinimumRate"
        limit = vc.run(
            "Withholdings", "WithholdingExclusionLimit", LIRPF,
            taxpayer_situation=vc.enum(module.WithholdingExclusionSituation, annual.taxpayer_situation),
            descendants_entitled_to_allowance=vc.integer(annual.descendants_entitled_to_allowance),
            recipient_receives_public_pension=vc.boolean(False),
            recipient_receives_unemployment_benefit=vc.boolean(False),
        ).exclusion_limit
    result = vc.run(
        "Withholdings", "EmploymentWithholdingRate", LIRPF,
        total_remuneration=vc.money(annual.total_remuneration_cents),
        withholding_rate_base=vc.money(annual.withholding_rate_base_cents),
        personal_and_family_allowance_for_withholding_rate=vc.money(
            annual.personal_and_family_allowance_for_withholding_rate_cents),
        judicial_food_annuities_for_children=vc.money(0),
        children_entitled_to_descendants_allowance=vc.boolean(annual.descendants_entitled_to_allowance > 0),
        housing_investment_deduction_communicated=vc.boolean(False),
        employment_relation_kind=vc.enum(module.MinimumWithholdingRateCase, kind),
        income_obtained_in_ceuta_or_melilla_with_deduction=vc.boolean(False),
        penitentiary_institution_income=vc.boolean(False),
        special_employment_relation_with_disability=vc.boolean(False),
        withholding_exclusion_limit=limit,
    )
    return int(result.withholding_rate * 10_000)


def _computable(regular: int, annual_extra: int):
    return vc.run(
        BASE, "SsGeneralRegimeComputableRemuneration", LGSS,
        entitled_monthly_remuneration=vc.money(regular),
        actually_received_monthly_remuneration=vc.money(regular),
        non_monthly_remunerations=vc.array([vc.money(annual_extra)]),
        excluded_remunerations=vc.array([]),
    ).monthly_computable_remuneration


def _base(computable, minimum: int):
    floor = vc.run(
        BASE, "SsGeneralRegimeMinimumContributionBase", LGSS,
        minimum_interprofessional_wage=vc.money(122_100),  # RD 126/2026, art. 1
        minimum_base_fixed_by_the_budget_law=vc.option(vc.money(minimum)),
    )
    return vc.run(
        BASE, "SsGeneralRegimeContributionBase", LGSS,
        monthly_computable_remuneration=computable,
        minimum_contribution_base=floor.minimum_contribution_base,
        maximum_contribution_base=vc.money(MAXIMUM_BASE),
    )


def _contributions(data, common, professional, computable):
    module = vc.module(QUOTA, LGSS)
    unemployment = (550, 155) if data.contract_type == "indefinido" else (670, 160)
    # El enum carece de MEI. Se aplica como segundo tipo independiente sobre la base de CC.
    rates = (
        ("common", "CommonContingencies", 2360, 470),
        ("mei", "CommonContingencies", 75, 15),
        ("professional", "ProfessionalContingencies", data.professional_rate_bps, 0),
        ("unemployment", "Unemployment", *unemployment),
        ("fogasa", "WageGuaranteeFund", 20, 0),
        ("vocational_training", "VocationalTraining", 60, 10),
    )
    employer, employee = {}, {}
    for key, contingency, company_bps, worker_bps in rates:
        uses_professional = contingency != "CommonContingencies"
        rate = module.SsContingencyRate(
            contingency=vc.enum(module.SsSocialSecurityContingency, contingency),
            employer_rate=_rate(company_bps), employee_rate=_rate(worker_bps),
            applies_to_overtime_remuneration=vc.boolean(uses_professional),
        )
        result = vc.run(
            QUOTA, "SsGeneralRegimeContributionQuota", LGSS,
            contribution_base=(professional if uses_professional else common).contribution_base,
            overtime_remuneration=vc.money(0), contingency_rates=vc.array([rate]),
        )
        employer[key] = int(result.employer_contribution)
        employee[key] = int(result.employee_contribution)
    # Escalas sobre la remuneración sin topar, en el mismo paquete de Catala.
    for amounts, column in ((employer, 2), (employee, 3)):
        amounts["solidarity"] = _scale(
            LGSS, computable, [(row[0], row[1], row[column]) for row in SOLIDARITY]
        )
    return employer, employee


def calculate_monthly_payroll(**inputs) -> dict:
    """Acepta los campos de PayrollInput. Todo importe se expresa en céntimos."""
    data = PayrollInput(**inputs)
    with export._record_scopes() as calls:
        row = _calculate(data)
    return {**row, "trace": export._trace(calls)}


def _calculate(data: PayrollInput) -> dict:
    regular = data.base_salary_cents + data.supplements_cents
    computable = _computable(regular, data.annual_extra_pay_cents)
    # La prorrata es interna. Aislarla con la misma entrada anual sin salario ordinario.
    prorata = int(_computable(0, data.annual_extra_pay_cents))
    common = _base(computable, MINIMUM_CC.get(data.contribution_group, MINIMUM_AT_EP))
    professional = _base(computable, MINIMUM_AT_EP)
    employer, employee = _contributions(data, common, professional, computable)
    gross = regular + (prorata if data.prorated_extra_pay else data.extra_pay_paid_cents)
    rate = data.irpf_rate_bps
    if data.irpf_estimate:
        if gross > data.irpf_estimate.total_remuneration_cents:
            raise ValueError("Bruto mensual superior a la remuneración anual")
        rate = _estimated_rate(data.irpf_estimate)
    withholding = _scale(LIRPF, vc.money(gross), [(0, None, rate)])
    employer_total, employee_total = sum(employer.values()), sum(employee.values())
    return {
        "year": 2026, "unit": "EUR_cent",
        "irpf_rate_source": "estimated" if data.irpf_estimate else "provided",
        "professional_rate_bps": data.professional_rate_bps,
        "employee_naf": data.employee_naf, "period_yyyymm": data.period_yyyymm,
        "regular_pay_cents": regular, "prorated_extra_pay_cents": prorata,
        "gross_cents": gross, "common_base_cents": int(common.contribution_base),
        "professional_base_cents": int(professional.contribution_base),
        "employee_contributions_cents": employee, "employer_contributions_cents": employer,
        "employee_total_cents": employee_total, "employer_total_cents": employer_total,
        "irpf_rate_bps": rate, "withholding_cents": withholding,
        "net_cents": gross - employee_total - withholding,
        "employer_cost_cents": gross + employer_total,
    }


class _Payment(BaseModel):
    """Proyección de una nómina calculada, con identificación obligatoria para el lote."""

    model_config = ConfigDict(strict=True)
    employee_naf: Naf
    period_yyyymm: Period
    regular_pay_cents: int = Field(gt=0)
    prorated_extra_pay_cents: Cents
    gross_cents: int = Field(gt=0)
    withholding_cents: Cents


def _payments(payrolls):
    rows = [_Payment.model_validate(item) for item in payrolls]
    if not rows:
        raise ValueError("Lote vacío")
    if len({(r.employee_naf, r.period_yyyymm) for r in rows}) != len(rows):
        raise ValueError("Nómina duplicada para un mismo NAF y mes")
    return rows


def aggregate_model_111(payrolls) -> dict:
    """Rendimientos dinerarios del trabajo de un solo pagador, sin complementaria."""
    rows = _payments(payrolls)
    quarters = {(int(r.period_yyyymm[-2:]) - 1) // 3 + 1 for r in rows}
    if len(quarters) != 1:
        raise ValueError("El lote abarca varios trimestres")
    withheld = sum(r.withholding_cents for r in rows)
    return {
        "year": 2026, "quarter": quarters.pop(), "unit": "EUR_cent",
        "periods": sorted({r.period_yyyymm for r in rows}),
        "boxes": {"01": len({r.employee_naf for r in rows}), "02": sum(r.gross_cents for r in rows),
                  "03": withheld, "28": withheld, "29": 0, "30": withheld},
    }


class CraWorker(StrictModel):
    employee_naf: Naf
    concepts: dict[Literal["0001", "0004"], Annotated[int, Field(gt=0, le=999_999_999)]] = Field(min_length=1)


class CraDraft(StrictModel):
    company_ccc: Ccc
    period_yyyymm: Period
    workers: list[CraWorker] = Field(min_length=1)

    @model_validator(mode="after")
    def unique_workers(self):
        if len({w.employee_naf for w in self.workers}) != len(self.workers):
            raise ValueError("NAF duplicado en CRA")
        return self


def build_cra_siltra_draft(company_ccc: str, period_yyyymm: str, payrolls) -> dict:
    """Comunicación inicial, régimen 0111, conceptos incluidos en base. Sin E/S."""
    rows = _payments(payrolls)
    if any(row.period_yyyymm != period_yyyymm for row in rows):
        raise ValueError("El CRA debe corresponder a un único mes de liquidación")
    workers = []
    for row in sorted(rows, key=lambda r: r.employee_naf):
        concepts = {"0001": row.regular_pay_cents}
        if row.prorated_extra_pay_cents:
            concepts["0004"] = row.prorated_extra_pay_cents
        workers.append(CraWorker(employee_naf=row.employee_naf, concepts=concepts))
    return CraDraft(company_ccc=company_ccc, period_yyyymm=period_yyyymm, workers=workers).model_dump()


def calculate_payroll_batch(company_ccc: str, payrolls: list[PayrollInput]) -> dict:
    """Traza conjunta del lote. La matriz y las huellas se leen una vez por petición."""
    with export._record_scopes() as calls:
        rows = [_calculate(item) for item in payrolls]
    summary = aggregate_model_111(rows)
    drafts = [
        build_cra_siltra_draft(company_ccc, month, [r for r in rows if r["period_yyyymm"] == month])
        for month in summary["periods"]
    ]
    return {"model_111": summary, "cra_siltra": drafts, "trace": export._trace(calls)}


def write_cra_siltra_draft(path: Path, draft: dict, *, red_authorization: str,
                           process_version: str, confirmed: bool = False) -> None:
    """Fichero CRA 1.2 para validación por el autorizado RED. Nunca sobrescribe ni envía."""
    if confirmed is not True:
        raise PermissionError("La escritura del CRA requiere confirmación expresa")
    if not re.fullmatch(r"[A-Z0-9]{1,8}\.CRA", path.name):
        raise ValueError("Nombre de fichero CRA inválido")
    if not re.fullmatch(r"[0-9]{8}", red_authorization) or not re.fullmatch(r"WS[0-9]{3}", process_version):
        raise ValueError("Autorización RED o versión de proceso inválida")
    cra = CraDraft.model_validate(draft)
    # TGSS, mensaje CRA 1.2, págs. 3-4. Campos numéricos sin uso a ceros.
    stamp = datetime.now().strftime("%Y%m%d%H%M")
    lines = [
        f"ETICRA12{process_version}{red_authorization}        {stamp}{path.stem:<8}CRA  {'0' * 14}",
        f"DDE0111{cra.company_ccc}{cra.period_yyyymm}{'0' * 15}",
    ]
    for worker in cra.workers:
        lines.append(f"TRB{worker.employee_naf}")
        for code, cents in sorted(worker.concepts.items()):
            lines.append(f"CRE{code}I{cents:09d}")
    with NamedTemporaryFile(dir=path.parent) as stream:
        os.fchmod(stream.fileno(), 0o600)
        for line in lines:
            stream.write(f"{line:<70}\r\n".encode("ascii"))
        stream.flush()
        os.link(stream.name, path)
