"""Puertos de los impuestos que la ruta todavía no puede calcular enteros: IS (W4-IS-07) e ISD.

Un **puerto** es la frontera explícita entre la ruta vertical y un módulo: recibe hechos y devuelve,
o una cifra con evidencia, o el hueco con su ticket. Lo que no puede pasar es que un puerto invente
un tipo fijo para «parecer» completo:

- `UnavailableCompanyTaxPort` y `UnavailableGiftTaxPort` devuelven `unavailable` con los tickets que
  bloquean la pieza. Son las implementaciones por defecto de la ruta.
- `CatalaCompanyTaxPort` y `CatalaGiftTaxPort` ejecutan los módulos ya fusionados y devuelven, con
  evidencia de cada *scope* (huella, estado de cobertura y *commit*), lo que **sí** está determinado:
  la base del art. 10, el régimen de tipos del art. 29, la cuota íntegra del art. 30.1 y la cuota
  líquida ordinaria del art. 30.2 en el caso acreditado nulo en el IS, y la liquidación ordinaria
  gallega en el ISD. Cuando la cadena no llega a la cuota, el importe no se fabrica y la magnitud que
  sí existe se publica con su nombre en `determinations`.

**Los hechos no se presumen.** Todos los campos que declara el llamador admiten `None` = «no consta»:
ninguna certificación es verdadera por defecto, no hay reversión ausente por defecto, no hay grupo de
parentesco por defecto y el período impositivo son dos cierres acreditados, no un `365` de oficio.
`missing_facts()` publica la lista de lo que falta y los dos puertos conectados a Catala devuelven
`unavailable` —nombrando los hechos y los tickets que los publican— sin ejecutar ningún *scope*: un
hecho ausente no es un cero y el puerto no lo convierte en uno.

**El régimen de tipos se distingue.** `LisTaxRate` publica un `single_tax_rate` también cuando lo que
rige es la escala del art. 29.1, y ese valor es el 25 por ciento testigo. El puerto certifica el tipo
único solo con `single_tax_rate_applies`; con `scale_applies` publica la escala real tramo a tramo
(`impuesto_sociedades.applicable_scale.first_bracket_limit`, `...first_bracket_rate`…) y deja el tipo
único sin publicar.

**La íntegra y la líquida se publican por separado.** La cuota íntegra del art. 30.1 la calcula
`LisGrossTax` y la líquida ordinaria del art. 30.2 la calcula `LisNetTax` solo en el caso acreditado
nulo de bonificaciones y deducciones; ninguna se multiplica ni se minora en Python. La líquida
publicada tampoco es la cuota a ingresar. La diferencial concilia la líquida con las retenciones
declaradas y los pagos acreditados contrastados con W4-IS-08.

Los contratos `IS07_CONTRACT` y `ISD_CONTRACT` de este módulo no son documentación suelta: son la
lista de entradas y salidas que la ruta necesita, y `vertical_gaps` los publica tal cual en
`docs/vertical/IS07_PORT_CONTRACT.md` y `docs/vertical/ISD_PORT_CONTRACT.md` (el test comprueba que
los tres digan lo mismo).
"""

from __future__ import annotations

import calendar
from dataclasses import dataclass, replace
from datetime import date
from typing import Any, Protocol, Sequence

import vertical_catala as vc
import vertical_states as states


@dataclass(frozen=True)
class PortRequest:
    """Lo que un puerto recibe: hechos ya calificados, sin propuestas de calificación."""

    actor: str
    exercise: int
    facts: tuple[tuple[str, str], ...] = ()

    def get(self, name: str) -> str | None:
        return dict(self.facts).get(name)


@dataclass(frozen=True)
class PortResult:
    """Lo que un puerto devuelve: cifra con evidencia, condición, o hueco."""

    state: states.State
    amount_cents: int | None = None
    reason: str = ""
    condition: str = ""
    blocked_by: tuple[str, ...] = ()
    evidence: tuple[states.Evidence, ...] = ()
    # Magnitudes que el *scope* sí determinó aunque la cuota no se publique. Van con su nombre
    # (`taxable_base`, `single_tax_rate`) para que ninguna se sume a una carga por parecer un
    # importe del impuesto.
    determinations: tuple["Determination", ...] = ()

    def as_term(self, tax: str, actor: str, exercise: int, label: str = "") -> states.Term:
        return states.Term(
            tax=tax,
            actor=actor,
            exercise=exercise,
            state=self.state,
            amount_cents=self.amount_cents,
            evidence=self.evidence,
            blocked_by=self.blocked_by,
            reason=self.reason,
            condition=self.condition,
            label=label,
        )


class CompanyTaxPort(Protocol):
    """Cuota del Impuesto sobre Sociedades del ejercicio, por actor y período."""

    def company_tax(self, request: PortRequest) -> PortResult: ...


class GiftTaxPort(Protocol):
    """Cuota del ISD de una donación genuina, por actor y período."""

    def gift_tax(self, request: PortRequest) -> PortResult: ...


# --------------------------------------------------------------------------- #
# Implementaciones por defecto: el hueco, con nombre y ticket
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class UnavailableCompanyTaxPort:
    """IS: sin base del art. 10 ni imputación del art. 11 no hay cuota que publicar."""

    blocked_by: tuple[str, ...] = ("W4-IS-07",)

    def company_tax(self, request: PortRequest) -> PortResult:
        return PortResult(
            state=states.State.UNAVAILABLE,
            reason=(
                "sin los hechos de W4-IS-07 no hay base imponible del art. 10 LIS ni renta imputable por período "
                "del art. 11: la cuota del IS no es un tipo fijo y no se estima"
            ),
            blocked_by=self.blocked_by,
            evidence=(
                states.Evidence(
                    kind="contrato",
                    reference="IS07_CONTRACT",
                    detail=(
                        "el contrato congelado de `LisDeferredPriceOperation` publica "
                        "`total_consideration * collected_share`, que es la suma de cobros exigibles "
                        "y no la renta fiscal proporcional"
                    ),
                ),
            ),
        )


@dataclass(frozen=True)
class UnavailableGiftTaxPort:
    """ISD sin hechos suficientes para la liquidación gallega."""

    blocked_by: tuple[str, ...] = ("W5-ISD-01", "W5-ISD-02", "W5-ISD-03", "W5-ISD-04")

    def gift_tax(self, request: PortRequest) -> PortResult:
        return PortResult(
            state=states.State.UNAVAILABLE,
            reason=(
                "faltan los hechos de calificación, base y reducciones de la donación gallega"
            ),
            blocked_by=self.blocked_by,
            evidence=(
                states.Evidence(
                    kind="contrato",
                    reference="ISD_CONTRACT",
                    detail="parentesco del art. 20.6 como supuesto, no como cálculo",
                ),
            ),
        )


# --------------------------------------------------------------------------- #
# Determinaciones de los puertos conectados a Catala
# --------------------------------------------------------------------------- #


class PortIncoherent(RuntimeError):
    """Los hechos del puerto se contradicen o salen del dominio del *scope*: no se corrigen."""


@dataclass(frozen=True)
class Determination:
    """Una magnitud que un *scope* publica, con su nombre propio.

    Una base imponible no es una cuota: el nombre viaja con el importe para que el consumidor no
    pueda sumar `taxable_base` a una carga. La tasa va en ``rate_text`` como la fracción exacta del
    runtime (`"1/4"`), no como `float`.
    """

    name: str
    state: states.State
    amount_cents: int | None = None
    rate_text: str = ""
    evidence: tuple[states.Evidence, ...] = ()

    def as_json(self) -> dict[str, object]:
        return {
            "name": self.name,
            "state": self.state.value,
            "amount_cents": self.amount_cents,
            "rate_text": self.rate_text,
            "evidence": [item.as_json() for item in self.evidence],
        }


def _eur(cents: int) -> str:
    return f"{cents / 100:,.2f}"


LIS_PACKAGE = "lis_2026"
CCAA_PACKAGE = "ccaa_2026"
RELATIONSHIP_GROUPS = ("GroupI", "GroupII", "GroupIII", "GroupIV")
REDUCTION_ORIGINS = ("State", "RegionalOwn", "RegionalImprovementOfStateReduction")


def _contains_february_29(start: date, end: date) -> bool:
    """Si el intervalo cerrado [inicio, cierre] contiene un 29 de febrero."""
    for year in range(start.year, end.year + 1):
        if calendar.isleap(year) and start <= date(year, 2, 29) <= end:
            return True
    return False


def _period_days(start: date | None, end: date | None) -> int | None:
    """Días del período impositivo, contados **inclusive** (cierre − inicio + 1)."""
    if start is None or end is None:
        return None
    return (end - start).days + 1


def _check_tax_period(start: date | None, end: date | None) -> None:
    """Art. 27 LIS: el período impositivo no puede exceder de doce meses.

    Doce meses **no son 365 días**: un ejercicio natural que contiene el 29 de febrero
    (2028-01-01 a 2028-12-31) dura 366 días inclusive y sigue siendo de doce meses. Por eso el
    techo no es 365, sino 366 **con** el 29 de febrero dentro; 366 días sin él —o cualquier cifra
    superior, o un cierre anterior al inicio— excede de doce meses y no es un período del art. 27.
    """
    if start is None or end is None:
        return
    if end < start:
        raise PortIncoherent(
            "las fechas del período impositivo están desordenadas: el cierre es anterior al inicio"
        )
    days = _period_days(start, end) or 0
    if days <= 0:
        raise PortIncoherent("el período impositivo no puede tener cero días")
    if days > 366:
        raise PortIncoherent(
            f"art. 27 LIS: el período impositivo no puede exceder de doce meses y tiene {days} días"
        )
    if days == 366 and not _contains_february_29(start, end):
        raise PortIncoherent(
            "art. 27 LIS: 366 días solo son doce meses si el período contiene el 29 de febrero; "
            "este período no lo contiene y excede de doce meses"
        )


