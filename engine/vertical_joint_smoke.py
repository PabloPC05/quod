"""Smoke conjunto de dos alternativas sintéticas sobre los módulos ya integrados.

Hasta ahora la ruta vertical publicaba el hueco del IS y del ISD con un puerto que solo nombraba el
ticket. Los módulos de `LisTaxableBase` (W4-IS-07) y de `Galicia_isd_ordinary_liquidation`
(adaptador del ISD gallego) están fusionados en `main`, así que este módulo **los ejecuta** en el
backend Python de `clerk build` y publica, por actor y ejercicio, qué está determinado y qué sigue
sin cifra.

Dos hechos distintos, y **ninguna** equivalencia ni recomendación:

- **A — retribución real del trabajo**: la sociedad paga `40.000,00` al socio por trabajo prestado.
  Es gasto deducible en el IS (baja la base del art. 10) y rendimiento del trabajo en el IRPF. No
  hay donación: la remuneración no se trata como regalo y el ISD se publica `not_applicable`. La
  aportación patronal que calculan los módulos del perfil es coste del mismo ejercicio y también
  baja la base (arts. 10.3 y 11.3.1.º LIS, con el art. 15 como lista cerrada de no deducibles): la
  base se determina después de contabilizarla, no antes.
- **B — donación genuina y separable**: la sociedad no paga nada y el ascendiente del socio le dona
  `40.000,00` en escritura pública, con competencia gallega acreditada. El ISD se liquida con el
  adaptador gallego; la sociedad tributa por una base mayor.

A y B son **dos hechos distintos**, no dos formas alternativas de hacer lo mismo ni dos opciones que
este módulo proponga: cambia quién paga, cambia la caja de la sociedad, cambia el canal del dinero y
cambia el impuesto que grava la renta (IRPF frente a ISD). El documento lo dice con sus motivos, no
ordena y no emite ninguna `Recommendation`.

Tres reglas que el código hace mecánicas:

1. **Una base no es una cuota, y una cuota líquida no es la cuota a ingresar.** El IS publica
   `taxable_base`, el régimen de tipos, la cuota íntegra del art. 30.1 (`cuota_integra`) y la líquida
   ordinaria del art. 30.2 (`cuota_liquida`) cuando el hecho sintético acredita el caso nulo de
   bonificaciones y deducciones. Las tres magnitudes llevan nombre propio y ninguna se suma como
   carga: la diferencial, los pagos a cuenta y las retenciones no están publicados. El total es
   `None` aunque todos los términos estén determinados —el perímetro no está cerrado—; el subtotal
   suma solo lo determinado y se llama subtotal.
2. **Una ausencia no es un cero.** El ISD de A es `not_applicable` (no hay acto gratuito), no `$0`;
   el de B es la cuota que devuelve el adaptador, con el sujeto pasivo del art. 5.b) como hecho y
   `W5-ISD-02` todavía `pendiente`.
3. **Las etiquetas de cobertura se leen, no se suben.** La evidencia de cada *scope* cita el estado
   de `docs/COVERAGE.md` tal cual (`pendiente` en los módulos que lo están) y su `sha256`, que
   `MODULE_SHA256` registra para que la prueba lo verifique contra el fichero real.

Los hechos que el smoke pasa van **explícitos uno a uno** (certificación del agregado, ausencia
declarada de reversión, límite del art. 26.1 acreditado, cierres del período, no aplicación del
art. 105, caso nulo del art. 30.2, no sujeción al art. 30 bis, parentesco del art. 20.2, patrimonio
preexistente, competencia gallega): declararlos no es presumirlos, y un campo en `None` —«no
consta»— haría que el puerto no ejecutara la cadena.

El perímetro es **deliberadamente parcial** (`OUTSIDE_PERIMETER`): no mide la cuota diferencial del
IS ni sus pagos a cuenta, ni las bonificaciones y deducciones del art. 30.2, ni la cuota líquida
mínima del art. 30 bis, ni la cuota marginal de Seguridad Social, ni el IVA, ni al donante como
contribuyente. Por eso el total de cada alternativa es siempre `Absent` —también cuando todos los
términos presentes están determinados— y el subtotal nunca se presenta como carga completa.

Nada de esto es una declaración ante la AEAT: el perfil es sintético, ninguna cifra es de un cliente
y ningún módulo de la ruta está en `validado_aeat`.
"""

from __future__ import annotations

import json
import sys
import dataclasses
from dataclasses import dataclass
from datetime import date
from pathlib import Path

ENGINE_DIR = Path(__file__).resolve().parent
if str(ENGINE_DIR) not in sys.path:  # pragma: no cover - depende de cómo se importe
    sys.path.insert(0, str(ENGINE_DIR))

import vertical_catala as vc  # noqa: E402
import vertical_delta as delta  # noqa: E402
import vertical_facts as case_facts  # noqa: E402
import vertical_irpf as irpf  # noqa: E402
import vertical_ports as ports  # noqa: E402
import vertical_scenarios as scenarios  # noqa: E402
import vertical_states as states  # noqa: E402

REPO_ROOT = ENGINE_DIR.parent
DOCUMENT = REPO_ROOT / "docs" / "vertical" / "JOINT_SMOKE.md"
BUILD_COMMAND = "LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh clerk build"
RUN_COMMAND = "LD_LIBRARY_PATH= nix develop --command python3 engine/vertical_joint_smoke.py doc --write"

# Huella de cada módulo que el smoke ejecuta, tomada del fichero real al registrar la ejecución.
# La prueba la compara con `vertical_catala.module_sha256`: si un módulo cambia, el registro deja de
# valer y hay que reejecutar el smoke en vez de heredar la cifra anterior.
MODULE_SHA256: dict[str, str] = {
    "Lis_taxable_base": "92917b7e9450eb6cde8c70af68bcf8a6e8f51f8dd1765b9d134f18a33fc2317a",
    "Lis_tax_rate": "557d75c876354f969cd64edbd45e81d26eec51544c626457f0e377641f5e77ad",
    "Lis_gross_tax": "2bea872f634c741e67512c1f9901e4539aa48f7412fa18eaf57f3daacd184fcf",
    "Lis_net_tax": "d7a5059f24710ab64cb5cc3d262408f59db4aaf04e369266988965d7daca5d7e",
    "Galicia_isd_ordinary_liquidation": "1c55734c9ab71e78f38bb1cf421d1b25e794f14d51f3fd710f2298f90810bfc1",
}

# Perímetro que las dos alternativas publican. No es el perímetro completo de la carga total: es el
# de los impuestos que este smoke toca, y se comprueba entero para que un par (actor, ejercicio)
# omitido no se lea como «no hay impuesto».
SMOKE_PERIMETER: dict[str, tuple[str, ...]] = {
    "socio_a": ("irpf_estatal", "irpf_autonomico", "isd"),
    "sociedad_x": ("impuesto_sociedades",),
}

