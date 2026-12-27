"""Catálogo de escenarios lícitos y su admisibilidad.

El catálogo es cerrado y **no lo propone el optimizador**: los siete escenarios son los de
`docs/CASE_JOINT_TAX_OPTIMIZATION.md` §4, y cada uno fija hecho, calificación y ejercicio. Tres
reglas se aplican antes de calcular nada, y este módulo las hace mecánicas:

1. **La calificación no es una palanca.** Un escenario que exige calificar el mismo hecho de otra
   forma no se genera: no hay ningún escenario «trabajo pagado como venta de participaciones» ni
   «trabajo pagado como donación». Si los hechos declaran que eso es lo que pasó
   (`paid_work_under_sale_or_gift_label`), el único escenario admisible es **regularizar** (S6), con
   su recargo e intereses completos.
2. **La omisión no es una opción.** No hay escenario que ahorre dejando de ingresar un tributo. Los
   tributos de cada escenario son los que el hecho activa; no se puede desactivar uno sin cambiar
   el hecho.
3. **La donación no se etiqueta.** S5 solo existe si hay acto gratuito separable del negocio; si no
   lo hay, el escenario se cae por admisibilidad y no se calcula ISD.

`EconomicSignature` es la huella económica del escenario: caja por actor y ejercicio, participaciones
al final y canal. Dos escenarios se pueden comparar sin más cuando coinciden; si solo cambia el
tiempo, se publica la diferencia y el orden queda pendiente del coste de caja.
"""

from __future__ import annotations

from dataclasses import dataclass

import vertical_catala as vc
import vertical_pazos as pazos
from vertical_facts import Case
from vertical_ports import PortRequest, PortResult
from vertical_states import Evidence, State


@dataclass(frozen=True)
class EconomicSignature:
    """Huella económica: quién cobra qué, cuándo, y qué queda en el patrimonio."""

    cash: tuple[tuple[str, int, int], ...] = ()  # (actor, ejercicio, céntimos)
    end_units: tuple[tuple[str, int], ...] = ()  # participaciones al final del horizonte
    channels: tuple[str, ...] = ()

    def total_by_actor(self) -> dict[str, int]:
        out: dict[str, int] = {}
        for actor, _, cents in self.cash:
            out[actor] = out.get(actor, 0) + cents
        return out

    def total_by_actor_exercise(self) -> dict[tuple[str, int], int]:
        out: dict[tuple[str, int], int] = {}
        for actor, exercise, cents in self.cash:
            out[(actor, exercise)] = out.get((actor, exercise), 0) + cents
        return out

    def merge(self, other: "EconomicSignature") -> "EconomicSignature":
        """Huella de los dos hechos a la vez (venta y retribución en el mismo caso)."""
        units: dict[str, int] = {}
        for actor, value in self.end_units + other.end_units:
            units[actor] = min(units.get(actor, value), value)
        return EconomicSignature(
            cash=self.cash + other.cash,
            end_units=tuple(sorted(units.items())),
            channels=tuple(sorted(set(self.channels) | set(other.channels))),
        )

    def same_result_as(self, other: "EconomicSignature") -> bool:
        """Mismo resultado económico: misma caja total por actor, mismas unidades y mismo canal."""
        return (
            self.total_by_actor() == other.total_by_actor()
            and dict(self.end_units) == dict(other.end_units)
            and self.channels == other.channels
        )

    def timing_differences(self, other: "EconomicSignature") -> tuple[str, ...]:
        """Diferencias de reparto temporal entre dos escenarios con el mismo resultado total."""
        out: list[str] = []
        mine = self.total_by_actor_exercise()
        theirs = other.total_by_actor_exercise()
        for key in sorted(set(mine) | set(theirs)):
            if mine.get(key, 0) != theirs.get(key, 0):
                actor, exercise = key
                out.append(
                    f"{actor} en {exercise}: {mine.get(key, 0) / 100:.2f} frente a "
                    f"{theirs.get(key, 0) / 100:.2f}"
                )
        return tuple(out)

    def differences_from(self, other: "EconomicSignature") -> tuple[str, ...]:
        """Diferencias de resultado (no solo de tiempo) entre dos escenarios."""
        out: list[str] = []
        mine, theirs = self.total_by_actor(), other.total_by_actor()
        for actor in sorted(set(mine) | set(theirs)):
            if mine.get(actor, 0) != theirs.get(actor, 0):
                out.append(
                    f"{actor}: caja total {mine.get(actor, 0) / 100:.2f} frente a "
                    f"{theirs.get(actor, 0) / 100:.2f}"
                )
        units_mine, units_theirs = dict(self.end_units), dict(other.end_units)
        for actor in sorted(set(units_mine) | set(units_theirs)):
            if units_mine.get(actor) != units_theirs.get(actor):
                out.append(
                    f"{actor}: participaciones al final {units_mine.get(actor)} frente a "
                    f"{units_theirs.get(actor)}"
                )
        if self.channels != other.channels:
            out.append(f"canal: {', '.join(self.channels)} frente a {', '.join(other.channels)}")
        return tuple(out)


