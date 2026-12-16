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
    residence: str  # "GA" (Galicia) | "comun" | …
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
    # Canal factura (renta de actividad económica): hechos del art. 95.1 RIRPF. `None` es «no
    # constan» y entonces la retención no se calcula; no se supone el 15 por ciento.
    professional_withholding: ProfessionalWithholdingFacts | None = None


@dataclass(frozen=True)
class ContingencyRateFacts:
    """Un tipo de cotización declarado: la contingencia, el tipo de cada parte y su base.

    Los tipos no están en `sources/`: los fija la Ley de Presupuestos Generales del Estado de cada
    ejercicio (art. 145.1 LGSS) y la tarifa de primas (art. 146.1), y entran como parámetros del
    llamador (ADR 016 §1). Este dato es la fracción exacta en texto (`"0.236"`), no un `float`.
    """

    contingency: str  # etiqueta de `SsSocialSecurityContingency`
    employer_rate: str
    employee_rate: str
    applies_to_overtime_remuneration: bool = False


@dataclass(frozen=True)
class SocialSecurityFacts:
    """Cotización de la Seguridad Social del hecho: régimen, base declarada y tipos declarados.

    `regime` es `"general"`, `"reta"` o `"ninguna"`. `"ninguna"` **declara** que no hay cotización
    en el perímetro (es un cero acreditado); `None` en el `Case` significa «no consta» y entonces
    no se calcula ni se supone nada. `table_source` es la procedencia de la tabla de tipos: vacío
    quiere decir que no consta, y sin tabla no hay cuota (nunca un cero).
    """

    regime: str
    # Art. 148.3 con art. 19.2: el tope mínimo es la cuantía de la Ley de Presupuestos o, salvo
    # disposición expresa en contrario, el salario mínimo interprofesional incrementado en un sexto.
    monthly_interprofessional_wage_cents: int | None = None
    minimum_base_from_budget_law_cents: int | None = None
    # Art. 147.1: lo que el trabajador tiene derecho a percibir cada mes y lo que percibe de hecho.
    entitled_monthly_remuneration_cents: int | None = None
    actually_received_monthly_remuneration_cents: int | None = None
    non_monthly_remunerations_cents: tuple[int, ...] = ()
    # Art. 147.2: conceptos excluidos, con la letra que los excluye. Las horas extraordinarias van
    # aquí con `Overtime` (art. 147.2.e), que es el único canal: el contrato congelado del módulo las
    # recibe en esta lista y las publica aparte en `overtime_remuneration`. Un campo aparte para las
    # horas extraordinarias sería un segundo canal que el motor no lee y que se perdería en silencio.
    excluded_remunerations_cents: tuple[tuple[int, str], ...] = ()
    # Art. 148.2: tope máximo único para todas las actividades y categorías.
    maximum_contribution_base_cents: int | None = None
    contributed_months: int = 12
    contingency_rates: tuple[ContingencyRateFacts, ...] = ()
    table_source: str = ""
    table_is_official: bool = False
    # Art. 308.1.c) LGSS: rendimiento neto mensual medio del RETA (para `Ss_reta_computable_income`).
    monthly_average_net_income_cents: int | None = None


@dataclass(frozen=True)
class IvaFacts:
    """IVA del hecho: calificación de la operación, tipo, contraprestación y cuota soportada.

    El tipo no se escribe aquí como porcentaje: se declara la **clase** del art. 90.Uno LIVA y el
    tipo lo publica `Iva_tax_rate` (W4-IVA-04). La cuota soportada y su clase (art. 96) son hechos
    del gasto; que sea deducible lo decide el módulo, no este dato.
    """

    operation_qualification: str = "SubjectAndNotExempt"  # | "Exempt" | "NotSubject"
    rate_class: str = "GeneralRate"  # | "ReducedRate" | "SuperReducedRate" | "ZeroRate"
    consideration_cents: int | None = None
    supported_expense_class: str | None = None
    supported_quota_cents: int | None = None