# Perímetro **deliberadamente parcial**: esto no es la carga total del caso y no se publica como si
# lo fuera. Cada línea dice qué falta y por qué, y mientras falte una el total de cada alternativa es
# `Absent` (el subtotal se llama subtotal y no se compara entre alternativas).
OUTSIDE_PERIMETER: tuple[tuple[str, str], ...] = (
    (
        "cuota líquida mínima del art. 30 bis y bonificaciones y deducciones del art. 30.2",
        "la ruta solo publica la líquida ordinaria cuando el hecho acredita que no procede ninguna "
        "bonificación ni deducción y que la entidad no tributa al art. 30 bis; el resto del "
        "art. 30.2 no está modelado",
    ),
    (
        "cuota diferencial del IS, pagos a cuenta y retenciones",
        "arts. 17, 40 y 41: ningún *scope* los publica, así que la cuota líquida determinada no es "
        "la cuota a ingresar y no se suma como si lo fuera",
    ),
    (
        "cuota marginal de Seguridad Social (RETA y Régimen General)",
        "W4-SS-02, W4-SS-03 y W4-SS-07 siguen `pendiente`: la cuota marginal de una revisión de la "
        "base no se calcula. Lo que ya está determinado no es un término de carga y por eso tampoco "
        "entra en el subtotal: la aportación del trabajador está dentro del rendimiento neto del "
        "trabajo y la del empresario es coste de la sociedad, que se publica como flujo, se paga "
        "además del salario bruto y baja la base del art. 10 LIS (sección 4)",
    ),
    (
        "IVA",
        "el perímetro del smoke no contiene entregas de bienes ni prestaciones de servicios, y los "
        "módulos de deducción siguen en esqueleto",
    ),
    (
        "el donante como contribuyente",
        "el donante del hecho B no es actor de este perímetro: el smoke no le liquida el ISD ni "
        "declara por él",
    ),
    (
        "cuota líquida y cuota diferencial del ISD",
        "el adaptador gallego no aplica deducciones ni retenciones propias del impuesto",
    ),
    (
        "IP/ITSGF, ITPAJD y tributos locales",
        "los hechos no acreditan patrimonio, inmuebles ni actividad sujeta a esos tributos",
    ),
)

# El total de una alternativa se publica solo con el perímetro cerrado. Hoy no lo está
# (`OUTSIDE_PERIMETER`), así que `total_cents()` es `None` **aunque** todos los términos presentes
# estén determinados: una suma de las piezas que sí están es un subtotal, no una carga total.
PERIMETER_COMPLETE = False

EXERCISE = 2026
SALARY_CENTS = 4_000_000
# La Seguridad Social no es una cifra declarada aquí: la calculan `Ss_general_regime_contribution_base`
# y `Ss_contribution_quota` con los hechos de cotización del perfil, y el resultado se publica como
# flujo (aportación del trabajador y del empresario) que nunca se suma a la carga.
GIFT_CENTS = 4_000_000
# El resultado contable que declara el hecho es **antes** de la aportación patronal del Régimen
# General, que no es un dato de la firma: la calculan `Ss_general_regime_contribution_base` y
# `Ss_contribution_quota`. Es un gasto de personal devengado y contabilizado en el mismo ejercicio y
# la ruta lo resta del resultado contable antes de las correcciones del art. 10.3 LIS (arts. 11.1 y
# 11.3.1.º LIS), en vez de publicar una base que lo ignore mientras el mismo importe se publica como
# coste de la sociedad.
ACCOUNTING_RESULT_BEFORE_EMPLOYER_CONTRIBUTION_CENTS = 9_000_000
ACCOUNTING_RESULT_WITHOUT_SALARY_CENTS = 13_000_000
# Corrección sintética de prueba: la procedencia se nombra porque su dueño (W4-IS-03) sigue
# `pendiente`; no se presenta como una corrección calculada por un módulo fusionado.
TEST_ADJUSTMENT = ("W4-IS-03 (entrada de prueba sintética)", 500_000)
NET_TURNOVER_CENTS = 120_000_000
# Período impositivo de los hechos sintéticos: un ejercicio natural, con sus dos cierres acreditados
# y contado inclusive (365 días en 2026).
TAX_PERIOD_START = date(EXERCISE, 1, 1)
TAX_PERIOD_END = date(EXERCISE, 12, 31)

LIMITS: tuple[str, ...] = (
    "ningún módulo está en `validado_aeat`: el smoke publica el estado de `docs/COVERAGE.md` tal cual",
    "la cuota íntegra del IS (art. 30.1) y la líquida ordinaria del art. 30.2 se publican solo en el "
    "caso acreditado nulo de bonificaciones y deducciones; las bonificaciones, las deducciones, la "
    "cuota líquida mínima del art. 30 bis, la cuota diferencial y los pagos a cuenta no están "
    "modelados, así que la líquida publicada no es la cuota a ingresar",
    "el perímetro es **deliberadamente parcial**: faltan la cuota diferencial del IS, los pagos a "
    "cuenta, la cuota marginal de Seguridad Social, el IVA, el donante como contribuyente del ISD y "
    "la cuota líquida del ISD, así que el total de cada alternativa es `Absent` aunque todos los "
    "términos presentes estén determinados, y el subtotal no es la carga completa",
    "la cuota del ISD es la del adaptador gallego con el sujeto pasivo del art. 5.b) como hecho; "
    "`W5-ISD-02` sigue `pendiente` y no se usa como acreditación del contribuyente",
    "la corrección del IS es una entrada de prueba, no la salida de su ticket `W4-IS-03`",
    "el coste real de la Seguridad Social se cuenta una sola vez: la aportación del empresario es "
    "coste de la sociedad, se paga además del salario bruto —la caja declarada de la firma del hecho "
    "no la contiene— y baja la base del art. 10 LIS como gasto de personal devengado y contabilizado "
    "en el ejercicio (arts. 10.3 y 11.3.1.º LIS, con el art. 15 como lista cerrada de no "
    "deducibles), y la del trabajador ya está dentro del rendimiento neto (art. 19.2.a LIRPF); "
    "ninguna de las dos se suma otra vez como término de carga",
    "el resultado contable que declara el hecho es posterior al salario y anterior a la aportación "
    "patronal, que la calculan los módulos: la composición de la base imponible —resultado "
    "declarado, cuota patronal contabilizada y correcciones— se publica entera en la sección 4 para "
    "que ninguna de esas piezas se lea como el resultado contable formal del ejercicio",
    "el perfil es sintético y genérico; no hay datos de personas ni sociedades reales",
    "el smoke no emite una `Recommendation`, no ordena y no presenta A y B como alternativas "
    "equivalentes: son dos hechos distintos (retribución de trabajo frente a liberalidad de un "
    "ascendiente), con caja y canal distintos",
)