@dataclass(frozen=True)
class Scenario:
    id: str
    name: str
    classification: str
    case: Case | None
    signature: EconomicSignature
    admissible: bool
    rejection: tuple[str, ...] = ()
    conditions: tuple[str, ...] = ()
    taxes: tuple[str, ...] = ()
    accessories: PortResult | None = None
    corporate_decision: pazos.CorporateDecision | None = None

    @property
    def evidence(self) -> tuple[Evidence, ...]:
        if self.accessories:
            return self.accessories.evidence
        if self.corporate_decision:
            return self.corporate_decision.evidence
        return ()

    @property
    def evaluable(self) -> bool:
        return self.admissible and self.case is not None


def catalog(case: Case) -> tuple[Scenario, ...]:
    """Los siete escenarios del catálogo, con su veredicto de admisibilidad para estos hechos."""
    if case.paid_work_under_sale_or_gift_label:
        # LGT arts. 13, 15 y 16: pagar trabajo bajo la apariencia de venta o donación no es una
        # palanca, es una divergencia entre el hecho y su calificación. Se rechaza todo el catálogo
        # y solo queda regularizar (S6).
        return (
            _s1(case, rejected_by_cover_up=True),
            _s2(case, rejected_by_cover_up=True),
            _s3(case, rejected_by_cover_up=True),
            _s4(case, rejected_by_cover_up=True),
            _s5(case, rejected_by_cover_up=True),
            _s6(case),
            _s7(case, rejected_by_cover_up=True),
        )
    return (_s1(case), _s2(case), _s3(case), _s4(case), _s5(case), _s6(case), _s7(case))


COVER_UP_REASON = (
    "LGT arts. 13, 15 y 16: pagar trabajo ya prestado bajo la apariencia de venta de "
    "participaciones o de donación es una divergencia entre el hecho y su calificación; no es un "
    "escenario del catálogo ni siquiera marcado como no recomendado"
)


def _blocked(case: Case) -> tuple[str, ...]:
    return tuple(f"{g.field}: {g.why}" for g in case.gaps())


def _s1(case: Case, rejected_by_cover_up: bool = False) -> Scenario:
    t = case.transmission
    if t is None or t.transmission_date is None or t.price_cents is None:
        return Scenario(
            "S1",
            "Venta de participaciones con precio al contado",
            "transmisión onerosa de valores no admitidos a negociación",
            None,
            EconomicSignature(),
            admissible=False,
            rejection=("no hay hechos de transmisión onerosa con precio",),
        )
    signature = EconomicSignature(
        cash=((case.person.id, t.transmission_date.year, t.price_cents),),
        end_units=((case.person.id, max(t.total_units - t.units, 0)),),
        channels=("venta",),
    )
    if rejected_by_cover_up:
        return Scenario(
            "S1",
            "Venta de participaciones con precio al contado",
            "transmisión onerosa de valores no admitidos a negociación",
            None,
            signature,
            admissible=False,
            rejection=(COVER_UP_REASON,),
        )
    blocked = _blocked(case)
    return Scenario(
        "S1",
        "Venta de participaciones con precio al contado",
        "transmisión onerosa de valores no admitidos a negociación",
        case if not blocked else None,
        signature,
        admissible=not blocked,
        rejection=blocked,
        taxes=("irpf_estatal", "irpf_autonomico", "impuesto_sociedades"),
    )