@dataclass(frozen=True)
class GiftIntent:
    """Donación pretendida: solo hay ISD que calcular si el acto es separable del negocio."""

    separable_from_business: bool
    amount_cents: int | None
    donee_relationship_degrees: int | None
    donor_age: int | None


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
    # Cotización a la Seguridad Social del hecho. `None` es «no consta» y entonces el gasto del
    # art. 19.2.a LIRPF no se supone; `regime="ninguna"` declara que no hay cotización (cero
    # acreditado, no un desconocido).
    social_security: SocialSecurityFacts | None = None
    # IVA del hecho. `None` es «no hay operación sujeta en el perímetro» y el término se publica
    # `not_applicable`; con hechos, la cuota devengada la calcula `Iva_tax_rate` (W4-IVA-04).
    iva: IvaFacts | None = None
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
    notes: tuple[str, ...] = field(default=())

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

    def gaps(self) -> list[FactGap]:
        """Datos esenciales que faltan. Una lista vacía no significa «caso válido»: significa que
        no falta ningún hecho de los que este módulo sabe exigir."""
        out: list[FactGap] = []
        if self.person.birth_date is None:
            out.append(FactGap("person.birth_date", "art. 57 y 61.3.ª LIRPF: sin fecha de nacimiento no hay mínimo", ("irpf_estatal", "irpf_autonomico")))
        if not self.person.residence.strip():
            out.append(FactGap("person.residence", "art. 4.2 LIRPF: sin residencia no hay normativa autonómica aplicable", ("irpf_autonomico",)))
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
            if t.total_units and not 0 < t.units <= t.total_units:
                out.append(FactGap("transmission.units", "la parte transmitida tiene que caber en el capital", ("irpf_estatal",)))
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
            # Art. 19.2.a LIRPF: la cotización a cargo del trabajador es gasto del rendimiento del
            # trabajo. Si no consta ni la cotización ni la tabla de tipos, no se resta un cero: el
            # rendimiento neto no está acreditado.
            if c.gross_cents and self.social_security is None:
                out.append(
                    FactGap(
                        "social_security",
                        (
                            "art. 19.2.a LIRPF y arts. 147-148 LGSS: hay retribución y no consta la "
                            "cotización ni la tabla de tipos que la calcula; el gasto no se supone"
                        ),
                        ("irpf_estatal", "cotizaciones_ss"),
                    )
                )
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
        social_security=general_regime_synthetic_facts(),
        notes=(
            "perfil sintético: no corresponde a ninguna persona ni sociedad real",
            "el precio pactado queda por debajo del mínimo del art. 37.1.b)",
            "la tabla de tipos de cotización del perfil es sintética: la tabla oficial de 2026 no "
            "está en sources/ (ADR 016 §1), así que la cuota no acredita cotización real",
        ),
    )


def general_regime_synthetic_facts(annual_gross_cents: int | None = None) -> SocialSecurityFacts:
    """Hechos de cotización del perfil sintético (régimen general).

    **Ningún número de aquí es el de 2026.** El salario mínimo, el tope máximo y los tipos los fija
    cada ejercicio la Ley de Presupuestos Generales del Estado (arts. 145.1, 146.1, 148.1 y 148.2
    LGSS) y esa tabla no está en `sources/` (ADR 016 §1): entran como parámetros del llamador, con
    su procedencia declarada en `table_source` y `table_is_official=False` para que la ruta no
    confunda una cifra de perfil con una cotización acreditada. La base mínima **no** se teclea: la
    deriva el art. 148.3 con el art. 19.2 del salario mínimo declarado.
    """
    monthly = (annual_gross_cents if annual_gross_cents is not None else 12_000 * EUR) // 12
    return SocialSecurityFacts(
        regime="general",
        monthly_interprofessional_wage_cents=1_200 * EUR,
        entitled_monthly_remuneration_cents=monthly,
        actually_received_monthly_remuneration_cents=monthly,
        maximum_contribution_base_cents=4_909 * EUR + 50,
        contributed_months=12,
        contingency_rates=(
            ContingencyRateFacts("CommonContingencies", "0.236", "0.047"),
            ContingencyRateFacts("ProfessionalContingencies", "0.015", "0.0", True),
            ContingencyRateFacts("Unemployment", "0.055", "0.0155", True),
            ContingencyRateFacts("WageGuaranteeFund", "0.002", "0.0", True),
            ContingencyRateFacts("VocationalTraining", "0.006", "0.001", True),
        ),
        table_source=(
            "tabla sintética del perfil: la tabla oficial de bases y tipos de 2026 no está en "
            "sources/ (ADR 016 §1)"
        ),
        table_is_official=False,
    )


def no_social_security() -> SocialSecurityFacts:
    """Declara que el perímetro no tiene cotización: cero acreditado, no un desconocido."""
    return SocialSecurityFacts(regime="ninguna")


def reta_synthetic_facts() -> SocialSecurityFacts:
    """Hechos de cotización del perfil sintético por RETA (art. 308.1 LGSS).

    El rendimiento neto mensual medio entra como hecho (art. 308.1.c) y los tramos y tipos como
    parámetros del llamador: `Ss_reta_contribution` y `Ss_reta_annual_regularisation` siguen en
    esqueleto (W4-SS-04 y W4-SS-05), así que la cuota mensual no se publica.
    """
    return SocialSecurityFacts(
        regime="reta",
        monthly_average_net_income_cents=1_000 * EUR,
        contributed_months=12,
        table_source=(
            "tabla sintética del perfil: la tabla oficial de tramos y tipos del RETA de 2026 no "
            "está en sources/ (ADR 016 §1)"
        ),
        table_is_official=False,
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
        # El canal factura es RETA: la cuota mensual del art. 308.1.b) no se publica porque
        # `ss_reta_contribution` y `ss_reta_annual_regularisation` siguen en esqueleto.
        social_security=reta_synthetic_facts(),
        # Art. 78 y 90.Uno LIVA: la contraprestación facturada y la clase del tipo. El porcentaje
        # no se declara aquí: lo publica `Iva_tax_rate` (W4-IVA-04).
        iva=IvaFacts(
            operation_qualification="SubjectAndNotExempt",
            rate_class="GeneralRate",
            consideration_cents=13_000 * EUR,
        ),
        business_income_cents=12_000 * EUR,
        notes=base.notes + ("canal factura: la renta es de actividad profesional y el IVA es flujo",),
    )