# Qué ticket es dueño de cada hecho cuando la cadena no se puede ejecutar sin él. Un hecho del
# llamador (el resultado contable, las fechas) no se presume: si falta, el puerto devuelve el hueco
# nombrando el hecho y el ticket que lo publica.
COMPANY_FACT_TICKETS: dict[str, tuple[str, ...]] = {
    "accounting_result_cents": ("W4-IS-07",),
    "net_turnover_previous_period_cents": ("W4-IS-06",),
    "adjustments_certified_complete": ("W4-IS-03",),
    "reversal_of_non_deductible_expense_applies": ("W4-IS-11",),
    "prior_period_loss_offset_cents": ("W4-IS-05",),
    "loss_offset_limit_certified": ("W4-IS-05",),
    "entity_meets_article_101": ("W4-IS-06",),
    "entity_is_newly_created": ("W4-IS-06",),
    "positive_base_period_ordinal_as_new_entity": ("W4-IS-06",),
    "entity_is_asset_holding": ("W4-IS-06",),
    "tax_period_start_date": ("W4-IS-06",),
    "tax_period_end_date": ("W4-IS-06",),
    # Art. 30.1, párrafo segundo: ningún *scope* publica las cantidades del art. 105, así que el hecho
    # del llamador es el que decide si la base de la cuota es la del art. 10.
    "entity_applies_article_105": ("art105_reserva_nivelacion",),
    # Art. 30.2 y art. 30 bis: no los publica ningún ticket, son hechos del llamador; el hueco que
    # dejan es la cuota líquida y su nombre es el de la pieza que falta.
    "net_tax_adjustments_certified_nil": ("cuota_liquida_is",),
    "entity_subject_to_article_30_bis": ("cuota_liquida_is",),
}


@dataclass(frozen=True)
class PriorPeriodInstalment:
    """Art. 40.2. El llamador completa, en su caso, los doce meses de referencia."""

    paid_cents: int
    prior_period_gross_tax_cents: int
    prior_period_deductions_and_bonuses_cents: int
    prior_period_withholdings_and_payments_on_account_cents: int


@dataclass(frozen=True)
class PeriodInstalment:
    """Art. 40.3. Magnitudes acumuladas hasta el vencimiento."""

    paid_cents: int
    partial_period_taxable_base_cents: int
    period_bonuses_cents: int
    withholdings_and_payments_on_account_cents: int


@dataclass(frozen=True)
class CompanyPayments:
    """Relación completa de pagos acreditados, en orden, y retenciones anuales sin fraccionados."""

    withholdings_and_payments_on_account_cents: int
    net_turnover_previous_twelve_months_cents: int
    entity_under_article_29_4_or_5: bool
    period_instalment_option_exercised: bool
    instalments: tuple[PriorPeriodInstalment | PeriodInstalment, ...]


@dataclass(frozen=True)
class CompanyTaxFacts:
    """Hechos del Impuesto sobre Sociedades que los *scope* del ticket necesitan.

    **Ningún campo se certifica por defecto.** `None` es «no consta» en todos los campos que el
    llamador declara, y un hecho que no consta es un hueco, no un cero ni un `False` optimista: con
    `adjustments_certified_complete=None` no hay agregado certificado; con
    `reversal_of_non_deductible_expense_applies=None` no se puede afirmar la ausencia de reversión
    de los arts. 11.5 y 11.6; con `loss_offset_limit_certified=None` el límite del art. 26.1 no
    está acreditado. `missing_facts()` publica esa lista y el puerto no ejecuta la cadena sin ella.

    Las correcciones llegan con la procedencia que las publica (W4-IS-01/03/04 y el delta del art.
    11.4); este puerto no las calcula ni las reinterpreta. Si los hechos dicen que al período le
    corresponde una reversión de los arts. 11.5 o 11.6, el agregado no puede estar certificado
    completo: la omisión de una reversión aplicable no es un agregado certificado (ADR 038 §17.9).

    El período impositivo se declara con sus **cierres acreditados** (`tax_period_start_date` y
    `tax_period_end_date`), no con un número de días: `tax_period_days` los cuenta inclusive y
    rechaza lo que excede de doce meses (art. 27 LIS). Ese techo admite 366 días cuando el ejercicio
    contiene el 29 de febrero.

    Los tres hechos de la cuota —`entity_applies_article_105` (art. 30.1, párrafo segundo),
    `net_tax_adjustments_certified_nil` (art. 30.2) y `entity_subject_to_article_30_bis`
    (art. 30 bis)— siguen la misma regla. El del art. 105 entra en `missing_facts()` porque cambia la
    base de la cuota íntegra; los dos del art. 30.2 y del art. 30 bis entran en
    `missing_net_tax_facts()` porque solo afectan a la cuota líquida.
    """

    accounting_result_cents: int | None = None
    net_turnover_previous_period_cents: int | None = None
    adjustments: tuple[tuple[str, int], ...] = ()
    adjustments_certified_complete: bool | None = None
    reversal_of_non_deductible_expense_applies: bool | None = None
    prior_period_loss_offset_cents: int | None = None
    loss_offset_limit_certified: bool | None = None
    entity_meets_article_101: bool | None = None
    entity_is_newly_created: bool | None = None
    positive_base_period_ordinal_as_new_entity: int | None = None
    entity_is_asset_holding: bool | None = None
    tax_period_start_date: date | None = None
    tax_period_end_date: date | None = None
    # Art. 30.1, párrafo segundo, y art. 105: la entidad aplica la reserva de nivelación y la base de
    # la cuota no es la del art. 10. `None` es «no consta»: sin declararlo, la cuota íntegra no se
    # determina, porque suponer que no aplica sería certificar un hecho del llamador.
    entity_applies_article_105: bool | None = None
    # Art. 30.2: acreditación explícita de que sobre la cuota íntegra no procede ninguna bonificación
    # ni deducción. `None` es «no consta» y entonces no hay cuota líquida; `False` declara que sí
    # proceden y el hueco tiene otro nombre. No entra en `missing_facts()`: la base y la cuota
    # íntegra del art. 30.1 se publican sin ella.
    net_tax_adjustments_certified_nil: bool | None = None
    # Art. 30 bis: la entidad está obligada a la tributación mínima. `None` es «no consta» y no
    # autoriza a publicar la líquida ordinaria como cuota del ejercicio.
    entity_subject_to_article_30_bis: bool | None = None
    payments_on_account: CompanyPayments | None = None

    def __post_init__(self) -> None:
        # Solo contradicciones: dos hechos que no pueden ser verdad a la vez, o un importe que no
        # es un dato del impuesto. Un hecho ausente (`None`) no es una contradicción.
        if self.reversal_of_non_deductible_expense_applies and self.adjustments_certified_complete:
            raise PortIncoherent(
                "los hechos declaran una reversión de los arts. 11.5 o 11.6 y el agregado de "
                "correcciones como completo: la reversión la publica W4-IS-11 y su omisión no es "
                "un agregado certificado"
            )
        if self.prior_period_loss_offset_cents is not None and self.prior_period_loss_offset_cents < 0:
            raise PortIncoherent("el importe compensado no puede ser negativo")
        if (
            self.net_turnover_previous_period_cents is not None
            and self.net_turnover_previous_period_cents < 0
        ):
            raise PortIncoherent("la cifra de negocios del período anterior no puede ser negativa")
        if (
            self.positive_base_period_ordinal_as_new_entity is not None
            and self.positive_base_period_ordinal_as_new_entity < 0
        ):
            raise PortIncoherent("el ordinal del período positivo no puede ser negativo")
        _check_tax_period(self.tax_period_start_date, self.tax_period_end_date)

    @property
    def tax_period_days(self) -> int | None:
        """Días del período, inclusive: cierre − inicio + 1. `None` si falta alguna de las fechas."""
        return _period_days(self.tax_period_start_date, self.tax_period_end_date)

    def missing_facts(self) -> tuple[str, ...]:
        """Hechos sin los que la cadena del IS no se ejecuta. Un hueco no es un cero."""
        out: list[str] = []
        for name, value in (
            ("accounting_result_cents", self.accounting_result_cents),
            ("net_turnover_previous_period_cents", self.net_turnover_previous_period_cents),
            ("adjustments_certified_complete", self.adjustments_certified_complete),
            (
                "reversal_of_non_deductible_expense_applies",
                self.reversal_of_non_deductible_expense_applies,
            ),
            ("prior_period_loss_offset_cents", self.prior_period_loss_offset_cents),
            ("loss_offset_limit_certified", self.loss_offset_limit_certified),
            ("entity_meets_article_101", self.entity_meets_article_101),
            ("entity_is_newly_created", self.entity_is_newly_created),
            ("entity_is_asset_holding", self.entity_is_asset_holding),
            ("tax_period_start_date", self.tax_period_start_date),
            ("tax_period_end_date", self.tax_period_end_date),
            ("entity_applies_article_105", self.entity_applies_article_105),
        ):
            if value is None:
                out.append(name)
        if (
            self.entity_is_newly_created is not None
            and self.entity_is_newly_created
            and self.positive_base_period_ordinal_as_new_entity is None
        ):
            # El ordinal solo se exige cuando la entidad es de nueva creación (art. 29.1).
            out.append("positive_base_period_ordinal_as_new_entity")
        return tuple(out)

    def missing_net_tax_facts(self) -> tuple[str, ...]:
        """Hechos sin los que la cuota líquida del art. 30.2 no se publica.

        No están en `missing_facts()` a propósito: la base del art. 10 y la cuota íntegra del
        art. 30.1 se determinan sin ellos, y fundir las dos listas obligaría a renunciar a la íntegra
        por no tener la acreditación de la líquida. La ausencia de estos dos hechos deja la cuota
        líquida `unavailable` con su nombre y no toca las magnitudes del art. 30.1.
        """
        out: list[str] = []
        if self.net_tax_adjustments_certified_nil is None:
            out.append("net_tax_adjustments_certified_nil")
        if self.entity_subject_to_article_30_bis is None:
            out.append("entity_subject_to_article_30_bis")
        return tuple(out)