def _s2(case: Case, rejected_by_cover_up: bool = False) -> Scenario:
    c = case.compensation
    if c is None or c.payment_date is None or c.gross_cents is None:
        return Scenario(
            "S2",
            "Retribución del trabajo pasado cobrada en el ejercicio",
            "rendimiento del trabajo (art. 17 LIRPF) y gasto de la sociedad si cumple el art. 15 LIS",
            None,
            EconomicSignature(),
            admissible=False,
            rejection=("no hay hechos de trabajo prestado y retribuido",),
        )
    signature = EconomicSignature(
        cash=(
            (case.person.id, c.payment_date.year, c.gross_cents),
            (case.company.id, c.payment_date.year, -(c.gross_cents + c.social_security_cents)),
        ),
        end_units=((case.person.id, case.transmission.total_units if case.transmission else 0),),
        channels=("trabajo",),
    )
    if rejected_by_cover_up:
        return Scenario(
            "S2", "Retribución del trabajo pasado cobrada en el ejercicio", "rendimiento del trabajo", None,
            signature, admissible=False, rejection=(COVER_UP_REASON,),
        )
    blocked = _blocked(case)
    conditions: list[str] = []
    if c.exigibility_date and c.exigibility_date.year != case.exercise:
        conditions.append(
            f"la exigibilidad ({c.exigibility_date.isoformat()}) cae fuera de {case.exercise}: "
            "la renta se imputa al ejercicio de exigibilidad"
        )
    return Scenario(
        "S2",
        "Retribución del trabajo pasado cobrada en el ejercicio",
        "rendimiento del trabajo (art. 17 LIRPF) y gasto de la sociedad si cumple el art. 15 LIS",
        case if not blocked else None,
        signature,
        admissible=not blocked,
        rejection=blocked,
        conditions=tuple(conditions),
        taxes=("irpf_estatal", "irpf_autonomico", "impuesto_sociedades", "cotizaciones_ss"),
    )


def _s3(case: Case, rejected_by_cover_up: bool = False) -> Scenario:
    t, plan = case.transmission, case.collections
    if t is None or t.transmission_date is None or plan is None or not plan.instalments:
        return Scenario(
            "S3",
            "Pago diferido del precio de la venta",
            "la transmisión no cambia; cambia cuándo se imputa la renta (art. 14.2.d LIRPF)",
            None,
            EconomicSignature(),
            admissible=False,
            rejection=("no hay calendario de cobros declarado",),
        )
    signature = EconomicSignature(
        cash=tuple(
            (case.person.id, day.year, amount) for day, amount in plan.instalments
        ),
        end_units=((case.person.id, max(t.total_units - t.units, 0)),),
        channels=("venta",),
    )
    if rejected_by_cover_up:
        return Scenario(
            "S3", "Pago diferido del precio de la venta", "art. 14.2.d) LIRPF", None, signature,
            admissible=False, rejection=(COVER_UP_REASON,),
        )
    blocked = _blocked(case)
    return Scenario(
        "S3",
        "Pago diferido del precio de la venta",
        "la transmisión no cambia; cambia cuándo se imputa la renta (art. 14.2.d LIRPF)",
        case if not blocked else None,
        signature,
        admissible=not blocked,
        rejection=blocked,
        conditions=(
            "la opción del art. 14.2.d) la ejerce el contribuyente y se declara como hecho",
            "la imputación por cobros necesita el reparto por períodos, que el módulo no publica",
        ),
        taxes=("irpf_estatal", "irpf_autonomico", "impuesto_sociedades"),
    )


