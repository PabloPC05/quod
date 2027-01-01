"""Hechos del caso vertical: contribuyente, sociedad y ejercicio (solo perfiles sintéticos).

Los hechos son **datos**, no estimaciones: un importe pactado, una fecha, una prueba documental.
La validación de este módulo no calcula nada: dice qué dato esencial falta y qué términos bloquea,
para que el escenario se publique incompleto en vez de rellenarse con un cero.

El perfil de `synthetic_case()` es sintético a propósito (AGENTS.md y
`docs/CASE_JOINT_TAX_OPTIMIZATION.md` §1): nombres genéricos, importes redondos, ninguna persona ni
sociedad reales, y ningún importe de este módulo es asesoramiento ni ahorro recomendado.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import date
from decimal import Decimal
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from vertical_pazos import CorporateActionFacts, CorporateRetaFacts, RegularisationFacts
    from vertical_ports import CompanyTaxFacts, GiftTaxFacts


# Territorios con cierre autonómico ejecutable en `vertical_irpf.assess`. Se mantiene el registro
# detallado en `engine/irpf_ccaa.py`.
SUPPORTED_IRPF_RESIDENCES: tuple[str, ...] = (
    "AN", "AR", "AS", "CN", "CB", "CM", "CL", "CT", "EX", "GA", "MD", "MC", "CV", "IB", "LR",
)


@dataclass(frozen=True)
class FactGap:
    """Un dato esencial que falta y lo que bloquea."""

    field: str
    why: str
    blocks: tuple[str, ...] = ()

    def as_json(self) -> dict[str, object]:
        return {"field": self.field, "why": self.why, "blocks": list(self.blocks)}


@dataclass(frozen=True)
class Person:
    id: str
    birth_date: date | None
    residence: str  # Código territorial del registro de `engine/irpf_ccaa.py`.
    residence_evidence: str
    exercise: int


@dataclass(frozen=True)
class Company:
    id: str
    unlisted: bool
    registered_office: str  # "comun" (territorio común) | foral
    prior_year_net_turnover_cents: int | None


@dataclass(frozen=True)
class ShareTransmission:
    """Transmisión onerosa de participaciones no cotizadas (arts. 35 y 37.1.b LIRPF)."""

    units: int
    total_units: int
    acquisition_date: date | None
    acquisition_amount_cents: int | None
    acquisition_expenses_cents: int
    investment_and_improvement_cents: int
    transmission_date: date | None
    price_cents: int | None
    transmission_expenses_cents: int
    # Arts. 37.1.b), párrafos tercero y cuarto: ya prorrateados a la parte transmitida. El
    # llamador entrega la parte que corresponde a los valores vendidos, nunca el total social.
    net_equity_portion_cents: int | None
    three_year_average_portion_cents: int | None
    independent_parties_price_evidence: bool


@dataclass(frozen=True)
class CollectionPlan:
    """Calendario de cobros del precio (art. 14.2.d) LIRPF)."""

    delivery_date: date | None
    instalments: tuple[tuple[date, int], ...] = ()

    @property
    def last_installment_due_date(self) -> date | None:
        if not self.instalments:
            return None
        return max(day for day, _ in self.instalments)

    @property
    def total_cents(self) -> int:
        return sum(amount for _, amount in self.instalments)


@dataclass(frozen=True)
class ProfessionalWithholdingFacts:
    """Hechos del art. 95.1 RIRPF que el contribuyente comunica al pagador (W4-PF-03).

    Son hechos, no criterios del motor: el tramo de inicio del 7 por ciento, la comunicación al
    pagador y el supuesto del párrafo cuarto los declara el contribuyente y el pagador los conserva
    (art. 95.1, párrafos segundo y tercero). Ninguno se presume.
    """

    start_up_tax_period_index: int
    activity_exercised_in_year_before_start: bool
    start_up_conditions_communicated_to_payer: bool
    ceuta_or_melilla_deduction: bool
    four_supports_seven_percent: bool  # art. 95.1, párrafo cuarto, letras a) a d)


@dataclass(frozen=True)
class Compensation:
    """Trabajo ya prestado y su retribución: contrato, funciones, devengo, exigibilidad y pago."""

    contract_kind: str  # "laboral" | "administrador" | "factura"
    functions: str
    exclusive: bool | None
    work_performed: bool
    accrual_date: date | None
    exigibility_date: date | None
    payment_date: date | None
    gross_cents: int | None
    withholding_cents: int
    social_security_cents: int
    invoice_recoverable_iva_cents: int = 0
    # Canal factura (renta de actividad económica): hechos del art. 95.1 RIRPF. `None` es «no
    # constan» y entonces la retención no se calcula; no se supone el 15 por ciento.
    professional_withholding: ProfessionalWithholdingFacts | None = None


@dataclass(frozen=True)
class GiftIntent:
    """Donación pretendida: solo hay ISD que calcular si el acto es separable del negocio."""

    separable_from_business: bool
    amount_cents: int | None
    donee_relationship_degrees: int | None
    donor_age: int | None


@dataclass(frozen=True)
class DescendantFacts:
    birth_date: date
    disability_level: str = "None"
    requires_assistance_or_reduced_mobility: bool = False
    lives_with_taxpayer: bool = True
    non_exempt_annual_income_cents: int = 0
    files_declaration: bool = False
    declaration_income_cents: int = 0
    adoption_or_foster_care_increase_period: bool = False
    death_date: date | None = None
    taxpayers_sharing_minimum: int = 1


@dataclass(frozen=True)
class AscendantFacts:
    birth_date: date
    disability_level: str = "None"
    requires_assistance_or_reduced_mobility: bool = False
    non_exempt_annual_income_cents: int = 0
    files_declaration: bool = False
    declaration_income_cents: int = 0
    cohabitation_period_start: date | None = None
    cohabitation_period_end: date | None = None
    death_date: date | None = None
    taxpayers_sharing_minimum: int = 1


@dataclass(frozen=True)
class ReinvestmentFacts:
    transmission_value_cents: int
    third_party_financing_used: bool = False
    outstanding_loan_principal_cents: int = 0
    capital_gain_cents: int = 0
    reinvested_amount_cents: int = 0
    new_home_is_primary_residence: bool = False
    reinvestment_within_two_years: bool = False


@dataclass(frozen=True)
class LossHarvestingFacts:
    capital_gain_or_loss_cents: int
    transfer_date: date
    asset_kind: str = "UnlistedSecurity"
    reacquisition_date: date | None = None
    homogeneous_acquisition_date: date | None = None


@dataclass(frozen=True)
class Case:
    exercise: int
    accrual_date: date
    person: Person
    company: Company
    transmission: ShareTransmission | None = None
    collections: CollectionPlan | None = None
    compensation: Compensation | None = None
    gift: GiftIntent | None = None
    # Optional family-unit and personal-minimum facts. Empty collections retain legacy behavior.
    spouse_case: Case | None = None
    descendants: tuple[DescendantFacts, ...] = ()
    ascendants: tuple[AscendantFacts, ...] = ()
    disability_level: str = "None"
    disability_requires_assistance_or_reduced_mobility: bool = False
    # Art. 42.3.c/e) in-kind compensation facts.
    flexible_health_insured_persons: int = 0
    flexible_health_insured_disabled_persons: int = 0
    flexible_health_insurance_paid_cents: int = 0
    flexible_transport_paid_cents: int = 0
    # Art. 38.1 reinvestment facts; absent means the legacy exemption amount remains in force.
    reinvestment: ReinvestmentFacts | None = None
    # Loss potentially realised this year (choice lever) and independently harvested latent loss.
    loss_compensation_loss: LossHarvestingFacts | None = None
    loss_harvesting: LossHarvestingFacts | None = None
    # El encubrimiento no es una palanca: si los hechos dicen que el trabajo se pagó bajo la
    # apariencia de venta o donación, el catálogo entero se rechaza (LGT arts. 13, 15 y 16).
    paid_work_under_sale_or_gift_label: bool = False
    # Rendimiento del capital mobiliario del ejercicio (intereses, dividendos): es un hecho del
    # caso, no una estimación, y entra por `Movable_capital_income`.
    movable_capital_income_cents: int = 0
    # Renta neta de actividad económica/profesional del ejercicio (arts. 27-32 LIRPF), **neta** de
    # gastos y ya con las reducciones que el contribuyente declare: la ruta no reimplementa esa
    # cadena. `None` es «no consta» y no se lee como cero: si el canal es factura, el ingreso es de
    # actividad y sin este hecho la cuota del IRPF se publica `unavailable`, no a cero.
    business_income_cents: int | None = None
    # Art. 14.2.d) LIRPF: la imputación por cobros es una OPCIÓN del contribuyente. `None` es «no
    # consta si se ejerció» (y entonces la cuota del ejercicio siguiente es condicional), `True` la
    # ejerce y `False` la descarta (la renta se imputa por la regla general, en la alteración).
    deferred_price_election: bool | None = None
    pending_general_capital_losses_cents: int = 0
    pending_movable_capital_losses_cents: int = 0
    pending_savings_capital_losses_cents: int = 0
    # Rentas inmobiliarias del art. 23. `None` conserva el caso sintético legado (sin alquiler).
    rental_gross_cents: int = 0
    rental_vat_cents: int = 0
    rental_financing_and_repair_cents: int = 0
    rental_taxes_and_charges_cents: int = 0
    rental_doubtful_balances_cents: int = 0
    rental_doubtful_balances_qualify: bool = False
    rental_third_party_services_cents: int = 0
    rental_other_expenses_cents: int = 0
    rental_amortization_cents: int = 0
    rental_acquisition_cost_cents: int = 0
    rental_cadastral_value_excluding_land_cents: int = 0
    rental_is_dwelling: bool = False
    rental_net_income_self_assessed_before_verification: bool = False
    rental_initial_rent_cents: int = 0
    rental_previous_contract_rent_cents: int = 0
    rental_new_contract_by_same_lessor: bool = False
    rental_new_contract_with_different_tenant: bool = False
    rental_first_lease: bool = False
    rental_landlord_is_gran_tenedor: bool = False
    rental_minimum_term_completed: bool = False
    rental_maximum_price_index_cents: int = 0
    rental_in_tensioned_market: bool = False
    rental_tenant_age: int = 0
    rental_age_qualifying_tenant_share: str = "0"
    rental_social_housing_arrangement: bool = False
    rental_rehabilitated_previous_two_years: bool = False
    rental_tacit_extension: bool = False
    rental_related_party: bool = False
    # Imputación del art. 85: ausencia de inmueble imputable se expresa con los defaults.
    imputed_estate_is_urban: bool = False
    imputed_estate_is_habitual_dwelling: bool = False
    imputed_estate_cadastral_value_cents: int | None = None
    imputed_estate_cadastral_value_notified: bool = False
    imputed_estate_days: int = 0
    # Art. 85.1, párrafo segundo, y DA 55.ª: períodos impositivos transcurridos desde que la
    # valoración colectiva de carácter general entró en vigor (0 = período impositivo
    # corriente). `None` es «no consta revisión catastral colectiva».
    imputed_estate_periods_since_collective_valuation_in_force: int | None = None
    # Reducciones y deducciones: importes declarados/documentados, nunca calculados en Python.
    prevision_social_reduction_cents: int = 0
    primary_residence_transitional_amount_cents: int = 0
    primary_residence_transitional_rate: str = "0"
    # DT 18.ª.2 y art. 70.1 LIRPF en su redacción a 31-12-2012 (ADR 085):
    # comprobación patrimonial de la deducción transitoria por vivienda habitual.
    # None = dato no aportado: la base no se limita por el art. 70.1 y la ruta lo
    # avisa en sus notas, nunca en silencio. Los patrimonios llegan ya depurados
    # por el art. 70.2 y los intereses son los satisfechos en el período.
    primary_residence_transitional_patrimony_start_cents: int | None = None
    primary_residence_transitional_patrimony_end_cents: int | None = None
    primary_residence_transitional_interest_and_financing_expenses_cents: int | None = None
    donations_base_cents: int = 0
    donations_effective_rate: str = "0"
    donations_to_foundations_cents: int = 0
    political_party_contributions_cents: int = 0
    primary_residence_exemption_cents: int = 0
    primary_residence_reinvestment_exemption_cents: int = 0
    startup_reinvestment_exemption_cents: int = 0
    over65_annuity_reinvestment_exemption_cents: int = 0
    capital_gain_abatement_cents: int = 0
    transitional_home_eligible: bool = False
    transitional_deduction_practiced_before_2013: bool = False
    filing_mode: str = "Individual"
    family_unit_modality: str = "NotInFamilyUnit"
    lives_with_parent_of_a_member_child: bool = False
    notes: tuple[str, ...] = field(default=())
    company_tax_facts: CompanyTaxFacts | None = None
    gift_tax_facts: GiftTaxFacts | None = None
    regularisation: RegularisationFacts | None = None
    corporate_reta: CorporateRetaFacts | None = None
    corporate_action: CorporateActionFacts | None = None
    # Ganancia de la transmisión por año de exigibilidad, en céntimos (no el precio).
    deferred_gain_schedule_cents: tuple[tuple[int, int], ...] | None = None
    # Fracción anual declarada. Cero es un tipo explícito y None deja la comparación abierta.
    discount_rate: Decimal | float | None = None

    def __post_init__(self) -> None:
        if self.discount_rate is not None:
            if type(self.discount_rate) not in (int, float, Decimal):
                raise ValueError("discount_rate debe ser un tipo anual numérico")
            rate = Decimal(str(self.discount_rate))
            if not rate.is_finite() or rate <= -1:
                raise ValueError("discount_rate debe ser finito y superior a -1")

    @property
    def scheduled_gain(self) -> bool:
        return self.deferred_price_election is True and self.deferred_gain_schedule_cents is not None

    # ------------------------------------------------------------------ #
    # Validación de hechos esenciales
    # ------------------------------------------------------------------ #

    @property
    def professional_activity_applicable(self) -> bool:
        """Si el perímetro tiene renta de actividad económica (canal factura, con IVA).

        El canal `factura` es el único de los tres que no es rendimiento del trabajo: se emite
        factura, se repercute IVA y la renta es de actividad económica. Con este hecho, cero no es
        un valor por defecto: es una cifra que hay que declarar.
        """
        return self.compensation is not None and self.compensation.contract_kind == "factura"

    def route_scope_gaps(self) -> list[FactGap]:
        """Supuestos que la cadena ejecutable **no sabe calcular** (no son datos que falten).

        Son los dos límites del perímetro de la ruta: el territorio (solo se ejecutan cierres
        inscritos en el registro autonómico) y la transmisión (solo participaciones no cotizadas,
        art. 37.1.b LIRPF, con un reparto de unidades coherente). `vertical_irpf.assess` los vuelve a exigir, de modo que ni
        `gaps()` ni una llamada directa a la cadena emiten una cifra para un supuesto fuera de ellos.
        """
        out: list[FactGap] = []
        residence = self.person.residence.strip()
        if residence and residence not in SUPPORTED_IRPF_RESIDENCES:
            out.append(
                FactGap(
                    "person.residence",
                    (
                        f"art. 4.2 LIRPF: la residencia {residence!r} no es un territorio cableado; la "
                        f"cadena ejecutable solo aplica las normativas de {', '.join(SUPPORTED_IRPF_RESIDENCES)}; "
                        "no se aproxima la de otro territorio ni se emite cuota autonómica fuera del registro"
                    ),
                    ("irpf_estatal", "irpf_autonomico"),
                )
            )
        if self.transmission is not None:
            t = self.transmission
            if not self.company.unlisted:
                out.append(
                    FactGap(
                        "company.unlisted",
                        (
                            "art. 37.1.b) LIRPF: la ruta solo calcula la transmisión de participaciones "
                            "no cotizadas; una sociedad cotizada (art. 37.1.a) queda fuera de su alcance"
                        ),
                        ("irpf_estatal", "irpf_autonomico"),
                    )
                )
            if t.total_units <= 0:
                out.append(
                    FactGap(
                        "transmission.total_units",
                        "el capital social tiene que tener participaciones: con total_units <= 0 no hay parte transmitida que valorar",
                        ("irpf_estatal", "irpf_autonomico"),
                    )
                )
            elif t.units <= 0 or t.units > t.total_units:
                out.append(
                    FactGap(
                        "transmission.units",
                        "la parte transmitida tiene que ser positiva y caber en el capital social",
                        ("irpf_estatal", "irpf_autonomico"),
                    )
                )
        return out

    def gaps(self) -> list[FactGap]:
        """Datos esenciales que faltan. Una lista vacía no significa «caso válido»: significa que
        no falta ningún hecho de los que este módulo sabe exigir."""
        out: list[FactGap] = []
        if self.person.birth_date is None:
            out.append(FactGap("person.birth_date", "art. 57 y 61.3.ª LIRPF: sin fecha de nacimiento no hay mínimo", ("irpf_estatal", "irpf_autonomico")))
        if not self.person.residence.strip():
            out.append(FactGap("person.residence", "art. 4.2 LIRPF: sin residencia no hay normativa autonómica aplicable", ("irpf_autonomico",)))
        out.extend(self.route_scope_gaps())
        if not self.person.residence_evidence.strip():
            out.append(FactGap("person.residence_evidence", "la residencia es un hecho con prueba, no una etiqueta", ("irpf_autonomico",)))
        if self.company.registered_office != "comun":
            out.append(FactGap("company.registered_office", "el modelo solo cubre territorio común; un domicilio foral no se aproxima", ("impuesto_sociedades",)))
        if self.company.unlisted and self.transmission is not None:
            t = self.transmission
            for name, value in (
                ("transmission.acquisition_date", t.acquisition_date),
                ("transmission.transmission_date", t.transmission_date),
                ("transmission.acquisition_amount_cents", t.acquisition_amount_cents),
                ("transmission.price_cents", t.price_cents),
                ("transmission.net_equity_portion_cents", t.net_equity_portion_cents),
                ("transmission.three_year_average_portion_cents", t.three_year_average_portion_cents),
            ):
                if value is None:
                    out.append(FactGap(name, "art. 37.1.b) LIRPF: sin este dato el mínimo legal y la ganancia no son calculables", ("irpf_estatal", "irpf_autonomico")))
        if self.compensation is not None:
            c = self.compensation
            for name, value in (
                ("compensation.accrual_date", c.accrual_date),
                ("compensation.exigibility_date", c.exigibility_date),
                ("compensation.payment_date", c.payment_date),
                ("compensation.gross_cents", c.gross_cents),
            ):
                if value is None:
                    out.append(FactGap(name, "arts. 14.1 y 17 LIRPF: sin fecha y sin importe no hay renta imputable", ("irpf_estatal",)))
            if not c.functions.strip():
                out.append(FactGap("compensation.functions", "art. 17 LIRPF frente a art. 15.e) LIS: sin funciones no se separa trabajo de retribución de administrador", ("irpf_estatal", "impuesto_sociedades")))
            if c.contract_kind not in {"laboral", "administrador", "factura"}:
                out.append(FactGap("compensation.contract_kind", "el canal de pago cambia la calificación y la cotización", ("cotizaciones_ss",)))
        if self.professional_activity_applicable and self.business_income_cents is None:
            # El canal factura no es rendimiento del trabajo: es renta de actividad económica
            # (arts. 27-32 LIRPF) y su cuota no se aproxima con un cero. Sin este hecho la cadena
            # del IRPF no se ejecuta y el término se publica `unavailable`, no a cero.
            out.append(
                FactGap(
                    "business_income_cents",
                    (
                        "arts. 27-32 LIRPF: el canal factura es renta de actividad económica y no "
                        "consta su renta neta; no se asume cero ni se reutiliza el bruto del trabajo"
                    ),
                    ("irpf_estatal", "irpf_autonomico", "iva"),
                )
            )
        if self.gift is not None and self.gift.separable_from_business:
            if self.gift.amount_cents is None or self.gift.donee_relationship_degrees is None or self.gift.donor_age is None:
                out.append(FactGap("gift", "arts. 3, 20 y 21 ISD: sin importe, parentesco y edad del donante no hay base ni reducción", ("isd",)))
        if self.collections is not None:
            if self.collections.delivery_date is None or not self.collections.instalments:
                out.append(FactGap("collections", "art. 14.2.d) LIRPF: sin entrega y calendario no hay aplazamiento del precio", ("irpf_estatal",)))
        return out

    # ------------------------------------------------------------------ #
    # Variantes del caso (mismos hechos, otra fecha o otra etiqueta)
    # ------------------------------------------------------------------ #

    def with_compensation(self, compensation: Compensation | None) -> "Case":
        return replace(self, compensation=compensation)

    def with_gift(self, gift: GiftIntent | None) -> "Case":
        return replace(self, gift=gift)

    def with_collections(self, collections: CollectionPlan | None) -> "Case":
        return replace(self, collections=collections)

    def with_transmission(self, transmission: ShareTransmission | None) -> "Case":
        return replace(self, transmission=transmission)


# --------------------------------------------------------------------------- #
# Perfil sintético de la ruta Pazos (ningún dato real)
# --------------------------------------------------------------------------- #

EUR = 100


def synthetic_case() -> Case:
    """Caso vertical sintético: socio residente en Galicia y sociedad no cotizada en territorio común.

    Cifras redondas y genéricas. El precio pactado (40.000,00) queda **por debajo** del mínimo del
    art. 37.1.b) (60.000,00), de modo que la ruta ejercita el suelo legal en vez de la simple resta
    precio − coste; es el punto del caso que no se puede aproximar con un tipo fijo.
    """
    person = Person(
        id="socio_a",
        birth_date=date(1981, 3, 10),
        residence="GA",
        residence_evidence="certificado sintético de residencia fiscal",
        exercise=2026,
    )
    company = Company(
        id="sociedad_x",
        unlisted=True,
        registered_office="comun",
        prior_year_net_turnover_cents=900_000 * EUR,
    )
    transmission = ShareTransmission(
        units=1_000,
        total_units=10_000,
        acquisition_date=date(2019, 5, 2),
        acquisition_amount_cents=10_000 * EUR,
        acquisition_expenses_cents=200 * EUR,
        investment_and_improvement_cents=0,
        transmission_date=date(2026, 6, 30),
        price_cents=40_000 * EUR,
        transmission_expenses_cents=0,
        net_equity_portion_cents=60_000 * EUR,
        three_year_average_portion_cents=3_000 * EUR,
        independent_parties_price_evidence=False,
    )
    collections = CollectionPlan(
        delivery_date=date(2026, 6, 30),
        instalments=((date(2026, 6, 30), 20_000 * EUR), (date(2027, 12, 31), 20_000 * EUR)),
    )
    compensation = Compensation(
        contract_kind="laboral",
        functions="dirección de operaciones, jornada completa",
        exclusive=True,
        work_performed=True,
        accrual_date=date(2025, 12, 31),
        exigibility_date=date(2026, 3, 31),
        payment_date=date(2026, 3, 31),
        gross_cents=12_000 * EUR,
        withholding_cents=1_800 * EUR,
        social_security_cents=780 * EUR,
    )
    return Case(
        exercise=2026,
        accrual_date=date(2026, 12, 31),
        person=person,
        company=company,
        transmission=transmission,
        collections=collections,
        compensation=compensation,
        gift=None,
        notes=(
            "perfil sintético: no corresponde a ninguna persona ni sociedad real",
            "el precio pactado queda por debajo del mínimo del art. 37.1.b)",
        ),
    )


def invoice_case() -> Case:
    """Mismo perfil, canal factura: renta de actividad profesional con retención del art. 95.1 RIRPF.

    Los ingresos íntegros facturados (13.000,00) y la **renta neta declarada** de la actividad
    (`business_income_cents`, 12.000,00) son hechos distintos: la renta neta no se calcula aquí y la
    retención la calcula la cadena auditada (`Withholdings.FixedWithholdings` →
    `Pf_professional_activity_withholding`, W1-18 y W4-PF-03), no un 15 por ciento escrito aquí.
    """
    base = synthetic_case()
    compensation = replace(
        base.compensation,
        contract_kind="factura",
        functions="servicios profesionales de dirección, facturados",
        accrual_date=date(2026, 12, 31),
        exigibility_date=date(2026, 12, 31),
        payment_date=date(2026, 12, 31),
        # Ingresos íntegros facturados (13.000,00); la renta neta declarada es 12.000,00. La
        # retención del art. 95.1 se practica sobre los ingresos íntegros, no sobre el neto.
        gross_cents=13_000 * EUR,
        withholding_cents=0,
        invoice_recoverable_iva_cents=2_100 * EUR,
        professional_withholding=ProfessionalWithholdingFacts(
            start_up_tax_period_index=5,
            activity_exercised_in_year_before_start=True,
            start_up_conditions_communicated_to_payer=False,
            ceuta_or_melilla_deduction=False,
            four_supports_seven_percent=False,
        ),
    )
    return replace(
        base,
        compensation=compensation,
        business_income_cents=12_000 * EUR,
        notes=base.notes + ("canal factura: la renta es de actividad profesional y el IVA es flujo",),
    )