@dataclass(frozen=True)
class ReductionFact:
    """Reducción del art. 20 ya calculada por el *scope* de su ticket, con su origen."""

    reduction_amount_cents: int
    origin: str = "RegionalOwn"
    replaced_state_reduction_cents: int | None = None

    def __post_init__(self) -> None:
        if self.reduction_amount_cents < 0:
            raise PortIncoherent("una reducción negativa no es una reducción")
        if self.origin not in REDUCTION_ORIGINS:
            raise PortIncoherent(f"origen de reducción desconocido: {self.origin!r}")
        if (
            self.replaced_state_reduction_cents is not None
            and self.origin != "RegionalImprovementOfStateReduction"
        ):
            raise PortIncoherent(
                "solo la mejora autonómica de una reducción estatal sustituye un importe estatal "
                "(Ley 22/2009 art. 48.1.a)"
            )
        if self.replaced_state_reduction_cents is not None and self.replaced_state_reduction_cents < 0:
            raise PortIncoherent("el importe estatal sustituido no puede ser negativo")


GIFT_FACT_TICKETS: dict[str, tuple[str, ...]] = {
    # Arts. 618, 619 y 623 CC y art. 3.1 ISD: la calificación del acto la publican los hechos y el
    # sujeto pasivo del art. 5.b) lo publica su ticket. Sin ellos no hay hecho imponible que medir.
    "liberality_proven": ("W5-ISD-01",),
    "donee_acceptance_proven": ("W5-ISD-01",),
    "merit_or_service_rendered_to_donor": ("W5-ISD-01",),
    "service_constitutes_payable_debt": ("W5-ISD-01",),
    "donee_bears_charge_below_value": ("W5-ISD-01",),
    "onerous_consideration_paid": ("W5-ISD-01",),
    "title_is_succession_or_life_insurance": ("W5-ISD-01",),
    "assets_covered_by_article_20_6": ("W5-ISD-01",),
    "recipient_is_legal_person": ("W5-ISD-02",),
    "recipient_is_physical_person": ("W5-ISD-02",),
    "asset_value_cents": ("W5-ISD-01",),
    "relationship_group": ("W5-ISD-01",),
    "preexisting_wealth_cents": ("W5-ISD-01",),
}


@dataclass(frozen=True)
class GiftTaxFacts:
    """Hechos de una donación genuina y separable, ya calificados por el llamador.

    **Ningún campo se presume.** `None` es «no consta»: el puerto no presume donación (ánimo de
    liberalidad), ni aceptación del donatario, ni que el acto sea gratuito y no remuneratorio, ni
    competencia autonómica, ni parentesco del art. 20.2, ni ausencia de reversión. Los hechos de los
    arts. 618, 619 y 623 CC y del art. 3.1 ISD los declara quien califica; `missing_facts()` los
    nombra y el adaptador no se ejecuta sin ellos.

    Un valor, una carga, una deuda o un patrimonio preexistente negativos no son datos del impuesto
    y se rechazan en vez de corregirse (ADR 003 §4.4).
    """

    asset_value_cents: int | None = None
    deductible_charges_cents: int | None = None
    deductible_debts_cents: int | None = None
    relationship_group: str | None = None
    preexisting_wealth_cents: int | None = None
    state_reductions: tuple[ReductionFact, ...] = ()
    regional_reductions: tuple[ReductionFact, ...] = ()
    regional_reductions_regulated: bool | None = None
    regional_regulation_applicable: bool | None = None
    regional_scale_approved: bool | None = None
    regional_coefficients_approved: bool | None = None
    donation_formalized_in_public_deed: bool | None = None
    liberality_proven: bool | None = None
    donee_acceptance_proven: bool | None = None
    merit_or_service_rendered_to_donor: bool | None = None
    service_constitutes_payable_debt: bool | None = None
    donee_bears_charge_below_value: bool | None = None
    onerous_consideration_paid: bool | None = None
    title_is_succession_or_life_insurance: bool | None = None
    assets_covered_by_article_20_6: bool | None = None
    recipient_is_legal_person: bool | None = None
    recipient_is_physical_person: bool | None = None
    real_obligation_to_contribute: bool | None = None
    real_estate_located_abroad: bool | None = None
    taxpayer_or_donor_not_resident: bool | None = None

    def __post_init__(self) -> None:
        for name, value in (
            ("asset_value", self.asset_value_cents),
            ("deductible_charges", self.deductible_charges_cents),
            ("deductible_debts", self.deductible_debts_cents),
            ("preexisting_wealth", self.preexisting_wealth_cents),
        ):
            if value is not None and value < 0:
                raise PortIncoherent(f"{name} negativo: no es un dato del impuesto")
        if self.relationship_group is not None and self.relationship_group not in RELATIONSHIP_GROUPS:
            raise PortIncoherent(f"grupo de parentesco desconocido: {self.relationship_group!r}")

    def missing_facts(self) -> tuple[str, ...]:
        """Hechos sin los que la calificación y la liquidación no existen. No se presumen."""
        out: list[str] = []
        for name, value in (
            ("liberality_proven", self.liberality_proven),
            ("donee_acceptance_proven", self.donee_acceptance_proven),
            ("merit_or_service_rendered_to_donor", self.merit_or_service_rendered_to_donor),
            ("service_constitutes_payable_debt", self.service_constitutes_payable_debt),
            ("donee_bears_charge_below_value", self.donee_bears_charge_below_value),
            ("onerous_consideration_paid", self.onerous_consideration_paid),
            ("title_is_succession_or_life_insurance", self.title_is_succession_or_life_insurance),
            ("assets_covered_by_article_20_6", self.assets_covered_by_article_20_6),
            ("recipient_is_legal_person", self.recipient_is_legal_person),
            ("recipient_is_physical_person", self.recipient_is_physical_person),
            ("asset_value_cents", self.asset_value_cents),
            ("relationship_group", self.relationship_group),
            ("preexisting_wealth_cents", self.preexisting_wealth_cents),
        ):
            if value is None:
                out.append(name)
        return tuple(out)


def _missing_facts_result(
    missing: Sequence[str],
    tickets: dict[str, tuple[str, ...]],
    *,
    tax_label: str,
) -> PortResult:
    """El hueco por hechos: nombra los que faltan y los tickets que los publican, sin cifra."""
    blocked: list[str] = []
    for name in missing:
        for ticket in tickets.get(name, ()):
            if ticket not in blocked:
                blocked.append(ticket)
    return PortResult(
        state=states.State.UNAVAILABLE,
        reason=(
            f"{tax_label}: los hechos no declaran {', '.join(missing)}; un hecho que no consta no "
            "es un cero ni un `False`, así que no se ejecuta el *scope* y no se publica ninguna "
            "magnitud"
        ),
        blocked_by=tuple(blocked),
    )


def _required_money(value: int | None, name: str) -> int:
    if value is None:
        raise PortIncoherent(f"el hecho {name} no consta y no se sustituye por cero")
    return value


def _required_bool(value: bool | None, name: str) -> bool:
    if value is None:
        raise PortIncoherent(f"el hecho {name} no consta y no se presume")
    return value


