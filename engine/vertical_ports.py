"""Puertos de los impuestos que la ruta todavía no puede calcular enteros: IS (W4-IS-07) e ISD.

Un **puerto** es la frontera explícita entre la ruta vertical y un módulo: recibe hechos y devuelve,
o una cifra con evidencia, o el hueco con su ticket. Lo que no puede pasar es que un puerto invente
un tipo fijo para «parecer» completo:

- `UnavailableCompanyTaxPort` y `UnavailableGiftTaxPort` devuelven `unavailable` con los tickets que
  bloquean la pieza. Son las implementaciones por defecto de la ruta.
- `CatalaCompanyTaxPort` y `CatalaGiftTaxPort` ejecutan los módulos ya fusionados y devuelven, con
  evidencia de cada *scope* (huella, estado de cobertura y *commit*), lo que **sí** está determinado:
  la base del art. 10 y el tipo del art. 29 en el IS, y la liquidación ordinaria gallega en el ISD.
  Cuando la cadena no llega a la cuota, el importe no se fabrica y la magnitud que sí existe se
  publica con su nombre en `determinations`.

Los contratos `IS07_CONTRACT` y `ISD_CONTRACT` de este módulo no son documentación suelta: son la
lista de entradas y salidas que la ruta necesita, y `vertical_gaps` los publica tal cual en
`docs/vertical/IS07_PORT_CONTRACT.md` y `docs/vertical/ISD_PORT_CONTRACT.md` (el test comprueba que
los tres digan lo mismo).
"""

from __future__ import annotations