@dataclass(frozen=True)
class Alternative:
    """Una alternativa con sus hechos ya calificados: qué paga la sociedad y qué recibe el socio."""

    id: str
    name: str
    vehicle: str
    change: str
    case: case_facts.Case
    company: ports.CompanyTaxFacts
    gift: ports.GiftTaxFacts | None
    signature: scenarios.EconomicSignature
    notes: tuple[str, ...] = ()


@dataclass(frozen=True)
class AlternativeRun:
    alternative: Alternative
    terms: tuple[states.Term, ...]
    determinations: tuple[ports.Determination, ...]
    notes: tuple[str, ...]
    flows: tuple[states.Flow, ...] = ()

    def subtotal_cents(self) -> int:
        """Suma de los términos determinados. `subtotal` y no `total`: no es la carga completa."""
        return sum(term.amount_cents or 0 for term in self.terms if term.state is states.State.DETERMINED)

    def total_blockers(self) -> tuple[str, ...]:
        """Lo que impide publicar un total: términos sin cifra y el perímetro sin cerrar.

        Un término `not_applicable` no bloquea nada —es una ausencia afirmada, no un hueco—, pero el
        perímetro parcial sí: mientras `OUTSIDE_PERIMETER` tenga piezas, la suma de los términos
        presentes es un subtotal y el total no se publica.
        """
        out = [
            f"{term.tax} de {term.actor} en {term.exercise}: {term.state.value}"
            for term in self.terms
            if term.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL)
        ]
        if not PERIMETER_COMPLETE:
            out.append(
                "el perímetro es parcial: faltan "
                + ", ".join(item for item, _ in OUTSIDE_PERIMETER)
                + "; el subtotal no es la carga total"
            )
        return tuple(out)

    def total_cents(self) -> int | None:
        """Total de la alternativa, o `None` si el perímetro no está cerrado o falta un término."""
        if self.total_blockers():
            return None
        return self.subtotal_cents()


@dataclass(frozen=True)
class DeterminationDelta:
    """Diferencia de una magnitud determinada entre las dos alternativas (no es una cuota)."""

    name: str
    baseline_cents: int | None
    candidate_cents: int | None
    note: str

    @property
    def delta_cents(self) -> int | None:
        if self.baseline_cents is None or self.candidate_cents is None:
            return None
        return self.candidate_cents - self.baseline_cents

    def as_json(self) -> dict[str, object]:
        return {
            "name": self.name,
            "baseline_cents": self.baseline_cents,
            "candidate_cents": self.candidate_cents,
            "delta_cents": self.delta_cents,
            "note": self.note,
        }


@dataclass(frozen=True)
class JointSmoke:
    alternatives: tuple[AlternativeRun, ...]
    deltas: tuple[delta.DeltaPoint, ...]
    determination_deltas: tuple[DeterminationDelta, ...]
    equivalent: bool
    equivalence_reasons: tuple[str, ...]
    notes: tuple[str, ...]
    limits: tuple[str, ...] = LIMITS

    # ------------------------------------------------------------------ #
    # Lectura del resultado
    # ------------------------------------------------------------------ #

    def baseline(self) -> AlternativeRun:
        return self.alternatives[0]

    def candidate(self) -> AlternativeRun:
        return self.alternatives[1]

    def terms_of(self, run: AlternativeRun, actor: str) -> tuple[states.Term, ...]:
        return tuple(term for term in run.terms if term.actor == actor)

    def as_json(self) -> dict[str, object]:
        return {
            "generated_by": "engine/vertical_joint_smoke.py",
            "commit": vc.repo_commit(),
            "backend": vc.BACKEND,
            "build_command": BUILD_COMMAND,
            "module_sha256": dict(MODULE_SHA256),
            "alternatives": [
                {
                    "id": run.alternative.id,
                    "name": run.alternative.name,
                    "vehicle": run.alternative.vehicle,
                    "signature": {
                        "cash": [list(item) for item in run.alternative.signature.cash],
                        "end_units": [list(item) for item in run.alternative.signature.end_units],
                        "channels": list(run.alternative.signature.channels),
                    },
                    "terms": [
                        {
                            "tax": term.tax,
                            "actor": term.actor,
                            "exercise": term.exercise,
                            "state": term.state.value,
                            "amount_cents": term.amount_cents,
                            "label": term.label,
                            "reason": term.reason,
                            "blocked_by": list(term.blocked_by),
                            "evidence": [item.as_json() for item in term.evidence],
                        }
                        for term in run.terms
                    ],
                    "determinations": [item.as_json() for item in run.determinations],
                    "flows": [item.as_json() for item in run.flows],
                    "subtotal_cents": run.subtotal_cents(),
                    "total_cents": run.total_cents(),
                    "total_blockers": list(run.total_blockers()),
                    "notes": list(run.notes),
                }
                for run in self.alternatives
            ],
            "perimeter": {
                "taxes_by_actor": {actor: list(taxes) for actor, taxes in SMOKE_PERIMETER.items()},
                "complete": False,
                "outside": [{"item": item, "why": why} for item, why in OUTSIDE_PERIMETER],
            },
            "comparison": {
                "baseline": self.baseline().alternative.id,
                "candidate": self.candidate().alternative.id,
                "equivalent": self.equivalent,
                "equivalence_reasons": list(self.equivalence_reasons),
                "ordering_allowed": False,
                "deltas": [point.as_json() for point in self.deltas],
                "determination_deltas": [item.as_json() for item in self.determination_deltas],
            },
            "notes": list(self.notes),
            "limits": list(self.limits),
        }


# --------------------------------------------------------------------------- #
# Hechos sintéticos
# --------------------------------------------------------------------------- #


def _person() -> case_facts.Person:
    return case_facts.Person(
        id="socio_a",
        birth_date=date(1981, 3, 10),
        residence="GA",
        residence_evidence="certificado sintético de residencia fiscal",
        exercise=EXERCISE,
    )


def _company() -> case_facts.Company:
    return case_facts.Company(
        id="sociedad_x",
        unlisted=True,
        registered_office="comun",
        prior_year_net_turnover_cents=NET_TURNOVER_CENTS,
    )


def _base_case() -> case_facts.Case:
    return case_facts.Case(
        exercise=EXERCISE,
        accrual_date=date(EXERCISE, 12, 31),
        person=_person(),
        company=_company(),
    )


