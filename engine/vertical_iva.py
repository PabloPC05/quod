"""IVA del hecho: cuota devengada calculada por los módulos, y deducción con su hueco.

Lo que la ruta **sí** calcula: la cuota devengada (repercutida). La base sale de
`Iva_taxable_base` (W4-IVA-01, art. 78 LIVA) y el tipo y la cuota de `Iva_tax_rate` (W4-IVA-04,
arts. 90 y 91): aquí no se escribe ni un 21 por ciento. Si el hecho declara un gasto de los que el
art. 96.1 LIVA excluye de la deducción, su límite lo publica `Iva_deduction_limits` (W4-IVA-06).

Lo que la ruta **no** calcula, y por eso no publica un cero: el derecho a deducir (arts. 92 a 95) y
su ejercicio (arts. 98 a 100). `Iva_deduction_right` (W4-IVA-05) e `Iva_deduction_exercise`
(W4-IVA-08) siguen en esqueleto —solo la `catala-metadata` congelada, sin bloque `catala`—, así que
la posición de IVA (devengado menos deducible) no se cierra: se publica el devengado como flujo y la
deducción como `unavailable` con sus tickets.

El IVA no es carga del actor y no se mezcla con la retención del IRPF: la retención (art. 99 LIRPF)
minora la cuota diferencial y el IVA repercutido es caja del que lo cobra y cuota soportada del que
lo paga, con un concepto propio en `states.Flow`.
"""

from __future__ import annotations

from dataclasses import dataclass

import vertical_catala as vc
import vertical_states as states
from vertical_facts import Case, IvaFacts

IVA = "iva_2026"
BASE_MODULE = "Iva_taxable_base"
RATE_MODULE = "Iva_tax_rate"
LIMITS_MODULE = "Iva_deduction_limits"

# Tickets que faltan para cerrar la deducción soportada (docs/COVERAGE.md).
DEDUCTION_BLOCKERS = ("W4-IVA-05", "W4-IVA-08")


@dataclass(frozen=True)
class Iva:
    """IVA del hecho: cuota devengada calculada y deducción soportada con su hueco.

    `state` es el estado del **término** de IVA del perímetro, no el de la cuota devengada: la
    devengada está calculada (`accrued_cents` y su flujo) y la que no se cierra es la posición de
    deducción, así que el término es `unavailable` (o `not_applicable` si no hay hecho imponible).
    """

    state: states.State
    actor: str = ""
    counterpart: str = ""
    exercise: int = 0
    taxable_base_cents: int | None = None
    rate_text: str = ""
    accrued_cents: int | None = None
    supported_quota_limit_cents: int | None = None
    reason: str = ""
    blocked_by: tuple[str, ...] = ()
    evidence: tuple[states.Evidence, ...] = ()
    detail: str = ""

    def flows(self) -> tuple[states.Flow, ...]:
        """La cuota devengada es caja del pagador, nunca carga suya ni del profesional."""
        if not self.accrued_cents or not self.counterpart:
            return ()
        return (
            states.Flow(
                actor=self.counterpart,
                exercise=self.exercise,
                concept="iva_repercutido_recuperable",
                amount_cents=self.accrued_cents,
                counted_in_burden=False,
                detail=(
                    "arts. 88 y 92 LIVA: cuota devengada por el profesional y soportada por la "
                    "sociedad; que sea deducible depende del derecho del art. 92-95 (W4-IVA-05), "
                    "hoy en esqueleto, así que se publica como caja y no como coste"
                ),
            ),
        )

    def term(self, actor: str, exercise: int) -> states.Term:
        """El término de IVA del perímetro: devengado calculado, deducción sin cerrar."""
        if self.state is states.State.NOT_APPLICABLE:
            return states.Term(
                tax="iva",
                actor=actor,
                exercise=exercise,
                state=states.State.NOT_APPLICABLE,
                amount_cents=None,
                evidence=self.evidence,
                reason=self.reason,
                label="sin hecho imponible de IVA en el perímetro del caso",
            )
        return states.Term(
            tax="iva",
            actor=actor,
            exercise=exercise,
            state=states.State.UNAVAILABLE,
            amount_cents=None,
            evidence=self.evidence,
            reason=self.reason,
            blocked_by=self.blocked_by,
            label="IVA del perímetro (devengado calculado, deducción sin cerrar)",
        )

    def as_json(self) -> dict[str, object]:
        return {
            "state": self.state.value,
            "taxable_base_cents": self.taxable_base_cents,
            "rate": self.rate_text,
            "accrued_cents": self.accrued_cents,
            "supported_quota_limit_cents": self.supported_quota_limit_cents,
            "reason": self.reason,
            "blocked_by": list(self.blocked_by),
            "evidence": [item.as_json() for item in self.evidence],
            "detail": self.detail,
        }


# --------------------------------------------------------------------------- #
# Ejecución
# --------------------------------------------------------------------------- #