# --------------------------------------------------------------------------- #
# Puertos conectados a la ejecución real de Catala
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class CatalaCompanyTaxPort:
    """IS de un ejercicio con la base, el tipo, la cuota íntegra y la líquida ejecutados en Catala.

    Lo que este puerto **sí** determina: la base imponible (`LisTaxableBase`), el régimen de tipos
    (`LisTaxRate`) y la cuota íntegra del art. 30.1 (`LisGrossTax`), cada uno con la huella de su
    módulo y el estado de `docs/COVERAGE.md`. La cuota **líquida** del art. 30.2 solo se determina en
    el caso acreditado nulo de bonificaciones y deducciones (`LisNetTax`); fuera de él el término se
    publica `unavailable` con `cuota_liquida_is` y la íntegra sigue publicada como `determinations`.
    W4-IS-08 contrasta cada pago acreditado. El saldo se publica aparte de la carga.

    **La íntegra no es la líquida.** La cuota del art. 30.1 se publica con nombre propio
    (`impuesto_sociedades.cuota_integra`) y **nunca** como importe del término mientras falte la
    líquida: un consumidor que sume la íntegra como carga del ejercicio está publicando una magnitud
    intermedia. Lo mismo vale para la líquida ordinaria, que tampoco es la cuota a ingresar.

    **Régimen de tipos, distinguido.** `LisTaxRate` publica *siempre* un `single_tax_rate`, y con la
    escala aplicable ese valor es el 25 por ciento testigo, no el tipo del ejercicio. Por eso, cuando
    `scale_applies` es cierto, la determinación `impuesto_sociedades.single_tax_rate` **no** se
    publica: se publica la escala real que llega de `applicable_scale`, tramo a tramo, con nombre
    propio (`...applicable_scale.first_bracket_limit` y `...first_bracket_rate`). Solo cuando
    `single_tax_rate_applies` es cierto el tipo único es una determinación del ejercicio.

    **Base negativa y base desconocida son estados distintos.** Con base negativa la base se publica
    con su importe negativo y la cuota no existe (art. 26: se compensa en períodos siguientes), con
    `blocked_by` vacío: no falta ningún hecho. Con la base sin determinar no se publica ninguna
    magnitud y `blocked_by` nombra los hechos y los tickets que los publican.

    **Hechos explícitos.** Si `missing_facts()` no está vacío, no se ejecuta ningún *scope*: el
    puerto devuelve `unavailable` nombrando los hechos que faltan y los tickets que los publican. Los
    dos hechos del art. 30.2 y del art. 30 bis viven en `missing_net_tax_facts()` y no bloquean la
    cadena hasta la cuota íntegra.
    """

    facts: CompanyTaxFacts
    # La cuota líquida del art. 30.2 no es un ticket: es la pieza que falta cuando el llamador no
    # acredita el caso nulo de bonificaciones y deducciones o cuando la entidad tributa al art. 30 bis.
    blocked_by: tuple[str, ...] = ("cuota_liquida_is",)

    def company_tax(self, request: PortRequest) -> PortResult:
        missing = self.facts.missing_facts()
        if missing:
            return _missing_facts_result(
                missing,
                COMPANY_FACT_TICKETS,
                tax_label="el Impuesto sobre Sociedades no se ejecuta",
            )
        try:
            outcome = _lis_taxable_base(self.facts)
            status = outcome.outcome.base_status
            amounts = outcome.outcome.amounts.value
        except vc.BridgeUnavailable as error:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=f"la cadena del IS no se pudo ejecutar: {error}",
                blocked_by=("clerk-build",),
            )
        except vc.ScopeError as error:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=f"el *scope* de la base del IS no publicó su salida: {error}",
                blocked_by=("W4-IS-07",),
            )

        status_label = str(status.code)
        status_evidence = vc.evidence(
            "Lis_taxable_base",
            "LisTaxableBase",
            "outcome.base_status",
            f"art. 10.1 y 10.3: estado del contrato de la base ({status_label})",
        )
        if amounts is None:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la base del art. 10 no se publica con el estado {status_label}: el agregado de "
                    "correcciones o la acreditación del límite del art. 26.1 no están completos, y "
                    "una ausencia no es una base cero"
                ),
                blocked_by=("W4-IS-07",),
                evidence=(status_evidence,),
                determinations=(
                    Determination(
                        name="impuesto_sociedades.taxable_base",
                        state=states.State.UNAVAILABLE,
                        evidence=(status_evidence,),
                    ),
                ),
            )

        base_cents = int(amounts.taxable_base)
        income_cents = int(amounts.income_before_loss_offset)
        offset_cents = _required_money(
            self.facts.prior_period_loss_offset_cents, "prior_period_loss_offset_cents"
        )
        base_evidence = vc.evidence(
            "Lis_taxable_base",
            "LisTaxableBase",
            "outcome.amounts.taxable_base",
            (
                f"art. 10.1 y 10.3: renta del período {_eur(income_cents)} menos compensación "
                f"{_eur(offset_cents)}; el límite del art. 26.1 lo "
                "aplica su dueño (W4-IS-05)"
            ),
            value_cents=base_cents,
        )

        base_determination = Determination(
            "impuesto_sociedades.taxable_base",
            states.State.DETERMINED,
            base_cents,
            evidence=(base_evidence,),
        )

        try:
            rate = _lis_tax_rate(self.facts)
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la base imponible está determinada ({_eur(base_cents)}) pero el tipo del art. 29 "
                    f"no se pudo ejecutar: {error}"
                ),
                blocked_by=("W4-IS-06",),
                evidence=(status_evidence, base_evidence),
                determinations=(base_determination,),
            )

        scale_applies = bool(rate.scale_applies)
        single_applies = bool(rate.single_tax_rate_applies)
        regime_evidence: tuple[states.Evidence, ...]
        regime_determinations: tuple[Determination, ...]
        regime_text: str
        if scale_applies:
            # La escala sustituye al tipo único: el `single_tax_rate` que publica el *scope* es el
            # 25 por ciento testigo y no se certifica como el tipo del ejercicio.
            brackets = _scale_brackets(rate.applicable_scale)
            if not brackets:
                return PortResult(
                    state=states.State.UNAVAILABLE,
                    reason=(
                        f"la base imponible está determinada ({_eur(base_cents)}) pero el *scope* del "
                        "tipo declara aplicable la escala del art. 29.1 y no publica ningún tramo: no "
                        "se sustituye por el tipo único testigo"
                    ),
                    blocked_by=("W4-IS-06",),
                    evidence=(status_evidence, base_evidence),
                    determinations=(base_determination,),
                )
            regime_determinations = tuple(
                Determination(
                    name,
                    states.State.DETERMINED,
                    amount_cents=limit,
                    evidence=(
                        vc.evidence(
                            "Lis_tax_rate",
                            "LisTaxRate",
                            "applicable_scale",
                            f"art. 29.1 y DT 44.ª.2.a): {detail}",
                            value_cents=limit,
                        ),
                    ),
                )
                if limit is not None
                else Determination(
                    name,
                    states.State.DETERMINED,
                    rate_text=bracket_rate,
                    evidence=(
                        vc.evidence(
                            "Lis_tax_rate",
                            "LisTaxRate",
                            "applicable_scale",
                            f"art. 29.1 y DT 44.ª.2.a): {detail}",
                        ),
                    ),
                )
                for name, limit, bracket_rate, detail in brackets
            )
            regime_evidence = tuple(
                item.evidence[0] for item in regime_determinations if item.evidence
            )
            regime_text = "la escala del art. 29.1 y DT 44.ª.2.a) (" + _scale_summary(brackets) + ")"
        elif single_applies:
            rate_text = str(rate.single_tax_rate.to_json()).strip('"')
            rate_evidence = vc.evidence(
                "Lis_tax_rate",
                "LisTaxRate",
                "single_tax_rate",
                f"art. 29.1 y DT 44.ª: tipo único aplicable del ejercicio {rate_text}",
            )
            # El tipo no lleva importe: es una fracción (`"1/4"`) y no se suma a ninguna carga.
            regime_determinations = (
                Determination(
                    "impuesto_sociedades.single_tax_rate",
                    states.State.DETERMINED,
                    rate_text=rate_text,
                    evidence=(rate_evidence,),
                ),
            )
            regime_evidence = (rate_evidence,)
            regime_text = f"el tipo único del art. 29.1 ({rate_text})"
        else:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la base imponible está determinada ({_eur(base_cents)}) pero el *scope* del tipo "
                    "no declara aplicable ni el tipo único del art. 29.1 ni su escala: el régimen de "
                    "tipos no está determinado y no se publica como si lo estuviera"
                ),
                blocked_by=("W4-IS-06",),
                evidence=(status_evidence, base_evidence),
                determinations=(base_determination,),
            )

        determinations_before_gross = (base_determination,) + regime_determinations
        evidence_before_gross = (status_evidence, base_evidence) + regime_evidence

        try:
            gross = _lis_gross_tax(self.facts)
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la base imponible ({_eur(base_cents)}) y {regime_text} están determinados, pero "
                    f"la cuota íntegra del art. 30.1 no se pudo ejecutar: {error}"
                ),
                blocked_by=("W4-IS-30",),
                evidence=evidence_before_gross,
                determinations=determinations_before_gross,
            )

        gross_status = str(gross.outcome.gross_tax_status.code)
        gross_cents = (
            None if gross.outcome.gross_tax.value is None else int(gross.outcome.gross_tax.value)
        )
        gross_status_evidence = vc.evidence(
            "Lis_gross_tax",
            "LisGrossTax",
            "outcome.gross_tax_status",
            f"art. 30.1: estado de la cuota íntegra ({gross_status})",
        )

        if gross_status == "TaxableBaseNotPositive":
            # Art. 26: la base negativa no se grava y se compensa en períodos siguientes. La base es
            # un hecho determinado —se publica con su importe negativo— y lo que falta no es un dato:
            # por eso `blocked_by` va vacío y este estado no se confunde con el de la base sin
            # determinar, que sí nombra hechos y tickets.
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"arts. 10.1 y 26: la base imponible es negativa ({_eur(base_cents)}) y no se "
                    "grava; se compensa en los períodos impositivos siguientes, así que no hay cuota "
                    "íntegra del art. 30.1 ni líquida del art. 30.2. No es una cuota cero —la base "
                    "está determinada— ni un importe desconocido"
                ),
                blocked_by=(),
                evidence=evidence_before_gross + (gross_status_evidence,),
                determinations=determinations_before_gross,
            )

        if gross_status != "GrossTaxDetermined" or gross_cents is None:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la base imponible ({_eur(base_cents)}) y {regime_text} están determinados, pero "
                    f"la cuota íntegra del art. 30.1 no se publica con el estado {gross_status}: la "
                    "cuota líquida del art. 30.2 opera sobre una cuota íntegra que no existe y no se "
                    "sustituye por cero"
                ),
                blocked_by=("cuota_integra_is",),
                evidence=evidence_before_gross + (gross_status_evidence,),
                determinations=determinations_before_gross,
            )

        gross_evidence = vc.evidence(
            "Lis_gross_tax",
            "LisGrossTax",
            "outcome.gross_tax",
            (
                f"art. 30.1: cuota íntegra del período sobre una base de {_eur(base_cents)} con "
                f"{regime_text}"
            ),
            value_cents=gross_cents,
        )
        gross_determination = Determination(
            "impuesto_sociedades.cuota_integra",
            states.State.DETERMINED,
            gross_cents,
            evidence=(gross_evidence,),
        )
        determinations_with_gross = determinations_before_gross + (gross_determination,)
        evidence_with_gross = evidence_before_gross + (gross_evidence,)

        missing_net = self.facts.missing_net_tax_facts()
        if missing_net:
            tickets = tuple(
                dict.fromkeys(
                    ticket for name in missing_net for ticket in COMPANY_FACT_TICKETS.get(name, ())
                )
            )
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la cuota íntegra del art. 30.1 está determinada ({_eur(gross_cents)}) y se "
                    f"publica aparte, pero la cuota líquida del art. 30.2 no: falta "
                    f"{', '.join(missing_net)}. La líquida exige acreditar que no procede ninguna "
                    "bonificación ni deducción y que la entidad no tributa al art. 30 bis, y la "
                    "íntegra no la sustituye"
                ),
                blocked_by=tickets or self.blocked_by,
                evidence=evidence_with_gross,
                determinations=determinations_with_gross,
            )

        try:
            net = _lis_net_tax(self.facts)
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la cuota íntegra del art. 30.1 está determinada ({_eur(gross_cents)}), pero el "
                    f"*scope* de la cuota líquida del art. 30.2 no se pudo ejecutar: {error}"
                ),
                blocked_by=("cuota_liquida_is",),
                evidence=evidence_with_gross,
                determinations=determinations_with_gross,
            )

        net_status = str(net.outcome.net_tax_status.code)
        net_cents = None if net.outcome.net_tax.value is None else int(net.outcome.net_tax.value)
        net_status_evidence = vc.evidence(
            "Lis_net_tax",
            "LisNetTax",
            "outcome.net_tax_status",
            f"art. 30.2: estado de la cuota líquida ({net_status})",
        )
        if net_status != "NetTaxDetermined" or net_cents is None:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"la cuota íntegra del art. 30.1 está determinada ({_eur(gross_cents)}), pero la "
                    f"cuota líquida del art. 30.2 no se publica con el estado {net_status}: "
                    "hay bonificaciones o deducciones aplicables, su ausencia no consta, la entidad "
                    "tributa al art. 30 bis o el caso nulo no está acreditado. Ningún módulo modela "
                    "esos ajustes, así que no hay cifra"
                ),
                blocked_by=self.blocked_by,
                evidence=evidence_with_gross + (net_status_evidence,),
                determinations=determinations_with_gross,
            )

        net_evidence = vc.evidence(
            "Lis_net_tax",
            "LisNetTax",
            "outcome.net_tax",
            (
                "art. 30.2: cuota líquida ordinaria con el caso acreditado nulo de bonificaciones y "
                f"deducciones sobre la cuota íntegra de {_eur(gross_cents)}; no es la cuota a ingresar"
            ),
            value_cents=net_cents,
        )
        net_determination = Determination(
            "impuesto_sociedades.cuota_liquida",
            states.State.DETERMINED,
            net_cents,
            evidence=(net_evidence,),
        )
        ordinary = PortResult(
            state=states.State.DETERMINED,
            amount_cents=net_cents,
            blocked_by=("cuota_diferencial_is",),
            evidence=evidence_with_gross + (net_evidence,),
            determinations=determinations_with_gross + (net_determination,),
        )
        payments = self.facts.payments_on_account
        if payments is None:
            return ordinary
        try:
            paid, proof = _lis_payments(payments, rate)
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            return replace(ordinary, reason=f"sin diferencial del IS: {error}",
                           blocked_by=("cuota_diferencial_is", "W4-IS-08"))
        balance = net_cents - paid
        # El saldo es una conciliación, no una salida ficticia del módulo del modelo 202.
        reconciliation = states.Evidence(
            "contrato", "impuesto_sociedades.cuota_diferencial",
            f"cuota líquida ordinaria ({net_cents}) menos pagos acreditados ({paid}), en céntimos",
            value_cents=balance,
        )
        differential = Determination(
            reconciliation.reference, states.State.DETERMINED, balance,
            evidence=(net_evidence, *proof, reconciliation),
        )
        return replace(ordinary, blocked_by=(), evidence=(*ordinary.evidence, *proof, reconciliation),
                       determinations=(*ordinary.determinations, differential))