from dataclasses import dataclass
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
                "sin W4-IS-07 no hay base imponible del art. 10 LIS ni renta imputable por período "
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
    """ISD: la donación genuina no tiene cadena estatal cerrada ni auditoría independiente."""

    blocked_by: tuple[str, ...] = ("W5-ISD-01", "W5-ISD-02", "W5-ISD-03", "W5-ISD-04")

    def gift_tax(self, request: PortRequest) -> PortResult:
        return PortResult(
            state=states.State.UNAVAILABLE,
            reason=(
                "la donación solo entra con acto gratuito separable y la cadena estatal del ISD "
                "(arts. 9, 16, 17, 20, 21 y 22) sigue pendiente; W5-ISD-04 está fusionado pero sin "
                "auditoría independiente nueva"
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


@dataclass(frozen=True)
class CompanyTaxFacts:
    """Hechos del Impuesto sobre Sociedades que los *scope* del ticket necesitan.

    Las correcciones llegan con la procedencia que las publica (W4-IS-01/03/04 y el delta del art.
    11.4); este puerto no las calcula ni las reinterpreta. `adjustments_certified_complete` es una
    declaración del llamador y, si los hechos dicen que al período le corresponde una reversión de
    los arts. 11.5 o 11.6, no puede ser verdadera: la omisión de una reversión aplicable no es un
    agregado certificado (ADR 038 §17.9).
    """

    accounting_result_cents: int
    net_turnover_previous_period_cents: int
    adjustments: tuple[tuple[str, int], ...] = ()
    adjustments_certified_complete: bool = True
    reversal_of_non_deductible_expense_applies: bool = False
    prior_period_loss_offset_cents: int = 0
    loss_offset_limit_certified: bool = True
    entity_meets_article_101: bool = False
    entity_is_newly_created: bool = False
    positive_base_period_ordinal_as_new_entity: int = 0
    entity_is_asset_holding: bool = False
    tax_period_days: int = 365

    def __post_init__(self) -> None:
        if self.reversal_of_non_deductible_expense_applies and self.adjustments_certified_complete:
            raise PortIncoherent(
                "los hechos declaran una reversión de los arts. 11.5 o 11.6 y el agregado de "
                "correcciones como completo: la reversión la publica W4-IS-11 y su omisión no es "
                "un agregado certificado"
            )
        if self.prior_period_loss_offset_cents < 0:
            raise PortIncoherent("el importe compensado no puede ser negativo")
        if self.net_turnover_previous_period_cents < 0:
            raise PortIncoherent("la cifra de negocios del período anterior no puede ser negativa")
        if not 1 <= self.tax_period_days <= 365:
            raise PortIncoherent("los días del período impositivo salen del dominio del art. 27")
        if self.positive_base_period_ordinal_as_new_entity < 0:
            raise PortIncoherent("el ordinal del período positivo no puede ser negativo")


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


@dataclass(frozen=True)
class GiftTaxFacts:
    """Hechos de una donación genuina y separable, ya calificados por el llamador.

    El puerto no califica: recibe los hechos de los arts. 618, 619 y 623 CC y del art. 3.1 ISD y el
    adaptador gallego publica la naturaleza. Un valor, una carga, una deuda o un patrimonio
    preexistente negativos no son datos del impuesto y se rechazan en vez de corregirse
    (ADR 003 §4.4).
    """

    asset_value_cents: int
    deductible_charges_cents: int = 0
    deductible_debts_cents: int = 0
    relationship_group: str = "GroupII"
    preexisting_wealth_cents: int = 0
    state_reductions: tuple[ReductionFact, ...] = ()
    regional_reductions: tuple[ReductionFact, ...] = ()
    regional_reductions_regulated: bool = True
    regional_regulation_applicable: bool = True
    regional_scale_approved: bool = False
    regional_coefficients_approved: bool = False
    donation_formalized_in_public_deed: bool = False
    liberality_proven: bool = True
    donee_acceptance_proven: bool = True
    merit_or_service_rendered_to_donor: bool = False
    service_constitutes_payable_debt: bool = False
    donee_bears_charge_below_value: bool = False
    onerous_consideration_paid: bool = False
    title_is_succession_or_life_insurance: bool = False
    assets_covered_by_article_20_6: bool = False
    recipient_is_legal_person: bool = False
    recipient_is_physical_person: bool = True
    real_obligation_to_contribute: bool = False
    real_estate_located_abroad: bool = False
    taxpayer_or_donor_not_resident: bool = False

    def __post_init__(self) -> None:
        for name, value in (
            ("asset_value", self.asset_value_cents),
            ("deductible_charges", self.deductible_charges_cents),
            ("deductible_debts", self.deductible_debts_cents),
            ("preexisting_wealth", self.preexisting_wealth_cents),
        ):
            if value < 0:
                raise PortIncoherent(f"{name} negativo: no es un dato del impuesto")
        if self.relationship_group not in RELATIONSHIP_GROUPS:
            raise PortIncoherent(f"grupo de parentesco desconocido: {self.relationship_group!r}")


# --------------------------------------------------------------------------- #
# Puertos conectados a la ejecución real de Catala
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class CatalaCompanyTaxPort:
    """IS de un ejercicio con la base del art. 10 y el tipo del art. 29 ejecutados en Catala.

    Lo que este puerto **sí** determina: la base imponible (`LisTaxableBase`) y el tipo aplicable
    (`LisTaxRate`), cada uno con la huella de su módulo y el estado de `docs/COVERAGE.md`. Lo que
    **no** determina: la cuota íntegra. Ningún *scope* de `src/lis/` multiplica la base por el tipo
    —`LisTaxRate` publica el tipo y la escala, no la cuota—, y este puerto no hace esa multiplicación
    en Python: el término se publica `unavailable` con las dos magnitudes determinadas como
    evidencia, para que el hueco quede acotado a la pieza que falta y no a todo el impuesto.
    """

    facts: CompanyTaxFacts
    blocked_by: tuple[str, ...] = ("W4-IS-07 (cuota íntegra)",)

    def company_tax(self, request: PortRequest) -> PortResult:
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
        base_evidence = vc.evidence(
            "Lis_taxable_base",
            "LisTaxableBase",
            "outcome.amounts.taxable_base",
            (
                f"art. 10.1 y 10.3: renta del período {_eur(income_cents)} menos compensación "
                f"{_eur(int(self.facts.prior_period_loss_offset_cents))}; el límite del art. 26.1 lo "
                "aplica su dueño (W4-IS-05)"
            ),
            value_cents=base_cents,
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
                determinations=(
                    Determination(
                        "impuesto_sociedades.taxable_base",
                        states.State.DETERMINED,
                        base_cents,
                        evidence=(base_evidence,),
                    ),
                ),
            )

        rate_text = str(rate.single_tax_rate.to_json()).strip('"')
        rate_evidence = vc.evidence(
            "Lis_tax_rate",
            "LisTaxRate",
            "single_tax_rate",
            (
                f"art. 29.1 y DT 44.ª: tipo aplicable del ejercicio {rate_text}"
                + (" (escala del art. 29.1, sin tipo único)" if bool(rate.scale_applies) else "")
            ),
        )
        return PortResult(
            state=states.State.UNAVAILABLE,
            reason=(
                f"la base imponible ({_eur(base_cents)}) y el tipo ({rate_text}) están determinados "
                "por *scope* ejecutado, pero ningún *scope* publica la cuota íntegra del IS y este "
                "puerto no multiplica en Python: la cuota sigue sin cifra"
            ),
            blocked_by=self.blocked_by,
            evidence=(status_evidence, base_evidence, rate_evidence),
            determinations=(
                Determination(
                    "impuesto_sociedades.taxable_base",
                    states.State.DETERMINED,
                    base_cents,
                    evidence=(base_evidence,),
                ),
                # El tipo no lleva importe: es una fracción (`"1/4"`) y no se suma a ninguna carga.
                Determination(
                    "impuesto_sociedades.single_tax_rate",
                    states.State.DETERMINED,
                    rate_text=rate_text,
                    evidence=(rate_evidence,),
                ),
            ),
        )


@dataclass(frozen=True)
class CatalaGiftTaxPort:
    """ISD de una donación genuina con la liquidación ordinaria gallega ejecutada en Catala.

    El puerto exige que los hechos ya estén calificados como acto gratuito separable: una
    remuneración no es una donación y este puerto no la convierte en una. El adaptador
    `GaliciaIsdOrdinaryLiquidation` decide el desenlace con tres valores; los dos que no son
    `Determined` no entregan importe.

    El sujeto pasivo del art. 5.b) entra como hecho (`recipient_is_physical_person`) y **no** como
    acreditación de `W5-ISD-02`, que sigue `pendiente`: la cuota es la del adaptador, no una firma
    del contribuyente.
    """

    facts: GiftTaxFacts
    blocked_by: tuple[str, ...] = ("W5-ISD-02 (sujeto pasivo)",)

    def gift_tax(self, request: PortRequest) -> PortResult:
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
        accounting_result=vc.money(facts.accounting_result_cents),
        tax_adjustments=adjustments,
        adjustments_certification=vc.enum(
            module.LisAdjustmentsCertification,
            "AdjustmentsCertifiedComplete"
            if facts.adjustments_certified_complete
            else "AdjustmentsCertifiedIncomplete",
        ),
        prior_period_loss_offset=vc.money(facts.prior_period_loss_offset_cents),
        loss_offset_limit_certification=vc.enum(
            module.LisLossOffsetLimitCertification,
            "LossOffsetLimitCertified"
            if facts.loss_offset_limit_certified
            else "LossOffsetLimitNotCertified",
        ),
    )


def _lis_tax_rate(facts: CompanyTaxFacts) -> Any:
    return vc.run(
        "Lis_tax_rate",
        "LisTaxRate",
        LIS_PACKAGE,
        net_turnover_previous_period=vc.money(facts.net_turnover_previous_period_cents),
        entity_meets_article_101=vc.boolean(facts.entity_meets_article_101),
        entity_is_newly_created=vc.boolean(facts.entity_is_newly_created),
        positive_base_period_ordinal_as_new_entity=vc.integer(
            facts.positive_base_period_ordinal_as_new_entity
        ),
        entity_is_asset_holding_entity=vc.boolean(facts.entity_is_asset_holding),
        tax_period_days=vc.integer(facts.tax_period_days),
    )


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
        liberality_proven=vc.boolean(facts.liberality_proven),
        donee_acceptance_proven=vc.boolean(facts.donee_acceptance_proven),
        merit_or_service_rendered_to_donor=vc.boolean(facts.merit_or_service_rendered_to_donor),
        service_constitutes_payable_debt=vc.boolean(facts.service_constitutes_payable_debt),
        donee_bears_charge_below_value=vc.boolean(facts.donee_bears_charge_below_value),
        onerous_consideration_paid=vc.boolean(facts.onerous_consideration_paid),
        title_is_succession_or_life_insurance=vc.boolean(facts.title_is_succession_or_life_insurance),
        assets_covered_by_article_20_6=vc.boolean(facts.assets_covered_by_article_20_6),
        recipient_is_legal_person=vc.boolean(facts.recipient_is_legal_person),
        recipient_is_physical_person=vc.boolean(facts.recipient_is_physical_person),
        asset_value=vc.money(facts.asset_value_cents),
        deductible_charges=vc.money(facts.deductible_charges_cents),
        deductible_debts=vc.money(facts.deductible_debts_cents),
        regional_reductions_regulated=vc.boolean(facts.regional_reductions_regulated),
        regional_regulation_applicable=vc.boolean(facts.regional_regulation_applicable),
        state_reductions=reductions(facts.state_reductions),
        regional_reductions=reductions(facts.regional_reductions),
        relationship_group=vc.enum(tariff_module.IsdRelationshipGroup, facts.relationship_group),
        preexisting_wealth=vc.money(facts.preexisting_wealth_cents),
        regional_scale_approved=vc.boolean(facts.regional_scale_approved),
        regional_coefficients_approved=vc.boolean(facts.regional_coefficients_approved),
        real_obligation_to_contribute=vc.boolean(facts.real_obligation_to_contribute),
        real_estate_located_abroad=vc.boolean(facts.real_estate_located_abroad),
        taxpayer_or_donor_not_resident=vc.boolean(facts.taxpayer_or_donor_not_resident),
        donation_formalized_in_public_deed=vc.boolean(facts.donation_formalized_in_public_deed),
    )