def assess(case: Case) -> Iva:
    """IVA del hecho: devengado por la cadena, deducción soportada como hueco con motivo."""
    facts = case.iva
    if facts is None:
        return Iva(
            state=states.State.NOT_APPLICABLE,
            actor=case.person.id,
            counterpart=case.company.id,
            exercise=case.exercise,
            reason=(
                "el perímetro del caso no contiene entregas de bienes ni prestaciones de servicios "
                "sujetas: sin hecho imponible no hay cuota que publicar"
            ),
            evidence=(
                states.Evidence(
                    kind="hecho",
                    reference="case.iva",
                    detail="los hechos no declaran operación sujeta a IVA",
                ),
            ),
        )
    if facts.consideration_cents is None:
        return Iva(
            state=states.State.UNAVAILABLE,
            actor=case.person.id,
            counterpart=case.company.id,
            exercise=case.exercise,
            reason=(
                "art. 78 LIVA: hay operación sujeta y no consta la contraprestación, así que la "
                "base imponible no se calcula y no se pone un cero"
            ),
            blocked_by=("hechos",),
            evidence=(
                states.Evidence(
                    kind="hecho",
                    reference="case.iva.consideration_cents",
                    detail="no consta la contraprestación de la operación",
                ),
            ),
        )

    accrual = case.accrual_date
    if case.compensation is not None and case.compensation.accrual_date is not None:
        accrual = case.compensation.accrual_date

    base = vc.run(
        BASE_MODULE,
        "IvaTaxableBase",
        IVA,
        consideration_amount=vc.money(facts.consideration_cents),
        commissions_freight_transport_and_insurance_amount=vc.money(0),
        price_deferral_interest_amount=vc.money(0),
        interest_excess_over_usual_market_amount=vc.money(0),
        subsidies_linked_to_price_amount=vc.money(0),
        taxes_and_levies_amount=vc.money(0),
        retained_perceptions_amount=vc.money(0),
        packaging_and_containers_amount=vc.money(0),
        debts_assumed_by_recipient_amount=vc.money(0),
        indemnities_amount=vc.money(0),
        prior_or_simultaneous_discounts_amount=vc.money(0),
        sums_paid_in_name_and_on_behalf_of_client_amount=vc.money(0),
        vat_quota_not_expressly_charged_amount=vc.money(0),
        express_vat_repercussion_is_mandatory=vc.boolean(True),
        transaction_is_resolved_with_retained_perceptions=vc.boolean(False),
    )
    base_run = vc.reading(BASE_MODULE, "IvaTaxableBase", base, "taxable_base")

    qualification = vc.enum(
        vc.module(RATE_MODULE, IVA).IvaOperationQualification, facts.operation_qualification
    )
    rate_class = vc.enum(vc.module(RATE_MODULE, IVA).IvaTaxRateClass, facts.rate_class)
    rate = vc.run(
        RATE_MODULE,
        "IvaTaxRate",
        IVA,
        operation_qualification=qualification,
        operation_rate_class=rate_class,
        accrual_date=vc.date(accrual.year, accrual.month, accrual.day),
    )
    rate_run = vc.reading_decimal(RATE_MODULE, "IvaTaxRate", rate, "applicable_tax_rate")
    amount = vc.run(
        RATE_MODULE,
        "IvaTaxAmount",
        IVA,
        taxable_base=base.taxable_base,
        operation_qualification=qualification,
        operation_rate_class=rate_class,
        accrual_date=vc.date(accrual.year, accrual.month, accrual.day),
    )
    accrued_run = vc.reading(RATE_MODULE, "IvaTaxAmount", amount, "accrued_vat_amount")

    evidence: list[states.Evidence] = [
        base_run.evidence("art. 78 LIVA: base imponible de la contraprestación"),
        rate_run.evidence(f"arts. 90 y 91 LIVA: tipo aplicable ({rate_run.rate_text})"),
        accrued_run.evidence("arts. 88 y 90 LIVA: cuota devengada"),
    ]
    supported: int | None = None
    if facts.supported_expense_class and facts.supported_quota_cents is not None:
        limits_module = vc.module(LIMITS_MODULE, IVA)
        limits = vc.run(
            LIMITS_MODULE,
            "IvaNonDeductibleExpenses",
            IVA,
            expense_class=vc.enum(
                limits_module.IvaNonDeductibleExpenseClass, facts.supported_expense_class
            ),
            quota_amount=vc.money(facts.supported_quota_cents),
            free_samples_or_low_value_advertising=vc.boolean(False),
            destined_to_be_delivered_for_consideration=vc.boolean(False),
            exclusively_industrial_commercial_agrarian_clinical_or_scientific=vc.boolean(False),
            fiscally_deductible_for_irpf_or_corporate_income_tax=vc.boolean(True),
        )
        supported_run = vc.reading(
            LIMITS_MODULE, "IvaNonDeductibleExpenses", limits, "deductible_amount"
        )
        supported = supported_run.value
        evidence.append(
            supported_run.evidence("art. 96.1 y 96.2 LIVA: límite de la cuota soportada deducible")
        )

    detail = (
        f"base {int(base_run.value or 0) / 100:.2f} al tipo {rate_run.rate_text} del art. 90.Uno "
        f"LIVA y cuota devengada {int(accrued_run.value or 0) / 100:.2f}"
    )
    if supported is not None:
        detail += f"; límite del art. 96 sobre la cuota soportada: {supported / 100:.2f}"
    return Iva(
        state=states.State.UNAVAILABLE,
        actor=case.person.id,
        counterpart=case.company.id,
        exercise=case.exercise,
        taxable_base_cents=int(base_run.value or 0),
        rate_text=rate_run.rate_text,
        accrued_cents=int(accrued_run.value or 0),
        supported_quota_limit_cents=supported,
        reason=(
            "arts. 92 a 95 y 98 a 100 LIVA: el derecho a deducir y su ejercicio los publican "
            "`iva_deduction_right` (W4-IVA-05) e `iva_deduction_exercise` (W4-IVA-08), que siguen "
            "en esqueleto; sin derecho acreditado la posición de IVA no se cierra y no se pone un "
            "cero. La cuota devengada sí está calculada y se publica como flujo"
        ),
        blocked_by=DEDUCTION_BLOCKERS,
        evidence=tuple(evidence),
        detail=detail,
    )