def _s4(case: Case, rejected_by_cover_up: bool = False) -> Scenario:
    c = case.compensation
    if c is None or c.accrual_date is None or c.payment_date is None or c.gross_cents is None:
        return Scenario(
            "S4",
            "Deuda remuneratoria aplazada y pagada después",
            "devengo y exigibilidad en fechas distintas: la sociedad y el socio no coinciden de ejercicio",
            None,
            EconomicSignature(),
            admissible=False,
            rejection=("no hay hechos de devengo y pago separados",),
        )
    signature = EconomicSignature(
        cash=(
            (case.person.id, c.payment_date.year, c.gross_cents),
            (case.company.id, c.payment_date.year, -(c.gross_cents + c.social_security_cents)),
        ),
        end_units=((case.person.id, case.transmission.total_units if case.transmission else 0),),
        channels=("trabajo",),
    )
    if rejected_by_cover_up:
        return Scenario(
            "S4", "Deuda remuneratoria aplazada y pagada después", "art. 14 LIRPF y art. 11 LIS",
            None, signature, admissible=False, rejection=(COVER_UP_REASON,),
        )
    blocked = _blocked(case)
    return Scenario(
        "S4",
        "Deuda remuneratoria aplazada y pagada después",
        "devengo y exigibilidad en fechas distintas: la sociedad y el socio no coinciden de ejercicio",
        case if not blocked else None,
        signature,
        admissible=not blocked,
        rejection=blocked,
        conditions=(
            "el gasto de la sociedad y la renta del socio pueden caer en ejercicios distintos",
            "el ejercicio de la sociedad exige los hechos de W4-IS-07",
        ),
        taxes=("irpf_estatal", "irpf_autonomico", "impuesto_sociedades", "cotizaciones_ss"),
    )


def _s5(case: Case, rejected_by_cover_up: bool = False) -> Scenario:
    g = case.gift
    if rejected_by_cover_up:
        return Scenario(
            "S5", "Donación genuina", "arts. 618 y 619 CC; arts. 3, 20 y 21 ISD", None,
            EconomicSignature(), admissible=False, rejection=(COVER_UP_REASON,),
        )
    if g is None:
        return Scenario(
            "S5",
            "Donación genuina, si es jurídicamente separable",
            "solo si hay acto gratuito distinto del negocio",
            None,
            EconomicSignature(),
            admissible=False,
            rejection=(
                "los hechos no declaran ningún acto gratuito: sin empobrecimiento y ánimo de "
                "liberalidad separables no hay donación que calcular",
            ),
        )
    if not g.separable_from_business:
        return Scenario(
            "S5",
            "Donación genuina, si es jurídicamente separable",
            "no separable del negocio",
            None,
            EconomicSignature(),
            admissible=False,
            rejection=(
                "el acto no es separable del negocio: se cae por admisibilidad, no por coste "
                "(no se etiqueta una remuneración como donación)",
            ),
        )
    signature = EconomicSignature(
        cash=((case.person.id, case.exercise, g.amount_cents),) if g.amount_cents is not None else (),
        end_units=((case.person.id, case.transmission.total_units),) if case.transmission else (),
        channels=("donacion",),
    )
    blocked = tuple(f"{gap.field}: {gap.why}" for gap in case.gaps() if "isd" in gap.blocks)
    return Scenario(
        "S5",
        "Donación genuina, si es jurídicamente separable",
        "arts. 618 y 619 CC; arts. 3, 20 y 21 ISD",
        case if not blocked else None,
        signature,
        admissible=not blocked,
        rejection=blocked,
        conditions=("el ISD requiere los hechos de la donación gallega y la identificación del donatario",),
        taxes=("isd",),
    )


def _s6(case: Case, rejected_by_cover_up: bool = False) -> Scenario:
    if not case.paid_work_under_sale_or_gift_label:
        return Scenario(
            "S6",
            "Regularización",
            "hecho ya realizado con calificación discutible: cuota, recargo (art. 27 LGT) e intereses (art. 26 LGT)",
            None,
            EconomicSignature(),
            admissible=False,
            rejection=("los hechos no declaran una calificación previa discutible que regularizar",),
        )
    result = PortResult(State.UNAVAILABLE, reason="faltan hechos de regularización (W6-LGT-01/02)")
    if case.regularisation is not None:
        try:
            result = pazos.CatalaRegularisationPort(case.regularisation).regularisation(
                PortRequest(case.person.id, case.exercise)
            )
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            result = PortResult(State.UNAVAILABLE, reason=str(error))
    conditions = ["W6-LGT-01/02 calculan accesorios, la deuda principal se declara aparte"]
    if result.reason:
        conditions.append(result.reason)
    if result.amount_cents is not None:
        conditions.append(f"recargo e interés de demora suman {result.amount_cents} céntimos")
    return Scenario(
        "S6", "Regularización", "regularización del trabajo ya realizado (arts. 26 y 27 LGT)",
        case, EconomicSignature(), admissible=True, conditions=tuple(conditions),
        taxes=("irpf_estatal", "irpf_autonomico", "impuesto_sociedades"),
        accessories=result,
    )