def _company_facts(accounting_result_cents: int) -> ports.CompanyTaxFacts:
    """Hechos del IS de la sociedad, **todos explícitos**.

    Que estén explícitos no es presumirlos: la certificación del agregado, la ausencia de reversión
    de los arts. 11.5 y 11.6, la acreditación del límite del art. 26.1, los dos cierres del período,
    la no aplicación del art. 105 y el caso nulo del art. 30.2 los declara el hecho sintético. Un
    campo en `None` sería «no consta» y el puerto no ejecutaría la cadena hasta la cuota íntegra (o
    no publicaría la líquida), que es justo lo que este smoke quiere ejercitar.
    """
    return ports.CompanyTaxFacts(
        accounting_result_cents=accounting_result_cents,
        net_turnover_previous_period_cents=NET_TURNOVER_CENTS,
        adjustments=(TEST_ADJUSTMENT,),
        adjustments_certified_complete=True,
        reversal_of_non_deductible_expense_applies=False,
        prior_period_loss_offset_cents=0,
        loss_offset_limit_certified=True,
        entity_meets_article_101=False,
        entity_is_newly_created=False,
        positive_base_period_ordinal_as_new_entity=0,
        entity_is_asset_holding=False,
        tax_period_start_date=TAX_PERIOD_START,
        tax_period_end_date=TAX_PERIOD_END,
        # Art. 30.1, párrafo segundo: la sociedad del hecho no aplica la reserva de nivelación.
        entity_applies_article_105=False,
        # Art. 30.2: el hecho sintético acredita que sobre la cuota íntegra no procede ninguna
        # bonificación ni deducción, y que la entidad no tributa al art. 30 bis. La liquida del
        # art. 30.2 se publica por esta acreditación, no porque el puerto la presuma.
        net_tax_adjustments_certified_nil=True,
        entity_subject_to_article_30_bis=False,
    )


def salary_alternative() -> Alternative:
    """A: la sociedad retribuye trabajo real; el socio cobra un rendimiento del trabajo.

    La caja de la sociedad es el salario, y la cotización patronal va como flujo calculado por
    `Ss_general_regime_contribution_base` y `Ss_contribution_quota`: el coste real se cuenta **una
    sola vez** —como gasto de personal que baja la base del art. 10 y como caja, no como término de
    carga dos veces— y no se añade otra vez como carga. Los hechos de cotización del perfil
    declaran la base y la tabla de tipos, que no están en `sources/` (ADR 016 §1).
    """
    compensation = case_facts.Compensation(
        contract_kind="laboral",
        functions="dirección financiera de la sociedad",
        exclusive=False,
        work_performed=True,
        accrual_date=date(EXERCISE, 6, 30),
        exigibility_date=date(EXERCISE, 6, 30),
        payment_date=date(EXERCISE, 6, 30),
        gross_cents=SALARY_CENTS,
        withholding_cents=800_000,
    )
    return Alternative(
        id="A",
        name="Retribución real del trabajo",
        vehicle="la sociedad paga al socio un rendimiento del trabajo por funciones efectivas",
        change=f"retribución del trabajo de {_eur(SALARY_CENTS)}",
        case=dataclasses.replace(
            _base_case().with_compensation(compensation),
            social_security=case_facts.general_regime_synthetic_facts(SALARY_CENTS),
        ),
        company=_company_facts(ACCOUNTING_RESULT_BEFORE_EMPLOYER_CONTRIBUTION_CENTS),
        gift=None,
        signature=scenarios.EconomicSignature(
            cash=(
                ("socio_a", EXERCISE, SALARY_CENTS),
                ("sociedad_x", EXERCISE, -SALARY_CENTS),
            ),
            end_units=(("socio_a", 1_000),),
            channels=("nomina",),
        ),
        notes=(
            "la retención de 8.000,00 es un flujo: minora la cuota diferencial y no se suma a la carga",
            "la cotización se calcula con W4-SS-01 y W4-SS-02 y se publica como flujo: la del "
            "trabajador ya está dentro del rendimiento neto del trabajo y la del empresario es coste "
            "de la sociedad que además baja la base del art. 10 LIS como gasto de personal "
            "contabilizado; no se añade otra vez como término ni como carga",
        ),
    )


def gift_alternative() -> Alternative:
    """B: donación genuina y separable del ascendiente, con competencia gallega acreditada.

    Todos los hechos de calificación van declarados uno a uno: liberalidad, aceptación, ausencia de
    méritos o servicios retribuidos, ausencia de contraprestación onerosa, título que no es sucesorio
    ni de seguro de vida, destinatario persona física, parentesco del art. 20.2 y patrimonio
    preexistente. Ninguno se presume: `None` sería «no consta» y el puerto no liquidaría.
    """
    gift = ports.GiftTaxFacts(
        asset_value_cents=GIFT_CENTS,
        deductible_charges_cents=0,
        deductible_debts_cents=0,
        relationship_group="GroupII",
        preexisting_wealth_cents=0,
        state_reductions=(),
        regional_reductions=(),
        regional_reductions_regulated=True,
        regional_regulation_applicable=True,
        regional_scale_approved=True,
        regional_coefficients_approved=True,
        donation_formalized_in_public_deed=True,
        liberality_proven=True,
        donee_acceptance_proven=True,
        merit_or_service_rendered_to_donor=False,
        service_constitutes_payable_debt=False,
        donee_bears_charge_below_value=False,
        onerous_consideration_paid=False,
        title_is_succession_or_life_insurance=False,
        assets_covered_by_article_20_6=False,
        recipient_is_legal_person=False,
        recipient_is_physical_person=True,
        real_obligation_to_contribute=False,
        real_estate_located_abroad=False,
        taxpayer_or_donor_not_resident=False,
    )
    return Alternative(
        id="B",
        name="Donación genuina y separable del ascendiente",
        vehicle="el ascendiente del socio le dona el mismo importe en escritura pública",
        change=f"donación genuina de {_eur(GIFT_CENTS)}",
        case=_base_case(),
        company=_company_facts(ACCOUNTING_RESULT_WITHOUT_SALARY_CENTS),
        gift=gift,
        signature=scenarios.EconomicSignature(
            cash=(("socio_a", EXERCISE, GIFT_CENTS),),
            end_units=(("socio_a", 1_000),),
            channels=("donacion",),
        ),
        notes=(
            "la donación no es renta del IRPF: su gravamen es el ISD del art. 3.1.b), y por eso el "
            "IRPF del socio se publica con cero acreditado y no con un hueco",
            "el donante es un tercero ajeno a la sociedad: no hay negocio del que la liberalidad "
            "pueda no ser separable, pero tampoco es actor de este perímetro y no se le liquida nada",
        ),
    )


def alternatives() -> tuple[Alternative, Alternative]:
    return salary_alternative(), gift_alternative()


# --------------------------------------------------------------------------- #
# Ejecución
# --------------------------------------------------------------------------- #


