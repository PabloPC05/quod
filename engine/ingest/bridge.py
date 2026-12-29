"""Capa 4 (b): del `VerifiedFiscalDossier` a los hechos del motor Catala.

No calcula impuestos: agrega hechos verificados y deja que los *scopes* decidan. Lo que la ruta del
motor no admite se publica en `pending_confirmations`, nunca se descarta en silencio.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date
from typing import Any

from .coherence import DEFAULT_TAX_YEAR
from .firewall import MatchedLot, PendingConfirmation, VerifiedFiscalDossier
from .schema import (
    AccountBalanceRecord, AeatBoxSummaryRecord, DeductibleCustodyExpenseRecord, DividendOrFixedIncomeRecord,
    EmploymentIncomeRecord, InterestIncomeRecord, Issue, MortgagePaymentRecord, PensionPlanEventRecord,
    RealEstateRecord, Record,
)

LIRPF = "lirpf_2026"
IP = "ip_2026"


def _vc() -> Any:
    import vertical_catala  # noqa: PLC0415 (`engine/` en sys.path, como el resto de la ruta)

    return vertical_catala


def _int(value: Any) -> int:
    return int(getattr(value, "value", value))


@dataclass(frozen=True)
class SavingsAssessment:
    """Base del ahorro que sale de los *scopes* auditados, en céntimos."""

    computable_capital_gain_cents: int
    deferred_capital_loss_cents: int
    net_movable_capital_income_cents: int
    savings_capital_gain_or_loss_cents: int
    savings_tax_base_cents: int
    pending_movable_loss_cents: int
    pending_capital_loss_cents: int


@dataclass(frozen=True)
class IrpfInputs:
    tax_year: int
    interest_cents: int = 0
    dividend_cents: int = 0
    custody_expenses_cents: int = 0
    savings_withholding_cents: int = 0
    foreign_withholding_cents: int = 0
    employment_gross_cents: int = 0
    employment_withholding_cents: int = 0
    employment_social_security_cents: int = 0
    rental_gross_cents: int = 0
    rental_expenses_cents: int = 0
    pension_contributions_cents: int = 0
    lots: tuple[MatchedLot, ...] = ()
    aeat_boxes: tuple[AeatBoxSummaryRecord, ...] = ()
    issues: tuple[Issue, ...] = ()
    pending_confirmations: tuple[PendingConfirmation, ...] = ()

    @property
    def movable_capital_income_cents(self) -> int:
        return self.interest_cents + self.dividend_cents

    def _capital_gain(self) -> tuple[int, int]:
        """(ganancia o pérdida computable, pérdida diferida) con `WashSaleLossBlock` lote a lote."""
        lots = [lot for lot in self.lots if not lot.is_exempt_transfer]
        if not lots:
            return 0, 0
        vc = _vc()
        computable = deferred = 0
        for lot in lots:
            sold = date.fromisoformat(lot.disposal_date)
            again = None
            if lot.repurchase_date:
                day = date.fromisoformat(lot.repurchase_date)
                again = vc.date(day.year, day.month, day.day)
            kind = vc.module("Capital_gains_rules", LIRPF).CapitalAssetKind
            result = vc.run(
                "Capital_gains_rules", "WashSaleLossBlock", LIRPF,
                asset_kind=vc.enum(kind, "ListedSecurity"),
                transfer_date=vc.date(sold.year, sold.month, sold.day),
                reacquisition_date=vc.option(None),
                homogeneous_acquisition_date=vc.option(again),
                capital_gain_or_loss=vc.money(lot.gain_cents),
            )
            computable += _int(result.computed_capital_gain_or_loss) + lot.released_loss_cents
            deferred += _int(result.deferred_capital_loss)
        return computable, deferred

    def evaluate_savings(
        self, pending_movable_loss_cents: int = 0, pending_capital_loss_cents: int = 0
    ) -> SavingsAssessment:
        """Base imponible del ahorro (arts. 25, 26, 33, 46 y 49 LIRPF) con los *scopes* de Catala."""
        vc = _vc()
        zero = vc.money(0)
        gain, deferred = self._capital_gain()
        gross = vc.run(
            "Movable_capital_income", "SavingsMovableCapital", LIRPF,
            profit_participation_income=vc.money(self.dividend_cents),
            share_premium_distribution_amount=zero, share_acquisition_value=zero,
            share_premium_from_unlisted_securities=vc.boolean(False), equity_value_of_last_closed_year=zero,
            benefits_distributed_from_equity_reserves=zero, unavailable_reserves_generated_after_acquisition=zero,
            interest_income=vc.money(self.interest_cents), price_deferral_consideration=zero,
            deferred_price_in_habitual_economic_activity=vc.boolean(False), debt_securities_transfer_value=zero,
            debt_securities_acquisition_value=zero, debt_securities_accessory_expenses=zero,
            transmission_by_reason_of_death=vc.boolean(False), gratuitous_inter_vivos_transmission=vc.boolean(False),
            capitalization_insurance_and_annuity_income=zero,
        )
        movable = vc.run(
            "Movable_capital_income", "NetMovableCapitalIncome", LIRPF,
            gross_movable_capital_income=gross.gross_savings_movable_capital_income,
            gross_general_movable_capital_income=zero,
            administration_and_deposit_expenses=vc.money(self.custody_expenses_cents),
            assistance_technical_and_lease_expenses=zero,
            generation_period_exceeds_two_years=vc.boolean(False), irregularly_obtained_in_time=vc.boolean(False),
            accrued_in_single_tax_period=vc.boolean(False),
        )
        gains = vc.run(
            "Capital_gains_exemptions", "NetCapitalGainsAndLosses", LIRPF,
            computed_capital_gain_or_loss=vc.money(gain), unjustified_capital_gain=zero,
            primary_residence_exemption=zero, primary_residence_reinvestment_exemption=zero,
            startup_reinvestment_exemption=zero, over65_annuity_reinvestment_exemption=zero, abatement_amount=zero,
        )
        base = vc.run(
            "Tax_bases_integration", "SavingsTaxBase", LIRPF,
            net_movable_capital_income=movable.net_movable_capital_income, excess_related_party_income=zero,
            savings_capital_gain_or_loss=gains.savings_capital_gain_or_loss,
            pending_movable_capital_income_loss_from_prior_years=vc.money(pending_movable_loss_cents),
            pending_savings_capital_loss_from_prior_years=vc.money(pending_capital_loss_cents),
        )
        return SavingsAssessment(
            gain, deferred, _int(movable.net_movable_capital_income), _int(gains.savings_capital_gain_or_loss),
            _int(base.savings_tax_base), _int(base.pending_movable_capital_income_loss_carried_forward),
            _int(base.pending_savings_capital_loss_carried_forward),
        )

    def apply_to(self, case: Any) -> Any:
        """Devuelve el `Case` de `engine/vertical_irpf.py` con estos hechos sumados."""
        from vertical_facts import Compensation, LossHarvestingFacts  # noqa: PLC0415

        if case.exercise != self.tax_year:
            raise ValueError(f"el caso es de {case.exercise} y los hechos son de {self.tax_year}")
        updates: dict[str, Any] = {
            "movable_capital_income_cents": case.movable_capital_income_cents + self.movable_capital_income_cents,
            "rental_gross_cents": case.rental_gross_cents + self.rental_gross_cents,
            "rental_other_expenses_cents": case.rental_other_expenses_cents + self.rental_expenses_cents,
        }
        if self.employment_gross_cents:
            if case.compensation is not None:
                raise ValueError("el caso ya tiene retribución: no se suman dos relaciones de trabajo sin revisarlo")
            year_end = date(self.tax_year, 12, 31)
            updates["compensation"] = Compensation(
                contract_kind="laboral", functions="trabajo por cuenta ajena según certificado aportado",
                exclusive=None, work_performed=True, accrual_date=year_end, exigibility_date=year_end,
                payment_date=year_end, gross_cents=self.employment_gross_cents,
                withholding_cents=self.employment_withholding_cents,
                social_security_cents=self.employment_social_security_cents,
            )
        if any(not lot.is_exempt_transfer for lot in self.lots):
            slot = next((s for s in ("loss_harvesting", "loss_compensation_loss") if getattr(case, s) is None), None)
            if slot is None:
                raise ValueError("el caso no tiene hueco para el saldo de ventas de valores")
            # La antiaplicación ya se ha resuelto lote a lote; aquí entra el saldo computable.
            updates[slot] = LossHarvestingFacts(
                capital_gain_or_loss_cents=self._capital_gain()[0],
                transfer_date=max(date.fromisoformat(lot.disposal_date) for lot in self.lots),
                asset_kind="ListedSecurity",
            )
        updates["notes"] = tuple(case.notes) + (
            f"hechos ingeridos de documentos; {len(self.pending_confirmations)} confirmaciones pendientes",
        )
        return replace(case, **updates)


def _in_year(record: Record, tax_year: int) -> bool:
    day = getattr(record, "event_date", None)
    return day is None or day.startswith(f"{tax_year}-")


def to_irpf_inputs(dossier: VerifiedFiscalDossier, tax_year: int = DEFAULT_TAX_YEAR) -> IrpfInputs:
    """Entradas para simulación. La liquidación de ingesta se entrega mediante finalize_irpf."""
    return _inputs(dossier, tax_year, full_assessment=False)


def _inputs(dossier: VerifiedFiscalDossier, tax_year: int, *, full_assessment: bool,
            individual_2025: bool = False) -> IrpfInputs:
    pending = list(dossier.pending_confirmations)
    issues = list(dossier.issues)

    def of(cls: type[Record]) -> list:
        return [r for r in dossier.of_type(cls) if _in_year(r, tax_year)]

    def ask(code: str, question: str, record: Record | None = None) -> None:
        name = record.provenance.file_name if record else ""
        pending.append(PendingConfirmation(code, question, name, record))

    interests, dividends = of(InterestIncomeRecord), of(DividendOrFixedIncomeRecord)
    custody_records = of(DeductibleCustodyExpenseRecord)
    dividend_custody = sum(r.custody_expenses_cents for r in dividends)
    custody = sum(r.total_deductible_cents for r in custody_records) + dividend_custody
    if custody_records and dividend_custody:
        ask("custody_double_count", "hay gastos de custodia en los dividendos y aparte: ¿son los mismos?")
    lots = tuple(lot for lot in dossier.lots if lot.disposal_date.startswith(f"{tax_year}-"))
    withheld = (
        sum(r.withholding_cents for r in interests) + sum(r.spanish_withholding_cents for r in dividends)
        + sum(lot.withholding_cents for lot in lots)
    )
    foreign = sum(r.foreign_withholding_cents for r in dividends)
    employment = of(EmploymentIncomeRecord)
    estates = of(RealEstateRecord)
    rented = [r for r in estates if r.use == "rented"]
    pensions = of(PensionPlanEventRecord)
    contributions = sum(r.amount_cents for r in pensions if r.event_kind != "redemption")

    if withheld and not full_assessment:
        ask("not_routed_to_engine", f"retenciones del ahorro por {withheld} céntimos: "
            "apply_to no las traslada al caso. Usar finalize_irpf para liquidar.")
    if custody and not full_assessment:
        ask("not_routed_to_engine", f"gastos de custodia por {custody} céntimos: se deducen en "
            "`evaluate_savings`, apply_to no los traslada al caso. Usar finalize_irpf")
    if any(r.expenses_cents for r in interests):
        ask("interest_expenses", "gastos sobre cuentas: el art. 26.1.a LIRPF solo admite los de valores; no se deducen")
    for r in pensions:
        if r.event_kind == "redemption":
            ask("pension_redemption", "rescate de plan de pensiones (rendimiento del trabajo): no se ha sumado", r)
    # Individual2025 comprueba la clase de aportación y aplica el límite en Catala.
    if contributions and not individual_2025:
        ask("pension_art52_limit", f"aportaciones a previsión social por {contributions} céntimos: aplicar el "
            "límite del art. 52 LIRPF antes de reducir la base; no se han trasladado")
    for r in of(MortgagePaymentRecord):
        ask("mortgage_transitional", f"hipoteca (escritura {r.deed_date or 'sin fecha'}): confirmar si aplica "
            "el régimen transitorio de la DT 18.ª LIRPF", r)
    for r in estates:
        if r.use != "rented":
            ask("real_estate_use", "inmueble no alquilado: confirmar uso, titularidad y días para el art. 85", r)
    if rented:
        ask("rental_detail", "alquiler: clasificar gastos, amortización y reducción del art. 23")
    for lot in lots:
        if lot.is_exempt_transfer:
            ask("exempt_transfer", f"{lot.isin}: traspaso sin tributación; comprobar que se arrastra el coste")
    if dossier.of_type(AeatBoxSummaryRecord):
        issues.append(Issue("aeat_boxes_not_summed", "las casillas AEAT son de contraste: no se suman", "info"))

    return IrpfInputs(
        tax_year=tax_year,
        interest_cents=sum(r.gross_cents for r in interests),
        dividend_cents=sum(r.gross_cents for r in dividends),
        custody_expenses_cents=custody,
        savings_withholding_cents=withheld,
        foreign_withholding_cents=foreign,
        employment_gross_cents=sum(r.gross_cents for r in employment),
        employment_withholding_cents=sum(r.withholding_cents for r in employment),
        employment_social_security_cents=sum(r.social_security_cents for r in employment),
        rental_gross_cents=sum(r.rental_gross_cents for r in rented),
        rental_expenses_cents=sum(r.rental_expenses_cents for r in rented),
        pension_contributions_cents=contributions,
        lots=lots,
        aeat_boxes=dossier.of_type(AeatBoxSummaryRecord),
        issues=tuple(issues),
        pending_confirmations=tuple(pending),
    )


def _assess(inputs: IrpfInputs, case: Any) -> Any:
    import vertical_irpf

    # apply_to agrega los dividendos al campo genérico. Aquí tienen su entrada propia en Catala.
    facts = replace(inputs, dividend_cents=0).apply_to(case)
    return vertical_irpf.assess_with_savings(
        facts, _vc(), dividend_cents=inputs.dividend_cents, savings_withholding_cents=inputs.savings_withholding_cents,
        custody_expenses_cents=inputs.custody_expenses_cents,
    )


@dataclass(frozen=True)
class WealthInputs:
    case: Any  # vertical_patrimonio_isd.WealthCase
    issues: tuple[Issue, ...] = ()
    pending_confirmations: tuple[PendingConfirmation, ...] = ()


def to_wealth_case(dossier: VerifiedFiscalDossier, **facts: Any) -> WealthInputs:
    """`WealthCase` a 31 de diciembre. `facts` añade o sustituye campos que no salen de documentos."""
    from vertical_patrimonio_isd import WealthCase  # noqa: PLC0415

    pending = list(dossier.pending_confirmations)
    values: dict[str, Any] = {"assets_cents": 0}
    balances = dossier.of_type(AccountBalanceRecord)
    for r in balances:
        if r.q4_average_balance_cents is None:
            pending.append(PendingConfirmation(
                "q4_average_missing", "falta el saldo medio del cuarto trimestre (art. 12 Ley 19/1991)",
                r.provenance.file_name, r))
    if len(balances) == 1:
        values["deposits_accrual_balance_cents"] = balances[0].balance_dec31_cents
        values["deposits_last_quarter_average_cents"] = balances[0].q4_average_balance_cents or 0
    elif balances:
        # El art. 12 compara saldo y media **por depósito**: el *scope* se ejecuta cuenta a cuenta.
        vc = _vc()
        total = 0
        for r in balances:
            result = vc.run("Ip_deposits_and_fixed_income", "IpDepositsValue", IP,
                            accrual_balance=vc.money(r.balance_dec31_cents),
                            last_quarter_average_balance=vc.money(r.q4_average_balance_cents or 0),
                            funds_withdrawn_for_assets_or_debt_repayment=vc.money(0),
                            loan_proceeds_deposited_in_last_quarter=vc.money(0))
            total += _int(result.deposits_value)
        values["deposits_accrual_balance_cents"] = total
    estates = dossier.of_type(RealEstateRecord)
    if len(estates) == 1:
        values["cadastral_value_cents"] = estates[0].cadastral_value_cents
        pending.append(PendingConfirmation(
            "real_estate_valuation", "IP toma el mayor de catastral, comprobado y adquisición: faltan los dos últimos",
            estates[0].provenance.file_name, estates[0]))
    elif estates:
        pending.append(PendingConfirmation(
            "real_estate_valuation", f"{len(estates)} inmuebles: valorar cada uno; no se han incluido"))
    pending.append(PendingConfirmation(
        "wealth_completeness", "confirmar valores y fondos a 31/12, deudas pendientes y otros bienes: "
        "solo se incluyen depósitos e inmueble documentados"))
    values.update(facts)
    return WealthInputs(WealthCase(**values), dossier.issues, tuple(pending))