# --------------------------------------------------------------------------- #
# Contratos (los mismos que publican los documentos de `docs/vertical/`)
# --------------------------------------------------------------------------- #

IS07_CONTRACT: dict[str, object] = {
    "document": "docs/vertical/IS07_PORT_CONTRACT.md",
    "title": "Contrato del puerto del Impuesto sobre Sociedades (W4-IS-07)",
    "ticket": "W4-IS-07",
    "module": "src/lis/2026/lis_taxable_base.catala_en.md",
    "scopes": ("LisTaxableBase", "LisDeferredPriceOperation", "LisAccountingImputation", "LisTaxRate"),
    "status": (
        "módulo fusionado en `main` y ejecutado por `CatalaCompanyTaxPort`: publica la base del "
        "art. 10 y el tipo del art. 29 (W4-IS-06); la cuota del IS sigue sin *scope*"
    ),
    "required_inputs": (
        "resultado contable del ejercicio y agregado de correcciones con su procedencia",
        "certificación del agregado: completo o incompleto, con la reversión de los arts. 11.5 y 11.6 "
        "declarada si al período le corresponde",
        "importe compensado del art. 26.1 ya acotado por su dueño (W4-IS-05) y su acreditación",
        "cifra de negocios del período anterior y régimen del art. 29 con la DT 44.ª",
    ),
    "required_outputs": (
        "renta del período antes de compensar: la publica `LisTaxableBase` como "
        "`income_before_loss_offset`",
        "base imponible tras compensar BIN: la publica `LisTaxableBase` como `taxable_base`",
        "tipo aplicable del ejercicio: lo publica `LisTaxRate`; la escala del art. 29 y la DT 44.ª va "
        "en `applicable_scale`",
        "cuota íntegra y cuota diferencial del IS: ningún *scope* las publica todavía",
    ),
    "current_gap": (
        "ningún *scope* de `src/lis/` multiplica la base por el tipo para publicar la cuota íntegra, y "
        "el puerto no hace esa multiplicación en Python: el término del IS se publica `unavailable` "
        "con la base y el tipo determinados"
    ),
    "unlocked_by": (
        "un *scope* que publique la cuota íntegra y diferencial del IS a partir de la base y el tipo, "
        "con su recongelado y su Oracle ciego",
    ),
    "route_behaviour": (
        "El término `impuesto_sociedades` se publica `unavailable` con `W4-IS-07 (cuota íntegra)` en "
        "`blocked_by` y **con** las magnitudes determinadas (`taxable_base`, `single_tax_rate`) en "
        "`determinations`, cada una con su `sha256` y el estado de `docs/COVERAGE.md`. El total de la "
        "ruta es `Absent`; el subtotal no incluye ninguna de esas magnitudes. El adaptador de "
        "`engine/vertical_total_burden.py` no convierte el término en `parametrico` ni sube su estado "
        "de cobertura: si el módulo está en `auditado`, la puerta de ADR 010 §6 sigue cerrada."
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
        "adaptador `Galicia_isd_ordinary_liquidation` fusionado y ejecutado por `CatalaGiftTaxPort`; "
        "`W5-ISD-02` (sujeto pasivo) sigue `pendiente`"
    ),
    "required_inputs": (
        "liberalidad, aceptación, méritos o servicios, contraprestación onerosa y título sucesorio: "
        "los hechos de los arts. 618, 619 y 623 CC y del art. 3.1 ISD, que el *scope* califica",
        "valor del bien, cargas y deudas deducibles ya determinados, no negativos",
        "reducciones del art. 20 con su origen (estatal, propia o mejora de la estatal), ya "
        "calculadas por el *scope* de su ticket",
        "competencia gallega acreditada y las dos aprobaciones autonómicas separadas: escala "
        "(art. 21.1) y coeficientes (art. 22.1)",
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
        "el *scope* de cada ticket y el adaptador no las recalcula ni las suma"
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
        "`Indeterminate`, sin importe en los dos casos. Un hecho de remuneración no llega a este "
        "puerto: sin acto gratuito separable no hay ISD que calcular. La cobertura del adaptador se "
        "publica tal cual (`pendiente`) y el adaptador de `engine/vertical_total_burden.py` no sube el "
        "estado ni abre la puerta de ADR 010 §6."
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
