"""Nóminas mensuales y agregación local. Ninguna ruta escribe ni transmite ficheros."""

from fastapi import APIRouter
from pydantic import Field

from engine import payroll

from .routes_empresa import _calculation
from .schemas_empresa import EmpresaTrace

router = APIRouter(prefix="/v1/nominas", tags=["Nóminas Régimen General y CRA/SILTRA"])


class MonthlyPayroll(payroll.StrictModel):
    year: int
    unit: str
    irpf_rate_source: str
    professional_rate_bps: payroll.Bps
    employee_naf: payroll.Naf | None
    period_yyyymm: payroll.Period | None
    regular_pay_cents: int
    prorated_extra_pay_cents: int
    gross_cents: int
    common_base_cents: int
    professional_base_cents: int
    employee_contributions_cents: dict[str, int]
    employer_contributions_cents: dict[str, int]
    employee_total_cents: int
    employer_total_cents: int
    irpf_rate_bps: payroll.Bps
    withholding_cents: int
    net_cents: int
    employer_cost_cents: int
    trace: list[EmpresaTrace]


class IdentifiedPayroll(payroll.PayrollInput):
    employee_naf: payroll.Naf
    period_yyyymm: payroll.Period


class BatchRequest(payroll.StrictModel):
    company_ccc: payroll.Ccc
    payrolls: list[IdentifiedPayroll] = Field(min_length=1)


class Model111(payroll.StrictModel):
    year: int
    quarter: int
    unit: str
    periods: list[payroll.Period]
    boxes: dict[str, int]


class BatchResult(payroll.StrictModel):
    model_111: Model111
    cra_siltra: list[payroll.CraDraft]
    trace: list[EmpresaTrace]


@router.post("/calcular", response_model=MonthlyPayroll)
def calcular(request: payroll.PayrollInput):
    """Calcula una nómina de 2026, con importes en céntimos y evidencia de Catala."""
    with _calculation(payroll.LGSS):
        return payroll.calculate_monthly_payroll(**request.model_dump())


@router.post("/lote-trimestre", response_model=BatchResult)
def lote_trimestre(request: BatchRequest):
    """Calcula el lote, agrega los pagos del trimestre y separa los CRA por mes."""
    with _calculation(payroll.LGSS):
        return payroll.calculate_payroll_batch(request.company_ccc, request.payrolls)