def _lis_payments(facts: CompanyPayments, rate: Any) -> tuple[int, tuple[states.Evidence, ...]]:
    module = "Lis_instalment_payment"
    scope = "LisInstalmentPaymentObligation"
    withheld = facts.withholdings_and_payments_on_account_cents
    turnover = facts.net_turnover_previous_twelve_months_cents
    if (type(withheld) is not int or type(turnover) is not int
            or type(facts.entity_under_article_29_4_or_5) is not bool
            or type(facts.period_instalment_option_exercised) is not bool or facts.instalments is None):
        raise vc.ScopeError("faltan hechos del art. 40 o retenciones del ejercicio")
    if min(withheld, turnover) < 0 or len(facts.instalments) > 3:
        raise PortIncoherent("retenciones, cifra de negocios o número de pagos fuera de dominio")
    obligation = vc.run(
        module, scope, LIS_PACKAGE,
        entity_under_article_29_4_or_5=vc.boolean(facts.entity_under_article_29_4_or_5),
        net_turnover_previous_twelve_months=vc.money(turnover),
        period_instalment_option_exercised=vc.boolean(facts.period_instalment_option_exercised),
    )
    required = obligation.instalment_payment_required.value
    current = obligation.period_instalment_modality_applies.value
    proof = [
        states.Evidence("hecho", "payments_on_account.withholdings_and_payments_on_account_cents",
                        "retenciones e ingresos a cuenta del ejercicio", value_cents=withheld),
        vc.evidence(module, scope, "instalment_payment_required", f"obligación de pago = {required}"),
        vc.evidence(module, scope, "period_instalment_modality_applies", f"art. 40.3 = {current}"),
    ]
    if not required and facts.instalments:
        raise PortIncoherent("pagos declarados para una entidad exenta del art. 40.1")
    if current and turnover >= 1_000_000_000:
        raise vc.ScopeError("la DA 14.ª queda fuera del contrato de W4-IS-08")
    paid = 0
    for index, item in enumerate(facts.instalments, 1):
        if not isinstance(item, PeriodInstalment if current else PriorPeriodInstalment):
            raise PortIncoherent("el pago declarado contradice la modalidad del art. 40")
        if any(type(value) is not int for value in vars(item).values()):
            raise vc.ScopeError(f"faltan importes del pago fraccionado {index}")
        if isinstance(item, PeriodInstalment):
            if not rate.single_tax_rate_applies or rate.scale_applies:
                raise vc.ScopeError("el art. 40.3 necesita un tipo único, no el testigo de la escala")
            scope = "LisPeriodInstalmentPayment"
            result = vc.run(
                module, scope, LIS_PACKAGE,
                partial_period_taxable_base=vc.money(item.partial_period_taxable_base_cents),
                applicable_tax_rate=rate.single_tax_rate,
                period_bonuses=vc.money(item.period_bonuses_cents),
                withholdings_and_payments_on_account=vc.money(item.withholdings_and_payments_on_account_cents),
                prior_instalments_of_the_period=vc.money(paid),
            )
        else:
            scope = "LisPriorPeriodInstalmentPayment"
            result = vc.run(
                module, scope, LIS_PACKAGE,
                prior_period_gross_tax=vc.money(item.prior_period_gross_tax_cents),
                prior_period_deductions_and_bonuses=vc.money(item.prior_period_deductions_and_bonuses_cents),
                prior_period_withholdings_and_payments_on_account=vc.money(
                    item.prior_period_withholdings_and_payments_on_account_cents),
            )
        payment = vc.reading(module, scope, result, "instalment_payment_amount")
        if item.paid_cents < 0 or item.paid_cents != payment.value:
            raise PortIncoherent(f"el pago acreditado {index} no concuerda con W4-IS-08")
        paid += item.paid_cents
        proof.append(payment.evidence(f"pago fraccionado {index} acreditado"))
    return withheld + paid, tuple(proof)


