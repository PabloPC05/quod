"""Smoke conjunto de dos alternativas sintéticas sobre los módulos ya integrados.

Hasta ahora la ruta vertical publicaba el hueco del IS y del ISD con un puerto que solo nombraba el
ticket. Los módulos de `LisTaxableBase` (W4-IS-07) y de `Galicia_isd_ordinary_liquidation`
(adaptador del ISD gallego) están fusionados en `main`, así que este módulo **los ejecuta** en el
backend Python de `clerk build` y publica, por actor y ejercicio, qué está determinado y qué sigue
sin cifra.

Dos alternativas, y ninguna equivalencia declarada de antemano:

- **A — retribución real del trabajo**: la sociedad paga `40.000,00` al socio por trabajo prestado.
  Es gasto deducible en el IS (baja la base del art. 10) y rendimiento del trabajo en el IRPF. No
  hay donación: la remuneración no se trata como regalo y el ISD se publica `not_applicable`.
- **B — donación genuina y separable**: la sociedad no paga nada y el ascendiente del socio le dona
  `40.000,00` en escritura pública, con competencia gallega acreditada. El ISD se liquida con el
  adaptador gallego; la sociedad tributa por una base mayor.

Las dos alternativas son comparables porque se ejecutan sobre el mismo perímetro (actor, ejercicio e
impuesto), pero **no** son económicamente equivalentes: cambia la caja de la sociedad y cambia quién
entrega el dinero al socio. El módulo lo publica con sus motivos y no ordena.

Tres reglas que el código hace mecánicas:

1. **Una base no es una cuota.** El IS publica `taxable_base` y `single_tax_rate` determinados, y el
   término `impuesto_sociedades` sigue `unavailable` porque ningún *scope* multiplica base por tipo.
   El total es `Absent`; el subtotal suma solo lo determinado y se llama subtotal.
2. **Una ausencia no es un cero.** El ISD de A es `not_applicable` (no hay acto gratuito), no `$0`;
   el de B es la cuota que devuelve el adaptador, con el sujeto pasivo del art. 5.b) como hecho y
   `W5-ISD-02` todavía `pendiente`.
3. **Las etiquetas de cobertura se leen, no se suben.** La evidencia de cada *scope* cita el estado
   de `docs/COVERAGE.md` tal cual (`pendiente` en los módulos que lo están) y su `sha256`, que
   `MODULE_SHA256` registra para que la prueba lo verifique contra el fichero real.

Nada de esto es una declaración ante la AEAT: el perfil es sintético, ninguna cifra es de un cliente
y ningún módulo de la ruta está en `validado_aeat`.
"""

from __future__ import annotations

import json
import sys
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
    "Lis_taxable_base": "fc358a99464bc72c5d4c4f16e58d49ea99e5dc241ff8bd18c60ba9831141a774",
    "Lis_tax_rate": "557d75c876354f969cd64edbd45e81d26eec51544c626457f0e377641f5e77ad",
    "Galicia_isd_ordinary_liquidation": "1c55734c9ab71e78f38bb1cf421d1b25e794f14d51f3fd710f2298f90810bfc1",
}

# Perímetro que las dos alternativas publican. No es el perímetro completo de la carga total: es el
# de los impuestos que este smoke toca, y se comprueba entero para que un par (actor, ejercicio)
# omitido no se lea como «no hay impuesto».
SMOKE_PERIMETER: dict[str, tuple[str, ...]] = {
    "socio_a": ("irpf_estatal", "irpf_autonomico", "isd"),
    "sociedad_x": ("impuesto_sociedades",),
}

EXERCISE = 2026
SALARY_CENTS = 4_000_000
GIFT_CENTS = 4_000_000
ACCOUNTING_RESULT_CENTS = 9_000_000
ACCOUNTING_RESULT_WITHOUT_SALARY_CENTS = 13_000_000
# Corrección sintética de prueba: la procedencia se nombra porque su dueño (W4-IS-03) sigue
# `pendiente`; no se presenta como una corrección calculada por un módulo fusionado.
TEST_ADJUSTMENT = ("W4-IS-03 (entrada de prueba sintética)", 500_000)
NET_TURNOVER_CENTS = 120_000_000

LIMITS: tuple[str, ...] = (
    "ningún módulo está en `validado_aeat`: el smoke publica el estado de `docs/COVERAGE.md` tal cual",
    "la cuota del IS no se calcula: no hay *scope* que multiplique la base por el tipo y aquí no se "
    "hace en Python",
    "la cuota del ISD es la del adaptador gallego con el sujeto pasivo del art. 5.b) como hecho; "
    "`W5-ISD-02` sigue `pendiente` y no se usa como acreditación del contribuyente",
    "la corrección del IS es una entrada de prueba, no la salida de su ticket `W4-IS-03`",
    "el perfil es sintético y genérico; no hay datos de personas ni sociedades reales",
    "el smoke no emite una `Recommendation` ni ordena las dos alternativas",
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

    def subtotal_cents(self) -> int:
        """Suma de los términos determinados. `subtotal` y no `total`: no es la carga completa."""
        return sum(term.amount_cents or 0 for term in self.terms if term.state is states.State.DETERMINED)

    def total_blockers(self) -> tuple[str, ...]:
        """Términos que impiden publicar un total: los que no tienen cifra ni son una ausencia."""
        return tuple(
            f"{term.tax} de {term.actor} en {term.exercise}: {term.state.value}"
            for term in self.terms
            if term.state in (states.State.UNAVAILABLE, states.State.CONDITIONAL)
        )

    def total_cents(self) -> int | None:
        """Total de la alternativa, o `None` si algún término del perímetro no está determinado."""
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
                    "subtotal_cents": run.subtotal_cents(),
                    "total_cents": run.total_cents(),
                    "total_blockers": list(run.total_blockers()),
                    "notes": list(run.notes),
                }
                for run in self.alternatives
            ],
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


