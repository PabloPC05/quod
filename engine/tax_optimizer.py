"""Comparaciones experimentales de economías de opción, en céntimos de euro.

Se comparan incrementos de cuota líquida (sin retenciones), a normativa, edad y
rentas recurrentes constantes de 2026. Los calendarios son escenarios nominales
sin descuento, no liquidaciones de ejercicios futuros. Los importes de distintas
palancas no son aditivos. Nunca se ordenan cuotas incompletas como si fueran cero.

Perímetro personal: declaración individual, trabajo dinerario y capital mobiliario
sin gastos. Las condiciones indicadas en cada resultado se han de acreditar antes
de contratar. Ninguna alternativa autoriza recalificar un servicio ya prestado.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date
from fractions import Fraction
from functools import cache
from itertools import chain as concatenate
from types import FunctionType
from typing import Any, Literal

import vertical_catala as vc
import vertical_coverage as coverage
import vertical_irpf as irpf
import vertical_patrimonio_isd as wealth
import vertical_pazos as pazos
import vertical_ports as ports
import vertical_socios_sl as sl
from vertical_facts import Case, CollectionPlan, Compensation, ShareTransmission
from vertical_states import State

END = date(2026, 12, 31)
START = date(2026, 1, 1)
LIS = ("Lis_taxable_base", "Lis_tax_rate", "Lis_gross_tax", "Lis_net_tax")
YEARS = "Proyección nominal con normativa y perfil constantes de 2026. Revisar cada ejercicio."


@dataclass(frozen=True)
class Provenance:
    modules: tuple[tuple[str, str], ...]
    requirements: tuple[str, ...]
    gaps: tuple[str, ...] = ()

    @property
    def level(self) -> str:
        # Una simulación compuesta carece de contraste oficial propio.
        states = {state for _, state in self.modules}
        if not states or states - {"auditado", "validado_aeat"}:
            return "pendiente"
        return "auditado"


def _cents(**amounts: int) -> None:
    for name, value in amounts.items():
        if type(value) is not int or value < 0:
            raise ValueError(f"{name} debe ser un entero no negativo en céntimos")


def _amount(result: ports.PortResult) -> int:
    if result.state != State.DETERMINED or result.amount_cents is None:
        raise ValueError(result.reason or "cuota sin determinar")
    return result.amount_cents


def _company(facts: ports.CompanyTaxFacts) -> ports.PortResult:
    if (facts.tax_period_start_date, facts.tax_period_end_date) != (START, END):
        raise ValueError("se requiere un ejercicio social completo de 2026")
    return ports.CatalaCompanyTaxPort(facts).company_tax(ports.PortRequest("sl", 2026))


def _parts(total: int, n: int) -> tuple[int, ...]:
    q, remainder = divmod(total, n)
    return tuple(q + (i < remainder) for i in range(n))


def _validate(case: Case) -> None:
    if case.paid_work_under_sale_or_gift_label:
        raise ValueError("art. 16 LGT: se rechaza el encubrimiento de trabajo")
    if case.exercise != 2026 or case.person.exercise != 2026 or case.accrual_date != END:
        raise ValueError("se requiere un ejercicio completo de 2026")
    c = case.compensation
    if c:
        if (c.contract_kind not in ("laboral", "administrador") or not c.work_performed
                or c.exigibility_date is None or c.exigibility_date.year != case.exercise
                or c.gross_cents is None):
            raise ValueError("solo trabajo real con bruto y exigibilidad acreditados en 2026")
        _cents(gross=c.gross_cents, contributions=c.social_security_cents)
    _cents(movable=case.movable_capital_income_cents)
    if replace(case, compensation=None, movable_capital_income_cents=0, notes=()) != Case(
        case.exercise, case.accrual_date, case.person, case.company
    ):
        raise ValueError("el perfil base solo admite trabajo y capital mobiliario recurrentes")


def _value(a: irpf.Assessment, name: str) -> int:
    amount = a.value(name)
    if amount is None:
        raise ValueError(f"IRPF sin determinar: {name}")
    return amount


def _net(a: irpf.Assessment) -> int:
    return _value(a, "modelo100_total_net_tax_liability")


class _IncomeChain:
    """Adaptador local de entradas de vertical_irpf.assess.

    La vertical fija a cero las otras rentas del art. 20 y los dividendos, y
    solo recibe plusvalías de una venta íntegra. Inyectamos los hechos en los
    tres inputs Catala, nunca en sus salidas. Como assess no expone backend,
    se enlaza su misma función a un espacio de nombres privado por cálculo.
    Así no se modifica vc ni se comparte estado entre simulaciones concurrentes.
    """

    def __init__(self, case: Case):
        _validate(case)
        self.case = case
        self.entries = coverage.load()
        self.modules = {"Exemptions_and_accrual"}
        self.dividend = self.gain = 0
        self.assess = FunctionType(irpf.assess.__code__, {**vars(irpf), "vc": self})

    def __getattr__(self, name: str) -> Any:
        return getattr(vc, name)

    def run(self, module: str, scope: str, package: str, **inputs: Any) -> Any:
        self.modules.add(module)
        if scope == "EmploymentIncomeReduction":
            inputs["non_employment_income_excluding_exempt"] = vc.money(
                self.case.movable_capital_income_cents + self.dividend + self.gain)
        elif scope == "SavingsMovableCapital":
            inputs["profit_participation_income"] = vc.money(self.dividend)
        elif scope == "NetCapitalGainsAndLosses" and self.gain:
            if int(inputs["computed_capital_gain_or_loss"]):
                raise ValueError("dos imputaciones para la misma ganancia")
            inputs["computed_capital_gain_or_loss"] = vc.money(self.gain)
        return vc.run(module, scope, package, **inputs)

    def reading(self, module: str, scope: str, result: Any, output: str) -> vc.ScopeRun:
        # Una sola lectura de la matriz para toda la curva.
        self.modules.add(module)
        state = coverage.state_of(vc.relative_module_path(module), self.entries)
        return vc.ScopeRun(module, scope, output, int(getattr(result, output)), coverage_state=state or "")

    def evaluate(self, salary: int = 0, dividend: int = 0, reta: int = 0,
                 gain: int = 0, *, director: bool = True) -> irpf.Assessment:
        c = self.case.compensation
        if salary or reta:
            c = Compensation("administrador" if director else "laboral", "trabajo acreditado",
                             True, True, END, END, END,
                             salary + ((c.gross_cents or 0) if c else 0), 0,
                             reta + (c.social_security_cents if c else 0))
        self.dividend, self.gain = dividend, gain
        return self.assess(replace(self.case, compensation=c))

    def provenance(self, modules: tuple[str, ...], requirements: tuple[str, ...],
                   gaps: tuple[str, ...] = ()) -> Provenance:
        return _provenance(self.modules.union(modules), self.entries, requirements, gaps)


def _provenance(modules: set[str], entries: dict[str, coverage.CoverageEntry],
                requirements: tuple[str, ...], gaps: tuple[str, ...] = ()) -> Provenance:
    states = {}
    pending = set(modules)
    while pending:
        module = pending.pop()
        if module in states:
            continue
        path = vc.module_path(module)
        states[module] = coverage.state_of(vc.relative_module_path(module), entries) or "sin_cobertura"
        if path:
            for line in path.read_text().splitlines():
                if line.startswith("> Using "):
                    pending.add(line.split()[2])
    return Provenance(tuple(sorted(states.items())), requirements, gaps)


@dataclass(frozen=True)
class SalaryPlan:
    """Socio en RETA todo el año. El presupuesto es el bruto percibido por el socio.

    El beneficio es previo al sueldo y al IS. La SL declara agregado sin ajustes,
    sin BIN, sin deducciones ni tributación mínima. El coste fijo preexistente,
    si es deducible, ya figura en compensation.social_security_cents. En modo
    marginal se incluye la cuota base automáticamente (no aportarla otra vez).
    Los límites de mercado son los de los servicios realmente contratables.
    El patrimonio neto incluye el beneficio después de IS del escenario sin sueldo.
    No hay beneficios imputados directamente al patrimonio neto.
    """
    company: sl.SocioSLCase
    total_cents: int
    step_cents: int = 100_000
    reta: Literal["fixed", "marginal"] = "fixed"
    baseline_reta_work_cents: int = 0
    baseline_reta_dividends_cents: int = 0
    minimum_salary_cents: int = 0
    maximum_salary_cents: int | None = None


@dataclass(frozen=True)
class MixPoint:
    salary_cents: int
    dividend_cents: int
    years: int
    irpf_delta_cents: int
    company_tax_savings_cents: int
    reta_delta_cents: int
    net_joint_burden_cents: int
    blocked_reason: str = ""


@dataclass(frozen=True)
class MixCurve:
    scenario: Literal["S2", "S4"]
    imputed_years: tuple[int, ...]
    curve: tuple[MixPoint, ...]
    optimum: MixPoint | None
    savings_vs_all_dividend_cents: int | None
    savings_vs_all_salary_cents: int | None


@dataclass(frozen=True)
class SalaryResult:
    s2: MixCurve
    s4: MixCurve
    provenance: Provenance

    @property
    def optimum(self) -> MixPoint | None:
        return min((p for p in (self.s2.optimum, self.s4.optimum) if p),
                   key=lambda p: p.net_joint_burden_cents, default=None)

    @property
    def savings_vs_all_dividend_cents(self) -> int | None:
        return self._saving(self.s2.curve[0])

    @property
    def savings_vs_all_salary_cents(self) -> int | None:
        return self._saving(self.s2.curve[-1])

    def _saving(self, reference: MixPoint) -> int | None:
        best = self.optimum
        if best is None or reference.blocked_reason:
            return None
        return reference.net_joint_burden_cents - best.net_joint_burden_cents


def _curve(name: Literal["S2", "S4"], years: tuple[int, ...], rows: list[MixPoint]) -> MixCurve:
    best = min((p for p in rows if not p.blocked_reason),
               key=lambda p: p.net_joint_burden_cents, default=None)

    def saving(point: MixPoint) -> int | None:
        if best is None or point.blocked_reason:
            return None
        return point.net_joint_burden_cents - best.net_joint_burden_cents

    return MixCurve(name, years, tuple(rows), best, saving(rows[0]), saving(rows[-1]))


def _lsc(c: sl.SocioSLCase, salary: int, dividend: int, profit: int) -> str:
    if salary and c.is_director:
        module = "Lsc_director_remuneration"
        regime = vc.run(module, "LscDirectorRemunerationRegime", sl.LSC,
                        remuneration_system_set_in_bylaws=vc.boolean(c.remuneration_system_set_in_bylaws))
        item = sl._structure(module, "LscDirectorRemunerationItem", sl.LSC,
                             concept=sl._enum(module, "LscDirectorRemunerationConcept", "FixedAllowance", sl.LSC),
                             amount=vc.money(salary))
        limit = vc.run(module, "LscDirectorRemunerationMaximum", sl.LSC,
                       annual_maximum_approved_by_general_meeting=vc.money(
                           c.annual_director_remuneration_maximum_cents),
                       directors_remuneration=vc.array([item]))
        if regime.office_is_gratuitous.value or not limit.remuneration_within_approved_maximum.value:
            return "art. 217 LSC: cargo gratuito o máximo aprobado insuficiente"
    if dividend:
        distribution = round(dividend / Fraction(c.participation_share))
        decision = pazos.corporate_action(pazos.DividendFacts(
            distribution, c.participation_share, profit, c.freely_disposable_reserves_cents,
            c.legal_reserve_balance_cents, c.net_assets_cents, c.share_capital_cents,
            c.prior_year_losses_cents, 0, c.research_and_development_assets_cents, 1))
        if decision.reason:
            return decision.reason
        if decision.partner_cash_cents != dividend:
            return "el reparto proporcional no entrega el dividendo solicitado"
    return ""


def optimize_salary_dividend_mix(plan: SalaryPlan) -> SalaryResult:
    """Mínimo exacto sobre la malla, con ambos extremos. S4 difiere la exigibilidad
    de la mitad del sueldo, manteniendo el devengo del gasto y el dividendo en S2.
    """
    c = plan.company
    total = plan.total_cents
    maximum = plan.maximum_salary_cents if plan.maximum_salary_cents is not None else total
    _cents(total=total, step=plan.step_cents, profit=c.annual_profit_before_salary_cents,
           minimum_salary=plan.minimum_salary_cents, maximum_salary=maximum,
           turnover=c.net_turnover_previous_period_cents, baseline_work=plan.baseline_reta_work_cents,
           baseline_dividends=plan.baseline_reta_dividends_cents)
    if plan.minimum_salary_cents > maximum:
        raise ValueError("intervalo de remuneración de mercado vacío")
    if not plan.step_cents or total > c.annual_profit_before_salary_cents:
        raise ValueError("paso positivo y presupuesto dentro del beneficio previo")
    if (not c.company_is_sl or not 0 < Fraction(c.participation_share) <= 1
            or c.irpf_case.company.registered_office != "comun"):
        raise ValueError("se requiere una SL en territorio común y participación positiva hasta el 100 %")
    if plan.reta not in ("fixed", "marginal"):
        raise ValueError("régimen RETA desconocido")
    chain = _IncomeChain(c.irpf_case)
    # La renta se asigna por exigibilidad, incluso si el servicio ya se devengó.
    years = tuple(irpf.impute_income(c.irpf_case, due).imputed_tax_year
                  for due in (END, date(2027, 12, 31)))
    if years != (2026, 2027):
        raise ValueError("la exigibilidad no determina los dos ejercicios del escenario S4")
    company = ports.CompanyTaxFacts(
        accounting_result_cents=c.annual_profit_before_salary_cents,
        net_turnover_previous_period_cents=c.net_turnover_previous_period_cents,
        adjustments_certified_complete=True, reversal_of_non_deductible_expense_applies=False,
        prior_period_loss_offset_cents=0, loss_offset_limit_certified=True,
        entity_meets_article_101=c.entity_meets_article_101, entity_is_newly_created=c.entity_is_newly_created,
        positive_base_period_ordinal_as_new_entity=c.positive_base_period_ordinal,
        entity_is_asset_holding=c.entity_is_asset_holding, tax_period_start_date=c.tax_period_start,
        tax_period_end_date=c.tax_period_end, entity_applies_article_105=False,
        net_tax_adjustments_certified_nil=True, entity_subject_to_article_30_bis=False)
    initial_tax = _amount(_company(company))
    modules = LIS + ("Lsc_director_remuneration", "Lsc_legal_reserve", "Lsc_dividend_distribution")
    if plan.reta == "marginal":
        if not c.is_director or c.reta_days_registered != 365:
            raise ValueError("RETA marginal requiere administrador en alta todo el año")
        previous = c.irpf_case.compensation
        if (plan.baseline_reta_work_cents > ((previous.gross_cents or 0) if previous else 0)
                or plan.baseline_reta_dividends_cents > c.irpf_case.movable_capital_income_cents):
            raise ValueError("las rentas previas computables en RETA deben constar en IRPF")
        modules += ("Ss_autonomo_societario", "Ss_reta_computable_income", "Ss_reta_contribution")
        facts = pazos.CorporateRetaFacts(
            c.participation_share, c.is_director, c.effective_control_family_holds_half,
            c.effective_control_presumptions_rebutted, c.effective_control_admin_proves,
            plan.baseline_reta_dividends_cents, plan.baseline_reta_work_cents,
            c.reta_group7_minimum_base_cents)
        _amount(pazos.CatalaCorporateRetaPort(facts).contribution(ports.PortRequest("socio", 2026), 0))

    @cache
    def annual(salary: int, dividend: int) -> tuple[int, int]:
        reta = 0
        if plan.reta == "marginal":
            # contribution() mantiene constante el dividendo en sus dos extremos.
            # Aquí cambia también: se comparan las dos cuotas completas del puerto.
            port = pazos.CatalaCorporateRetaPort(replace(
                facts, equity_profit_distributions_cents=facts.equity_profit_distributions_cents + dividend))
            monthly, _ = port._monthly(facts.baseline_work_income_cents + salary, "mix anual")
            reta = monthly * 12
        return _net(chain.evaluate(salary, dividend, reta, director=c.is_director)), reta

    baseline, base_reta = annual(0, 0)
    s2, s4 = [], []
    for salary in concatenate(range(0, total, plan.step_cents), (total,)):
        dividend = total - salary
        result = c.annual_profit_before_salary_cents - salary
        tax = _amount(_company(replace(company, accounting_result_cents=result))) if salary else initial_tax
        saving = initial_tax - tax
        balance = replace(c, net_assets_cents=c.net_assets_cents - salary + saving)
        reason = _lsc(balance, salary, dividend, result - tax)
        if not reason and not plan.minimum_salary_cents <= salary <= maximum:
            reason = "importe fuera del intervalo acreditado de remuneración de mercado"
        for periods, rows in ((1, s2), (2, s4)):
            payments = [annual(part, dividend if i == 0 else 0)
                        for i, part in enumerate(_parts(salary, periods))]
            personal = sum(p - baseline for p, _ in payments)
            contributions = sum(r - base_reta for _, r in payments)
            rows.append(MixPoint(salary, dividend, periods, personal, saving, contributions,
                                 personal + contributions - saving, reason))
    return SalaryResult(_curve("S2", years[:1], s2), _curve("S4", years, s4), chain.provenance(modules, (
        "Servicios reales, retribución de mercado deducible y documentada. SL sin otros ajustes ni BIN.",
        "Art. 217 LSC: estatutos, máximo de junta y proporcionalidad del cargo. Solo importe fijo. "
        "Art. 218: participación en beneficios sujeta a estatutos y límite de la SL. "
        "Art. 219: remuneración en acciones propia de SA. Ambos sistemas quedan fuera.",
        "LSC arts. 273-275: beneficio distribuible, reservas, patrimonio neto y acuerdo de reparto proporcional.",
        "RETA societario en alta todo el año. Acreditar coste invariable o base mínima y grupo 7 "
        "de la Orden PJC/297/2026. Las rentas computables previas ya están en el perfil.",
        "S4 exige pacto previo y exigibilidad efectiva en dos ejercicios, no mero retraso del pago "
        "(art. 14 LIRPF). El gasto se devenga íntegro al inicio (art. 11 LIS).", YEARS)))


@dataclass(frozen=True)
class TransmissionPlan:
    taxpayer: Case
    sale: ShareTransmission


@dataclass(frozen=True)
class TransmissionRow:
    with_base_income: bool
    independent_price_proven: bool
    collections: CollectionPlan
    gain_cents: int
    annual_gains_cents: tuple[int, ...]
    annual_irpf_deltas_cents: tuple[int, ...]
    available: bool

    @property
    def irpf_delta_cents(self) -> int:
        return sum(self.annual_irpf_deltas_cents)


@dataclass(frozen=True)
class TransmissionResult:
    rows: tuple[TransmissionRow, ...]
    optimum: TransmissionRow
    max_savings_cents: int
    conditional_max_savings_cents: int
    provenance: Provenance


def optimize_share_transmission(plan: TransmissionPlan) -> TransmissionResult:
    """Calendarios de precio casi uniforme con último vencimiento el 31 de
    diciembre. Se conserva el céntimo prorrateando la ganancia acumulada sobre
    el precio efectivamente exigible. El prorrateo es una hipótesis de calendario.
    """
    case, sale = plan.taxpayer, plan.sale
    _validate(case)
    delivery, price = sale.transmission_date, sale.price_cents
    if (delivery is None or delivery.year != 2026 or sale.acquisition_date is None
            or sale.acquisition_date > delivery or price is None or price < 5
            or sale.net_equity_portion_cents is None or sale.three_year_average_portion_cents is None
            or sale.acquisition_amount_cents is None):
        raise ValueError("venta incompleta, fecha incoherente o precio insuficiente para cinco plazos")
    _cents(price=price, cost=sale.acquisition_amount_cents, acquisition=sale.acquisition_expenses_cents,
           investment=sale.investment_and_improvement_cents, expenses=sale.transmission_expenses_cents)
    gains = {}
    schedules = []
    for proof in (False, True):
        sale_case = replace(case, transmission=replace(sale, independent_parties_price_evidence=proof))
        gains[proof] = _value(irpf.assess(sale_case), "capital_gain_or_loss")
        if gains[proof] < 0:
            raise ValueError("las pérdidas requieren hechos de recompra y compensación interanual")
    for years in range(1, 6):
        timeline = CollectionPlan(delivery, tuple(
            (date(2026 + i, 12, 31) if i else delivery, amount)
            for i, amount in enumerate(_parts(price, years))))
        condition = irpf.installment_condition(replace(case, transmission=sale, collections=timeline))
        if condition is None:
            raise ValueError("no consta la condición de aplazamiento")
        if years == 1 or condition.deferral_exceeds_one_year:
            schedules.append(timeline)

    rows = []
    for with_base in (True, False):
        profile = case if with_base else replace(case, compensation=None, movable_capital_income_cents=0)
        chain = _IncomeChain(profile)
        baseline = _net(chain.evaluate())

        @cache
        def impact(cents: int) -> int:
            return _net(chain.evaluate(gain=cents)) - baseline

        for proof, gain in gains.items():
            for schedule in schedules:
                collected = allocated = 0
                instalments = []
                for _, payment in schedule.instalments:
                    collected += payment
                    cumulative = round(Fraction(gain * collected, price))
                    instalments.append(cumulative - allocated)
                    allocated = cumulative
                rows.append(TransmissionRow(
                    with_base, proof, schedule, gain, tuple(instalments), tuple(map(impact, instalments)),
                    not proof or sale.independent_parties_price_evidence))
    actual = [r for r in rows if r.with_base_income]
    best = min((r for r in actual if r.available), key=lambda r: r.irpf_delta_cents)
    cash = actual[0].irpf_delta_cents
    return TransmissionResult(tuple(rows), best, cash - best.irpf_delta_cents,
                              cash - min(r.irpf_delta_cents for r in actual),
                              chain.provenance(("Capital_gains_rules",), (
        "Art. 37.1.b LIRPF: fondos propios y promedio trienal de la parte transmitida. "
        "Solo se admite el precio independiente con prueba objetiva de mercado.",
        "Art. 14.2.d LIRPF: entrega real, último plazo a más de un año y opción por "
        "imputar al hacerse exigibles los cobros. Sin descuento, intereses ni anticipo.",
        "Referencia: contado sin prueba con la renta previa. Las filas sin renta son diagnósticas.", YEARS),
        ("TemporalImputation verifica el plazo. El calendario reparte el precio y la ganancia "
         "al céntimo por proporción acumulada, sin un scope específico de prorrateo.",)))


@dataclass(frozen=True)
class WealthPlan:
    taxpayer: Case
    portfolio: wealth.WealthCase
    dividends_cents: tuple[int, ...] = (0, 1_000_000, 5_000_000)
    asset_management_days: int = 0
    family_member_directs_and_is_remunerated: bool = False


@dataclass(frozen=True)
class ShieldPoint:
    dividend_cents: int
    irpf_cents: int
    without_exemption: wealth.WealthAssessment
    with_exemption: wealth.WealthAssessment
    savings_cents: int


@dataclass(frozen=True)
class WealthResult:
    eligible: bool
    exempt_cents: int
    curve: tuple[ShieldPoint, ...]
    provenance: Provenance

    @property
    def maximum_shield(self) -> ShieldPoint:
        """Mayor ahorro por exención entre los escenarios de renta aportados."""
        return max(self.curve, key=lambda point: point.savings_cents)


def optimize_wealth_shield(plan: WealthPlan) -> WealthResult:
    """Mismo patrimonio al devengo, con cuotas de bienes no productores aportadas.
    El escenario de referencia incluye las participaciones sin exención.
    """
    w = plan.portfolio
    chain = _IncomeChain(plan.taxpayer)
    _cents(assets=w.assets_cents, shares=w.shares_value_cents, days=plan.asset_management_days,
           necessary=w.shareholding_business_assets_net_debts_cents,
           equity=w.shareholding_entity_net_equity_cents, nonproducing=w.assets_not_producing_irpf_cents,
           ip=w.ip_tax_on_nonproducing_assets_cents, itsgf=w.itsgf_tax_on_nonproducing_assets_cents)
    if (not plan.dividends_cents or plan.asset_management_days > 365 or w.joint_filing
            or w.long_term_gains_cents or w.irpf_tax_on_long_term_gains_cents
            or w.shareholding_business_assets_net_debts_cents > w.shareholding_entity_net_equity_cents
            or (w.shares_value_cents and not w.shareholding_entity_net_equity_cents)
            or not all(0 <= Fraction(x) <= 1 for x in (w.shareholding_stake, w.shareholding_family_stake))
            or (not w.assets_not_producing_irpf_cents and
                (w.ip_tax_on_nonproducing_assets_cents or w.itsgf_tax_on_nonproducing_assets_cents))):
        raise ValueError("cartera, participaciones o perfil del límite conjunto fuera de dominio")
    # La vertical presupone entidad operativa y dirección personal. Ejecutar aquí
    # la exención completa permite también dirección familiar y entidad patrimonial.
    result = vc.run("Ip_business_and_shareholding_exemption", "IpShareholdingExemption", wealth.IP,
        shareholding_value=vc.money(w.shares_value_cents),
        entity_is_asset_management_company=vc.boolean(plan.asset_management_days > 0),
        asset_management_days=vc.integer(plan.asset_management_days),
        taxpayer_individual_stake=vc.decimal(w.shareholding_stake),
        family_group_stake=vc.decimal(w.shareholding_family_stake),
        taxpayer_directs_entity=vc.boolean(w.shareholding_taxpayer_directs),
        director_remuneration=vc.money(w.shareholding_director_remuneration_cents),
        business_and_professional_income=vc.money(w.shareholding_business_income_cents),
        personal_work_income=vc.money(w.shareholding_personal_work_income_cents),
        family_group_member_directs_and_is_remunerated=vc.boolean(plan.family_member_directs_and_is_remunerated),
        business_assets_net_of_debts_value=vc.money(w.shareholding_business_assets_net_debts_cents),
        entity_net_equity_value=vc.money(w.shareholding_entity_net_equity_cents),
        shares_valued_per_article_16_1=vc.money(w.shares_value_cents))
    exempt = int(result.shareholding_exempt_value)
    curve = []
    for dividend in sorted(set(plan.dividends_cents)):
        _cents(dividend=dividend)
        a = chain.evaluate(dividend=dividend)
        base = replace(w, shares_value_cents=0, assets_cents=w.assets_cents + w.shares_value_cents,
                       irpf_general_base_cents=_value(a, "general_tax_base"),
                       irpf_savings_base_cents=_value(a, "savings_tax_base"),
                       irpf_gross_tax_cents=_value(a, "modelo100_total_gross_tax"))
        before = wealth.evaluate_wealth_and_itsgf(base)
        after = wealth.evaluate_wealth_and_itsgf(replace(base, assets_cents=base.assets_cents - exempt))
        after = replace(after, business_exempt_cents=after.business_exempt_cents + exempt)
        if (w.ip_tax_on_nonproducing_assets_cents > after.ip_gross_tax_cents
                or w.itsgf_tax_on_nonproducing_assets_cents > after.itsgf_gross_tax_cents):
            raise ValueError("cuota de bienes no productores superior a la cuota íntegra")
        saving = (before.ip_tax_due_cents + before.itsgf_tax_due_cents
                  - after.ip_tax_due_cents - after.itsgf_tax_due_cents)
        curve.append(ShieldPoint(dividend, _net(a), before, after, saving))
    return WealthResult(bool(result.shareholding_conditions_met.value), exempt, tuple(curve),
                        chain.provenance((
        "Ip_business_and_shareholding_exemption", "Ip_primary_residence_exemption",
        "Ip_real_estate_and_business_valuation", "Ip_deposits_and_fixed_income", "Ip_shares_valuation",
        "Ip_taxable_base", "Ip_liquidable_base", "Ip_gross_tax", "Ip_irpf_joint_limit",
        "Ip_foreign_tax_and_ceuta_bonus", "Ip_filing_obligation", "Itsgf_taxable_base",
        "Itsgf_gross_tax", "Itsgf_joint_limit", "Itsgf_tax_due"), (
        "Art. 4.Ocho.Dos LIP: actividad económica, 5 % individual o 20 % familiar, dirección "
        "efectiva y remuneración superior al 50 % de rendimientos computables (incluida ella). "
        "Solo queda exenta la proporción afecta neta. No duplicar las participaciones en activos.",
        "Art. 31 LIP: límite del 60 % y reducción máxima del 80 %. Aportar escala, mínimo, "
        "bonificación y cuotas imputables a bienes no productores válidos en ambas carteras.",
        "Dividendos adicionales reales con la misma cartera al cierre. El ahorro compara IP e ITSGF "
        "a igualdad de renta, no equipara renunciar a un dividendo con ahorrar impuestos.")))


@dataclass(frozen=True)
class GaliciaPlan:
    """Hijo de al menos 21 años, residente competente en Galicia. Participaciones
    sin cargas, valor ISD igual al de mercado y coste fiscal ya documentado.
    """
    donor: Case
    transfer_date: date
    value_cents: int
    acquisition_cost_cents: int
    preexisting_wealth_cents: int
    wealth_exemption_accredited: bool
    director_ceases_immediately: bool
    donee_keeps_exemption_ten_years: bool
    permanent_absolute_disability: bool = False
    director_ceases_within_year: bool = False
    galician_management_or_domicile: bool = False
    management_kept_five_years: bool = False
    donee_keeps_exemption_five_years: bool = False
    activity_over_two_years: bool = False
    regional_reduction_requested: bool = False
    galician_civil_law_applicable: bool = False


@dataclass(frozen=True)
class Vehicle:
    name: str
    reduction_cents: int | None
    isd_cents: int | None
    donor_irpf_delta_cents: int | None
    reason: str = ""

    @property
    def total_cents(self) -> int | None:
        if self.isd_cents is None or self.donor_irpf_delta_cents is None:
            return None
        return self.isd_cents + self.donor_irpf_delta_cents


@dataclass(frozen=True)
class GaliciaResult:
    ordinary: Vehicle
    family: Vehicle
    pact: Vehicle
    state_eligible: bool
    regional_eligible: bool
    provenance: Provenance
    succession_group_ii_limit_cents: int = 100_000_000


def _donation_gain(plan: GaliciaPlan) -> int:
    module = "Capital_gains_rules"
    rules = vc.module(module)
    value = vc.money(plan.value_cents)
    result = vc.run(module, "CapitalGainOrLoss", irpf.LIRPF,
        asset_kind=vc.enum(rules.CapitalAssetKind, "UnlistedSecurity"), is_transmission=vc.boolean(True),
        acquisition_title=vc.enum(rules.TransferTitle, "Onerous"),
        transmission_title=vc.enum(rules.TransferTitle, "Lucrative"),
        acquisition_amount=vc.money(plan.acquisition_cost_cents), isd_acquisition_value=vc.money(0),
        acquisition_market_value=vc.money(0), investment_and_improvement_costs=vc.money(0),
        acquisition_expenses_and_taxes=vc.money(0), amortizations=vc.money(0),
        transmission_amount=vc.money(0), isd_transmission_value=value, normal_market_value=value,
        transmission_expenses_and_taxes=vc.money(0), quotation_value=vc.money(0),
        net_equity_value=vc.money(0), three_year_average_results=vc.money(0),
        independent_parties_price_evidence=vc.boolean(False))
    if int(result.capital_gain_or_loss) < 0:
        raise ValueError("pérdida lucrativa fuera del perímetro (art. 33.5.c LIRPF)")
    return int(result.capital_gain_or_loss)


def compare_galicia_transfer_vehicles(plan: GaliciaPlan) -> GaliciaResult:
    chain = _IncomeChain(plan.donor)
    _cents(value=plan.value_cents, cost=plan.acquisition_cost_cents, wealth=plan.preexisting_wealth_cents)
    birth, day = plan.donor.person.birth_date, plan.transfer_date
    if not birth or day.year != 2026 or day <= birth or not plan.value_cents or not plan.donor.company.unlisted:
        raise ValueError("se requieren fechas válidas y participaciones no cotizadas con valor positivo")
    age = vc.run("Fiscal_types", "CompletedAge", irpf.LIRPF,
                 birth_date=vc.date(birth.year, birth.month, birth.day),
                 reference_date=vc.date(day.year, day.month, day.day)).completed_age
    common = dict(
        donor_completed_age=age, donee_relationship_within_allowed_degrees=vc.boolean(True),
        donor_permanent_absolute_or_greater_disability=vc.boolean(plan.permanent_absolute_disability),
        assets_covered_by_wealth_tax_business_exemption=vc.boolean(plan.wealth_exemption_accredited))
    state = vc.run("Isd_donation_reductions", "IsdFamilyBusinessDonationReduction", wealth.ISD,
        **common, donated_business_acquisition_value=vc.money(plan.value_cents),
        donor_ceased_director_functions_and_remuneration=vc.boolean(plan.director_ceases_immediately),
        donee_keeps_assets_and_wealth_tax_exemption=vc.boolean(plan.donee_keeps_exemption_ten_years))
    # Art. 8.Uno: se estudia la opción autonómica sola, nunca sumada a la estatal.
    rules = vc.run("Galicia_isd_donation_reduction_rules", "GaliciaIsdDonationReductionRules", wealth.CCAA,
        state_reduction_based_on_asset_nature=vc.boolean(False),
        reduction_requested_by_taxpayer=vc.boolean(plan.regional_reduction_requested),
        asset_or_right_value=vc.money(plan.value_cents), charges_and_encumbrances_amount=vc.money(0),
        proportional_deductible_debts_amount=vc.money(0))
    regional = vc.run("Galicia_isd_home_and_family_business_reductions",
        "GaliciaIsdFamilyBusinessReduction", wealth.CCAA, **common,
        donated_business_acquisition_value=rules.reduction_base,
        donor_ceased_director_functions_within_one_year=vc.boolean(
            plan.director_ceases_immediately or plan.director_ceases_within_year),
        management_centre_or_tax_domicile_in_galicia=vc.boolean(plan.galician_management_or_domicile),
        management_centre_kept_five_years=vc.boolean(plan.management_kept_five_years),
        donee_keeps_assets_and_exemption_five_years=vc.boolean(
            plan.donee_keeps_exemption_ten_years or plan.donee_keeps_exemption_five_years),
        business_activity_period_over_two_years=vc.boolean(plan.activity_over_two_years))
    national = bool(state.family_business_reduction_applies.value)
    local = bool(regional.family_business_reduction_applies.value and rules.regional_reductions_available.value)
    baseline = _net(chain.evaluate())
    gain = _donation_gain(plan)

    def vehicle(name: str, *, business: bool = False, succession: bool = False) -> Vehicle:
        if succession and not plan.galician_civil_law_applicable:
            return Vehicle(name, None, None, None, "falta acreditar la ley civil gallega aplicable")
        if business and not (national or local):
            return Vehicle(name, None, None, None, "no se cumplen los requisitos de empresa familiar")
        transfer = dict(
            liberality_proven=not succession, donee_acceptance_proven=True,
            merit_or_service_rendered_to_donor=False, service_constitutes_payable_debt=False,
            donee_bears_charge_below_value=False, onerous_consideration_paid=False,
            title_is_succession_or_life_insurance=succession,
            assets_covered_by_article_20_6=business and national)
        classification = vc.run("Isd_transfer_and_taxable_event", "IsdTransferClassification", wealth.ISD,
                                **{k: vc.boolean(v) for k, v in transfer.items()})
        taxable = classification.donor_capital_gain_subject_to_personal_income_tax.value
        delta = _net(chain.evaluate(gain=gain if taxable else 0)) - baseline
        if succession:
            return Vehicle(name, None, None, delta, "ISD sucesorio sin módulo Catala de liquidación")
        state_reductions = regional_reductions = ()
        reduction = 0
        if business and local:
            reduction = int(regional.family_business_reduction)
            regional_reductions = (ports.ReductionFact(reduction, "RegionalOwn"),)
        elif business:
            reduction = int(state.family_business_reduction)
            state_reductions = (ports.ReductionFact(reduction, "State"),)
        facts = ports.GiftTaxFacts(**transfer,
            asset_value_cents=plan.value_cents, deductible_charges_cents=0, deductible_debts_cents=0,
            relationship_group="GroupII", preexisting_wealth_cents=plan.preexisting_wealth_cents,
            state_reductions=state_reductions, regional_reductions=regional_reductions,
            regional_reductions_regulated=True, regional_regulation_applicable=True,
            regional_scale_approved=True, regional_coefficients_approved=True,
            donation_formalized_in_public_deed=True, recipient_is_legal_person=False,
            recipient_is_physical_person=True, real_obligation_to_contribute=False,
            real_estate_located_abroad=False, taxpayer_or_donor_not_resident=False)
        tax = ports.CatalaGiftTaxPort(facts).gift_tax(ports.PortRequest("hijo", 2026))
        return Vehicle(name, reduction, _amount(tax), delta)

    return GaliciaResult(vehicle("donación ordinaria"), vehicle("empresa familiar", business=True),
                         vehicle("pacto de mejora", succession=True), national, local,
                         chain.provenance((
        "Fiscal_types", "Capital_gains_rules", "Isd_transfer_and_taxable_event", "Isd_donation_reductions",
        "Galicia_isd_home_and_family_business_reductions", "Galicia_isd_donation_reduction_rules",
        "Galicia_isd_ordinary_liquidation"), (
        "Grupo II, hijo de 21 años o más, escritura pública, competencia gallega, liberalidad "
        "aceptada sin contraprestación, cargas ni acumulaciones. Ordinaria sin requisitos especiales.",
        "Art. 20.6 LISD: exención IP, 65 años o incapacidad cualificada, cese y fin de remuneración "
        "inmediatos, mantenimiento y exención diez años. Solo entonces opera el art. 33.3.c LIRPF.",
        "Art. 8 DL gallego 1/2011: solicitar el 99 % en lugar del 95 %, sede en Galicia, actividad "
        "superior a dos años, cese en un año y mantenimiento cinco años. Acreditar los plazos.",
        "Arts. 209-215 Ley 2/2006 de Galicia: vecindad civil aplicable, capacidad, descendiente, "
        "escritura y entrega de presente. Arts. 33.3.b y 36 LIRPF: sin ganancia del mejorante, "
        "revisar subrogación si el mejorado transmite pronto."),
        ("Art. 6.Dos DL 1/2011: límite documental de 1.000.000 € por hijo del grupo II. "
         "Revisar acumulaciones. Sin liquidación sucesoria Catala, el pacto no se ordena.",)))


@dataclass(frozen=True)
class ReservePlan:
    """Importes de reducción acreditados externamente, no saldos contables.

    La nivelación propuesta debe caber también después de capitalizar. Se exige
    ejercicio completo sin compensación de BIN ni integración del art. 11.12.
    """
    company: ports.CompanyTaxFacts
    capitalization_cents: int
    equalization_cents: int


@dataclass(frozen=True)
class ReserveRow:
    capitalization_cents: int
    equalization_cents: int
    base_cents: int
    company_tax_cents: int | None
    savings_cents: int | None
    equivalent_base_tax_cents: int
    equivalent_base_delta_cents: int
    reason: str


@dataclass(frozen=True)
class ReserveResult:
    rows: tuple[ReserveRow, ...]
    provenance: Provenance


def simulate_lis_reserves(plan: ReservePlan) -> ReserveResult:
    """Cuotas ordinarias y sensibilidad a base equivalente, separadas.

    El puerto no liquida el art. 105. Se conserva su estado y se evalúa aparte
    cuánto varía el IS ordinario entre dos bases dadas con el mismo régimen.
    """
    f = plan.company
    cap, level = plan.capitalization_cents, plan.equalization_cents
    _cents(capitalization=cap, equalization=level)
    if f.entity_applies_article_105 is not False or f.prior_period_loss_offset_cents != 0:
        raise ValueError("se requiere referencia sin nivelación ni BIN")
    reference = _company(f)
    initial = _amount(reference)
    base = next(d.amount_cents for d in reference.determinations if d.name == "impuesto_sociedades.taxable_base")
    if base is None or f.net_turnover_previous_period_cents is None:
        raise ValueError("faltan base o INCN")
    # Guardas de dominio para los importes documentados. No calculan el derecho.
    if cap * (4 if f.net_turnover_previous_period_cents < 100_000_000 else 5) > base:
        raise ValueError("reducción superior al límite del art. 25 LIS")
    if level and (not f.entity_meets_article_101 or f.entity_is_asset_holding or f.entity_is_newly_created
                  or level * 10 > base - cap or level > 100_000_000):
        raise ValueError("entidad o importe fuera del art. 105 LIS")
    rows = []
    for capital in dict.fromkeys((0, cap)):
        adjustments = f.adjustments + ((("art. 25 acreditado", -capital),) if capital else ())
        adjusted = replace(f, adjustments=adjustments)
        ordinary = _company(adjusted) if capital else reference
        tax = _amount(ordinary)
        adjusted_base = next(d.amount_cents for d in ordinary.determinations
                             if d.name == "impuesto_sociedades.taxable_base")
        if adjusted_base is None:
            raise ValueError("base sin determinar")
        rows.append(ReserveRow(capital, 0, adjusted_base, tax, initial - tax, tax, initial - tax, ""))
        if level:
            outcome = _company(replace(adjusted, entity_applies_article_105=True))
            if outcome.amount_cents is not None or "Article105AdjustmentNotModeled" not in outcome.reason:
                raise ValueError(outcome.reason or "revisar el contrato del art. 105 LIS")
            # Contrafactual independiente: otra empresa sin reserva, mismo régimen
            # y menor resultado contable. No se certifica un ajuste ficticio del art. 105.
            if f.accounting_result_cents is None:
                raise ValueError("falta resultado contable")
            equivalent = _company(replace(adjusted, accounting_result_cents=f.accounting_result_cents - level))
            equivalent_tax = _amount(equivalent)
            rows.append(ReserveRow(capital, level, adjusted_base, None, None, equivalent_tax,
                                   initial - equivalent_tax, outcome.reason))
    return ReserveResult(tuple(rows), _provenance(set(LIS), coverage.load(), (
        "Art. 25 LIS: acreditar incremento de fondos propios computable, reducción aplicable, "
        "reserva separada e indisponible y mantenimiento tres años, incluida plantilla si procede.",
        "Art. 105 LIS: acreditar art. 101 y tipo habilitado, máximo 10 % de base positiva y un millón "
        "anual, dotación indisponible separada y reversión en cinco años. Es diferimiento."),
        ("La reducción de capitalización se aporta certificada. Catala no determina el derecho.",
         "Article105AdjustmentNotModeled: la sensibilidad a menor base ordinaria no acredita "
         "cuota ni ahorro por nivelación y queda fuera del ranking.")))


@dataclass(frozen=True)
class RankedOption:
    lever: str
    reference: str
    savings_cents: int | None
    provenance: Provenance


@dataclass(frozen=True)
class Optimization:
    salary: SalaryResult
    transmission: TransmissionResult
    wealth: WealthResult
    galicia: GaliciaResult
    reserves: ReserveResult
    ranking: tuple[RankedOption, ...]


def optimize_all(*, salary: SalaryPlan, transmission: TransmissionPlan, wealth: WealthPlan,
                 galicia: GaliciaPlan, reserves: ReservePlan) -> Optimization:
    """Orden descriptivo de ahorros frente a referencias propias, sin sumarlos.
    Los importes indeterminados figuran al final sin puntuación.
    """
    mix = optimize_salary_dividend_mix(salary)
    sale = optimize_share_transmission(transmission)
    shield = optimize_wealth_shield(wealth)
    gifts = compare_galicia_transfer_vehicles(galicia)
    lis = simulate_lis_reserves(reserves)
    ordinary, family = gifts.ordinary.total_cents, gifts.family.total_cents
    ranking = (
        RankedOption("salary", "todo dividendo S2", mix.savings_vs_all_dividend_cents, mix.provenance),
        RankedOption("transmission", "contado sin prueba y renta real", sale.max_savings_cents, sale.provenance),
        RankedOption("wealth", "sin exención con el mismo dividendo",
                     shield.maximum_shield.savings_cents if shield.eligible else None, shield.provenance),
        RankedOption("galicia", "donación ordinaria",
                     ordinary - family if ordinary is not None and family is not None else None, gifts.provenance),
        RankedOption("reserves", "sin reservas, solo capitalización cuantificada",
                     max(r.savings_cents for r in lis.rows if r.savings_cents is not None), lis.provenance),
    )
    return Optimization(mix, sale, shield, gifts, lis, tuple(sorted(
        ranking, key=lambda x: (x.savings_cents is None, -(x.savings_cents or 0), x.lever))))


def compare_individual_2025(facts: dict[str, Any], boxes: dict[str, Any]) -> list[dict[str, Any]]:
    """Efecto aislado de partidas ya documentadas, sin proyectar las opciones de 2026."""
    from vertical_irpf_2025 import evaluate_irpf_2025

    alternatives = {}
    if facts.get("pension_contribution_cents"):
        alternatives["plan_individual"] = {"pension_contribution_cents": 0}
    if facts.get("donations_to_foundations_cents"):
        alternatives["donativos_fundaciones"] = {"donations_to_foundations_cents": 0}
    if facts["custody_expenses_cents"]:
        alternatives["gastos_de_custodia"] = {"custody_expenses_cents": 0}
    if boxes["0325"]:
        alternatives["compensacion_perdidas_fondos"] = {
            "fund_values": tuple((cost, value) for cost, value in facts["fund_values"] if value >= cost)
        }
    comparisons = []
    for name, changes in alternatives.items():
        without = evaluate_irpf_2025({**facts, **changes}, backend="python")
        comparisons.append({
            "palanca": name, "estado": "simulacion", "incluida_en_calculo": True,
            "ahorro_centimos": without["0585"] - boxes["0585"],
        })
    return comparisons