def run_alternative(alternative: Alternative) -> AlternativeRun:
    """Ejecuta el perímetro de una alternativa y publica sus términos."""
    terms: list[states.Term] = []
    determinations: list[ports.Determination] = []
    notes: list[str] = list(alternative.notes)
    assessment: irpf.Assessment | None = None

    try:
        assessment = irpf.assess(alternative.case)
    except (irpf.FactsIncomplete, vc.BridgeUnavailable, vc.ScopeError) as error:
        for tax in ("irpf_estatal", "irpf_autonomico"):
            terms.append(
                states.Term(
                    tax=tax,
                    actor=alternative.case.person.id,
                    exercise=alternative.case.exercise,
                    state=states.State.UNAVAILABLE,
                    amount_cents=None,
                    reason=f"la cadena del IRPF no se pudo ejecutar: {error}",
                    blocked_by=("clerk-build",),
                )
            )
        notes.append(f"IRPF no ejecutado: {error}")
    else:
        terms.extend(assessment.terms)
        notes.extend(assessment.notes)

    if alternative.gift is None:
        reason = (
            "los hechos no declaran un acto gratuito separable: una retribución del trabajo no es "
            "una donación y el ISD no tiene hecho imponible en este perímetro"
        )
        terms.append(
            states.Term(
                tax="isd",
                actor=alternative.case.person.id,
                exercise=alternative.case.exercise,
                state=states.State.NOT_APPLICABLE,
                amount_cents=None,
                reason=reason,
                evidence=(
                    states.Evidence(
                        kind="hecho",
                        reference="hechos del caso: retribución del trabajo, sin liberalidad",
                        detail=reason,
                    ),
                ),
                label="sin donación en los hechos",
            )
        )
    else:
        gift_result = ports.CatalaGiftTaxPort(alternative.gift).gift_tax(
            ports.PortRequest(actor=alternative.case.person.id, exercise=alternative.case.exercise)
        )
        terms.append(
            gift_result.as_term(
                "isd",
                alternative.case.person.id,
                alternative.case.exercise,
                "cuota del ISD (adaptador gallego; sujeto pasivo del art. 5.b) como hecho)",
            )
        )
        determinations.extend(gift_result.determinations)
        if gift_result.amount_cents is not None:
            notes.append(
                "la cuota del ISD sale del adaptador gallego con una sola tarifa y un solo "
                "coeficiente; la base no se recalcula aquí"
            )

    employer_contribution_cents = _employer_contribution_cents(assessment)
    company_facts = _company_facts_after_employer_contribution(
        alternative.company, employer_contribution_cents
    )
    company_result = ports.CatalaCompanyTaxPort(company_facts).company_tax(
        ports.PortRequest(actor=alternative.case.company.id, exercise=alternative.case.exercise)
    )
    terms.append(
        company_result.as_term(
            "impuesto_sociedades",
            alternative.case.company.id,
            alternative.case.exercise,
            "Impuesto sobre Sociedades del ejercicio (base, régimen de tipos, cuota íntegra y cuota "
            "líquida ordinaria; no es la cuota a ingresar)",
        )
    )
    determinations.extend(company_result.determinations)
    _check_company_base_composition(company_facts, company_result)

    flows: list[states.Flow] = []
    if alternative.id == "A" and assessment is not None and assessment.social_security is not None:
        # El coste real de la Seguridad Social del hecho, publicado como caja y **nunca** como carga:
        # la aportación del trabajador ya está dentro del rendimiento neto del trabajo y la del
        # empresario es coste de la sociedad, que ya restó la base del art. 10. Las dos las calculan
        # W4-SS-01 y W4-SS-02.
        flows.extend(assessment.social_security.flows())

    _check_perimeter(tuple(terms))
    return AlternativeRun(
        alternative, tuple(terms), tuple(determinations), tuple(notes), tuple(flows)
    )


def _employer_contribution_cents(assessment: irpf.Assessment | None) -> int | None:
    """La aportación del empresario del hecho, tal como la determina `vertical_ss`."""
    if assessment is None or assessment.social_security is None:
        return None
    return assessment.social_security.annual_employer_cents


def _company_facts_after_employer_contribution(
    facts: ports.CompanyTaxFacts, contribution_cents: int | None
) -> ports.CompanyTaxFacts:
    """Resta del resultado contable la aportación patronal devengada y contabilizada en el ejercicio.

    El hecho declara el resultado contable **antes** de esa cuota —no es un dato de la firma del
    hecho: la calculan `Ss_general_regime_contribution_base` y `Ss_contribution_quota`— y la ruta la
    contabiliza como gasto de personal del mismo ejercicio, que es lo que la hace deducible (art.
    11.3.1.º, párrafo primero, LIS) y lo que la mete en la base del art. 10.3 LIS: no está en
    ninguna letra de la lista cerrada de no deducibles del art. 15 LIS. Sin cuota determinada no se
    resta nada y el resultado contable se publica tal cual.
    """
    if contribution_cents is None or facts.accounting_result_cents is None:
        return facts
    return dataclasses.replace(
        facts, accounting_result_cents=facts.accounting_result_cents - contribution_cents
    )


def _check_company_base_composition(
    facts: ports.CompanyTaxFacts, result: ports.PortResult
) -> None:
    """La base publicada tiene que ser la del resultado contable corregido, no otra.

    Si la cuota patronal se resta del resultado contable y la base que se publica no la refleja, el
    registro diría dos cosas incompatibles del mismo gasto. La comprobación es aritmética y del
    propio smoke: el resultado contable ya con la cuota, más el agregado certificado de correcciones
    y sin bases imponibles negativas que compensar.
    """
    base = next(
        (
            item.amount_cents
            for item in result.determinations
            if item.name == "impuesto_sociedades.taxable_base"
        ),
        None,
    )
    if base is None or facts.accounting_result_cents is None:
        return
    expected = facts.accounting_result_cents + TEST_ADJUSTMENT[1]
    if base != expected:
        raise ValueError(
            "la base del art. 10 publicada no es la del resultado contable corregido: "
            f"{base} frente a {expected} (resultado contable {facts.accounting_result_cents} y "
            f"correcciones {TEST_ADJUSTMENT})"
        )


def _check_perimeter(terms: tuple[states.Term, ...]) -> None:
    """Comprueba que el perímetro se publica entero: un par omitido no es «no hay impuesto»."""
    published = {(term.actor, term.tax) for term in terms}
    expected = {(actor, tax) for actor, taxes in SMOKE_PERIMETER.items() for tax in taxes}
    missing = sorted(expected - published)
    extra = sorted(published - expected)
    if missing or extra:
        raise ValueError(
            "el perímetro del smoke no coincide con el declarado: "
            f"faltan {missing or 'ninguno'}; sobran {extra or 'ninguno'}"
        )
    exercises = {term.exercise for term in terms}
    if exercises != {EXERCISE}:
        raise ValueError(f"el perímetro publica ejercicios fuera del caso: {sorted(exercises)}")


