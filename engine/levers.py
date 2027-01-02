"""Catálogo tipado y auditable de palancas fiscales (Oleada 7, ``docs/PLAN.md``).

Una palanca es una decisión del contribuyente que el solver (``engine/solver.py``) puede probar:
dominio legal, cita exacta del artículo que la sostiene, fecha límite, coste de caja, puntos de
ruptura legales y los impuestos que toca. Este módulo **no calcula impuestos**: describe el espacio
de búsqueda. El solver no es de confianza, y por eso cada palanca se convierte aquí en el
``cert_verifier.LeverDomain`` que el verificador de certificados usa como catálogo de confianza
(``build_legal_catalog``): si el solver declara un dominio distinto del de este catálogo, el
certificado se rechaza (``dominio_de_palanca_alterado``).

Reglas del modelo:

- Todo importe es un **entero en céntimos**; ni los topes ni los costes pasan por ``float``. Los
  redondeos de los topes porcentuales son siempre a la baja (el catálogo nunca amplía un tope legal).
- ``kind`` es ``discrete`` (``allowed_values`` cerrado, p. ej. 0/1: Nivel 1) o ``continuous``
  (intervalo ``[min_value, max_value]`` en céntimos: Nivel 2). Un valor ``neutral_value`` significa
  «no usar la palanca»: no se certifica como palanca aplicada y su coste de caja es 0.
- ``breakpoints_cents`` son los valores en los que la ley cambia de régimen (un tope, un umbral
  de una escala). El solver los inyecta en su rejilla para no saltárselos entre dos puntos.
- ``affected_taxes`` son los términos de ``total_burden.Tax`` que la palanca puede mover; si alguno
  es ``fuera_de_alcance`` en el escenario, el solver lo declara en ``affected_out_of_scope``.
- Las **incompatibilidades han de ser simétricas** y referirse a palancas del mismo catálogo;
  ``build_legal_catalog`` rechaza lo contrario en lugar de corregirlo en silencio.
- ``preconditions`` son los hechos que el Legal Planner debe acreditar antes de ofrecer la palanca:
  el catálogo no decide si el contribuyente reúne los requisitos, solo dice cuáles son.

Cada tope numérico está contrastado con el texto literal de ``sources/`` (ver ``legal_ref``); los
de 2026 son los de la redacción vigente del art. 52 LIRPF y de las letras c) y e) del art. 42.3. El
de la DT 18.ª sale de la redacción del art. 68.1 a 31-12-2012 (``LIRPF_35_2006_PRE2013`` del
``MANIFEST``), que es la que la disposición declara aplicable.

Solo stdlib más ``cert_verifier`` y ``total_burden``.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field

import cert_verifier as cv
import total_burden as tb

DISCRETE = "discrete"
CONTINUOUS = "continuous"
KINDS = (DISCRETE, CONTINUOUS)

# Fechas límite: ``DD/MM`` o una de estas etiquetas (la fecha depende de un hecho del caso).
DEADLINE_TOKENS = ("fin_campana", "plazo_reglamentario")
_DEADLINE_DATE = re.compile(r"^(0[1-9]|[12]\d|3[01])/(0[1-9]|1[0-2])$")

# --- Topes legales de 2026, en céntimos (cada uno trazado en la ``legal_ref`` de su palanca) ---
PENSION_BASE_LIMIT_CENTS = 150_000  # art. 52.1.b) LIRPF
PENSION_INCOME_SHARE_PERCENT = 30  # art. 52.1.a) LIRPF: 30 % de los rendimientos netos del trabajo y actividades
PENSION_EMPLOYER_INCREMENT_CENTS = 850_000  # art. 52.1.1.º LIRPF
PENSION_SELF_EMPLOYED_INCREMENT_CENTS = 425_000  # art. 52.1.2.º LIRPF
PENSION_INCREMENT_CEILING_CENTS = 850_000  # «en todo caso» 8.500 € entre los incrementos 1.º y 2.º
HEALTH_INSURANCE_LIMIT_CENTS = 50_000  # art. 42.3.c).2.º LIRPF, por persona
HEALTH_INSURANCE_DISABLED_LIMIT_CENTS = 150_000  # art. 42.3.c).2.º LIRPF, por persona con discapacidad
TRANSPORT_LIMIT_CENTS = 150_000  # art. 42.3.e) LIRPF, por trabajador
DT18_BASE_LIMIT_CENTS = 904_000  # DT 18.ª LIRPF -> art. 68.1 (redacción a 31-12-2012): 9.040 €
LOSS_CROSS_COMPENSATION_PERCENT = 25  # art. 49.1 LIRPF

_IRPF = (tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO)


class CatalogError(ValueError):
    """El catálogo de palancas es incoherente; el mensaje lista todos los defectos."""

    def __init__(self, errors: Iterable[str]) -> None:
        self.errors = tuple(errors)
        super().__init__("; ".join(self.errors))


def _is_int(value: object) -> bool:
    return type(value) is int  # excluye bool y float


@dataclass(frozen=True)
class CashCostModel:
    """Coste de caja ``fixed_cents + ceil(valor * numerator / denominator)``, todo en enteros.

    Con ``numerator = denominator = 1`` el coste es el propio importe (una aportación). El redondeo
    es al alza: el catálogo nunca subestima la liquidez que consume una palanca.
    """

    fixed_cents: int = 0
    numerator: int = 0
    denominator: int = 1

    def __post_init__(self) -> None:
        if not all(_is_int(n) for n in (self.fixed_cents, self.numerator, self.denominator)):
            raise ValueError("el modelo de coste de caja solo admite enteros")
        if self.fixed_cents < 0 or self.numerator < 0 or self.denominator <= 0:
            raise ValueError("el coste de caja no puede ser negativo ni dividir entre 0")

    def __call__(self, value: int) -> int:
        return self.fixed_cents + -(-value * self.numerator // self.denominator)


FREE = CashCostModel()  # la palanca no consume liquidez
AMOUNT = CashCostModel(numerator=1, denominator=1)  # el coste de caja es el propio importe


@dataclass(frozen=True)
class LeverSpec:
    """Una palanca fiscal: dominio, base legal, plazo, coste de caja, rupturas e impuestos que toca."""

    name: str
    kind: str
    legal_ref: str
    deadline: str
    min_value: int = 0
    max_value: int = 1
    allowed_values: tuple[int, ...] = ()
    neutral_value: int = 0
    incompatible_with: tuple[str, ...] = ()
    breakpoints_cents: tuple[int, ...] = ()
    affected_taxes: tuple[tb.Tax, ...] = _IRPF
    cash_cost: Callable[[int], int] = field(default=FREE, compare=True)
    preconditions: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        errors = self.validation_errors()
        if errors:
            raise CatalogError(f"`{self.name}`: {e}" for e in errors)

    # ------------------------------------------------------------------ validación

    def validation_errors(self) -> list[str]:
        bad: list[str] = []
        if not isinstance(self.name, str) or not self.name.strip() or self.name != self.name.strip():
            bad.append("nombre vacío o con espacios en los extremos")
        if self.kind not in KINDS:
            bad.append(f"`kind` debe ser uno de {', '.join(KINDS)}")
        if not isinstance(self.legal_ref, str) or not self.legal_ref.strip():
            bad.append("falta la cita del artículo (`legal_ref`)")
        if not isinstance(self.deadline, str) or not (
            self.deadline in DEADLINE_TOKENS or _DEADLINE_DATE.match(self.deadline)
        ):
            bad.append(f"`deadline` debe ser DD/MM o {', '.join(DEADLINE_TOKENS)}: {self.deadline!r}")
        ints = (self.min_value, self.max_value, self.neutral_value, *self.allowed_values, *self.breakpoints_cents)
        if not all(_is_int(v) for v in ints):
            return bad + ["los importes y valores deben ser enteros (céntimos), nunca `float` ni `bool`"]
        if self.min_value > self.max_value:
            bad.append(f"dominio vacío: mínimo {self.min_value} > máximo {self.max_value}")
        if not self.min_value <= self.neutral_value <= self.max_value:
            bad.append(f"el valor neutro {self.neutral_value} está fuera del dominio")
        if self.kind == DISCRETE:
            if list(self.allowed_values) != sorted(set(self.allowed_values)) or len(self.allowed_values) < 2:
                bad.append("una palanca discreta lleva `allowed_values` ordenados, sin repetidos y con al menos dos valores")
            elif not all(self.min_value <= v <= self.max_value for v in self.allowed_values):
                bad.append("`allowed_values` fuera de [min_value, max_value]")
            elif self.neutral_value not in self.allowed_values:
                bad.append("el valor neutro debe ser uno de `allowed_values`")
        elif self.kind == CONTINUOUS:
            if self.allowed_values:
                bad.append("una palanca continua no lleva `allowed_values`")
            if self.neutral_value != self.min_value:
                bad.append("el valor neutro de una palanca continua es su mínimo (no usarla)")
        if self.name in self.incompatible_with:
            bad.append("no puede ser incompatible consigo misma")
        if len(set(self.incompatible_with)) != len(self.incompatible_with):
            bad.append("incompatibilidades repetidas")
        if list(self.breakpoints_cents) != sorted(set(self.breakpoints_cents)):
            bad.append("`breakpoints_cents` debe estar ordenado y sin repetidos")
        elif not all(self.min_value <= b <= self.max_value for b in self.breakpoints_cents):
            bad.append("punto de ruptura fuera del dominio")
        if self.kind == DISCRETE and self.breakpoints_cents:
            bad.append("una palanca discreta no lleva puntos de ruptura")
        if not self.affected_taxes or not all(isinstance(t, tb.Tax) for t in self.affected_taxes):
            bad.append("`affected_taxes` debe listar al menos un `total_burden.Tax`")
        elif len(set(self.affected_taxes)) != len(self.affected_taxes):
            bad.append("`affected_taxes` repetidos")
        if not callable(self.cash_cost):
            bad.append("`cash_cost` debe ser invocable")
        else:
            try:
                at_neutral = self.cash_cost(self.neutral_value)
                at_max = self.cash_cost(self.max_value)
            except Exception as exc:  # noqa: BLE001 - un coste que falla invalida la palanca
                bad.append(f"`cash_cost` falla en los extremos del dominio: {exc!r}")
            else:
                if not _is_int(at_neutral) or not _is_int(at_max) or at_neutral < 0 or at_max < 0:
                    bad.append("`cash_cost` debe devolver enteros no negativos")
        if not all(isinstance(p, str) and p.strip() for p in self.preconditions):
            bad.append("precondición vacía")
        return bad

    # ------------------------------------------------------------------ uso

    @property
    def is_discrete(self) -> bool:
        return self.kind == DISCRETE

    def domain(self) -> cv.LeverDomain:
        """Dominio legal en la forma que consume ``cert_verifier`` (``legal_levers=``)."""
        return cv.LeverDomain(self.min_value, self.max_value, self.allowed_values, self.incompatible_with)

    def contains(self, value: int) -> bool:
        return (
            _is_int(value)
            and self.min_value <= value <= self.max_value
            and (not self.allowed_values or value in self.allowed_values)
        )

    def is_neutral(self, value: int) -> bool:
        return value == self.neutral_value

    def cash_cost_cents(self, value: int) -> int:
        """Liquidez que consume la palanca con ``value``: 0 con el valor neutro; ``ValueError`` fuera del dominio."""
        if not self.contains(value):
            raise ValueError(f"`{self.name}`={value!r} fuera de su dominio legal")
        if value == self.neutral_value:
            return 0
        cost = self.cash_cost(value)
        if not _is_int(cost) or cost < 0:
            raise ValueError(f"`{self.name}`: el coste de caja de {value} no es un entero no negativo ({cost!r})")
        return cost

    def applied(self, value: int) -> cv.AppliedLever:
        """La palanca con ``value`` en la forma que se certifica."""
        if not self.contains(value):
            raise ValueError(f"`{self.name}`={value!r} fuera de su dominio legal")
        return cv.AppliedLever(self.name, value, self.domain())

    def candidate_values(self) -> tuple[int, ...]:
        """Los valores que el Nivel 1 enumera (discreta) o ``(min, max)`` extremos de una continua."""
        return self.allowed_values if self.is_discrete else (self.min_value, self.max_value)


# --------------------------------------------------------------------------- #
# Catálogo de confianza para el verificador
# --------------------------------------------------------------------------- #


def validate_catalog(specs: Iterable[LeverSpec]) -> list[str]:
    """Defectos del conjunto: repetidos, incompatibilidades hacia palancas ausentes o no simétricas."""
    items = list(specs)
    errors: list[str] = []
    for spec in items:
        if not isinstance(spec, LeverSpec):
            errors.append(f"{spec!r} no es una `LeverSpec`")
    if errors:
        return errors
    names = [s.name for s in items]
    for name in sorted({n for n in names if names.count(n) > 1}):
        errors.append(f"palanca `{name}` repetida en el catálogo")
    by_name = {s.name: s for s in items}
    for spec in items:
        for other_name in spec.incompatible_with:
            other = by_name.get(other_name)
            if other is None:
                errors.append(f"`{spec.name}` es incompatible con `{other_name}`, que no está en el catálogo")
            elif spec.name not in other.incompatible_with:
                errors.append(
                    f"incompatibilidad asimétrica: `{spec.name}` excluye a `{other_name}` pero `{other_name}` no excluye a `{spec.name}`"
                )
    return errors


def build_legal_catalog(specs: Iterable[LeverSpec]) -> dict[str, cv.LeverDomain]:
    """Catálogo ``nombre -> LeverDomain`` para ``cert_verifier.verify_certificate(legal_levers=...)``.

    Falla cerrado (``CatalogError``) ante cualquier defecto: nunca devuelve un catálogo parcial.
    """
    items = tuple(specs)
    errors = validate_catalog(items)
    if errors:
        raise CatalogError(errors)
    return {s.name: s.domain() for s in items}


def index_by_name(specs: Iterable[LeverSpec]) -> dict[str, LeverSpec]:
    """``nombre -> LeverSpec`` tras validar el conjunto (mismas garantías que ``build_legal_catalog``)."""
    items = tuple(specs)
    errors = validate_catalog(items)
    if errors:
        raise CatalogError(errors)
    return {s.name: s for s in items}


# --------------------------------------------------------------------------- #
# Palancas discretas (Nivel 1)
# --------------------------------------------------------------------------- #


def joint_filing() -> LeverSpec:
    """Tributación individual (0) frente a conjunta (1), arts. 82 a 84 LIRPF."""
    return LeverSpec(
        name="joint_filing",
        kind=DISCRETE,
        legal_ref="arts. 82 a 84 LIRPF (unidad familiar a 31 de diciembre; opción por período, sin vincular a los siguientes)",
        deadline="fin_campana",
        allowed_values=(0, 1),
        incompatible_with=("minimum_allocation",),
        preconditions=(
            "unidad familiar de las modalidades 1.ª o 2.ª del art. 82.1 a 31 de diciembre",
            "todos los miembros contribuyentes por IRPF (art. 83.1) y la misma opción para todos (art. 83.2)",
        ),
    )


def minimum_allocation() -> LeverSpec:
    """Reparto de los mínimos familiares entre declarantes individuales, arts. 58 a 61 LIRPF.

    0 = prorrateo por partes iguales (art. 61.1.ª, primer párrafo); 1 = íntegro al primer contribuyente
    y 2 = íntegro al segundo, alternativas que solo existen cuando la ley deja abierta la atribución.
    """
    return LeverSpec(
        name="minimum_allocation",
        kind=DISCRETE,
        legal_ref="arts. 58 a 61 LIRPF (art. 61.1.ª: prorrateo por partes iguales; grado más cercano salvo rentas anuales no superiores a 8.000 €)",
        deadline="fin_campana",
        max_value=2,
        allowed_values=(0, 1, 2),
        incompatible_with=("joint_filing",),
        preconditions=(
            "dos o más contribuyentes con derecho al mínimo respecto del mismo ascendiente o descendiente (art. 61.1.ª)",
            "la atribución solo es elegible si el Legal Planner acredita que la ley la deja abierta (grado y rentas ≤ 8.000 €)",
            "declaraciones individuales: en conjunta los mínimos se suman en una única declaración",
        ),
    )


def loss_compensation_choice() -> LeverSpec:
    """Compensar (0, régimen del art. 49) o diferir la realización de la pérdida al ejercicio siguiente (1).

    El art. 49.2 obliga a compensar en la cuantía máxima que permita cada ejercicio: lo que se
    decide aquí es el momento en que se realiza o imputa la pérdida, no la cuantía compensada.
    """
    return LeverSpec(
        name="loss_compensation_choice",
        kind=DISCRETE,
        legal_ref="art. 49.1 y 49.2 LIRPF (compensación en la base del ahorro; 25 % cruzado; cuatro años)",
        deadline="31/12",
        allowed_values=(0, 1),
        preconditions=(
            "saldos negativos pendientes o pérdidas por realizar en la base imponible del ahorro",
            "la compensación en sí es obligatoria en su cuantía máxima (art. 49.2): la palanca solo elige el momento",
        ),
    )


def reinvestment_exemption(*, reinvested_amount_cents: int = 0) -> LeverSpec:
    """Exclusión de gravamen por reinversión en vivienda habitual (1), art. 38.1 LIRPF.

    ``reinvested_amount_cents`` es el importe que habría que reinvertir: es liquidez comprometida.
    """
    return LeverSpec(
        name="reinvestment_exemption",
        kind=DISCRETE,
        legal_ref="art. 38.1 LIRPF (reinversión del importe total de la transmisión de la vivienda habitual)",
        deadline="plazo_reglamentario",
        allowed_values=(0, 1),
        affected_taxes=(*_IRPF, tb.Tax.ITPAJD, tb.Tax.TRIBUTOS_LOCALES),
        cash_cost=CashCostModel(fixed_cents=reinvested_amount_cents),
        preconditions=(
            "transmisión de la vivienda habitual y adquisición de una nueva en las condiciones reglamentarias",
            "reinversión de la totalidad de lo percibido (si es menor, la exclusión es proporcional: art. 38.1, párrafo 2.º)",
        ),
    )


# --------------------------------------------------------------------------- #
# Palancas continuas por tramos (Nivel 2)
# --------------------------------------------------------------------------- #


def _employee_match_cents(employer_cents: int, *, multiplier_one: bool) -> int:
    """Aportación máxima del trabajador con derecho al incremento del art. 52.1.1.º (cuadro del artículo)."""
    if employer_cents <= 0:
        return 0
    if multiplier_one or employer_cents > 150_000:
        return employer_cents
    if employer_cents <= 50_000:
        return employer_cents * 25 // 10
    return 125_000 + (employer_cents - 50_000) // 4


def pension_plan_limit_parts(
    *,
    net_work_and_activity_income_cents: int | None = None,
    employer_contribution_cents: int = 0,
    employer_gross_over_60000: bool = False,
    self_employed_increment: bool = False,
) -> tuple[int | None, int]:
    """``(tope del 30 %, letra b) incrementada)`` del art. 52.1 LIRPF, en céntimos.

    Criterio de la AEAT (ADR 088): el límite máximo conjunto es el menor del 30 % de los
    rendimientos netos del trabajo y de actividades económicas (art. 52.1.a), redondeado a la
    baja, y de la letra b) incrementada (1.500 € más los incrementos de contribuciones
    empresariales —art. 52.1.1.º— y de autónomos —art. 52.1.2.º—, con techo común de 8.500 €).
    Sin rendimientos conocidos el 30 % no se puede aplicar y devuelve ``None``: no acota.
    """
    percentage_cap = None
    if net_work_and_activity_income_cents is not None:
        percentage_cap = max(0, net_work_and_activity_income_cents) * PENSION_INCOME_SHARE_PERCENT // 100
    increment = 0
    if employer_contribution_cents > 0:
        match = _employee_match_cents(employer_contribution_cents, multiplier_one=employer_gross_over_60000)
        increment += min(PENSION_EMPLOYER_INCREMENT_CENTS, employer_contribution_cents + match)
    if self_employed_increment:
        increment += PENSION_SELF_EMPLOYED_INCREMENT_CENTS
    letter_b = PENSION_BASE_LIMIT_CENTS + min(PENSION_INCREMENT_CEILING_CENTS, increment)
    return percentage_cap, letter_b


def pension_plan_limit_cents(**facts: object) -> int:
    """Límite máximo conjunto de reducción del art. 52.1 LIRPF, en céntimos (ADR 088).

    El menor del 30 % de los rendimientos netos y de la letra b) incrementada; sin rendimientos
    conocidos, la letra b) incrementada.
    """
    percentage_cap, letter_b = pension_plan_limit_parts(**facts)  # type: ignore[arg-type]
    return letter_b if percentage_cap is None else min(percentage_cap, letter_b)


def pension_plan_contribution(
    *,
    net_work_and_activity_income_cents: int | None = None,
    employer_contribution_cents: int = 0,
    employer_gross_over_60000: bool = False,
    self_employed_increment: bool = False,
) -> LeverSpec:
    """Aportación propia a planes de pensiones (individual o de empleo), art. 52 LIRPF.

    El dominio es la aportación **del contribuyente** que aún cabe bajo el límite conjunto: límite del
    art. 52.1 menos lo que ya aporta la empresa. Criterio de la AEAT (ADR 088): el límite es el menor
    del 30 % de los rendimientos netos (con ``net_work_and_activity_income_cents``) y de la letra b)
    incrementada (1.500 € más los incrementos); sin rendimientos conocidos no se aplica el 30 % y el
    tope es la letra b) incrementada. ``employer_contribution_cents`` abre el incremento de
    8.500 € (art. 52.1.1.º, cuadro de aportación máxima del trabajador) y ``self_employed_increment`` el
    de 4.250 € (art. 52.1.2.º), con el techo común de 8.500 €. Rupturas: el fin del tope general sin
    incrementos (lo que queda tras la aportación de la empresa) y el máximo.
    """
    employer = max(0, employer_contribution_cents)
    percentage_cap, letter_b = pension_plan_limit_parts(
        net_work_and_activity_income_cents=net_work_and_activity_income_cents,
        employer_contribution_cents=employer,
        employer_gross_over_60000=employer_gross_over_60000,
        self_employed_increment=self_employed_increment,
    )
    limit = letter_b if percentage_cap is None else min(percentage_cap, letter_b)
    max_own = max(0, limit - employer)
    general_base = PENSION_BASE_LIMIT_CENTS if percentage_cap is None else min(PENSION_BASE_LIMIT_CENTS, percentage_cap)
    general_room = max(0, general_base - employer)
    return LeverSpec(
        name="pension_plan_contribution",
        kind=CONTINUOUS,
        legal_ref="art. 51.1 y art. 52.1 LIRPF (1.500 € o 30 % de los rendimientos netos; incrementos de 8.500 € y 4.250 €; máximo 8.500 €)",
        deadline="31/12",
        max_value=max_own,
        breakpoints_cents=tuple(sorted({b for b in (general_room, max_own) if 0 < b <= max_own})),
        cash_cost=AMOUNT,
        preconditions=(
            "aportaciones a planes de pensiones, mutualidades de previsión social o planes de previsión social empresarial a nombre del contribuyente",
            "el incremento del art. 52.1.1.º exige contribución empresarial al mismo instrumento",
        ),
    )


def flexible_compensation(
    *,
    health_insured_persons: int = 1,
    health_insured_disabled_persons: int = 0,
    include_transport: bool = True,
) -> LeverSpec:
    """Retribución flexible exenta, art. 42.3 LIRPF: seguro de enfermedad (letra c) y transporte (letra e).

    Tope: 500 € por persona asegurada (1.500 € si tiene discapacidad) más 1.500 € de transporte. El coste
    de caja es el salario que se sustituye (1:1). Toca también cotizaciones: la renta exenta sale de la base.
    """
    if health_insured_persons < 0 or health_insured_disabled_persons < 0:
        raise CatalogError(("`flexible_compensation`: el número de asegurados no puede ser negativo",))
    health = (
        HEALTH_INSURANCE_LIMIT_CENTS * health_insured_persons
        + HEALTH_INSURANCE_DISABLED_LIMIT_CENTS * health_insured_disabled_persons
    )
    total = health + (TRANSPORT_LIMIT_CENTS if include_transport else 0)
    return LeverSpec(
        name="flexible_compensation",
        kind=CONTINUOUS,
        legal_ref="art. 42.3.c) y e) LIRPF (500 € por asegurado, 1.500 € con discapacidad; 1.500 € de transporte colectivo)",
        deadline="31/12",
        max_value=total,
        breakpoints_cents=tuple(sorted({b for b in (health, total) if 0 < b <= total})),
        affected_taxes=(*_IRPF, tb.Tax.COTIZACIONES_SS),
        cash_cost=AMOUNT,
        preconditions=(
            "pacto de retribución flexible con la empresa y requisitos de las letras c) y e) del art. 42.3",
            "el seguro cubre al trabajador y, en su caso, a cónyuge y descendientes (art. 42.3.c).1.º)",
        ),
    )


def pre2013_mortgage_amortization(*, regular_payments_cents: int = 0) -> LeverSpec:
    """Amortización extraordinaria de hipoteca pre-2013, DT 18.ª LIRPF (art. 68.1 a 31-12-2012).

    Base máxima de deducción de 9.040 € anuales, **compartida** con las cuotas ordinarias del año
    (``regular_payments_cents``): el dominio es lo que aún cabe en la base. La base efectiva
    también queda limitada por la comprobación patrimonial del art. 70.1 en su redacción a
    31-12-2012 (ADR 085): solo deduce lo que el aumento del patrimonio más los intereses
    cubran, de modo que el dominio real puede ser menor que ``room`` si ese dato no se aporta.
    """
    if regular_payments_cents < 0:
        raise CatalogError(("`pre2013_mortgage_amortization`: las cuotas ordinarias no pueden ser negativas",))
    room = max(0, DT18_BASE_LIMIT_CENTS - regular_payments_cents)
    return LeverSpec(
        name="pre2013_mortgage_amortization",
        kind=CONTINUOUS,
        legal_ref="DT 18.ª LIRPF y art. 68.1 LIRPF en la redacción vigente a 31-12-2012 (base máxima 9.040 € anuales)",
        deadline="31/12",
        max_value=room,
        breakpoints_cents=((room,) if room > 0 else ()),
        cash_cost=AMOUNT,
        preconditions=(
            "vivienda habitual adquirida (o cantidades satisfechas) antes de 1 de enero de 2013 y deducción practicada antes de esa fecha (DT 18.ª.1)",
            "obligación de presentar declaración (DT 18.ª.3)",
            "comprobación patrimonial del art. 70.1 en su redacción a 31-12-2012 (ADR 085): patrimonio inicial y final depurados (art. 70.2) e intereses y gastos de financiación del período declarados en Case",
        ),
    )


def tax_loss_harvesting(
    *,
    unrealised_loss_cents: int,
    offsettable_gains_cents: int = 0,
    capital_income_cents: int = 0,
    transaction_cost_bps: int = 0,
) -> LeverSpec:
    """Realización de pérdidas patrimoniales para compensarlas en el ejercicio, arts. 33.5 y 49 LIRPF.

    El dominio es la pérdida latente que se puede realizar. Rupturas legales (art. 49.1.b): hasta las
    ganancias patrimoniales del ejercicio la compensación es íntegra; más allá, solo el 25 % del saldo
    positivo de los rendimientos del capital mobiliario. ``transaction_cost_bps`` (puntos básicos
    sobre el importe) es el coste de caja de operar.
    """
    if min(unrealised_loss_cents, offsettable_gains_cents, capital_income_cents, transaction_cost_bps) < 0:
        raise CatalogError(("`tax_loss_harvesting`: ningún importe puede ser negativo",))
    cross = capital_income_cents * LOSS_CROSS_COMPENSATION_PERCENT // 100
    breaks = {offsettable_gains_cents, offsettable_gains_cents + cross, unrealised_loss_cents}
    return LeverSpec(
        name="tax_loss_harvesting",
        kind=CONTINUOUS,
        legal_ref="arts. 33.5.f) y g) y 49.1 LIRPF (valores homogéneos a dos meses o un año; compensación íntegra y 25 % cruzado)",
        deadline="31/12",
        max_value=unrealised_loss_cents,
        breakpoints_cents=tuple(sorted(b for b in breaks if 0 < b <= unrealised_loss_cents)),
        cash_cost=CashCostModel(numerator=transaction_cost_bps, denominator=10_000),
        preconditions=(
            "pérdida latente en valores o participaciones del contribuyente",
            "sin recompra de valores homogéneos dentro de los plazos del art. 33.5.f) y g), o la pérdida no se computa",
        ),
    )


def discrete_specs() -> tuple[LeverSpec, ...]:
    """Las cuatro palancas discretas del Nivel 1 de ``docs/PLAN.md``."""
    return (joint_filing(), minimum_allocation(), loss_compensation_choice(), reinvestment_exemption())


def merge_incompatibilities(specs: Iterable[LeverSpec], pairs: Mapping[str, Iterable[str]]) -> tuple[LeverSpec, ...]:
    """Copia de ``specs`` con incompatibilidades añadidas **en ambos sentidos** (la simetría no se olvida)."""
    from dataclasses import replace

    extra: dict[str, set[str]] = {}
    for name, others in pairs.items():
        for other in others:
            extra.setdefault(name, set()).add(other)
            extra.setdefault(other, set()).add(name)
    out = []
    for spec in specs:
        add = extra.get(spec.name, set()) - set(spec.incompatible_with)
        out.append(replace(spec, incompatible_with=(*spec.incompatible_with, *sorted(add))) if add else spec)
    return tuple(out)