@dataclass(frozen=True)
class CatalaGiftTaxPort:
    """ISD de una donación genuina con la liquidación ordinaria gallega ejecutada en Catala.

    El puerto exige que los hechos ya estén calificados como acto gratuito separable: una
    remuneración no es una donación y este puerto no la convierte en una. El adaptador
    `GaliciaIsdOrdinaryLiquidation` decide el desenlace con tres valores; los dos que no son
    `Determined` no entregan importe.

    El sujeto pasivo del art. 5.b) entra como hecho (`recipient_is_physical_person`) y **no** como
    acreditación de `W5-ISD-02`: la cuota es la del adaptador, no una firma
    del contribuyente.
    """

    facts: GiftTaxFacts
    blocked_by: tuple[str, ...] = ("W5-ISD-02 (sujeto pasivo)",)

    def gift_tax(self, request: PortRequest) -> PortResult:
        missing = self.facts.missing_facts()
        if missing:
            return _missing_facts_result(
                missing,
                GIFT_FACT_TICKETS,
                tax_label="el ISD de la donación no se ejecuta",
            )
        try:
            outcome = _galicia_ordinary_liquidation(self.facts)
        except vc.BridgeUnavailable as error:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=f"la cadena gallega del ISD no se pudo ejecutar: {error}",
                blocked_by=("clerk-build",),
            )
        except vc.ScopeError as error:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=f"el adaptador gallego no publicó su salida: {error}",
                blocked_by=("W5-ISD-GA-01",),
            )

        status_label = str(outcome.liquidation_status.code)
        status_evidence = vc.evidence(
            "Galicia_isd_ordinary_liquidation",
            "GaliciaIsdOrdinaryLiquidation",
            "liquidation_status",
            f"ISD arts. 3.1, 3.2 y 5.b): desenlace de la liquidación ({status_label})",
        )
        if status_label == "NotSubjectArticle3Two":
            return PortResult(
                state=states.State.NOT_APPLICABLE,
                reason=(
                    "art. 3.2 ISD: el incremento de patrimonio lo obtiene una persona jurídica y no "
                    "está sujeto a este impuesto; no hay cuota que sumar"
                ),
                blocked_by=(),
                evidence=(status_evidence,),
            )
        if status_label != "Determined" or outcome.tax_liability.value is None:
            return PortResult(
                state=states.State.UNAVAILABLE,
                reason=(
                    f"el adaptador devuelve {status_label}: las entradas no acreditan un hecho "
                    "imponible lucrativo de esta liquidación o caen fuera de su dominio territorial; "
                    "no se presume la donación ni se publica un importe"
                ),
                blocked_by=self.blocked_by,
                evidence=(status_evidence,),
            )

        determinations: list[Determination] = []
        for name, output, detail in (
            ("isd.taxable_base", "taxable_base", "ISD arts. 9.1.b), 16 y 17: base imponible"),
            (
                "isd.taxable_base_after_reductions",
                "taxable_base_after_reductions",
                "ISD art. 20.5: base liquidable una vez aplicadas las reducciones",
            ),
            ("isd.gross_tax", "gross_tax", "ISD arts. 21 y 22: cuota íntegra con una sola tarifa"),
            ("isd.tax_liability", "tax_liability", "ISD art. 22 y art. 10 gallego: cuota tributaria"),
        ):
            value = getattr(outcome, output).value
            if value is None:
                continue
            cents = int(value)
            determinations.append(
                Determination(
                    name,
                    states.State.DETERMINED,
                    cents,
                    evidence=(
                        vc.evidence(
                            "Galicia_isd_ordinary_liquidation",
                            "GaliciaIsdOrdinaryLiquidation",
                            output,
                            detail,
                            value_cents=cents,
                        ),
                    ),
                )
            )
        coefficient = outcome.multiplier_coefficient.value
        if coefficient is not None:
            determinations.append(
                Determination(
                    "isd.multiplier_coefficient",
                    states.State.DETERMINED,
                    rate_text=str(coefficient.to_json()).strip('"'),
                    evidence=(
                        vc.evidence(
                            "Galicia_isd_ordinary_liquidation",
                            "GaliciaIsdOrdinaryLiquidation",
                            "multiplier_coefficient",
                            "ISD art. 22: coeficiente multiplicador aplicable",
                        ),
                    ),
                )
            )

        liability_cents = int(outcome.tax_liability.value)
        return PortResult(
            state=states.State.DETERMINED,
            amount_cents=liability_cents,
            blocked_by=self.blocked_by,
            evidence=tuple(item.evidence[0] for item in determinations if item.evidence),
            determinations=tuple(determinations),
        )


def _lis_taxable_base(facts: CompanyTaxFacts) -> Any:
    module = vc.module("Lis_taxable_base", LIS_PACKAGE)
    adjustments = vc.array(
        [
            module.LisTaxAdjustment(adjustment_amount=vc.money(cents))
            for _, cents in facts.adjustments
        ]
    )
    return vc.run(
        "Lis_taxable_base",
        "LisTaxableBase",
        LIS_PACKAGE,
        accounting_result=vc.money(_required_money(facts.accounting_result_cents, "accounting_result_cents")),
        tax_adjustments=adjustments,
        adjustments_certification=vc.enum(
            module.LisAdjustmentsCertification,
            "AdjustmentsCertifiedComplete"
            if _required_bool(facts.adjustments_certified_complete, "adjustments_certified_complete")
            else "AdjustmentsCertifiedIncomplete",
        ),
        prior_period_loss_offset=vc.money(
            _required_money(facts.prior_period_loss_offset_cents, "prior_period_loss_offset_cents")
        ),
        loss_offset_limit_certification=vc.enum(
            module.LisLossOffsetLimitCertification,
            "LossOffsetLimitCertified"
            if _required_bool(facts.loss_offset_limit_certified, "loss_offset_limit_certified")
            else "LossOffsetLimitNotCertified",
        ),
    )


def _lis_tax_rate(facts: CompanyTaxFacts) -> Any:
    days = facts.tax_period_days
    if days is None:
        raise PortIncoherent(
            "el período impositivo necesita sus dos fechas acreditadas: sin cierre no hay días del "
            "art. 27 LIS y no se supone un ejercicio natural"
        )
    return vc.run(
        "Lis_tax_rate",
        "LisTaxRate",
        LIS_PACKAGE,
        net_turnover_previous_period=vc.money(
            _required_money(
                facts.net_turnover_previous_period_cents, "net_turnover_previous_period_cents"
            )
        ),
        entity_meets_article_101=vc.boolean(
            _required_bool(facts.entity_meets_article_101, "entity_meets_article_101")
        ),
        entity_is_newly_created=vc.boolean(
            _required_bool(facts.entity_is_newly_created, "entity_is_newly_created")
        ),
        positive_base_period_ordinal_as_new_entity=vc.integer(
            _required_money(
                facts.positive_base_period_ordinal_as_new_entity,
                "positive_base_period_ordinal_as_new_entity",
            )
        ),
        entity_is_asset_holding_entity=vc.boolean(
            _required_bool(facts.entity_is_asset_holding, "entity_is_asset_holding")
        ),
        tax_period_days=vc.integer(days),
    )


def _gross_tax_inputs(facts: CompanyTaxFacts) -> dict[str, Any]:
    """Las trece entradas del adaptador de la cuota íntegra, tal cual las declaran los hechos.

    Las comparten `Lis_gross_tax` y `Lis_net_tax`: la cuota líquida del art. 30.2 encadena la íntegra
    con el mismo contrato, así que la lista se escribe una sola vez y ningún puerto la reinterpreta.
    """
    days = facts.tax_period_days
    if days is None:
        raise PortIncoherent(
            "el período impositivo necesita sus dos fechas acreditadas: sin cierre no hay días del "
            "art. 27 LIS y no se supone un ejercicio natural"
        )
    base_module = vc.module("Lis_taxable_base", LIS_PACKAGE)
    return {
        "accounting_result": vc.money(
            _required_money(facts.accounting_result_cents, "accounting_result_cents")
        ),
        "tax_adjustments": vc.array(
            [
                base_module.LisTaxAdjustment(adjustment_amount=vc.money(cents))
                for _, cents in facts.adjustments
            ]
        ),
        "adjustments_certification": vc.enum(
            base_module.LisAdjustmentsCertification,
            "AdjustmentsCertifiedComplete"
            if _required_bool(facts.adjustments_certified_complete, "adjustments_certified_complete")
            else "AdjustmentsCertifiedIncomplete",
        ),
        "prior_period_loss_offset": vc.money(
            _required_money(facts.prior_period_loss_offset_cents, "prior_period_loss_offset_cents")
        ),
        "loss_offset_limit_certification": vc.enum(
            base_module.LisLossOffsetLimitCertification,
            "LossOffsetLimitCertified"
            if _required_bool(facts.loss_offset_limit_certified, "loss_offset_limit_certified")
            else "LossOffsetLimitNotCertified",
        ),
        "net_turnover_previous_period": vc.money(
            _required_money(
                facts.net_turnover_previous_period_cents, "net_turnover_previous_period_cents"
            )
        ),
        "entity_meets_article_101": vc.boolean(
            _required_bool(facts.entity_meets_article_101, "entity_meets_article_101")
        ),
        "entity_is_newly_created": vc.boolean(
            _required_bool(facts.entity_is_newly_created, "entity_is_newly_created")
        ),
        "positive_base_period_ordinal_as_new_entity": vc.integer(
            _required_money(
                facts.positive_base_period_ordinal_as_new_entity,
                "positive_base_period_ordinal_as_new_entity",
            )
        ),
        "entity_is_asset_holding_entity": vc.boolean(
            _required_bool(facts.entity_is_asset_holding, "entity_is_asset_holding")
        ),
        "tax_period_days": vc.integer(days),
        "entity_applies_article_105": vc.boolean(
            _required_bool(facts.entity_applies_article_105, "entity_applies_article_105")
        ),
    }


def _lis_gross_tax(facts: CompanyTaxFacts) -> Any:
    """Ejecuta `LisGrossTax` (art. 30.1) con el contrato del art. 10 y del art. 29."""
    return vc.run("Lis_gross_tax", "LisGrossTax", LIS_PACKAGE, **_gross_tax_inputs(facts))


def _lis_net_tax(facts: CompanyTaxFacts) -> Any:
    """Ejecuta `LisNetTax` (art. 30.2) con el caso acreditado nulo y el hecho del art. 30 bis."""
    module = vc.module("Lis_net_tax", LIS_PACKAGE)
    return vc.run(
        "Lis_net_tax",
        "LisNetTax",
        LIS_PACKAGE,
        **_gross_tax_inputs(facts),
        net_tax_adjustments_certification=vc.enum(
            module.LisNetTaxAdjustmentsCertification,
            "NetTaxAdjustmentsCertifiedNil"
            if _required_bool(
                facts.net_tax_adjustments_certified_nil, "net_tax_adjustments_certified_nil"
            )
            else "NetTaxAdjustmentsPresentOrNotCertified",
        ),
        entity_subject_to_article_30_bis=vc.boolean(
            _required_bool(facts.entity_subject_to_article_30_bis, "entity_subject_to_article_30_bis")
        ),
    )


# Nombres de los tramos: los del *scope* son una lista, y el nombre propio de cada determinación
# dice en qué tramo está (`first_bracket_limit`, `second_bracket_rate`…).
_SCALE_ORDINALS = (
    "first",
    "second",
    "third",
    "fourth",
    "fifth",
    "sixth",
    "seventh",
    "eighth",
    "ninth",
    "tenth",
)


def _bracket_word(index: int) -> str:
    if index <= len(_SCALE_ORDINALS):
        return _SCALE_ORDINALS[index - 1]
    return f"bracket_{index}"