def salary_alternative() -> Alternative:
    """A: la sociedad retribuye trabajo real; el socio cobra un rendimiento del trabajo."""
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
        social_security_cents=200_000,
    )
    return Alternative(
        id="A",
        name="Retribución real del trabajo",
        vehicle="la sociedad paga al socio un rendimiento del trabajo por funciones efectivas",
        change=f"retribución del trabajo de {_eur(SALARY_CENTS)}",
        case=_base_case().with_compensation(compensation),
        company=ports.CompanyTaxFacts(
            accounting_result_cents=ACCOUNTING_RESULT_CENTS,
            net_turnover_previous_period_cents=NET_TURNOVER_CENTS,
            adjustments=(TEST_ADJUSTMENT,),
            adjustments_certified_complete=True,
            reversal_of_non_deductible_expense_applies=False,
            prior_period_loss_offset_cents=0,
            loss_offset_limit_certified=True,
        ),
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
            "la cotización de 2.000,00 ya está dentro del rendimiento neto del trabajo; no se añade "
            "otra vez como carga ni como flujo excluido",
        ),
    )


def gift_alternative() -> Alternative:
    """B: donación genuina y separable del ascendiente, con competencia gallega acreditada."""
    gift = ports.GiftTaxFacts(
        asset_value_cents=GIFT_CENTS,
        deductible_charges_cents=0,
        deductible_debts_cents=0,
        relationship_group="GroupII",
        preexisting_wealth_cents=0,
        regional_reductions_regulated=True,
        regional_regulation_applicable=True,
        regional_scale_approved=True,
        regional_coefficients_approved=True,
        donation_formalized_in_public_deed=True,
        liberality_proven=True,
        donee_acceptance_proven=True,
        recipient_is_physical_person=True,
    )
    return Alternative(
        id="B",
        name="Donación genuina y separable del ascendiente",
        vehicle="el ascendiente del socio le dona el mismo importe en escritura pública",
        change=f"donación genuina de {_eur(GIFT_CENTS)}",
        case=_base_case(),
        company=ports.CompanyTaxFacts(
            accounting_result_cents=ACCOUNTING_RESULT_WITHOUT_SALARY_CENTS,
            net_turnover_previous_period_cents=NET_TURNOVER_CENTS,
            adjustments=(TEST_ADJUSTMENT,),
            adjustments_certified_complete=True,
            reversal_of_non_deductible_expense_applies=False,
            prior_period_loss_offset_cents=0,
            loss_offset_limit_certified=True,
        ),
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
            "pueda no ser separable",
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

    company_result = ports.CatalaCompanyTaxPort(alternative.company).company_tax(
        ports.PortRequest(actor=alternative.case.company.id, exercise=alternative.case.exercise)
    )
    terms.append(
        company_result.as_term(
            "impuesto_sociedades",
            alternative.case.company.id,
            alternative.case.exercise,
            "Impuesto sobre Sociedades del ejercicio (base y tipo; cuota sin cifra)",
        )
    )
    determinations.extend(company_result.determinations)

    _check_perimeter(tuple(terms))
    return AlternativeRun(alternative, tuple(terms), tuple(determinations), tuple(notes))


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
        "el total de cada alternativa es `Absent` porque la cuota del IS no está publicada; el "
        "subtotal solo suma lo determinado",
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


def render_markdown(smoke: JointSmoke | None = None) -> str:
    """Registro del smoke: salidas, huellas y lo que queda sin cifra. Sin marcas de tiempo."""
    smoke = smoke or build()
    lines = [
        "# Smoke conjunto de dos alternativas sintéticas (IS-07 y donación gallega)",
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
        "(`LisTaxRate`) y `Galicia_isd_ordinary_liquidation` (`GaliciaIsdOrdinaryLiquidation`), que a",
        "su vez encadena los *scope* del ISD estatal y gallego ya fusionados.",
        "",
        "## 2. Alternativas",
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
        "La base y el tipo del IS están determinados; la cuota no, porque ningún *scope* la publica.",
        "Sumar estas magnitudes a una carga sería contar una base como si fuera un impuesto. Las dos",
        "tasas de la tabla (`*.single_tax_rate` y `*.multiplier_coefficient`) son fracciones: no",
        "tienen Δ en céntimos y por eso no aparecen en la comparación de magnitudes.",
        "",
        "## 5. Totales",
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
        "`Total` es `Absent` mientras quede un término sin cifra: el subtotal suma solo lo",
        "determinado y **no es comparable entre alternativas**, porque cada una determina un impuesto",
        "distinto (el IRPF en A, el ISD en B) y la cuota del IS falta en las dos.",
        "",
        "## 6. Comparación",
        "",
        "Equivalencia económica **por hechos**: " + ("sí" if smoke.equivalent else "no") + ".",
        "",
    ]
    lines += [f"- {reason}" for reason in smoke.equivalence_reasons]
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
    lines += ["", "El orden no procede: `Ordering.allowed` es `False` en las dos alternativas.", ""]
    lines += ["## 7. Límites", ""]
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