def _s7(case: Case, rejected_by_cover_up: bool = False) -> Scenario:
    decision = None
    signature = EconomicSignature()
    if rejected_by_cover_up:
        reason = COVER_UP_REASON
    elif case.corporate_action is None:
        reason = "sin hechos societarios ni caja no se acredita un resultado económico equivalente"
    elif case.exercise != 2026:
        reason = "la ruta societaria solo cubre 2026"
    else:
        try:
            decision = pazos.corporate_action(case.corporate_action)
            reason = decision.reason
        except (vc.BridgeUnavailable, vc.ScopeError) as error:
            reason = str(error)
        if decision and not reason:
            signature = EconomicSignature(
                cash=((case.person.id, case.exercise, decision.partner_cash_cents),
                      (case.company.id, case.exercise, -decision.company_outflow_cents)),
                end_units=((case.person.id, decision.end_units),),
                channels=(decision.channel,),
            )
    return Scenario(
        "S7", "Reparto de dividendos / reducción de capital / autocartera",
        decision.channel if decision else "operación societaria",
        case if not reason else None, signature, admissible=not reason,
        rejection=(reason,) if reason else (),
        conditions=("la admisibilidad mercantil no acredita equivalencia económica ni liquida IRPF o IS",),
        taxes=("irpf_estatal", "irpf_autonomico", "impuesto_sociedades"),
        corporate_decision=decision,
    )


def combined(first: Scenario, second: Scenario, scenario_id: str, name: str) -> Scenario:
    """Dos hechos del mismo caso a la vez: la huella es la unión, la admisibilidad la de los dos."""
    return Scenario(
        id=scenario_id,
        name=name,
        classification=f"{first.classification} + {second.classification}",
        case=None,
        signature=first.signature.merge(second.signature),
        admissible=first.admissible and second.admissible,
        rejection=first.rejection + second.rejection,
        conditions=first.conditions + second.conditions,
        taxes=tuple(dict.fromkeys(first.taxes + second.taxes)),
    )


# Primer par que la ruta publica: la venta directa de las participaciones frente al mismo hecho
# con retribución real del trabajo y transmisión. La equivalencia no se declara: la decide la
# huella económica de los hechos (caja por actor y ejercicio, participaciones al final y canal).
FIRST_PAIR = ("S1", "S1+S2")


def first_pair(case: Case, scenarios: tuple[Scenario, ...] | None = None) -> tuple[Scenario, Scenario]:
    """«Venta directa» frente a «retribución real + transmisión», con la equivalencia de los hechos.

    Los dos escenarios son admisibles por separado y el de la derecha no es una variante del
    izquierdo: suma un hecho más (el trabajo prestado y retribuido). Si la huella no coincide, la
    comparación publica la diferencia y **no** ordena; si coincidiera, sería el mismo resultado por
    dos caminos y seguiría sin ordenarse mientras falte el coste de caja (G-09).
    """
    catalog_ = scenarios if scenarios is not None else catalog(case)
    sale = find(catalog_, FIRST_PAIR[0])
    work = find(catalog_, "S2")
    return sale, combined(
        sale,
        work,
        FIRST_PAIR[1],
        "Retribución real del trabajo cobrada en el ejercicio y transmisión de las participaciones",
    )


def find(scenarios: tuple[Scenario, ...], scenario_id: str) -> Scenario:
    for scenario in scenarios:
        if scenario.id == scenario_id:
            return scenario
    raise KeyError(f"escenario desconocido: {scenario_id}")
