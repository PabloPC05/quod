"""Venta de participaciones no cotizadas por persona física: contado frente a aplazado.

Dos escenarios de la **misma** operación y la **misma** relación entre partes: idéntico paquete
(participaciones, valor nominal, coste y fecha de adquisición, fecha de transmisión), idéntico
precio total y mismo comprador acreditado. Solo cambia el calendario **de vencimientos**. El módulo
ejecuta la cadena de Catala ya auditada para cada escenario y publica el resultado **por actor y por
año**.

Qué ejecuta de verdad (y qué no decide aquí):

- La ganancia patrimonial y el mínimo del art. 37.1.b) LIRPF: `Capital_gains_rules.CapitalGainOrLoss`.
- La condición del art. 14.2.d) LIRPF (precio en pagos sucesivos con más de un año entre la entrega
  y el vencimiento del último plazo): `Exemptions_and_accrual.TemporalImputation`, invocada a través
  de `vertical_irpf.installment_condition`.
- El **reparto del art. 14.2.d) por exigibilidad**: `Deferred_price_allocation`
  (`DeferredPriceIncomeAllocation`, contrato congelado en el ADR 060). Publica la renta imputable a
  cada ejercicio con redondeo acumulado, el acumulado y lo pendiente. Aquí no hay ninguna regla
  fiscal en Python: el módulo solo pasa hechos y lee la salida del *scope*.
- La cadena completa del IRPF estatal y gallego del ejercicio: `vertical_irpf.assess`, con la misma
  persona, la misma residencia y una renta del ahorro declarada que sirve de **baseline real sin
  operación**. La cuota marginal es la diferencia de dos ejecuciones, no un tipo.
- Si el comprador es sociedad y además es la entidad emisora: `Lsc_own_shares`, con los hechos del
  art. 140 declarados. Una autocartera **nula o indeterminada bloquea la admisibilidad** (no es un
  hallazgo menor): sin los hechos del art. 140 no hay operación que ordenar.

Límites que el módulo **publica como huecos** en vez de rellenarlos:

1. **La normativa de 2027 y posteriores no está fijada.** `sources/` y el paquete `lirpf_2026` solo
   tienen la redacción de 2026: ningún año distinto de ese se publica como liquidación. La cuota de
   2027 sale `unavailable` con `NORMATIVA-2027` y, aparte, se ofrece un **escenario de proyección**
   expresamente etiquetado (legislación de 2026 congelada) que no es una liquidación futura válida.
2. **El comprador sociedad no tiene cuota ni coste fiscal del activo.** `Lis_taxable_base` está
   `pendiente` (hueco G-01): el precio de adquisición de un activo no es un gasto deducible y el
   módulo no lo clasifica como tal ni valora el activo.
3. **La caja no mueve la renta.** Los vencimientos (`instalments`) son la exigibilidad y reparten; los
   cobros (`cash_collections`) son un hecho distinto y solo se publican, con su diferencia frente a
   lo exigible (impago si positiva, anticipo si negativa). Si la caja no consta acreditada, no se
   publica un cero.
4. **Ningún hecho ausente se lee como cero.** Si la condición del art. 14.2.d o la renta no están
   determinadas, la ganancia y la cuota de cada año salen `unavailable` con su motivo, sin fallback a
   la regla del art. 14.1.c) ni al reparto.

Identidades que el módulo contrasta (no son reglas nuevas, son comprobaciones del cableado): el
precio total y el coste de los dos escenarios coinciden; la cuota total es la suma de la estatal y la
autonómica; la marginal es la diferencia exacta con la baseline; la renta imputada a los años del
calendario suma la renta total del *scope*; y, cuando la opción del art. 14.2.d no se ejerce, la cuota
del año de la alteración coincide con la del escenario al contado.

Los hechos de `synthetic_pair()` son sintéticos y genéricos (AGENTS.md y
`docs/CASE_JOINT_TAX_OPTIMIZATION.md` §1). Este módulo no emite recomendación, no declara ante la
AEAT y no convierte `auditado` en `validado_aeat`.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date

import vertical_catala as vc
import vertical_irpf as irpf
import vertical_states as states
from vertical_facts import Case, CollectionPlan, Company, Person, ShareTransmission

EUR = 100

# Únicos ejercicios con redacción fijada en `sources/` y en el paquete `lirpf_2026`.
MODELLED_EXERCISES = (2026,)

# Contrato del reparto del art. 14.2.d): `Deferred_price_allocation`, congelado en el ADR 060. El
# motor no prorratea nada; ejecuta el *scope* una vez por ejercicio y lee su estado.
ALLOCATION_CONTRACT = "ART-14-2-D"
ALLOCATION_SCOPE = "Deferred_price_allocation"

# Etiqueta del escenario de proyección: aplica la redacción de 2026 a un ejercicio que no está
# modelado y no es una liquidación futura válida.
PROJECTION_LABEL = "proyeccion_legislacion_2026_congelada"


class Inadmissible(ValueError):
    """Los hechos no admiten la comparación: donación, remuneración simulada u otra operación."""


# --------------------------------------------------------------------------- #
# Hechos de la operación (sintéticos y genéricos)
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Seller:
    """Persona física vendedora. `birth_date` y `residence` son hechos, no etiquetas."""

    id: str
    birth_date: date | None
    residence: str
    residence_evidence: str


@dataclass(frozen=True)
class OwnSharesFacts:
    """Hechos del art. 140 LSC que declara el comprador cuando es la entidad emisora.

    No se presume ninguno: la autorización de la junta, el cargo a beneficios o reservas de libre
    disposición y la condición de la participación son los tres hechos adicionales que la letra d)
    exige, y su ausencia bloquea el término en vez de dar la operación por viable.
    """

    acquisition_case: str
    authorised_by_general_meeting: bool
    charged_to_profits_or_freely_disposable_reserves: bool
    separated_excluded_or_restricted_shareholding: bool


@dataclass(frozen=True)
class Buyer:
    """Comprador. `accredited` es el hecho de la acreditación, con su prueba documental."""

    id: str
    kind: str  # "persona_fisica" | "sociedad"
    accredited: bool
    accreditation_evidence: str
    is_issuer: bool = False
    legal_form: str = "SL"  # "SL" | "SA"`
    registered_office: str = "comun"
    prior_year_net_turnover_cents: int | None = None
    own_shares: OwnSharesFacts | None = None


@dataclass(frozen=True)
class Package:
    """Paquete transmitido: valor nominal, coste, fechas y precio. Idéntico en los dos escenarios."""

    units: int
    total_units: int
    nominal_value_cents_per_unit: int
    acquisition_date: date | None
    acquisition_amount_cents: int | None
    acquisition_expenses_cents: int
    investment_and_improvement_cents: int
    transmission_date: date | None
    price_cents: int | None
    transmission_expenses_cents: int
    net_equity_portion_cents: int | None
    three_year_average_portion_cents: int | None
    independent_parties_price_evidence: bool

    @property
    def nominal_cents(self) -> int:
        """Valor nominal de lo transmitido. No es el precio ni el valor temporal de nada."""
        return self.units * self.nominal_value_cents_per_unit


@dataclass(frozen=True)
class Settlement:
    """Calendario de **vencimientos** del precio y, aparte, el de caja.

    `instalments` son las fechas exigibles con su importe: es lo único que reparte la renta
    (art. 14.2.d: «a medida que se hagan exigibles los cobros correspondientes»).
    `cash_collections` es la caja efectiva, que se publica pero nunca mueve la renta: ni el impago ni
    el anticipo desplazan la imputación. `cash_calendar_accredited` distingue «no hay cobros» de «no
    consta», y sin acreditación no se publica un cero.

    `deferred_price_election` es la opción del art. 14.2.d) LIRPF: `True` la ejerce, `False` la
    descarta (manda la regla del art. 14.1.c) y `None` es «no consta si se ejerció», que no se lee
    como ninguna de las dos.
    """

    kind: str  # "contado" | "aplazado"
    delivery_date: date | None
    instalments: tuple[tuple[date, int], ...]
    deferred_price_election: bool | None = None
    cash_collections: tuple[tuple[date, int], ...] = ()
    cash_calendar_accredited: bool = False

    @property
    def total_cents(self) -> int:
        """Precio pactado: la suma de los vencimientos, no la de los cobros."""
        return sum(amount for _, amount in self.instalments)

    @property
    def last_due_date(self) -> date | None:
        return None if not self.instalments else max(day for day, _ in self.instalments)

    def due_in(self, year: int) -> int:
        """Importe **exigible** en el ejercicio (vencimientos dentro del año)."""
        return sum(amount for day, amount in self.instalments if day.year == year)

    def collected_in(self, year: int) -> int:
        """Caja cobrada en el ejercicio; cero no significa «no consta» (ver la acreditación)."""
        return sum(amount for day, amount in self.cash_collections if day.year == year)

    @property
    def due_years(self) -> tuple[int, ...]:
        return tuple(sorted({day.year for day, _ in self.instalments}))

    @property
    def years(self) -> tuple[int, ...]:
        """Años con hecho del calendario: vencimiento o cobro."""
        return tuple(
            sorted(
                {day.year for day, _ in self.instalments}
                | {day.year for day, _ in self.cash_collections}
            )
        )


@dataclass(frozen=True)
class TransferCase:
    """Un escenario completo: hechos de la operación y su calendario de vencimientos."""

    exercise: int
    accrual_date: date
    seller: Seller
    buyer: Buyer
    package: Package
    settlement: Settlement
    # Renta del ahorro declarada del ejercicio (intereses), la misma en los dos escenarios: es la
    # que hace que la baseline sin operación no sea cero y que la cuota marginal sea una diferencia
    # real y no la cuota entera.
    movable_capital_income_cents: int = 0
    pending_general_capital_losses_cents: int = 0
    pending_movable_capital_losses_cents: int = 0
    pending_savings_capital_losses_cents: int = 0
    # Perímetro: si los hechos traen renta del trabajo, la ausencia de cotización no se afirma.
    declares_work_income: bool = False
    gift_declared: bool = False
    paid_work_under_sale_label: bool = False
    # Supuestos especiales del art. 14 que el *scope* del reparto excluye de forma expresa (ADR 060
    # §9). Se declaran como hechos: activarlos cambia el estado a «no modelado», no a una cifra.
    bills_of_exchange_transmitted_before_maturity: bool = False
    consideration_is_life_or_temporary_annuity: bool = False
    loses_residence_before_full_imputation: bool = False


# --------------------------------------------------------------------------- #
# Estados: filas monetarias y hallazgos no monetarios
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Row:
    """Un importe de la tabla, de un actor, en un año y de un concepto, con su estado."""

    actor: str
    exercise: int
    concept: str
    state: states.State
    amount_cents: int | None = None
    evidence: tuple[states.Evidence, ...] = ()
    reason: str = ""
    blocked_by: tuple[str, ...] = ()
    label: str = ""

    def __post_init__(self) -> None:
        if self.state in (states.State.UNAVAILABLE, states.State.NOT_APPLICABLE) and self.amount_cents is not None:
            raise ValueError(
                f"{self.actor}/{self.exercise}/{self.concept}: `{self.state.value}` no lleva importe"
            )
        if self.state is states.State.DETERMINED and self.amount_cents is None:
            raise ValueError(f"{self.actor}/{self.exercise}/{self.concept}: `determined` exige importe")
        if self.state is states.State.UNAVAILABLE and not self.reason.strip():
            raise ValueError(f"{self.actor}/{self.exercise}/{self.concept}: `unavailable` sin motivo")

    @property
    def key(self) -> tuple[str, int, str]:
        return (self.actor, self.exercise, self.concept)

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "exercise": self.exercise,
            "concept": self.concept,
            "label": self.label,
            "state": self.state.value,
            "amount_cents": self.amount_cents,
            "reason": self.reason,
            "blocked_by": list(self.blocked_by),
            "evidence": [item.as_json() for item in self.evidence],
        }


@dataclass(frozen=True)
class Finding:
    """Resultado no monetario: una calificación, una condición cumplida o una viabilidad negada."""

    actor: str
    exercise: int
    concept: str
    state: states.State
    value: str | None = None
    evidence: tuple[states.Evidence, ...] = ()
    reason: str = ""
    blocked_by: tuple[str, ...] = ()
    label: str = ""

    def __post_init__(self) -> None:
        if self.state is states.State.DETERMINED and not (self.value or "").strip():
            raise ValueError(f"{self.actor}/{self.concept}: `determined` exige valor")
        if self.state is not states.State.DETERMINED and self.value is not None:
            raise ValueError(f"{self.actor}/{self.concept}: `{self.state.value}` no lleva valor")
        if self.state is states.State.UNAVAILABLE and not self.reason.strip():
            raise ValueError(f"{self.actor}/{self.concept}: `unavailable` sin motivo")

    def as_json(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "exercise": self.exercise,
            "concept": self.concept,
            "label": self.label,
            "state": self.state.value,
            "value": self.value,
            "reason": self.reason,
            "blocked_by": list(self.blocked_by),
            "evidence": [item.as_json() for item in self.evidence],
        }


@dataclass(frozen=True)
class ImputationRegime:
    """Lo que la cadena decide sobre el art. 14 y lo que la opción del contribuyente añade.

    `applies_spread` es `True` solo si la condición del art. 14.2.d se cumple **y** el contribuyente
    ejerció la opción; `False` si la descartó o si la operación no es a plazo; `None` si no consta.

    `deferral_exceeds_one_year` e `imputed_tax_year` son `None` cuando `TemporalImputation` no
    publica la condición: un hecho ausente no se lee como `False` ni como el ejercicio del caso.
    """

    deferral_exceeds_one_year: bool | None
    election: bool | None
    applies_spread: bool | None
    imputed_tax_year: int | None
    evidence: tuple[states.Evidence, ...] = ()
    detail: str = ""


@dataclass(frozen=True)
class Judgement:
    """Una afirmación con su motivo: comparabilidad, equivalencia de liquidez o procedencia de ordenar."""

    holds: bool | None
    reason: str

    def as_json(self) -> dict[str, object]:
        return {"holds": self.holds, "reason": self.reason}


# --------------------------------------------------------------------------- #
# Hechos → cadena ya auditada
# --------------------------------------------------------------------------- #


def _facts_case(
    case: TransferCase,
    *,
    with_transmission: bool,
    imputed_gain_cents: int | None = None,
) -> Case:
    """Vista de los hechos en el `Case` que la cadena vertical ya consume.

    `imputed_gain_cents` es la renta que el *scope* del reparto ha situado en el ejercicio: entra
    como renta del ahorro ya imputada y **no** se suma a la ganancia de la transmisión, que es de
    otro ejercicio (art. 14.1.c). La baseline se construye con `with_transmission=False` y sin
    renta imputada: son los mismos hechos sin la operación.
    """
    package = case.package
    transmission = (
        ShareTransmission(
            units=package.units,
            total_units=package.total_units,
            acquisition_date=package.acquisition_date,
            acquisition_amount_cents=package.acquisition_amount_cents,
            acquisition_expenses_cents=package.acquisition_expenses_cents,
            investment_and_improvement_cents=package.investment_and_improvement_cents,
            transmission_date=package.transmission_date,
            price_cents=package.price_cents,
            transmission_expenses_cents=package.transmission_expenses_cents,
            net_equity_portion_cents=package.net_equity_portion_cents,
            three_year_average_portion_cents=package.three_year_average_portion_cents,
            independent_parties_price_evidence=package.independent_parties_price_evidence,
        )
        if with_transmission
        else None
    )
    plan = case.settlement
    collections = (
        CollectionPlan(
            delivery_date=plan.delivery_date,
            instalments=plan.instalments,
            collections=plan.cash_collections,
            cash_calendar_accredited=plan.cash_calendar_accredited,
            bills_of_exchange_transmitted_before_maturity=(
                case.bills_of_exchange_transmitted_before_maturity
            ),
            consideration_is_life_or_temporary_annuity=(
                case.consideration_is_life_or_temporary_annuity
            ),
            loses_residence_before_full_imputation=(
                case.loses_residence_before_full_imputation
            ),
            deferred_price_election=plan.deferred_price_election,
        )
        if plan.delivery_date is not None and plan.instalments
        else None
    )
    return Case(
        exercise=case.exercise,
        accrual_date=case.accrual_date,
        person=Person(
            id=case.seller.id,
            birth_date=case.seller.birth_date,
            residence=case.seller.residence,
            residence_evidence=case.seller.residence_evidence,
            exercise=case.exercise,
        ),
        company=Company(
            id=case.buyer.id,
            unlisted=True,
            registered_office=case.buyer.registered_office,
            prior_year_net_turnover_cents=case.buyer.prior_year_net_turnover_cents,
        ),
        transmission=transmission,
        collections=collections,
        compensation=None,
        gift=None,
        movable_capital_income_cents=case.movable_capital_income_cents,
        deferred_price_election=case.settlement.deferred_price_election,
        imputed_savings_capital_gain_cents=imputed_gain_cents,
        pending_general_capital_losses_cents=case.pending_general_capital_losses_cents,
        pending_movable_capital_losses_cents=case.pending_movable_capital_losses_cents,
        pending_savings_capital_losses_cents=case.pending_savings_capital_losses_cents,
    )


def _fact(reference: str, detail: str) -> states.Evidence:
    return states.Evidence(kind="hecho", reference=reference, detail=detail)


def _contract(reference: str, detail: str) -> states.Evidence:
    return states.Evidence(kind="contrato", reference=reference, detail=detail)


def _modelled(year: int) -> bool:
    return year in MODELLED_EXERCISES


def _unmodelled_reason(year: int) -> str:
    return (
        f"{year}: la redacción fijada en sources/ y el paquete lirpf_2026 son de 2026; "
        "no se aplica la normativa de 2026 como certificada a un ejercicio que no está modelado, "
        "así que su cuota no se publica (ni como proyección congelada)"
    )


def _own_shares_evidence(detail: str) -> states.Evidence:
    return vc.evidence(
        "Lsc_own_shares",
        "LscLimitedLiabilityOwnSharesAcquisition",
        "acquisition_permitted",
        detail,
    )


def _own_shares_permitted(case: TransferCase) -> tuple[bool, object]:
    """Ejecuta el art. 140 LSC con los hechos declarados: `(permitida, salida del *scope*)`.

    No juzga viabilidad económica ni rellena los datos del art. 146.1.b): quien llama ya ha
    rechazado el caso si faltan.
    """
    own = case.buyer.own_shares
    if own is None:
        raise Inadmissible(
            "la autocartera no consta: sin los hechos del art. 140 LSC no hay adquisición que "
            "admitir ni ordenar"
        )
    generated = vc.module("Lsc_own_shares", "lsc_2026")
    result = vc.run(
        "Lsc_own_shares",
        "LscLimitedLiabilityOwnSharesAcquisition",
        "lsc_2026",
        acquisition_case=vc.enum(generated.LscOwnSharesAcquisitionCase, own.acquisition_case),
        authorised_by_general_meeting=vc.boolean(own.authorised_by_general_meeting),
        charged_to_profits_or_freely_disposable_reserves=vc.boolean(
            own.charged_to_profits_or_freely_disposable_reserves
        ),
        separated_excluded_or_restricted_shareholding=vc.boolean(
            own.separated_excluded_or_restricted_shareholding
        ),
    )
    return bool(result.acquisition_permitted), result


def check_own_shares_admissible(case: TransferCase) -> None:
    """La autocartera **nula o indeterminada** bloquea la admisibilidad, no solo el hallazgo.

    Si el comprador es la entidad emisora, la adquisición de participaciones propias tiene que estar
    autorizada por la junta, con cargo a beneficios o reservas de libre disposición y sobre una
    participación liberada, separada o de restringida transmisión (art. 140.1 LSC). Sin esos hechos
    la operación no se admite —no se supone viable— y si el *scope* del art. 140.2 la declara nula
    de pleno derecho, tampoco: una adquisición nula no es una transmisión onerosa que comparar.
    """
    buyer = case.buyer
    if buyer.kind != "sociedad" or not buyer.is_issuer:
        return
    if buyer.legal_form != "SL":
        raise Inadmissible(
            "el comprador es la entidad emisora y su forma no es la sociedad limitada: los datos del "
            "art. 146.1.b) LSC no constan, así que la autocartera es indeterminada y la operación no "
            "se admite"
        )
    if buyer.own_shares is None:
        raise Inadmissible(
            "el comprador es la entidad emisora y no constan los hechos del art. 140 LSC "
            "(autorización de la junta, cargo a beneficios o reservas de libre disposición y "
            "condición de la participación): la autocartera es indeterminada y la operación no se "
            "admite"
        )
    permitted, _ = _own_shares_permitted(case)
    if not permitted:
        raise Inadmissible(
            "el art. 140.2 LSC declara nula de pleno derecho la adquisición de participaciones "
            "propias con los hechos declarados: una adquisición nula no es la transmisión onerosa "
            "que los dos calendarios comparan"
        )


# --------------------------------------------------------------------------- #
# Admisibilidad: sin donación ni remuneración simuladas
# --------------------------------------------------------------------------- #


def check_admissible(case: TransferCase) -> None:
    """Rechaza la operación si los hechos no permiten comparar dos calendarios de la misma venta.

    No es cosmética: donación, trabajo pagado con etiqueta de venta, comprador no acreditado,
    calendario imposible y autocartera **nula o indeterminada** sacan el caso del perímetro. Cuando un
    hecho no consta, se rechaza; no se supone ni se convierte en un cero.
    """
    if case.gift_declared:
        raise Inadmissible(
            "los hechos declaran donación: la transmisión onerosa de participaciones no se compara "
            "con una donación y el ISD va por su propia cadena (W5-ISD)"
        )
    if case.paid_work_under_sale_label:
        raise Inadmissible(
            "los hechos pagan trabajo bajo la apariencia de venta: LGT arts. 13, 15 y 16 impiden "
            "usar el precio como si fuera una contraprestación de la actividad"
        )
    if case.settlement.kind not in {"contado", "aplazado"}:
        raise Inadmissible(f"calendario desconocido: {case.settlement.kind!r}")
    if case.buyer.kind not in {"persona_fisica", "sociedad"}:
        raise Inadmissible(f"comprador desconocido: {case.buyer.kind!r}")
    if not case.buyer.accredited:
        raise Inadmissible(
            "el comprador no consta acreditado: la comparación exige el mismo comprador acreditado "
            "en los dos escenarios, y la acreditación es un hecho con prueba, no una etiqueta"
        )
    if case.settlement.delivery_date is None:
        raise Inadmissible(
            "falta la fecha de entrega o puesta a disposición: sin ella el art. 14.2.d no tiene "
            "término con el que medir el plazo ni año de alteración que imputar"
        )
    if not case.settlement.instalments:
        raise Inadmissible("el calendario de vencimientos está vacío: no hay plazo que repartir")
    price = case.package.price_cents
    if price is None:
        raise Inadmissible("falta el precio pactado: es el divisor del reparto, no se estima")
    if price <= 0:
        raise Inadmissible(
            f"el precio pactado no es positivo ({price}): sin precio no hay cuota exigible que "
            "repartir y el reparto no se puede ejecutar"
        )
    if any(amount < 0 for _, amount in case.settlement.instalments):
        raise Inadmissible(
            "algún vencimiento lleva importe negativo: un precio en pagos sucesivos no admite "
            "plazos negativos y el *scope* lo declara incoherente"
        )
    if case.settlement.total_cents != price:
        raise Inadmissible(
            "el calendario no suma el precio pactado: "
            f"{case.settlement.total_cents} != {price}"
        )
    delivery = case.settlement.delivery_date
    if any(day < delivery for day, _ in case.settlement.instalments):
        raise Inadmissible(
            "algún vencimiento es anterior a la entrega: la operación a plazos exige pagos "
            "sucesivos posteriores a la puesta a disposición"
        )
    dues = [day for day, _ in case.settlement.instalments]
    if dues != sorted(dues):
        raise Inadmissible(
            "los vencimientos no están en orden no decreciente: sin posiciones, una lista ordenada "
            "y su permutación son indistinguibles y el corte del año no se puede comprobar"
        )
    if case.settlement.cash_calendar_accredited:
        if any(amount < 0 for _, amount in case.settlement.cash_collections):
            raise Inadmissible(
                "el calendario de caja acreditado lleva un cobro negativo: la caja es un hecho "
                "declarado y un importe negativo no lo es"
            )
    for name, value in (
        ("package.acquisition_date", case.package.acquisition_date),
        ("package.transmission_date", case.package.transmission_date),
        ("package.acquisition_amount_cents", case.package.acquisition_amount_cents),
        ("package.price_cents", case.package.price_cents),
        ("package.net_equity_portion_cents", case.package.net_equity_portion_cents),
        ("package.three_year_average_portion_cents", case.package.three_year_average_portion_cents),
        ("seller.birth_date", case.seller.birth_date),
    ):
        if value is None:
            raise Inadmissible(f"falta el hecho {name}: sin él la ganancia o el mínimo no son calculables")
    check_own_shares_admissible(case)


# --------------------------------------------------------------------------- #
# Escenario
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Scenario:
    """Ejecución de un calendario: régimen de imputación, filas por actor y año, y hallazgos."""

    key: str
    title: str
    settlement: Settlement
    regime: ImputationRegime
    rows: tuple[Row, ...] = ()
    findings: tuple[Finding, ...] = ()
    notes: tuple[str, ...] = ()
    invariants: tuple[str, ...] = ()
    # Escenario de proyección: aplica la redacción de 2026 a un ejercicio que no está modelado. No
    # es una liquidación futura válida y se etiqueta como tal en cada fila y en el JSON.
    is_projection: bool = False

    def row(self, actor: str, exercise: int, concept: str) -> Row | None:
        for item in self.rows:
            if (item.actor, item.exercise, item.concept) == (actor, exercise, concept):
                return item
        return None

    def amount(self, actor: str, exercise: int, concept: str) -> int | None:
        item = self.row(actor, exercise, concept)
        return None if item is None else item.amount_cents

    @property
    def complete(self) -> bool:
        # Una proyección nunca está «completa»: sus importes son determinados para la ley de 2026,
        # no para el ejercicio proyectado, y no se puede consumir como liquidación.
        if self.is_projection:
            return False
        return all(item.state is states.State.DETERMINED for item in self.rows)

    @property
    def absent(self) -> tuple[Row, ...]:
        return tuple(
            item for item in self.rows if item.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL)
        )

    @property
    def years(self) -> tuple[int, ...]:
        return tuple(sorted({item.exercise for item in self.rows}))

    def as_json(self) -> dict[str, object]:
        return {
            "key": self.key,
            "title": self.title,
            "settlement": {
                "kind": self.settlement.kind,
                "delivery_date": self.settlement.delivery_date.isoformat()
                if self.settlement.delivery_date
                else None,
                "instalments": [
                    {"due_date": day.isoformat(), "amount_cents": amount}
                    for day, amount in self.settlement.instalments
                ],
                "deferred_price_election": self.settlement.deferred_price_election,
            },
            "imputation_regime": {
                "deferral_exceeds_one_year": self.regime.deferral_exceeds_one_year,
                "election": self.regime.election,
                "applies_spread": self.regime.applies_spread,
                "imputed_tax_year": self.regime.imputed_tax_year,
                "detail": self.regime.detail,
                "evidence": [item.as_json() for item in self.regime.evidence],
            },
            "rows": [item.as_json() for item in self.rows],
            "findings": [item.as_json() for item in self.findings],
            "notes": list(self.notes),
            "invariants": list(self.invariants),
            "complete": self.complete,
            "is_projection": self.is_projection,
        }


def _regime(case: TransferCase) -> ImputationRegime:
    """Condición del art. 14.2.d por la cadena y opción del contribuyente por el hecho."""
    condition = irpf.installment_condition(_facts_case(case, with_transmission=True))
    if condition is None:
        # Sin condición publicada no se supone ninguna rama: ni que la operación no sea a plazo
        # (art. 14.1.c) ni que la renta se impute en el ejercicio del caso. El consumidor publica
        # `unavailable`, no un cero.
        return ImputationRegime(
            deferral_exceeds_one_year=None,
            election=case.settlement.deferred_price_election,
            applies_spread=None,
            imputed_tax_year=None,
            detail=(
                "sin entrega y calendario, TemporalImputation no publica la condición del "
                "art. 14.2.d: no se supone que la operación no sea a plazo ni cuál es su año de "
                "imputación"
            ),
        )
    deferral = condition.deferral_exceeds_one_year
    election = case.settlement.deferred_price_election
    if not deferral:
        applies: bool | None = False
        detail = condition.detail + "; sin aplazamiento superior al año no hay opción que ejercer"
    elif election is None:
        applies = None
        detail = (
            condition.detail
            + "; art. 14.2.d) es una opción del contribuyente y no consta si se ejerció"
        )
    else:
        applies = bool(election)
        detail = condition.detail + (
            "; el contribuyente ejerce la opción de imputar por exigibilidad (art. 14.2.d)"
            if election
            else "; el contribuyente descarta la opción y manda el art. 14.1.c)"
        )
    return ImputationRegime(
        deferral_exceeds_one_year=deferral,
        election=election,
        applies_spread=applies,
        imputed_tax_year=condition.imputed_tax_year,
        evidence=(
            vc.evidence(
                "Exemptions_and_accrual",
                "TemporalImputation",
                "installment_price_deferral_exceeds_one_year",
                detail,
            ),
            vc.evidence(
                "Exemptions_and_accrual",
                "TemporalImputation",
                "imputed_tax_year",
                "art. 14.1.c): año de la alteración patrimonial. No es el reparto del art. 14.2.d)",
                value_cents=None,
            ),
        ),
        detail=detail,
    )


def _seller_rows(case: TransferCase, regime: ImputationRegime) -> tuple[list[Row], list[str]]:
    """Renta y cuota del vendedor, por año, con lo que la cadena ejecuta y lo que no existe.

    La ganancia de la operación la publica `Capital_gains_rules`; su reparto por ejercicios, el
    *scope* del art. 14.2.d (`Deferred_price_allocation`). La cuota de cada ejercicio es la de la
    cadena completa con la renta imputada y la marginal es la diferencia exacta con la misma cadena
    sin la operación. Aquí no se prorratea nada y ningún hecho ausente se convierte en cero.
    """
    seller = case.seller.id
    facts = _facts_case(case, with_transmission=True)
    rows: list[Row] = []

    # Hechos del calendario: lo exigible (vencimientos) y, si consta acreditada, la caja. El impago
    # y el anticipo se publican como diferencia con signo, sin tocar la renta.
    for year in case.settlement.years:
        due = case.settlement.due_in(year)
        rows.append(
            Row(
                actor=seller,
                exercise=year,
                concept="precio_exigible",
                state=states.State.DETERMINED,
                amount_cents=due,
                evidence=(
                    _fact(
                        f"calendario de {case.settlement.kind}",
                        f"vencimiento de {due / 100:.2f} en {year} (exigibilidad, no cobro)",
                    ),
                ),
                label="precio exigible del ejercicio (vencimiento, no cobro)",
            )
        )
        if case.settlement.cash_calendar_accredited:
            collected = case.settlement.collected_in(year)
            rows.append(
                Row(
                    actor=seller,
                    exercise=year,
                    concept="caja_cobrada",
                    state=states.State.DETERMINED,
                    amount_cents=collected,
                    evidence=(
                        _fact(
                            "calendario de caja acreditado",
                            f"cobro efectivo de {collected / 100:.2f} en {year}",
                        ),
                    ),
                    label="caja cobrada del ejercicio (hecho declarado, no imputación)",
                )
            )
            rows.append(
                Row(
                    actor=seller,
                    exercise=year,
                    concept="diferencia_exigible_cobrado",
                    state=states.State.DETERMINED,
                    amount_cents=due - collected,
                    evidence=(
                        _fact(
                            "exigible menos caja",
                            "positivo es impago y negativo es anticipo; ninguno desplaza la renta",
                        ),
                    ),
                    label="diferencia entre lo exigible y lo cobrado (no es renta pendiente)",
                )
            )
        else:
            rows.append(
                Row(
                    actor=seller,
                    exercise=year,
                    concept="caja_cobrada",
                    state=states.State.UNAVAILABLE,
                    evidence=(
                        _fact(
                            "calendario de caja",
                            "los hechos no acreditan los cobros efectivos de este calendario",
                        ),
                    ),
                    reason=(
                        "la caja no consta acreditada: se publica lo exigible y no se escribe un "
                        "cero de cobros que nadie ha declarado"
                    ),
                    blocked_by=("CAJA-NO-ACREDITADA",),
                    label="caja cobrada del ejercicio (no afirmada)",
                )
            )

    # Renta total de la operación: la del *scope* del art. 37.1.b), sin prorratear.
    alteration_basis = irpf.assess(facts)
    total_income_run = alteration_basis.values.get("capital_gain_or_loss")
    total_income = None if total_income_run is None else int(total_income_run.value or 0)
    alteration_year = regime.imputed_tax_year
    years = sorted(
        set(case.settlement.years) | ({alteration_year} if alteration_year is not None else set())
    )

    imputed: dict[int, int] = {}
    quota_concepts = (
        ("irpf_estatal", "cuota líquida estatal (arts. 62-70 LIRPF)"),
        ("irpf_autonomico", "cuota líquida autonómica de Galicia (arts. 73-77 LIRPF)"),
        ("irpf_total", "cuota líquida total del ejercicio (art. 79 LIRPF)"),
        ("irpf_marginal_total", "cuota marginal de la operación frente a la baseline real"),
        ("neto_operacion", "exigible del ejercicio menos la cuota marginal de la operación"),
    )
    for year in years:
        allocation = irpf.deferred_price_allocation(facts, year, total_income)
        if allocation is None:
            reason = (
                "art. 14.2.d): no hay condición de TemporalImputation ni precio con los que "
                "ejecutar el reparto; no se publica ni la regla general ni un reparto supuesto"
            )
            for concept, label in (
                (
                    "ganancia_patrimonial",
                    "ganancia patrimonial imputable al ejercicio (art. 37.1.b)",
                ),
            ) + quota_concepts:
                rows.append(
                    Row(
                        actor=seller,
                        exercise=year,
                        concept=concept,
                        state=states.State.UNAVAILABLE,
                        evidence=(
                            _contract(
                                f"art. 14.2.d) LIRPF (contrato {ALLOCATION_CONTRACT})",
                                "sin condición publicada por TemporalImputation no hay entrada "
                                "coherente para el scope del reparto",
                            ),
                        ),
                        reason=reason,
                        blocked_by=(ALLOCATION_CONTRACT, "TEMPORAL-IMPUTATION"),
                        label=label,
                    )
                )
            continue
        if not allocation.publishes_amount:
            reason = (
                f"art. 14.2.d): el scope del reparto publica el estado {allocation.status} y ningún "
                f"importe; {allocation.detail}"
            )
            for concept, label in (
                (
                    "ganancia_patrimonial",
                    "ganancia patrimonial imputable al ejercicio (art. 37.1.b)",
                ),
            ) + quota_concepts:
                rows.append(
                    Row(
                        actor=seller,
                        exercise=year,
                        concept=concept,
                        state=states.State.UNAVAILABLE,
                        evidence=(
                            _contract(
                                f"art. 14.2.d) LIRPF (contrato {ALLOCATION_CONTRACT})",
                                f"estado del scope del reparto: {allocation.status}",
                            ),
                        ),
                        reason=reason,
                        blocked_by=(ALLOCATION_CONTRACT, allocation.status),
                        label=label,
                    )
                )
            continue

        imputable = int(allocation.imputable_cents or 0)
        imputed[year] = imputable
        rows.append(
            Row(
                actor=seller,
                exercise=year,
                concept="ganancia_patrimonial",
                state=states.State.DETERMINED,
                amount_cents=imputable,
                evidence=(
                    allocation.run.evidence(
                        "renta imputable al ejercicio por exigibilidad (art. 14.2.d); "
                        f"estado {allocation.status}, pendiente tras el ejercicio "
                        f"{(allocation.pending_cents or 0) / 100:.2f}"
                    ),
                ),
                label="ganancia patrimonial imputable al ejercicio (art. 37.1.b)",
            )
        )
        if not _modelled(year):
            for concept, label in quota_concepts:
                rows.append(
                    Row(
                        actor=seller,
                        exercise=year,
                        concept=concept,
                        state=states.State.UNAVAILABLE,
                        evidence=(
                            _contract("sources/ y lirpf_2026", "redacción de 2026 únicamente"),
                        ),
                        reason=_unmodelled_reason(year),
                        blocked_by=("NORMATIVA-2027",),
                        label=label,
                    )
                )
            continue

        # Ejercicio modelado: la cadena completa con la renta imputada y su baseline real.
        with_sale = irpf.assess(
            _facts_case(case, with_transmission=False, imputed_gain_cents=imputable)
        )
        without_sale = irpf.assess(_facts_case(case, with_transmission=False))
        for concept, run, label in (
            (
                "base_ahorro",
                with_sale.values["savings_taxable_base"],
                "base liquidable del ahorro (arts. 46 y 50 LIRPF)",
            ),
            (
                "irpf_estatal",
                with_sale.values["state_net_tax_liability"],
                "cuota líquida estatal (arts. 62-70 LIRPF)",
            ),
            (
                "irpf_autonomico",
                with_sale.values["regional_net_tax_liability"],
                "cuota líquida autonómica de Galicia (arts. 73-77 LIRPF)",
            ),
            (
                "irpf_total",
                with_sale.values["modelo100_total_net_tax_liability"],
                "cuota líquida total del ejercicio (art. 79 LIRPF)",
            ),
        ):
            rows.append(
                Row(
                    actor=seller,
                    exercise=year,
                    concept=concept,
                    state=states.State.DETERMINED,
                    amount_cents=int(run.value or 0),
                    evidence=(
                        run.evidence(
                            f"ejercicio {year}: la renta imputada por el art. 14.2.d entra en la "
                            "cadena completa"
                        ),
                    ),
                    label=label,
                )
            )
        rows.append(
            Row(
                actor=seller,
                exercise=year,
                concept="irpf_sin_operacion",
                state=states.State.DETERMINED,
                amount_cents=int(
                    without_sale.values["modelo100_total_net_tax_liability"].value or 0
                ),
                evidence=(
                    without_sale.values["modelo100_total_net_tax_liability"].evidence(
                        "mismos hechos sin la operación: baseline de la comparación"
                    ),
                ),
                label="cuota líquida total de la misma persona sin la operación (baseline real)",
            )
        )
        total = int(with_sale.values["modelo100_total_net_tax_liability"].value or 0)
        baseline = int(without_sale.values["modelo100_total_net_tax_liability"].value or 0)
        marginal = total - baseline
        for concept, with_run, without_run, label in (
            (
                "irpf_marginal_estatal",
                with_sale.values["state_net_tax_liability"],
                without_sale.values["state_net_tax_liability"],
                "cuota marginal estatal de la operación (arts. 62-70 LIRPF)",
            ),
            (
                "irpf_marginal_autonomico",
                with_sale.values["regional_net_tax_liability"],
                without_sale.values["regional_net_tax_liability"],
                "cuota marginal autonómica gallega de la operación (arts. 73-77 LIRPF)",
            ),
        ):
            rows.append(
                Row(
                    actor=seller,
                    exercise=year,
                    concept=concept,
                    state=states.State.DETERMINED,
                    amount_cents=int(with_run.value or 0) - int(without_run.value or 0),
                    evidence=(
                        with_run.evidence("cuota con la renta imputada"),
                        without_run.evidence("cuota de la baseline sin operación"),
                    ),
                    label=label,
                )
            )
        due = case.settlement.due_in(year)
        rows.append(
            Row(
                actor=seller,
                exercise=year,
                concept="irpf_marginal_total",
                state=states.State.DETERMINED,
                amount_cents=marginal,
                evidence=(
                    with_sale.values["modelo100_total_net_tax_liability"].evidence(
                        "cuota con la renta imputada menos la cuota de la baseline"
                    ),
                    without_sale.values["modelo100_total_net_tax_liability"].evidence(
                        "baseline real: mismos hechos, sin la operación"
                    ),
                ),
                label="cuota marginal de la operación frente a la baseline (diferencia, no un tipo)",
            )
        )
        rows.append(
            Row(
                actor=seller,
                exercise=year,
                concept="neto_operacion",
                state=states.State.DETERMINED,
                amount_cents=due - marginal,
                evidence=(
                    _fact(
                        "calendario de vencimientos",
                        f"exigible en {year}: {due / 100:.2f} (no se usa la caja)",
                    ),
                    with_sale.values["modelo100_total_net_tax_liability"].evidence(
                        f"cuota marginal {marginal / 100:.2f} descontada del exigible del ejercicio"
                    ),
                ),
                label="exigible del ejercicio menos la cuota marginal de la operación",
            )
        )

    invariants: list[str] = []
    if total_income is not None and imputed:
        spread = sum(imputed.values())
        if spread != total_income:
            raise ValueError(
                "art. 14.2.d): la renta imputada a los ejercicios del calendario no suma la renta "
                f"de la operación ({spread} != {total_income}): el reparto del scope está roto"
            )
        invariants.append(
            "art. 14.2.d) e I1: la renta imputada a los años del calendario más el año de la "
            f"alteración suma la renta total ({spread / 100:.2f})"
        )
    if total_income is not None:
        invariants.append(
            "art. 37.1.b): la renta de la operación la publica Capital_gains_rules "
            f"({total_income / 100:.2f})"
        )
    return rows, invariants


def _buyer_rows(case: TransferCase) -> list[Row]:
    """Vencimientos del comprador (obligación) y su caja (hecho), separados.

    La obligación nace con el vencimiento; el desembolso es caja. Si la caja no consta acreditada, el
    término sale `unavailable` en vez de repetir el vencimiento como si fuera un pago.
    """
    buyer = case.buyer.id
    rows: list[Row] = []
    for year in case.settlement.years:
        due = case.settlement.due_in(year)
        rows.append(
            Row(
                actor=buyer,
                exercise=year,
                concept="precio_exigible",
                state=states.State.DETERMINED,
                amount_cents=due,
                evidence=(
                    _fact(
                        f"calendario de {case.settlement.kind}",
                        f"vencimiento de {due / 100:.2f} en {year}",
                    ),
                ),
                label="precio exigible del ejercicio (vencimiento pactado)",
            )
        )
        if case.settlement.cash_calendar_accredited:
            paid = case.settlement.collected_in(year)
            rows.append(
                Row(
                    actor=buyer,
                    exercise=year,
                    concept="caja_pagada",
                    state=states.State.DETERMINED,
                    amount_cents=paid,
                    evidence=(
                        _fact(
                            "calendario de caja acreditado",
                            f"desembolso de {paid / 100:.2f} en {year}",
                        ),
                    ),
                    label="caja pagada del ejercicio (hecho declarado)",
                )
            )
        else:
            rows.append(
                Row(
                    actor=buyer,
                    exercise=year,
                    concept="caja_pagada",
                    state=states.State.UNAVAILABLE,
                    evidence=(
                        _fact(
                            "calendario de caja",
                            "los hechos no acreditan los desembolsos del comprador",
                        ),
                    ),
                    reason=(
                        "el desembolso no consta acreditado: el vencimiento no es un pago y no se "
                        "publica un cero de caja"
                    ),
                    blocked_by=("CAJA-NO-ACREDITADA",),
                    label="caja pagada del ejercicio (no afirmada)",
                )
            )
    if case.buyer.kind != "sociedad":
        return rows

    year = case.exercise
    rows.append(
        Row(
            actor=buyer,
            exercise=year,
            concept="caja_salida",
            state=states.State.DETERMINED,
            amount_cents=case.settlement.total_cents,
            evidence=(
                _fact(
                    "precio pactado",
                    "el desembolso acompaña al calendario; no es gasto del ejercicio en ningún caso",
                ),
            ),
            label="salida de caja del comprador (hecho)",
        )
    )
    rows.append(
        Row(
            actor=buyer,
            exercise=year,
            concept="coste_fiscal_del_activo",
            state=states.State.UNAVAILABLE,
            evidence=(
                _contract(
                    "Lis_taxable_base (W4-IS-07)",
                    "el coste fiscal del activo adquirido no lo valora ningún *scope* auditado",
                ),
            ),
            reason=(
                "el precio de adquisición es el coste de un activo, no un gasto deducible del "
                "ejercicio, y su cuantificación fiscal sigue el hueco G-01 (Lis_taxable_base "
                "`pendiente`): no se publica ni el coste ni el gasto"
            ),
            blocked_by=("G-01", "W4-IS-07"),
            label="coste fiscal del activo adquirido",
        )
    )
    rows.append(
        Row(
            actor=buyer,
            exercise=year,
            concept="gasto_deducible_del_precio",
            state=states.State.UNAVAILABLE,
            evidence=(
                _contract(
                    "Lis_taxable_base (W4-IS-07)",
                    "la calificación del desembolso como gasto no está modelada",
                ),
            ),
            reason=(
                "el módulo no clasifica el precio como gasto deducible: hacerlo lo computaría dos "
                "veces (en la adquisición y en la transmisión o la amortización) y ningún *scope* "
                "lo autoriza"
            ),
            blocked_by=("G-01", "W4-IS-07"),
            label="gasto deducible del precio (no se afirma)",
        )
    )
    rows.append(
        Row(
            actor=buyer,
            exercise=year,
            concept="cuota_sociedades",
            state=states.State.UNAVAILABLE,
            evidence=(
                _contract(
                    "Lis_taxable_base (W4-IS-07)",
                    "sin base imponible no hay cuota del IS que publicar",
                ),
            ),
            reason="la cuota del IS del comprador no se calcula: la base del art. 10 sigue en G-01",
            blocked_by=("G-01", "W4-IS-07"),
            label="cuota del Impuesto sobre Sociedades",
        )
    )
    return rows


def _buyer_findings(case: TransferCase) -> list[Finding]:
    """Acreditación del comprador y, si es la entidad emisora, la autocartera del art. 140 LSC."""
    buyer = case.buyer
    findings = [
        Finding(
            actor=buyer.id,
            exercise=case.exercise,
            concept="comprador_acreditado",
            state=states.State.DETERMINED,
            value="acreditado",
            evidence=(
                _fact(
                    "acreditación del comprador",
                    buyer.accreditation_evidence or "acreditación declarada sin detalle",
                ),
            ),
            label="acreditación del comprador (hecho con prueba)",
        )
    ]
    if buyer.kind != "sociedad" or not buyer.is_issuer:
        findings.append(
            Finding(
                actor=buyer.id,
                exercise=case.exercise,
                concept="autocartera_lsc",
                state=states.State.NOT_APPLICABLE,
                reason=(
                    "el comprador no es la entidad emisora: es una adquisición por tercero y no "
                    "entra en los arts. 140 y 146 LSC"
                ),
                label="régimen de autocartera (LSC)",
            )
        )
        return findings
    # La autocartera nula o indeterminada ya ha bloqueado la admisibilidad; aquí solo queda el caso
    # admitido, con los hechos del art. 140 declarados y ejecutados por su *scope*.
    permitted, _ = _own_shares_permitted(case)
    findings.append(
        Finding(
            actor=buyer.id,
            exercise=case.exercise,
            concept="autocartera_lsc",
            state=states.State.DETERMINED,
            value="permitida",
            evidence=(
                _own_shares_evidence(
                    "art. 140 LSC con los hechos declarados por el comprador; el módulo no añade "
                    "juicio de viabilidad económica"
                ),
            ),
            label="arts. 140 y 140.2 LSC sobre la adquisición de participaciones propias",
        )
    )
    return findings


def _other_obligation_rows(case: TransferCase) -> list[Row]:
    """Cotización e IVA: ausencias afirmadas sobre hechos, o bloqueadas si hay trabajo."""
    seller = case.seller.id
    rows: list[Row] = []
    if case.declares_work_income:
        rows.append(
            Row(
                actor=seller,
                exercise=case.exercise,
                concept="cotizaciones_ss",
                state=states.State.UNAVAILABLE,
                evidence=(_contract("Ss_* (lgss_2026)", "la cuota de la renta del trabajo no se cierra aquí"),),
                reason=(
                    "los hechos traen renta del trabajo: la ausencia de cotización no se afirma y "
                    "la ruta no publica su cuota"
                ),
                blocked_by=("G-05",),
                label="cotizaciones sociales",
            )
        )
    else:
        rows.append(
            Row(
                actor=seller,
                exercise=case.exercise,
                concept="cotizaciones_ss",
                state=states.State.NOT_APPLICABLE,
                evidence=(
                    _fact(
                        "hechos del caso",
                        "sin relación laboral ni actividad económica declarada",
                    ),
                ),
                reason=(
                    "los hechos no contienen trabajo ni actividad: no hay renta que cotice. Si la "
                    "hubiera, el término se publicaría bloqueado, no a cero"
                ),
                label="cotizaciones sociales",
            )
        )
    rows.append(
        Row(
            actor=seller,
            exercise=case.exercise,
            concept="iva",
            state=states.State.UNAVAILABLE,
            evidence=(
                _contract(
                    "LIVA art. 20.1.18",
                    "no hay *scope* que acredite la calificación de la entrega de participaciones",
                ),
            ),
            reason=(
                "la calificación de la entrega de participaciones a efectos del IVA no está "
                "modelada: no se publica un cero que nadie ha acreditado"
            ),
            blocked_by=("IVA-20.1.18",),
            label="IVA de la entrega de participaciones",
        )
    )
    return rows


def scenario(case: TransferCase) -> Scenario:
    """Ejecuta un escenario completo: vendedor, comprador y obligaciones del perímetro."""
    check_admissible(case)
    regime = _regime(case)
    seller_rows, seller_invariants = _seller_rows(case, regime)
    rows = seller_rows + _buyer_rows(case) + _other_obligation_rows(case)
    # Orden de presentación por año y actor: agrupa la tabla por ejercicio. No es una
    # clasificación de escenarios; eso lo dice `Comparison.ordering`.
    rows.sort(key=lambda item: (item.exercise, item.actor, item.concept))
    findings = _buyer_findings(case)
    notes = [
        "valor nominal de lo transmitido "
        f"{case.package.nominal_cents / 100:.2f} frente a precio {case.settlement.total_cents / 100:.2f}: "
        "el nominal no es el precio ni el valor temporal de nada",
        "el reparto se mide por vencimientos (exigibilidad) y no por caja: el impago y el anticipo "
        "se publican como diferencia con signo y no desplazan la renta",
        "los importes ausentes no se suman ni se ordenan: la tabla publica lo ejecutado y lo que "
        "falta, con su motivo",
    ]
    if case.buyer.kind == "sociedad":
        notes.append(
            "el precio que paga la sociedad es el coste de un activo, no un gasto deducible del "
            "ejercicio: el módulo publica la salida de caja y deja el coste fiscal y la cuota en G-01"
        )
    if case.buyer.kind == "sociedad" and case.buyer.is_issuer:
        notes.append(
            "la autocartera se decide con los arts. 140 y 140.2 LSC y los hechos declarados por el "
            "comprador: el módulo no juzga la viabilidad económica ni sustituye los datos del "
            "art. 146.1.b) cuando la forma es anónima"
        )
    if regime.applies_spread:
        notes.append(
            "art. 14.2.d) ejercida: la renta de cada ejercicio la publica "
            f"{ALLOCATION_SCOPE} por exigibilidad; el año de la alteración que da TemporalImputation "
            f"({regime.imputed_tax_year}) no es el reparto"
        )
    elif regime.applies_spread is False:
        notes.append(
            "art. 14.1.c): sin opción ejercida (o sin plazo superior al año) la renta entera se "
            "imputa al año de la alteración"
        )
    title = (
        "cobro al contado"
        if case.settlement.kind == "contado"
        else "cobro aplazado con precio en pagos sucesivos"
    )
    return Scenario(
        key=case.settlement.kind,
        title=title,
        settlement=case.settlement,
        regime=regime,
        rows=tuple(rows),
        findings=tuple(findings),
        notes=tuple(notes),
        invariants=tuple(seller_invariants),
    )


# --------------------------------------------------------------------------- #
# Comparación de los dos escenarios
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class Comparison:
    """Los dos escenarios de la misma operación, con lo comparable y lo que no se ordena."""

    exercise: int
    seller: str
    buyer: str
    scenarios: tuple[Scenario, ...]
    comparability: Judgement
    nominal: Row
    liquidity: Row
    ordering: Judgement
    normative: tuple[int, ...]
    projections: tuple[Scenario, ...] = ()
    notes: tuple[str, ...] = ()
    invariants: tuple[str, ...] = ()

    def scenario(self, key: str) -> Scenario:
        for item in self.scenarios:
            if item.key == key:
                return item
        raise KeyError(key)

    @property
    def gates(self) -> dict[str, object]:
        """Puertas que este módulo no cruza: no declara, no valida y no recomienda."""
        return {
            "aeat_gate": "intacta",
            "validado_aeat": False,
            "declara_aeat": False,
            "recommendation": False,
            "coverage_claimed": False,
        }

    def as_json(self) -> dict[str, object]:
        return {
            "exercise": self.exercise,
            "seller": self.seller,
            "buyer": self.buyer,
            "modelled_exercises": list(self.normative),
            "comparability": self.comparability.as_json(),
            "nominal_value": self.nominal.as_json(),
            "liquidity_equivalence": self.liquidity.as_json(),
            "ordering": self.ordering.as_json(),
            "scenarios": [item.as_json() for item in self.scenarios],
            "projections": [item.as_json() for item in self.projections],
            "notes": list(self.notes),
            "invariants": list(self.invariants),
            "gates": self.gates,
        }

    def render(self) -> str:
        """Tabla de años por actor, en el orden en que se ejecutó (no es una clasificación)."""
        lines = [
            f"# {self.seller} → {self.buyer}, ejercicio {self.exercise}",
            "",
            f"Valor nominal de lo transmitido: {self.nominal.amount_cents / 100:.2f} "
            "(no es el precio ni el valor temporal de nada)",
            "",
            "| escenario | actor | año | concepto | estado | importe | motivo |",
            "| :--- | :--- | ---: | :--- | :--- | ---: | :--- |",
        ]
        for scenario_item in self.scenarios:
            for row in scenario_item.rows:
                amount = "" if row.amount_cents is None else f"{row.amount_cents / 100:.2f}"
                lines.append(
                    f"| {scenario_item.key} | {row.actor} | {row.exercise} | {row.concept} | "
                    f"{row.state.value} | {amount} | {row.reason} |"
                )
            for finding in scenario_item.findings:
                lines.append(
                    f"| {scenario_item.key} | {finding.actor} | {finding.exercise} | "
                    f"{finding.concept} | {finding.state.value} | {finding.value or ''} | "
                    f"{finding.reason} |"
                )
        if self.projections:
            lines.append("")
            lines.append(
                "## Escenario de proyección (no es una liquidación futura válida)"
            )
            lines.append("")
            lines.append(
                "Aplica la redacción de 2026, la única fijada en `sources/`, a un ejercicio que no "
                "está modelado. Los demás hechos del ejercicio son los declarados para 2026. No se "
                "presenta como liquidación ni como recomendación."
            )
            lines.append("")
            lines.append("| escenario | actor | año | concepto | estado | importe | motivo |")
            lines.append("| :--- | :--- | ---: | :--- | :--- | ---: | :--- |")
            for projection in self.projections:
                for row in projection.rows:
                    amount = "" if row.amount_cents is None else f"{row.amount_cents / 100:.2f}"
                    lines.append(
                        f"| {projection.key} | {row.actor} | {row.exercise} | {row.concept} | "
                        f"{row.state.value} | {amount} | {row.reason} |"
                    )
        lines.append("")
        lines.append(
            f"Comparable: {self.comparability.holds} ({self.comparability.reason}). "
            f"Ordenable: {self.ordering.holds} ({self.ordering.reason})."
        )
        return "\n".join(lines)


def _same_operation(contado: TransferCase, aplazado: TransferCase) -> None:
    """Los dos escenarios tienen que ser la misma operación y la misma relación entre partes."""
    left, right = contado.package, aplazado.package
    for name in (
        "units",
        "total_units",
        "nominal_value_cents_per_unit",
        "acquisition_date",
        "acquisition_amount_cents",
        "acquisition_expenses_cents",
        "investment_and_improvement_cents",
        "transmission_date",
        "price_cents",
        "transmission_expenses_cents",
        "net_equity_portion_cents",
        "three_year_average_portion_cents",
        "independent_parties_price_evidence",
    ):
        if getattr(left, name) != getattr(right, name):
            raise Inadmissible(
                f"los dos escenarios no son la misma operación: package.{name} difiere "
                f"({getattr(left, name)!r} != {getattr(right, name)!r})"
            )
    if contado.seller != aplazado.seller:
        raise Inadmissible("los dos escenarios no tienen el mismo vendedor")
    if contado.buyer != aplazado.buyer:
        raise Inadmissible("los dos escenarios no tienen el mismo comprador")
    if contado.exercise != aplazado.exercise:
        raise Inadmissible("los dos escenarios no son del mismo ejercicio")
    if contado.settlement.kind != "contado" or aplazado.settlement.kind != "aplazado":
        raise Inadmissible("la comparación es contado frente a aplazado")


def _liquidity_row(contado: TransferCase, aplazado: TransferCase) -> Row:
    """El nominal coincide; el valor temporal no se equipara sin un tipo acreditado."""
    return Row(
        actor=contado.seller.id,
        exercise=contado.exercise,
        concept="equivalencia_de_liquidez",
        state=states.State.UNAVAILABLE,
        evidence=(
            _contract(
                "equivalencia de liquidez",
                "el valor nominal coincide en los dos calendarios; la diferencia temporal exige un "
                "tipo de descuento que no es un hecho del caso",
            ),
        ),
        reason=(
            "mismo precio y mismo valor nominal no son el mismo valor temporal: cuantificar la "
            "diferencia exige un tipo de descuento acreditado que los hechos no aportan y que "
            "sources/ no fija, así que no se fabrica ningún valor actual"
        ),
        blocked_by=("TIPO-DESCUENTO",),
        label="equivalencia de liquidez (no cuantificada)",
    )


def _ordering(scenarios: tuple[Scenario, ...]) -> Judgement:
    pending: list[str] = []
    for item in scenarios:
        for row in item.rows:
            if row.state is not states.State.DETERMINED:
                pending.append(f"{item.key}/{row.actor}/{row.exercise}/{row.concept}")
    if pending:
        return Judgement(
            holds=False,
            reason=(
                "no se ordena un resultado incompleto: "
                + ", ".join(pending[:6])
                + (" …" if len(pending) > 6 else "")
            ),
        )
    return Judgement(holds=True, reason="todos los importes de los dos escenarios están determinados")


def projection_scenario(case: TransferCase, year: int) -> Scenario:
    """Escenario de **proyección** de un ejercicio no modelado, con la ley de 2026 congelada.

    No es una liquidación futura válida: aplica la única redacción fijada en `sources/` (2026) a los
    hechos declarados de `year` y lo dice en el título, en cada fila y en el JSON. Se publica porque
    el reparto del art. 14.2.d es aritmética sobre hechos acreditados y el lector necesita ver la
    magnitud; no porque la cuota de `year` esté determinada. Si el reparto no publica importe, la
    proyección tampoco: se nombra el bloqueo y no se fabrica la cifra.
    """
    projection = replace(case, exercise=year, accrual_date=date(year, 12, 31))
    regime = _regime(projection)
    facts = _facts_case(projection, with_transmission=True)
    basis = irpf.assess(facts)
    total_income_run = basis.values.get("capital_gain_or_loss")
    total_income = None if total_income_run is None else int(total_income_run.value or 0)
    allocation = (
        None if total_income is None else irpf.deferred_price_allocation(facts, year, total_income)
    )
    key = f"{PROJECTION_LABEL}-{year}"
    title = (
        f"proyección {year} con la legislación de 2026 congelada "
        "(no es una liquidación futura válida)"
    )
    seller = case.seller.id
    label_prefix = (
        f"proyección {year} · legislación 2026 congelada · no es liquidación futura"
    )
    rows: list[Row] = []
    if allocation is None or not allocation.publishes_amount:
        status = "sin reparto posible" if allocation is None else f"estado {allocation.status}"
        rows.append(
            Row(
                actor=seller,
                exercise=year,
                concept="ganancia_patrimonial",
                state=states.State.UNAVAILABLE,
                evidence=(
                    _contract(
                        f"art. 14.2.d) LIRPF (contrato {ALLOCATION_CONTRACT})",
                        f"la proyección no se publica sin reparto: {status}",
                    ),
                ),
                reason=(
                    f"sin reparto del art. 14.2.d no hay ni siquiera proyección: {status}. No se "
                    "aplica la regla general como sustituto"
                ),
                blocked_by=(ALLOCATION_CONTRACT, "NORMATIVA-2027"),
                label=label_prefix,
            )
        )
        return Scenario(
            key=key,
            title=title,
            settlement=case.settlement,
            regime=regime,
            rows=tuple(rows),
            notes=(
                "proyección etiquetada: no es una liquidación futura válida ni una recomendación",
            ),
            is_projection=True,
        )

    imputable = int(allocation.imputable_cents or 0)
    rows.append(
        Row(
            actor=seller,
            exercise=year,
            concept="ganancia_patrimonial",
            state=states.State.DETERMINED,
            amount_cents=imputable,
            evidence=(
                allocation.run.evidence(
                    "renta imputada al ejercicio por exigibilidad (art. 14.2.d), proyectada con la "
                    f"redacción de 2026 congelada; estado {allocation.status}"
                ),
            ),
            label=label_prefix + " · renta imputable al ejercicio",
        )
    )
    with_sale = irpf.assess(
        _facts_case(projection, with_transmission=False, imputed_gain_cents=imputable)
    )
    without_sale = irpf.assess(_facts_case(projection, with_transmission=False))
    for concept, run, label in (
        (
            "irpf_estatal",
            with_sale.values["state_net_tax_liability"],
            "cuota líquida estatal (arts. 62-70 LIRPF de 2026)",
        ),
        (
            "irpf_autonomico",
            with_sale.values["regional_net_tax_liability"],
            "cuota líquida autonómica de Galicia (arts. 73-77 LIRPF de 2026)",
        ),
        (
            "irpf_total",
            with_sale.values["modelo100_total_net_tax_liability"],
            "cuota líquida total del ejercicio (art. 79 LIRPF de 2026)",
        ),
    ):
        rows.append(
            Row(
                actor=seller,
                exercise=year,
                concept=concept,
                state=states.State.DETERMINED,
                amount_cents=int(run.value or 0),
                evidence=(
                    run.evidence(
                        f"proyección de {year} con la redacción y la escala de 2026, no con las de "
                        f"{year}"
                    ),
                ),
                label=label_prefix + " · " + label,
            )
        )
    total = int(with_sale.values["modelo100_total_net_tax_liability"].value or 0)
    baseline = int(without_sale.values["modelo100_total_net_tax_liability"].value or 0)
    marginal = total - baseline
    rows.append(
        Row(
            actor=seller,
            exercise=year,
            concept="irpf_marginal_total",
            state=states.State.DETERMINED,
            amount_cents=marginal,
            evidence=(
                with_sale.values["modelo100_total_net_tax_liability"].evidence(
                    "cuota proyectada con la renta imputada menos la proyectada sin la operación"
                ),
                without_sale.values["modelo100_total_net_tax_liability"].evidence(
                    "baseline proyectada: mismos hechos, sin la operación"
                ),
            ),
            label=label_prefix + " · cuota marginal de la operación",
        )
    )
    rows.append(
        Row(
            actor=seller,
            exercise=year,
            concept="neto_operacion",
            state=states.State.DETERMINED,
            amount_cents=case.settlement.due_in(year) - marginal,
            evidence=(
                _fact(
                    "calendario de vencimientos",
                    f"exigible en {year}: {case.settlement.due_in(year) / 100:.2f}",
                ),
                with_sale.values["modelo100_total_net_tax_liability"].evidence(
                    f"cuota marginal proyectada {marginal / 100:.2f} descontada del exigible"
                ),
            ),
            label=label_prefix + " · exigible del ejercicio menos la cuota marginal",
        )
    )
    rows.sort(key=lambda item: (item.exercise, item.actor, item.concept))
    return Scenario(
        key=key,
        title=title,
        settlement=case.settlement,
        regime=regime,
        rows=tuple(rows),
        notes=(
            "proyección etiquetada: aplica la redacción y las escalas de 2026, las únicas fijadas en "
            f"sources/, al ejercicio {year}; no es una liquidación futura válida",
            "los demás hechos del ejercicio proyectado son los declarados para 2026 (renta del "
            "ahorro y circunstancias personales): no se simula certeza sobre ellos",
            "no se emite recomendación ni se ordena nada a partir de esta proyección",
        ),
        invariants=(
            f"proyección {year}: la cuota es la de la cadena con la renta imputada menos su baseline",
        ),
        is_projection=True,
    )


def compare(contado: TransferCase, aplazado: TransferCase) -> Comparison:
    """Ejecuta los dos calendarios de la misma operación y publica qué se puede y qué no afirmar."""
    _same_operation(contado, aplazado)
    first = scenario(contado)
    second = scenario(aplazado)
    scenarios = (first, second)
    invariants: list[str] = []
    if contado.settlement.total_cents == aplazado.settlement.total_cents:
        invariants.append("mismo precio total en los dos calendarios")
    # La igualdad de cuotas del año de la alteración solo es exigible si la opción del 14.2.d no se
    # ejerce: con la opción, ese año imputa solo su parte y las cuotas deben diferir.
    if second.regime.applies_spread is False:
        first_quota = first.amount(contado.seller.id, contado.exercise, "irpf_total")
        second_quota = second.amount(contado.seller.id, contado.exercise, "irpf_total")
        if first_quota is not None and second_quota is not None:
            if first_quota != second_quota:
                raise ValueError(
                    "con la misma renta imputada al mismo ejercicio la cuota no puede diferir: "
                    "el cableado de la cadena está roto"
                )
            invariants.append(
                "art. 14.1.c: si la opción del 14.2.d no se ejerce, la cuota del año de la "
                "alteración coincide con la del escenario al contado"
            )
    projections = tuple(
        projection_scenario(aplazado, year)
        for year in aplazado.settlement.years
        if not _modelled(year)
    )
    if projections:
        invariants.append(
            "los ejercicios no modelados no se publican como liquidación: la proyección va "
            "etiquetada (" + PROJECTION_LABEL + ") y no se ordena"
        )
    return Comparison(
        exercise=contado.exercise,
        seller=contado.seller.id,
        buyer=contado.buyer.id,
        scenarios=scenarios,
        nominal=Row(
            actor=contado.seller.id,
            exercise=contado.exercise,
            concept="valor_nominal",
            state=states.State.DETERMINED,
            amount_cents=contado.package.nominal_cents,
            evidence=(
                _fact(
                    "participaciones transmitidas",
                    f"{contado.package.units} de {contado.package.total_units} a "
                    f"{contado.package.nominal_value_cents_per_unit / 100:.2f} de nominal cada una",
                ),
            ),
            label="valor nominal: no es el precio ni el valor temporal",
        ),
        comparability=Judgement(
            holds=True,
            reason=(
                "misma operación (participaciones, nominal, coste, fechas) y mismo comprador "
                "acreditado: solo cambia el calendario de cobro, así que los dos escenarios son "
                "comparables aunque no sean equivalentes en liquidez"
            ),
        ),
        liquidity=_liquidity_row(contado, aplazado),
        ordering=_ordering(scenarios),
        normative=MODELLED_EXERCISES,
        projections=projections,
        notes=(
            "el resultado no es asesoramiento ni una recomendación de cobro",
            "no se declara ante la AEAT y no se cruza ninguna puerta de validación",
            f"el único ejercicio con redacción fijada es {', '.join(str(y) for y in MODELLED_EXERCISES)}",
            "la cuota de los ejercicios no modelados no se publica como liquidación: el escenario "
            "de proyección aplica la ley de 2026 congelada y va etiquetado como tal",
        ),
        invariants=tuple(invariants),
    )


# --------------------------------------------------------------------------- #
# Casos sintéticos genéricos (ninguna persona ni sociedad reales)
# --------------------------------------------------------------------------- #


def _package() -> Package:
    return Package(
        units=2_000,
        total_units=10_000,
        nominal_value_cents_per_unit=10 * EUR,
        acquisition_date=date(2019, 5, 2),
        acquisition_amount_cents=60_000 * EUR,
        acquisition_expenses_cents=1_000 * EUR,
        investment_and_improvement_cents=0,
        transmission_date=date(2026, 6, 30),
        price_cents=200_000 * EUR,
        transmission_expenses_cents=0,
        net_equity_portion_cents=150_000 * EUR,
        three_year_average_portion_cents=0,
        independent_parties_price_evidence=False,
    )


def _case(settlement: Settlement, *, buyer: Buyer | None = None) -> TransferCase:
    return TransferCase(
        exercise=2026,
        accrual_date=date(2026, 12, 31),
        seller=Seller(
            id="vendedor_a",
            birth_date=date(1981, 3, 10),
            residence="GA",
            residence_evidence="certificado sintético de residencia fiscal",
        ),
        buyer=buyer
        or Buyer(
            id="comprador_b",
            kind="persona_fisica",
            accredited=True,
            accreditation_evidence="acreditación sintética del comprador",
            prior_year_net_turnover_cents=None,
        ),
        package=_package(),
        # Renta del ahorro del ejercicio: hace que la baseline no sea cero y que la marginal sea
        # una diferencia real.
        movable_capital_income_cents=12_000 * EUR,
        settlement=settlement,
    )


def synthetic_pair() -> tuple[TransferCase, TransferCase]:
    """Contado y aplazado de la misma operación, con dos vencimientos anuales y caja acreditada.

    La caja del escenario aplazado no coincide con los vencimientos a propósito: en 2027 se cobran
    80.000 de un plazo de 100.000, así que hay un impago de 20.000 que **no** mueve la renta.
    """
    contado = _case(
        Settlement(
            kind="contado",
            delivery_date=date(2026, 6, 30),
            instalments=((date(2026, 6, 30), 200_000 * EUR),),
            deferred_price_election=None,
            cash_collections=((date(2026, 6, 30), 200_000 * EUR),),
            cash_calendar_accredited=True,
        )
    )
    aplazado = _case(
        Settlement(
            kind="aplazado",
            delivery_date=date(2026, 6, 30),
            instalments=((date(2026, 6, 30), 100_000 * EUR), (date(2027, 12, 31), 100_000 * EUR)),
            deferred_price_election=True,
            cash_collections=((date(2026, 6, 30), 100_000 * EUR), (date(2027, 12, 31), 80_000 * EUR)),
            cash_calendar_accredited=True,
        )
    )
    return contado, aplazado


def synthetic_zero_final_instalment_case() -> TransferCase:
    """Precio cobrado en la entrega y un último vencimiento de importe cero dos años después.

    El precepto mide el plazo con el **vencimiento** del último plazo, no con su importe: la condición
    de operación a plazo se cumple, el año del vencimiento cero imputa 0,00 exacto y la renta entera
    cae en 2026 (que es el año en que se hizo exigible todo el precio).
    """
    return _case(
        Settlement(
            kind="aplazado",
            delivery_date=date(2026, 6, 30),
            instalments=((date(2026, 6, 30), 200_000 * EUR), (date(2028, 12, 31), 0)),
            deferred_price_election=True,
            cash_collections=((date(2026, 6, 30), 200_000 * EUR),),
            cash_calendar_accredited=True,
        )
    )


def synthetic_loss_case() -> TransferCase:
    """Misma venta con pérdida patrimonial (coste por encima del precio)."""
    base = _case(
        Settlement(
            kind="contado",
            delivery_date=date(2026, 6, 30),
            instalments=((date(2026, 6, 30), 200_000 * EUR),),
            deferred_price_election=None,
            cash_collections=((date(2026, 6, 30), 200_000 * EUR),),
            cash_calendar_accredited=True,
        )
    )
    package = replace(
        base.package,
        acquisition_amount_cents=300_000 * EUR,
        acquisition_expenses_cents=0,
        net_equity_portion_cents=250_000 * EUR,
    )
    return replace(base, package=package)


def synthetic_issuer_buyer_case() -> TransferCase:
    """Misma venta con el comprador siendo la entidad emisora (autocartera del art. 140 LSC)."""
    buyer = Buyer(
        id="emisora_c",
        kind="sociedad",
        accredited=True,
        accreditation_evidence="acreditación sintética de la sociedad compradora",
        is_issuer=True,
        legal_form="SL",
        registered_office="comun",
        prior_year_net_turnover_cents=900_000 * EUR,
        own_shares=OwnSharesFacts(
            acquisition_case="AuthorisedByGeneralMeetingAgainstProfitsOrFreeReserves",
            authorised_by_general_meeting=True,
            charged_to_profits_or_freely_disposable_reserves=True,
            separated_excluded_or_restricted_shareholding=True,
        ),
    )
    return _case(
        Settlement(
            kind="contado",
            delivery_date=date(2026, 6, 30),
            instalments=((date(2026, 6, 30), 200_000 * EUR),),
            deferred_price_election=None,
        ),
        buyer=buyer,
    )


def synthetic_third_party_company_case() -> TransferCase:
    """Misma venta con un comprador sociedad que no es la emisora (adquisición por tercero)."""
    buyer = Buyer(
        id="tercero_d",
        kind="sociedad",
        accredited=True,
        accreditation_evidence="acreditación sintética del tercero",
        is_issuer=False,
        legal_form="SL",
        registered_office="comun",
        prior_year_net_turnover_cents=1_500_000 * EUR,
    )
    return _case(
        Settlement(
            kind="contado",
            delivery_date=date(2026, 6, 30),
            instalments=((date(2026, 6, 30), 200_000 * EUR),),
            deferred_price_election=None,
        ),
        buyer=buyer,
    )