def _scale_brackets(scale: Any) -> list[tuple[str, int | None, str, str]]:
    """La escala real de `applicable_scale`, tramo a tramo: (nombre, límite, tipo, detalle).

    Cada tramo lleva su límite superior (suelo + amplitud del tramo, en céntimos) cuando la escala
    lo acota, y su tipo como fracción exacta del runtime (`"19/100"`). El último tramo de la escala
    del art. 29.1 es «en adelante»: no tiene límite y por eso no se publica un importe para él.
    """
    out: list[tuple[str, int | None, str, str]] = []
    for index, bracket in enumerate(scale, start=1):
        floor = int(bracket.bracket_floor)
        width = getattr(bracket.bracket_width, "value", None)
        limit = floor + int(width) if width is not None else None
        bracket_rate = str(bracket.applicable_rate.to_json()).strip('"')
        word = _bracket_word(index)
        if limit is not None:
            out.append(
                (
                    f"impuesto_sociedades.applicable_scale.{word}_bracket_limit",
                    limit,
                    bracket_rate,
                    f"tramo {index} de la escala, hasta {_eur(limit)}",
                )
            )
        out.append(
            (
                f"impuesto_sociedades.applicable_scale.{word}_bracket_rate",
                None,
                bracket_rate,
                f"tramo {index} de la escala, tipo {bracket_rate}"
                + ("" if limit is not None else " (en adelante)"),
            )
        )
    return out


def _scale_summary(brackets: Sequence[tuple[str, int | None, str, str]]) -> str:
    parts: list[str] = []
    for _name, limit, bracket_rate, _detail in brackets:
        parts.append(
            f"hasta {_eur(limit)} al {bracket_rate}"
            if limit is not None
            else f"en adelante al {bracket_rate}"
        )
    return "; ".join(parts)


def _galicia_ordinary_liquidation(facts: GiftTaxFacts) -> Any:
    # La enumeración del grupo de parentesco se construye con la copia del paquete que ejecuta el
    # *scope*: `clerk build` genera un módulo por target y las enumeraciones de dos copias no son
    # iguales entre sí, así que un valor del paquete `isd_2026` no hace match dentro de
    # `ccaa_2026`. No es un detalle del test: es la forma en que el runtime compara variantes.
    tariff_module = vc.module("Isd_state_tariff_and_tax", CCAA_PACKAGE)
    reductions_module = vc.module("Isd_donation_reductions", CCAA_PACKAGE)

    def reductions(items: tuple[ReductionFact, ...]) -> Any:
        return vc.array(
            [
                reductions_module.IsdDonationReduction(
                    reduction_amount=vc.money(item.reduction_amount_cents),
                    reduction_origin=vc.enum(reductions_module.IsdReductionOrigin, item.origin),
                    replaced_state_reduction_amount=vc.option(
                        None
                        if item.replaced_state_reduction_cents is None
                        else vc.money(item.replaced_state_reduction_cents)
                    ),
                )
                for item in items
            ]
        )

    return vc.run(
        "Galicia_isd_ordinary_liquidation",
        "GaliciaIsdOrdinaryLiquidation",
        CCAA_PACKAGE,
        liberality_proven=vc.boolean(_required_bool(facts.liberality_proven, "liberality_proven")),
        donee_acceptance_proven=vc.boolean(
            _required_bool(facts.donee_acceptance_proven, "donee_acceptance_proven")
        ),
        merit_or_service_rendered_to_donor=vc.boolean(
            _required_bool(facts.merit_or_service_rendered_to_donor, "merit_or_service_rendered_to_donor")
        ),
        service_constitutes_payable_debt=vc.boolean(
            _required_bool(facts.service_constitutes_payable_debt, "service_constitutes_payable_debt")
        ),
        donee_bears_charge_below_value=vc.boolean(
            _required_bool(facts.donee_bears_charge_below_value, "donee_bears_charge_below_value")
        ),
        onerous_consideration_paid=vc.boolean(
            _required_bool(facts.onerous_consideration_paid, "onerous_consideration_paid")
        ),
        title_is_succession_or_life_insurance=vc.boolean(
            _required_bool(
                facts.title_is_succession_or_life_insurance, "title_is_succession_or_life_insurance"
            )
        ),
        assets_covered_by_article_20_6=vc.boolean(
            _required_bool(facts.assets_covered_by_article_20_6, "assets_covered_by_article_20_6")
        ),
        recipient_is_legal_person=vc.boolean(
            _required_bool(facts.recipient_is_legal_person, "recipient_is_legal_person")
        ),
        recipient_is_physical_person=vc.boolean(
            _required_bool(facts.recipient_is_physical_person, "recipient_is_physical_person")
        ),
        asset_value=vc.money(_required_money(facts.asset_value_cents, "asset_value_cents")),
        deductible_charges=vc.money(facts.deductible_charges_cents or 0),
        deductible_debts=vc.money(facts.deductible_debts_cents or 0),
        regional_reductions_regulated=vc.boolean(
            _required_bool(facts.regional_reductions_regulated, "regional_reductions_regulated")
        ),
        regional_regulation_applicable=vc.boolean(
            _required_bool(facts.regional_regulation_applicable, "regional_regulation_applicable")
        ),
        state_reductions=reductions(facts.state_reductions),
        regional_reductions=reductions(facts.regional_reductions),
        relationship_group=vc.enum(
            tariff_module.IsdRelationshipGroup,
            str(facts.relationship_group),
        ),
        preexisting_wealth=vc.money(
            _required_money(facts.preexisting_wealth_cents, "preexisting_wealth_cents")
        ),
        regional_scale_approved=vc.boolean(
            _required_bool(facts.regional_scale_approved, "regional_scale_approved")
        ),
        regional_coefficients_approved=vc.boolean(
            _required_bool(facts.regional_coefficients_approved, "regional_coefficients_approved")
        ),
        real_obligation_to_contribute=vc.boolean(
            _required_bool(facts.real_obligation_to_contribute, "real_obligation_to_contribute")
        ),
        real_estate_located_abroad=vc.boolean(
            _required_bool(facts.real_estate_located_abroad, "real_estate_located_abroad")
        ),
        taxpayer_or_donor_not_resident=vc.boolean(
            _required_bool(facts.taxpayer_or_donor_not_resident, "taxpayer_or_donor_not_resident")
        ),
        donation_formalized_in_public_deed=vc.boolean(
            _required_bool(facts.donation_formalized_in_public_deed, "donation_formalized_in_public_deed")
        ),
    )


# --------------------------------------------------------------------------- #
# Contratos (los mismos que publican los documentos de `docs/vertical/`)
# --------------------------------------------------------------------------- #

IS07_CONTRACT: dict[str, object] = {
    "document": "docs/vertical/IS07_PORT_CONTRACT.md",
    "title": "Contrato del puerto del Impuesto sobre Sociedades (W4-IS-07)",
    "ticket": "W4-IS-07",
    "module": "src/lis/2026/lis_taxable_base.catala_en.md",
    "scopes": (
        "LisTaxableBase",
        "LisDeferredPriceOperation",
        "LisAccountingImputation",
        "LisTaxRate",
        "LisGrossTax",
        "LisNetTax",
        "LisInstalmentPaymentObligation",
        "LisPriorPeriodInstalmentPayment",
        "LisPeriodInstalmentPayment",
    ),
    "status": (
        "módulos fusionados en `main` y ejecutados por `CatalaCompanyTaxPort`: la base del art. 10 "
        "(W4-IS-07), el régimen de tipos del art. 29 (W4-IS-06), la cuota íntegra del art. 30.1 "
        "(W4-IS-30) y la cuota líquida ordinaria del art. 30.2 en el caso acreditado nulo "
        "(`Lis_net_tax`) y los pagos fraccionados de W4-IS-08 con hechos declarados"
    ),
    "required_inputs": (
        "resultado contable del ejercicio y agregado de correcciones con su procedencia: sin ellos "
        "declarados el puerto no ejecuta la base y publica `unavailable` con los hechos que faltan",
        "certificación del agregado declarada explícitamente (completo o incompleto): el valor por "
        "defecto es «no consta», no «completo»",
        "presencia o ausencia de la reversión de los arts. 11.5 y 11.6 declarada por los hechos: "
        "`None` impide certificar el agregado, y declararla aplicable con el agregado completo es "
        "una contradicción",
        "importe compensado del art. 26.1 ya acotado por su dueño (W4-IS-05) y su acreditación "
        "declarada, no presumida",
        "cifra de negocios del período anterior y régimen del art. 29 con la DT 44.ª",
        "cierre e inicio del período impositivo acreditados, no un número de días tecleado: "
        "`tax_period_days` los cuenta inclusive y el art. 27 LIS admite 366 días si el período "
        "contiene el 29 de febrero",
        "art. 30.1, párrafo segundo: si la entidad aplica la reserva de nivelación del art. 105 "
        "declarada por los hechos; `None` impide la cuota íntegra, porque la base de la cuota no "
        "sería la del art. 10",
        "art. 30.2 y art. 30 bis: acreditación declarada de que no procede ninguna bonificación ni "
        "deducción sobre la cuota íntegra y de que la entidad no está obligada a la tributación "
        "mínima; sin esos dos hechos la cuota líquida no se publica y la íntegra sí",
        "para la diferencial, `payments_on_account` declara retenciones e ingresos a cuenta anuales, "
        "cifra de negocios de doce meses, exclusión y opción del art. 40 y lista completa de pagos "
        "acreditados en orden con los datos del art. 40.2 o 40.3. Una lista vacía acredita ausencia de pagos",
    ),
    "required_outputs": (
        "renta del período antes de compensar: la publica `LisTaxableBase` como "
        "`income_before_loss_offset`",
        "base imponible tras compensar BIN: la publica `LisTaxableBase` como `taxable_base`",
        "régimen de tipos del ejercicio, distinguido: cuando `single_tax_rate_applies` es cierto, el "
        "tipo único del art. 29.1 (`single_tax_rate`); cuando `scale_applies` es cierto, la escala "
        "real de `applicable_scale` tramo a tramo, y **no** el `single_tax_rate` testigo del 25 %",
        "cuota íntegra del art. 30.1: la publica `LisGrossTax` como "
        "`impuesto_sociedades.cuota_integra`, con la base negativa, la base no determinada, el "
        "art. 105 y el régimen de tipos indeterminado distinguidos por estado",
        "cuota líquida ordinaria del art. 30.2: la publica `LisNetTax` como "
        "`impuesto_sociedades.cuota_liquida` y es el importe del término, solo en el caso acreditado "
        "nulo de bonificaciones y deducciones y con la entidad no sujeta al art. 30 bis",
        "`impuesto_sociedades.cuota_diferencial` concilia la líquida con las retenciones e ingresos "
        "a cuenta y los pagos fraccionados contrastados con `Lis_instalment_payment`",
    ),
    "current_gap": (
        "la diferencial es una conciliación de importes con evidencia de sus componentes. W4-IS-08 "
        "no cubre la DA 14.ª y la modalidad del art. 40.3 requiere un tipo único. Fuera del caso "
        "acreditado nulo, el resto del art. 30.2 (bonificaciones y "
        "deducciones) y la tributación mínima del art. 30 bis siguen sin módulo, y la líquida se "
        "declara ausente con su nombre en vez de aproximarse"
    ),
    "unlocked_by": (
        "hechos completos y pagos coincidentes con W4-IS-08 y, para el "
        "resto del art. 30.2, los módulos de bonificaciones y deducciones y el de la tributación "
        "mínima; la líquida ordinaria no se sustituye por la íntegra ni al revés"
    ),
    "route_behaviour": (
        "El término `impuesto_sociedades` es `determined` con la cuota líquida ordinaria cuando el "
        "llamador acredita el caso nulo del art. 30.2 y la entidad no tributa al art. 30 bis, con "
        "`cuota_diferencial_is` en `blocked_by` mientras falten los pagos acreditados. Cuando "
        "la cuota íntegra está determinada y la líquida no (ajustes presentes o no acreditados, "
        "art. 30 bis o falta `missing_net_tax_facts()`), el término es `unavailable` con "
        "`cuota_liquida_is` y **con** las magnitudes determinadas en `determinations`: "
        "`taxable_base`, el régimen de tipos y `cuota_integra`. Con base negativa la base se publica "
        "con su importe negativo, la cuota no existe (art. 26) y `blocked_by` va vacío: no falta "
        "ningún hecho, y ese estado no se confunde con la base sin determinar. Si "
        "`missing_facts()` no está vacío, el término es `unavailable` nombrando los hechos que "
        "faltan (y W4-IS-03, W4-IS-05, W4-IS-06, W4-IS-11 o el art. 105 en `blocked_by`) y no se "
        "publica ninguna magnitud. Cada magnitud lleva su `sha256` y el estado de "
        "`docs/COVERAGE.md`. El total de la ruta es `Absent`; el subtotal no incluye ninguna de esas "
        "magnitudes. El adaptador de `engine/vertical_total_burden.py` no convierte el término en "
        "`parametrico` ni sube su estado de cobertura: si el módulo está en `auditado`, la puerta de "
        "ADR 010 §6 sigue cerrada."
    ),
}