def _determinations_by_name(run: AlternativeRun) -> dict[str, ports.Determination]:
    return {item.name: item for item in run.determinations}


def build() -> JointSmoke:
    """Ejecuta las dos alternativas y publica la comparación sin forzar la equivalencia."""
    baseline, candidate = alternatives()
    baseline_run = run_alternative(baseline)
    candidate_run = run_alternative(candidate)

    points: list[delta.DeltaPoint] = []
    base_terms = {(t.tax, t.actor, t.exercise): t for t in baseline_run.terms}
    cand_terms = {(t.tax, t.actor, t.exercise): t for t in candidate_run.terms}
    for key in sorted(set(base_terms) | set(cand_terms)):
        base = base_terms.get(key)
        cand = cand_terms.get(key)
        base_amount = base.amount_cents if base is not None and base.state is states.State.DETERMINED else None
        cand_amount = cand.amount_cents if cand is not None and cand.state is states.State.DETERMINED else None
        if base_amount is not None and cand_amount is not None:
            points.append(
                delta.DeltaPoint(
                    tax=key[0],
                    actor=key[1],
                    exercise=key[2],
                    baseline_cents=base_amount,
                    candidate_cents=cand_amount,
                    state=states.State.DETERMINED,
                    note="diferencia de cuota entre las dos alternativas",
                )
            )
        else:
            sides = []
            if base_amount is None:
                sides.append(f"A: {base.state.value if base else 'sin término'}")
            if cand_amount is None:
                sides.append(f"B: {cand.state.value if cand else 'sin término'}")
            points.append(
                delta.DeltaPoint(
                    tax=key[0],
                    actor=key[1],
                    exercise=key[2],
                    baseline_cents=base_amount,
                    candidate_cents=cand_amount,
                    state=states.State.UNAVAILABLE,
                    note=(
                        "sin Δ de cuota porque falta un importe en "
                        + "; ".join(sides)
                        + "; una ausencia no se lee como cero"
                    ),
                )
            )

    base_det = _determinations_by_name(baseline_run)
    cand_det = _determinations_by_name(candidate_run)
    determination_deltas: list[DeterminationDelta] = []
    for name in sorted(set(base_det) | set(cand_det)):
        base_item = base_det.get(name)
        cand_item = cand_det.get(name)
        if (base_item is None or base_item.amount_cents is None) and (
            cand_item is None or cand_item.amount_cents is None
        ):
            # Las tasas no tienen Δ en céntimos: son fracciones y se publican en su tabla.
            continue
        determination_deltas.append(
            DeterminationDelta(
                name=name,
                baseline_cents=base_item.amount_cents if base_item is not None else None,
                candidate_cents=cand_item.amount_cents if cand_item is not None else None,
                note=(
                    "Δ de una magnitud determinada, no de una cuota: "
                    f"{name} de la sociedad entre las dos alternativas"
                ),
            )
        )

    equivalent, reasons = _equivalence(baseline, candidate)
    notes = (
        "las dos alternativas son comparables, no equivalentes: se ejecuta el mismo perímetro y se "
        "publica el Δ por actor, ejercicio e impuesto",
        "el total de cada alternativa es `Absent` porque el perímetro no está cerrado (cuota "
        "diferencial y pagos a cuenta del IS, cuota marginal de Seguridad Social, IVA y cuota líquida "
        "del ISD); el subtotal solo suma lo determinado",
    )
    return JointSmoke(
        alternatives=(baseline_run, candidate_run),
        deltas=tuple(points),
        determination_deltas=tuple(determination_deltas),
        equivalent=equivalent,
        equivalence_reasons=reasons,
        notes=notes,
    )


def _equivalence(baseline: Alternative, candidate: Alternative) -> tuple[bool, tuple[str, ...]]:
    """Equivalencia por hechos, no por etiquetas: caja por actor y ejercicio, unidades y canal."""
    left = baseline.signature
    right = candidate.signature
    reasons: list[str] = []
    left_cash = left.total_by_actor_exercise()
    right_cash = right.total_by_actor_exercise()
    for key in sorted(set(left_cash) | set(right_cash)):
        if left_cash.get(key, 0) != right_cash.get(key, 0):
            reasons.append(
                f"caja de {key[0]} en {key[1]}: {_eur(left_cash.get(key, 0))} en A frente a "
                f"{_eur(right_cash.get(key, 0))} en B"
            )
    if dict(left.end_units) != dict(right.end_units):
        reasons.append("las participaciones al final del horizonte no coinciden")
    if left.channels != right.channels:
        reasons.append(
            "el canal del dinero no coincide: " + ", ".join(left.channels) + " frente a "
            + ", ".join(right.channels)
        )
    if reasons:
        return False, tuple(reasons)
    return True, (
        "misma caja por actor y ejercicio, mismas participaciones y mismo canal: la equivalencia la "
        "deciden los hechos",
    )


# --------------------------------------------------------------------------- #
# Publicación
# --------------------------------------------------------------------------- #


def _eur(cents: int | None) -> str:
    """Importe en euros con el formato del proyecto (miles con punto y céntimos con coma)."""
    if cents is None:
        return "—"
    sign = "-" if cents < 0 else ""
    units, rest = divmod(abs(cents), 100)
    return f"{sign}{units:,}".replace(",", ".") + f",{rest:02d}"


def _evidence_cell(term: states.Term) -> str:
    parts = []
    for item in term.evidence:
        if item.kind == "catala":
            parts.append(f"`{item.reference}` ({item.coverage_state})")
        else:
            parts.append(f"{item.reference} ({item.kind})")
    return "; ".join(parts) if parts else "—"


def _determination_cell(item: ports.Determination) -> str:
    if item.rate_text:
        return item.rate_text
    return _eur(item.amount_cents)


def _declared_company_cash_cents(run: AlternativeRun) -> int:
    """Caja de la sociedad **declarada** en la firma del hecho: el salario, no la cuota patronal.

    La firma es de hechos declarados; la aportación del empresario la calculan los módulos y no es un
    dato de la firma, así que este importe no la lleva dentro y el registro no puede leerlo como el
    coste en caja completo de la sociedad.
    """
    key = (run.alternative.case.company.id, run.alternative.case.exercise)
    return run.alternative.signature.total_by_actor_exercise().get(key, 0)


def _employer_contribution_flow(run: AlternativeRun) -> states.Flow | None:
    """La fila de caja de la aportación del empresario del hecho, tal como la publica `vertical_ss`."""
    for flow in run.flows:
        if flow.concept == "cotizacion_ss" and flow.actor == run.alternative.case.company.id:
            return flow
    return None