ISD_CONTRACT: dict[str, object] = {
    "document": "docs/vertical/ISD_PORT_CONTRACT.md",
    "title": "Contrato del puerto del ISD de una donación genuina (W5-ISD-04)",
    "ticket": "W5-ISD-04",
    "module": "src/isd/2026/isd_donation_reductions.catala_en.md",
    "scopes": (
        "Isd_transfer_and_taxable_event",
        "Isd_donation_taxpayer",
        "Isd_donation_taxable_base",
        "IsdDonationTaxableBaseReductions",
        "Isd_state_tariff_and_tax",
        "Galicia_isd_tariff",
        "Galicia_isd_multiplier_coefficient",
        "Galicia_isd_donation_reduction_rules",
        "Galicia_isd_ordinary_liquidation",
    ),
    "status": (
        "adaptador `Galicia_isd_ordinary_liquidation` fusionado y ejecutado por `CatalaGiftTaxPort` "
        "con los hechos de calificación declarados uno a uno (`None` es «no consta»); `W5-ISD-02` "
        "(sujeto pasivo) sigue `pendiente`"
    ),
    "required_inputs": (
        "liberalidad, aceptación, méritos o servicios, contraprestación onerosa, cargas inferiores al "
        "valor, título sucesorio o de seguro de vida y bienes del art. 20.6: los hechos de los "
        "arts. 618, 619 y 623 CC y del art. 3.1 ISD, declarados explícitamente; `None` no es `False` "
        "y el adaptador no se ejecuta",
        "valor del bien, cargas y deudas deducibles ya determinados, no negativos",
        "reducciones del art. 20 con su origen (estatal, propia o mejora de la estatal), ya "
        "calculadas por el *scope* de su ticket",
        "parentesco del art. 20.2 y patrimonio preexistente declarados: no hay grupo por defecto "
        "(`GroupII` no se presume) ni patrimonio cero supuesto",
        "competencia gallega acreditada y las dos aprobaciones autonómicas separadas: escala "
        "(art. 21.1) y coeficientes (art. 22.1); sin ellas no se presume la competencia",
    ),
    "required_outputs": (
        "base imponible y base liquidable: las publica el adaptador gallego",
        "la tarifa que rige —estatal o gallega, nunca la suma— y su origen: los publica el adaptador",
        "coeficiente multiplicador aplicable: lo publica el adaptador",
        "cuota íntegra y cuota tributaria del ISD: las publica el adaptador",
        "cuota líquida y diferencial del ISD: fuera del adaptador, que no aplica deducciones ni "
        "retenciones propias del impuesto",
    ),
    "current_gap": (
        "el sujeto pasivo del art. 5.b) entra como hecho (`recipient_is_physical_person`) y no como "
        "acreditación de `W5-ISD-02`, que sigue `pendiente`; las reducciones del art. 20 las publica "
        "el *scope* de cada ticket y el adaptador no las recalcula ni las suma. La calificación "
        "(arts. 618, 619 y 623 CC y art. 3.1 ISD), el valor del bien, el parentesco del art. 20.2 y "
        "el patrimonio preexistente son hechos del llamador: si faltan, `missing_facts()` los nombra "
        "y el puerto devuelve `unavailable` sin ejecutar el adaptador"
    ),
    "unlocked_by": (
        "auditoría independiente de `W5-ISD-02` y de la cadena estatal 01-03: entonces el sujeto "
        "pasivo podrá acreditarse por su módulo y no por un hecho del llamador"
    ),
    "route_behaviour": (
        "El término `isd` es `determined` cuando el adaptador devuelve `Determined`, con la cuota "
        "tributaria como importe y las cinco magnitudes (`taxable_base`, `taxable_base_after_reductions`, "
        "`gross_tax`, `multiplier_coefficient`, `tax_liability`) como `determinations`. Es "
        "`not_applicable` con `NotSubjectArticle3Two` (art. 3.2 ISD) y `unavailable` con "
        "`Indeterminate`, sin importe en los dos casos. Si `missing_facts()` no está vacío, el término "
        "es `unavailable` nombrando los hechos que faltan con `W5-ISD-01` o `W5-ISD-02` en "
        "`blocked_by`: no se presume donación, ni aceptación, ni competencia, ni parentesco, ni "
        "ausencia de reversión, y no se publica ninguna magnitud. Un hecho de remuneración no llega a "
        "este puerto: sin acto gratuito separable no hay ISD que calcular. La cobertura del adaptador "
        "se publica tal cual (`pendiente`) y el adaptador de `engine/vertical_total_burden.py` no sube "
        "el estado ni abre la puerta de ADR 010 §6."
    ),
}


def contracts() -> Sequence[dict[str, object]]:
    return (IS07_CONTRACT, ISD_CONTRACT)


def render_contract(contract: dict[str, object]) -> str:
    """El contrato en Markdown: es lo que fija su documento y lo que compara el test."""
    lines = [
        f"# {contract['title']}",
        "",
        "Puerto de `engine/vertical_ports.py`. Un puerto recibe **hechos ya calificados** y devuelve o",
        "una cifra con evidencia, o el hueco con su ticket. Nunca un tipo fijo ni un importe sin",
        "procedencia: mientras el módulo no esté auditado, el término se publica `unavailable` y no se",
        "suma.",
        "",
        f"- Ticket de referencia: `{contract['ticket']}`",
        f"- Módulo: `{contract['module']}`",
        f"- Estado de la fuente: {contract['status']}",
        "- *Scopes* implicados: "
        + ", ".join(f"`{scope}`" for scope in contract["scopes"]),  # type: ignore[union-attr]
        "",
        "## 1. Entradas que la ruta necesita",
        "",
    ]
    lines += [f"- {item}" for item in contract["required_inputs"]]  # type: ignore[union-attr]
    lines += ["", "## 2. Salidas exigidas al puerto", ""]
    lines += [f"- {item}" for item in contract["required_outputs"]]  # type: ignore[union-attr]
    lines += [
        "",
        "## 3. Hueco actual",
        "",
        str(contract["current_gap"]),
        "",
        "## 4. Qué lo desbloquea",
        "",
        str(contract["unlocked_by"]),
        "",
        "## 5. Cómo se comporta la ruta mientras tanto",
        "",
        str(contract["route_behaviour"]),
        "",
    ]
    return "\n".join(lines)


def documents() -> Sequence[tuple[str, str]]:
    """(ruta, contenido) de cada contrato, para generar y comprobar los documentos."""
    return tuple((str(c["document"]), render_contract(c)) for c in contracts())