def _company_base_rows(smoke: JointSmoke) -> list[str]:
    """Composición de la base del art. 10: resultado declarado, cuota patronal y correcciones.

    Las tres primeras piezas son hechos y el cuarto es la cifra que publica `LisTaxableBase`: la fila
    existe para que la base no se lea sin la cuota patronal que ya la minora.
    """
    corrections = TEST_ADJUSTMENT[1]
    out: list[str] = []
    for run in smoke.alternatives:
        declared = run.alternative.company.accounting_result_cents
        employer = _employer_contribution_flow(run)
        contribution = employer.amount_cents if employer is not None else None
        base = _determinations_by_name(run).get("impuesto_sociedades.taxable_base")
        out.append(
            f"| {run.alternative.id} | {_eur(declared)} | "
            + (f"{_eur(-contribution)} | " if contribution is not None else "— | ")
            + f"{_eur(corrections)} | {_eur(base.amount_cents if base is not None else None)} |"
        )
    return out


def render_markdown(smoke: JointSmoke | None = None) -> str:
    """Registro del smoke: salidas, huellas, subtotal frente a total y lo que queda sin cifra.

    Sin marcas de tiempo: el documento es el render de la ejecución y la prueba lo compara carácter
    a carácter con `render_markdown(build())`.
    """
    smoke = smoke or build()
    lines = [
        "# Smoke conjunto de dos hechos sintéticos (IS-07 y donación gallega)",
        "",
        "Registro generado por `engine/vertical_joint_smoke.py`. **Nada de esto es evidencia fiscal ni",
        "una declaración ante la AEAT**: el perfil es sintético, los módulos siguen en `pendiente` o",
        "`auditado` y ningún término está en `validado_aeat`.",
        "",
        "## 1. Qué se ejecuta y con qué huella",
        "",
        "| Módulo | `sha256` del `.catala_en.md` |",
        "| :--- | :--- |",
    ]
    lines += [f"| `{name}` | `{digest}` |" for name, digest in MODULE_SHA256.items()]
    lines += [
        "",
        "Backend: `" + vc.BACKEND + "` del build de Catala (`_target/python`). Comandos:",
        "",
        "```bash",
        BUILD_COMMAND,
        RUN_COMMAND,
        "```",
        "",
        "Módulos que la ejecución toca: `Lis_taxable_base` (`LisTaxableBase`), `Lis_tax_rate`",
        "(`LisTaxRate`), `Lis_gross_tax` (`LisGrossTax`) y `Lis_net_tax` (`LisNetTax`) en el IS, y",
        "`Galicia_isd_ordinary_liquidation` (`GaliciaIsdOrdinaryLiquidation`), que a su vez encadena",
        "los *scope* del ISD estatal y gallego ya fusionados.",
        "",
        "## 2. Dos hechos distintos, no dos opciones del mismo hecho",
        "",
        "A y B **no** son alternativas equivalentes ni opciones recomendadas: son dos hechos distintos",
        "que este registro compara para publicar qué determina cada uno. En A la sociedad retribuye",
        "trabajo real (canal nómina): paga salario y cotización, y el socio declara rendimiento del",
        "trabajo en el IRPF. En B hay una liberalidad de un ascendiente (canal donación): la sociedad",
        "no paga nada y el socio tributa por el ISD de la donación. Cambia quién entrega el dinero,",
        "cambia la caja de la sociedad y cambia el impuesto que grava la renta. Nada de esto es una",
        "recomendación: el registro no ordena y no emite `Recommendation`.",
        "",
        "| Id | Nombre | Vehículo | Hecho que cambia |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for run in smoke.alternatives:
        lines.append(
            f"| {run.alternative.id} | {run.alternative.name} | {run.alternative.vehicle} | "
            f"{run.alternative.change} |"
        )
    lines += ["", "## 3. Términos por alternativa", ""]
    lines += [
        "| Alternativa | Actor | Ejercicio | Impuesto | Estado | Importe | Evidencia |",
        "| :--- | :--- | :---: | :--- | :--- | ---: | :--- |",
    ]
    for run in smoke.alternatives:
        for term in sorted(run.terms, key=lambda t: (t.actor, t.tax)):
            lines.append(
                f"| {run.alternative.id} | {term.actor} | {term.exercise} | {term.tax} | "
                f"`{term.state.value}` | {_eur(term.amount_cents)} | {_evidence_cell(term)} |"
            )
    flows = [(run.alternative.id, item) for run in smoke.alternatives for item in run.flows]
    if flows:
        lines += [
            "",
            "Flujos de caja que **no** se suman a la carga (`counted_in_burden = False`):",
            "",
            "| Alternativa | Actor | Ejercicio | Concepto | Importe | Detalle |",
            "| :--- | :--- | :---: | :--- | ---: | :--- |",
        ]
        for alternative_id, flow in flows:
            lines.append(
                f"| {alternative_id} | {flow.actor} | {flow.exercise} | {flow.concept} | "
                f"{_eur(flow.amount_cents)} | {flow.detail} |"
            )
        lines += [
            "",
            "El coste real de la Seguridad Social se cuenta **una sola vez**: en A la aportación del",
            "empresario es coste de la sociedad y la del trabajador ya está dentro del rendimiento neto",
            "del trabajo (art. 19.2.a LIRPF). Las dos las calculan `Ss_general_regime_contribution_base`",
            "y `Ss_contribution_quota` con los hechos del perfil y su tabla declarada; el flujo existe",
            "para que la caja se vea, no para sumarse otra vez.",
        ]
        employer = _employer_contribution_flow(smoke.baseline())
        if employer is not None:
            declared = abs(_declared_company_cash_cents(smoke.baseline()))
            lines += [
                "",
                "La aportación del empresario **no está dentro de la caja declarada** de la sociedad.",
                "La firma económica del hecho declara el salario y no la cuota —es la caja que compara",
                "la sección 7—, porque la cuota la calculan los módulos y su importe no es un dato de",
                f"la firma. Se paga **además** del salario bruto: en {smoke.baseline().alternative.id}",
                f"el coste en caja de la sociedad es {_eur(declared)} de salario más",
                f"{_eur(employer.amount_cents)} de aportación patronal, "
                f"{_eur(declared + employer.amount_cents)} en total, y no el salario solo. Es coste",
                "de la sociedad y no carga del socio, así que no entra en el subtotal ni en el total",
                "de la sección 5; y como gasto de personal contabilizado del ejercicio baja la base",
                "imponible del IS (sección 4), donde se cuenta una sola vez.",
            ]
    lines += [
        "",
        "## 4. Magnitudes determinadas que no son una cuota",
        "",
        "| Alternativa | Magnitud | Estado | Importe o tasa |",
        "| :--- | :--- | :--- | ---: |",
    ]
    for run in smoke.alternatives:
        for item in sorted(run.determinations, key=lambda d: d.name):
            if item.state is not states.State.DETERMINED:
                continue
            lines.append(
                f"| {run.alternative.id} | {item.name} | `{item.state.value}` | "
                f"{_determination_cell(item)} |"
            )
    lines += [
        "",
        "La base imponible, la cuota íntegra del art. 30.1 y la cuota líquida ordinaria del art. 30.2",
        "están determinadas en las dos alternativas, porque el hecho sintético acredita el caso nulo de",
        "bonificaciones y deducciones. Sumar estas magnitudes a una carga sería contar una base como si",
        "fuera un impuesto, y contar la líquida ordinaria como la cuota a ingresar: la diferencial y los",
        "pagos a cuenta no están publicados. Las tasas de la",
        "tabla (`*.single_tax_rate`, `*.applicable_scale.*_rate` y `*.multiplier_coefficient`) son",
        "fracciones: no tienen Δ en céntimos y por eso no aparecen en la comparación de magnitudes.",
        f"Con una cifra de negocios de {_eur(NET_TURNOVER_CENTS)} la escala del art. 29.1 no entra",
        "(el umbral del millón es estricto) y el tipo único del 25 por ciento es el del ejercicio, no",
        "un valor testigo.",
        "",
        "La base del art. 10 no se publica sin decir de dónde sale. El hecho declara el resultado",
        "contable del ejercicio **antes** de la aportación patronal, porque la cuota la calculan los",
        "módulos de cotización y no es un dato de la firma; la ruta la contabiliza como gasto de",
        "personal devengado en el mismo ejercicio y la resta antes de las correcciones (arts. 10.3,",
        "11.1 y 11.3.1.º LIS). No está en ninguna letra de la lista cerrada de no deducibles del",
        "art. 15 LIS, así que baja la base:",
        "",
        "| Alternativa | Resultado contable declarado (antes de la cuota patronal) | Aportación patronal contabilizada | Correcciones certificadas (W4-IS-03) | Base del art. 10 |",
        "| :--- | ---: | ---: | ---: | ---: |",
    ]
    lines += _company_base_rows(smoke)
    lines += [
        "",
        "Es el mismo importe que la fila de caja de la sección 3: la cuota se cuenta una vez como",
        "gasto —que minora la base— y ninguna vez más como término de carga. Si no se contabilizara,",
        "la base del art. 10 sería mayor y el coste que el registro publica como flujo no habría",
        "entrado en el impuesto; por eso la composición va entera y el registro la comprueba",
        "aritméticamente al ejecutarse (`_check_company_base_composition`).",
        "",
        "## 5. Subtotal y total",
        "",
        "| Alternativa | Subtotal (solo lo determinado) | Total | Motivos de la ausencia de total |",
        "| :--- | ---: | ---: | :--- |",
    ]
    for run in smoke.alternatives:
        blockers = run.total_blockers()
        lines.append(
            f"| {run.alternative.id} | {_eur(run.subtotal_cents())} | {_eur(run.total_cents())} | "
            + ("; ".join(blockers) if blockers else "todos los términos están determinados")
            + " |"
        )
    lines += [
        "",
        "El **total** es `Absent` (`None`) mientras el perímetro no esté cerrado o quede un término",
        "sin cifra: un hueco no es un cero y una suma de lo presente no es la carga total. El",
        "**subtotal** suma solo lo determinado, se llama subtotal y **no es comparable",
        "entre alternativas**: cada una determina un impuesto distinto (el IRPF en A, el ISD en B) y",
        "la cuota diferencial del IS falta en las dos.",
        "",
        "## 6. Perímetro: parcial a propósito",
        "",
        "Este smoke **no** mide la carga completa del caso y no la presenta como si lo fuera. Lo que",
        "queda fuera, y por qué el total no se publica:",
        "",
        "| Pieza fuera del perímetro | Por qué no está |",
        "| :--- | :--- |",
    ]
    lines += [f"| {item} | {why} |" for item, why in OUTSIDE_PERIMETER]
    lines += [
        "",
        "## 7. Comparación",
        "",
        "Equivalencia económica **por hechos**: " + ("sí" if smoke.equivalent else "no") + ".",
        "",
    ]
    lines += [f"- {reason}" for reason in smoke.equivalence_reasons]
    employer = _employer_contribution_flow(smoke.baseline())
    if employer is not None:
        declared = _declared_company_cash_cents(smoke.baseline())
        lines += [
            "",
            "La caja de la sociedad que compara esta sección es la **declarada** en la firma del hecho:",
            f"el salario. En {smoke.baseline().alternative.id} la sociedad paga además la aportación",
            f"patronal que calculan los módulos ({_eur(employer.amount_cents)}), que no forma parte de",
            f"esa firma. El flujo de caja de la sociedad es {_eur(declared - employer.amount_cents)},",
            f"no {_eur(declared)}: esa parte es coste de la sociedad y no carga del socio, y no se",
            "cuenta dos veces. Ese coste tampoco queda fuera del impuesto: baja la base del art. 10",
            "(sección 4), y por eso la diferencia de base entre las dos alternativas es el coste en",
            "caja completo de la sociedad y no el salario.",
        ]
    lines += [
        "",
        "| Impuesto | Actor | Ejercicio | A | B | Δ | Estado | Motivo cuando no hay Δ |",
        "| :--- | :--- | :---: | ---: | ---: | ---: | :--- | :--- |",
    ]
    for point in smoke.deltas:
        motive = "" if point.state is states.State.DETERMINED else point.note
        lines.append(
            f"| {point.tax} | {point.actor} | {point.exercise} | {_eur(point.baseline_cents)} | "
            f"{_eur(point.candidate_cents)} | {_eur(point.delta_cents)} | `{point.state.value}` | "
            f"{motive} |"
        )
    lines += [
        "",
        "| Magnitud determinada | A | B | Δ |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for item in smoke.determination_deltas:
        lines.append(
            f"| {item.name} | {_eur(item.baseline_cents)} | {_eur(item.candidate_cents)} | "
            f"{_eur(item.delta_cents)} |"
        )
    lines += [
        "",
        "El orden no procede: `Ordering.allowed` es `False` en las dos alternativas, y la comparación",
        "no declara equivalencia entre dos hechos distintos.",
        "",
    ]
    lines += ["## 8. Límites", ""]
    lines += [f"- {limit}" for limit in smoke.limits]
    lines += [""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    command = args[0] if args else "run"
    if command == "run":
        print(json.dumps(build().as_json(), indent=2, ensure_ascii=False))
        return 0
    if command in {"summary", "doc"}:
        content = render_markdown()
        if command == "doc" and "--write" in args[1:]:
            DOCUMENT.parent.mkdir(parents=True, exist_ok=True)
            DOCUMENT.write_text(content, encoding="utf-8")
            print(f"escrito {DOCUMENT.relative_to(REPO_ROOT)}")
            return 0
        print(content, end="")
        return 0
    print(f"comando desconocido: {command}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
