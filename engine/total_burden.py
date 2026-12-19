"""Contrato de la función objetivo de carga total y de su informe (Oleada 7, ADR 010 §6).

No es el optimizador. Fija qué términos forman la carga total, de dónde sale cada importe y
cuándo un informe puede emitir una recomendación. El motor de la Oleada 7 solo puede minimizar
la carga total si sabe, término a término, qué cifra está calculada y cuál es una estimación.

Cada término de la función objetivo lleva una de tres procedencias:

- ``catala``: lo calcula un scope de Quod compilado. Solo vale para un impuesto con módulos
  formalizados (hoy, el IRPF estatal y el autonómico) y exige la referencia al módulo, al scope y a
  la salida, más la prueba de validación al céntimo (``COVERAGE.md`` en ``validado_aeat`` y los
  casos de contraste usados).
- ``parametrico``: se estima con un parámetro declarado (tipo efectivo, cuota fija, porcentaje),
  con su valor, su unidad y la fuente del parámetro (norma del ``MANIFEST`` y artículo, o
  «declarado por el usuario»). Es una estimación, no un cálculo.
- ``fuera_de_alcance``: el término existe en la carga total pero no se cuantifica. No lleva
  importe y nunca se suma; el informe lo nombra y dice por qué falta.

Mientras las Oleadas 4B (Sociedades) y 5B (ISD) no estén implementadas, el Impuesto sobre
Sociedades, el ISD y las cotizaciones entran como ``parametrico`` (o ``fuera_de_alcance``),
nunca como ``catala``: ``validate_term`` lo rechaza.

Un informe rechaza toda recomendación cuya diferencia de carga dependa de términos de más de una
procedencia si no la muestra desglosada por procedencia (``provenance_breakdown_shown``), y toda
recomendación que afecte a un término ``fuera_de_alcance`` sin declararlo en
``affected_out_of_scope``. El esquema JSON equivalente está en
``engine/schema/total_burden_report.schema.json``.

**Presupuesto de supuestos.** Todo informe lleva su ``trust_budget`` (``engine/trust_budget.py``):
la lista de supuestos ``trusted`` que han tocado esa cifra. Un término ``parametrico`` o
``fuera_de_alcance`` bloquea siempre la certificación ``validado_aeat``; uno ``catala`` solo no la
bloquea si su módulo está en ``validado_aeat`` (la evidencia y, si se aporta, ``docs/COVERAGE.md``) y
cita algún caso de contraste oficial. ``recommendation_trust_budget`` lo calcula sobre los dos
escenarios, ``recommendation_to_json`` lo serializa con el informe y ``validate_report_json`` rechaza
un documento cuyo ``trust_budget`` declarado afirme más validación de la que el informe respalda.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass, field
from enum import Enum

import trust_budget as trust


class Provenance(str, Enum):
    CATALA = "catala"
    PARAMETRICO = "parametrico"
    FUERA_DE_ALCANCE = "fuera_de_alcance"


class Tax(str, Enum):
    """Términos de la función objetivo de la Oleada 7 (`docs/PLAN.md`)."""

    IRPF_ESTATAL = "irpf_estatal"
    IRPF_AUTONOMICO = "irpf_autonomico"
    COTIZACIONES_SS = "cotizaciones_ss"  # RETA y Régimen General
    IVA = "iva"
    IMPUESTO_SOCIEDADES = "impuesto_sociedades"
    IP_ITSGF = "ip_itsgf"
    ISD = "isd"
    ITPAJD = "itpajd"
    TRIBUTOS_LOCALES = "tributos_locales"  # IBI, IAE, IIVTNU


# Impuestos con módulos Catala formalizados que pueden entrar como `catala`. Se amplía solo
# cuando una oleada cierra su Wave Gate (ADR 010 §6); 4B y 5B no están implementadas.
CATALA_AVAILABLE: frozenset[Tax] = frozenset({Tax.IRPF_ESTATAL, Tax.IRPF_AUTONOMICO})

# Formalizados en spec (Planner congelado) pero sin módulo: obligatoriamente paramétricos.
SPEC_ONLY: frozenset[Tax] = frozenset({Tax.IMPUESTO_SOCIEDADES, Tax.ISD})

PARAMETER_KINDS = ("tipo_efectivo", "tipo_marginal", "cuota_fija", "porcentaje_sobre_base")


@dataclass(frozen=True)
class CatalaSource:
    module: str
    scope: str
    output: str
    coverage_state: str  # estado de la fila en docs/COVERAGE.md
    golden_cases: tuple[str, ...] = ()


@dataclass(frozen=True)
class ParameterSource:
    kind: str  # uno de PARAMETER_KINDS
    value: str  # decimal en texto, sin redondear (p. ej. "0.25")
    unit: str  # "tipo", "euros", "euros/mes"...
    source: str  # "MANIFEST:LIS_27_2014 art. 29.1" o "declarado por el usuario"


@dataclass(frozen=True)
class ObjectiveTerm:
    tax: Tax
    provenance: Provenance
    amount_cents: int | None
    catala: CatalaSource | None = None
    parameter: ParameterSource | None = None
    out_of_scope_reason: str = ""


@dataclass(frozen=True)
class Scenario:
    name: str
    terms: tuple[ObjectiveTerm, ...]

    def total_cents(self) -> int:
        """Suma de los términos cuantificados; los `fuera_de_alcance` no suman nunca."""
        return sum(t.amount_cents or 0 for t in self.terms if t.provenance is not Provenance.FUERA_DE_ALCANCE)

    def by_tax(self) -> dict[Tax, ObjectiveTerm]:
        return {t.tax: t for t in self.terms}


@dataclass(frozen=True)
class Recommendation:
    baseline: Scenario
    candidate: Scenario
    levers: tuple[str, ...]
    provenance_breakdown_shown: bool = False
    affected_out_of_scope: tuple[Tax, ...] = ()


@dataclass
class ReportCheck:
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def validate_term(term: ObjectiveTerm) -> list[str]:
    errors: list[str] = []
    tag = f"{term.tax.value}"
    if term.provenance is Provenance.CATALA:
        if term.tax not in CATALA_AVAILABLE:
            errors.append(
                f"{tag}: procedencia `catala` sin módulos implementados; entra como `parametrico` "
                "o `fuera_de_alcance` (ADR 010 §6)"
            )
        if term.catala is None:
            errors.append(f"{tag}: `catala` sin módulo, scope y salida")
        elif term.catala.coverage_state != "validado_aeat" or not term.catala.golden_cases:
            errors.append(
                f"{tag}: `catala` exige validación al céntimo (COVERAGE `validado_aeat` y casos de "
                f"contraste); está en `{term.catala.coverage_state}`"
            )
        if term.amount_cents is None:
            errors.append(f"{tag}: `catala` sin importe")
    elif term.provenance is Provenance.PARAMETRICO:
        p = term.parameter
        if p is None:
            errors.append(f"{tag}: `parametrico` sin parámetro declarado")
        else:
            if p.kind not in PARAMETER_KINDS:
                errors.append(f"{tag}: tipo de parámetro `{p.kind}` desconocido ({', '.join(PARAMETER_KINDS)})")
            if not p.source.strip():
                errors.append(f"{tag}: `parametrico` sin fuente del parámetro")
            if not p.value.strip() or not p.unit.strip():
                errors.append(f"{tag}: `parametrico` sin valor o sin unidad")
        if term.amount_cents is None:
            errors.append(f"{tag}: `parametrico` sin importe estimado")
        if term.catala is not None:
            errors.append(f"{tag}: un término `parametrico` no puede citar un scope de Catala como fuente")
    else:
        if term.amount_cents is not None:
            errors.append(f"{tag}: `fuera_de_alcance` no lleva importe (nunca se suma)")
        if not term.out_of_scope_reason.strip():
            errors.append(f"{tag}: `fuera_de_alcance` sin motivo")
    return errors


def changed_terms(rec: Recommendation) -> list[tuple[ObjectiveTerm | None, ObjectiveTerm | None]]:
    """Pares (baseline, candidato) de los impuestos cuyo término cambia entre escenarios."""
    base, cand = rec.baseline.by_tax(), rec.candidate.by_tax()
    pairs = []
    for tax in sorted(set(base) | set(cand), key=lambda t: t.value):
        b, c = base.get(tax), cand.get(tax)
        if b is None or c is None or b.amount_cents != c.amount_cents or b.provenance != c.provenance:
            pairs.append((b, c))
    return pairs


def validate_recommendation(rec: Recommendation) -> ReportCheck:
    check = ReportCheck()
    for scenario in (rec.baseline, rec.candidate):
        taxes = [t.tax for t in scenario.terms]
        missing = [t.value for t in Tax if t not in taxes]
        if missing:
            check.errors.append(
                f"escenario `{scenario.name}`: faltan términos de la carga total ({', '.join(missing)}); "
                "lo no cuantificado entra como `fuera_de_alcance`, no se omite"
            )
        duplicated = {t.value for t in taxes if taxes.count(t) > 1}
        if duplicated:
            check.errors.append(f"escenario `{scenario.name}`: términos repetidos ({', '.join(sorted(duplicated))})")
        for term in scenario.terms:
            check.errors.extend(f"escenario `{scenario.name}`: {e}" for e in validate_term(term))
    changed = changed_terms(rec)
    provenances = {t.provenance for pair in changed for t in pair if t is not None}
    quantified = provenances - {Provenance.FUERA_DE_ALCANCE}
    if len(quantified) > 1 and not rec.provenance_breakdown_shown:
        check.errors.append(
            "la recomendación mezcla procedencias ("
            + ", ".join(sorted(p.value for p in quantified))
            + ") y no muestra el desglose por procedencia"
        )
    out = {t.tax for pair in changed for t in pair if t is not None and t.provenance is Provenance.FUERA_DE_ALCANCE}
    undeclared = out - set(rec.affected_out_of_scope)
    if undeclared:
        check.errors.append(
            "la recomendación afecta a términos `fuera_de_alcance` sin declararlo: "
            + ", ".join(sorted(t.value for t in undeclared))
        )
    if not rec.levers:
        check.errors.append("la recomendación no nombra ninguna palanca")
    return check


def provenance_breakdown(scenario: Scenario) -> dict[str, int]:
    """Subtotales por procedencia (los `fuera_de_alcance` cuentan términos, no euros)."""
    out: dict[str, int] = {p.value: 0 for p in Provenance}
    for t in scenario.terms:
        out[t.provenance.value] += 1 if t.provenance is Provenance.FUERA_DE_ALCANCE else (t.amount_cents or 0)
    return out


# --------------------------------------------------------------------------- #
# Presupuesto de supuestos (engine/trust_budget.py)
# --------------------------------------------------------------------------- #


def trust_assumptions_for_term(
    term: ObjectiveTerm,
    *,
    coverage: Mapping[str, str] | None = None,
    context: str = "",
) -> list[trust.TrustedAssumption]:
    """Supuestos `trusted` que introduce un término de la función objetivo.

    ``catala`` solo queda sin supuestos si su módulo está en ``validado_aeat`` y cita casos de
    contraste oficiales; ``parametrico`` y ``fuera_de_alcance`` siempre bloquean. Un término
    ``catala`` mal formado (sin módulo, o de un impuesto sin módulos implementados) también bloquea:
    ``validate_term`` lo rechaza, y aquí no puede contar como validado.
    """
    tax = term.tax.value
    common = {"tax": tax, "context": context}
    if term.provenance is Provenance.CATALA:
        out: list[trust.TrustedAssumption] = []
        if term.tax not in CATALA_AVAILABLE:
            out.append(
                trust.TrustedAssumption(
                    category=trust.Category.UNVALIDATED_AEAT,
                    reason=f"{tax}: procedencia `catala` sin módulos implementados para este impuesto",
                    source="ADR 010 §6; engine/total_burden.py:CATALA_AVAILABLE",
                    **common,
                )
            )
        cat = term.catala
        if cat is None:
            out.append(
                trust.TrustedAssumption(
                    category=trust.Category.UNVALIDATED_AEAT,
                    reason=f"{tax}: `catala` sin módulo, scope ni salida: no hay cálculo que validar",
                    source="engine/total_burden.py:validate_term",
                    **common,
                )
            )
        else:
            assumption = trust.assess_catala_module(
                tax=tax,
                module=cat.module,
                scope=cat.scope,
                declared_state=cat.coverage_state,
                golden_cases=cat.golden_cases,
                coverage=coverage,
                context=context,
            )
            if assumption is not None:
                out.append(assumption)
        return out
    if term.provenance is Provenance.PARAMETRICO:
        p = term.parameter
        detail = f"{p.kind} = {p.value} {p.unit}" if p else "sin parámetro declarado"
        return [
            trust.TrustedAssumption(
                category=trust.Category.PARAMETRIC_ESTIMATE,
                reason=f"{tax}: estimación con parámetro ({detail}), no un cálculo",
                source=(p.source.strip() if p and p.source.strip() else "parámetro sin fuente declarada"),
                **common,
            )
        ]
    return [
        trust.TrustedAssumption(
            category=trust.Category.OUT_OF_SCOPE,
            reason=term.out_of_scope_reason.strip() or f"{tax}: término no cuantificado, sin motivo declarado",
            source="engine/total_burden.py: fuera_de_alcance (ADR 010 §6)",
            **common,
        )
    ]


def scenario_trust_budget(
    scenario: Scenario, *, coverage: Mapping[str, str] | None = None
) -> trust.TrustBudget:
    """Presupuesto de un escenario: los supuestos de cada uno de sus términos."""
    builder = trust.BudgetBuilder()
    for term in scenario.terms:
        builder.examine(trust_assumptions_for_term(term, coverage=coverage, context=scenario.name))
    return builder.build()


def recommendation_trust_budget(
    rec: Recommendation, *, coverage: Mapping[str, str] | None = None
) -> trust.TrustBudget:
    """Presupuesto de una recomendación: línea base y candidato, cada supuesto con su escenario.

    Una recomendación compara dos cargas totales; un supuesto en cualquiera de las dos toca la
    diferencia, así que se cuentan los dos escenarios y no solo los términos que cambian.
    """
    return scenario_trust_budget(rec.baseline, coverage=coverage).merge(
        scenario_trust_budget(rec.candidate, coverage=coverage)
    )


def _term_from_json(raw: dict) -> ObjectiveTerm:
    cat, par = raw.get("catala"), raw.get("parameter")
    return ObjectiveTerm(
        tax=Tax(raw["tax"]),
        provenance=Provenance(raw["provenance"]),
        amount_cents=raw.get("amount_cents"),
        catala=CatalaSource(cat["module"], cat["scope"], cat["output"], cat["coverage_state"], tuple(cat.get("golden_cases", ())))
        if cat
        else None,
        parameter=ParameterSource(par["kind"], par["value"], par["unit"], par["source"]) if par else None,
        out_of_scope_reason=raw.get("out_of_scope_reason", ""),
    )


def _strict_bool(value: object, name: str) -> bool:
    """Booleano JSON estricto: `"false"`, `0` o `1` no son booleanos (``bool("false")`` sería `True`)."""
    if type(value) is not bool:
        raise ValueError(f"`{name}` debe ser un booleano JSON (true/false), no {value!r}")
    return value


def recommendation_from_json(raw: dict) -> Recommendation:
    """Carga un informe con la forma de `engine/schema/total_burden_report.schema.json`."""

    def scenario(data: dict) -> Scenario:
        return Scenario(data["name"], tuple(_term_from_json(t) for t in data["terms"]))

    return Recommendation(
        baseline=scenario(raw["baseline"]),
        candidate=scenario(raw["candidate"]),
        levers=tuple(raw["levers"]),
        provenance_breakdown_shown=_strict_bool(raw["provenance_breakdown_shown"], "provenance_breakdown_shown"),
        affected_out_of_scope=tuple(Tax(t) for t in raw["affected_out_of_scope"]),
    )


def _term_to_json(term: ObjectiveTerm) -> dict:
    out: dict = {"tax": term.tax.value, "provenance": term.provenance.value, "amount_cents": term.amount_cents}
    if term.catala is not None:
        c = term.catala
        out["catala"] = {
            "module": c.module,
            "scope": c.scope,
            "output": c.output,
            "coverage_state": c.coverage_state,
            "golden_cases": list(c.golden_cases),
        }
    if term.parameter is not None:
        p = term.parameter
        out["parameter"] = {"kind": p.kind, "value": p.value, "unit": p.unit, "source": p.source}
    if term.out_of_scope_reason:
        out["out_of_scope_reason"] = term.out_of_scope_reason
    return out


def recommendation_to_json(rec: Recommendation, *, coverage: Mapping[str, str] | None = None) -> dict:
    """Informe con la forma de `engine/schema/total_burden_report.schema.json`, con su `trust_budget`.

    El presupuesto se **calcula** a partir de los términos; no se acepta uno ya hecho, de modo que
    el informe serializado no puede declarar más validación de la que sus términos respaldan.
    """
    return {
        "baseline": {"name": rec.baseline.name, "terms": [_term_to_json(t) for t in rec.baseline.terms]},
        "candidate": {"name": rec.candidate.name, "terms": [_term_to_json(t) for t in rec.candidate.terms]},
        "levers": list(rec.levers),
        "provenance_breakdown_shown": rec.provenance_breakdown_shown,
        "affected_out_of_scope": [t.value for t in rec.affected_out_of_scope],
        "trust_budget": recommendation_trust_budget(rec, coverage=coverage).as_json(),
    }


def validate_report_json(raw: dict, *, coverage: Mapping[str, str] | None = None) -> ReportCheck:
    """`validate_recommendation` sobre un informe JSON, más la coherencia de su `trust_budget`.

    Si el documento trae `trust_budget` se exige que (a) sea internamente coherente
    (`TrustBudget.from_json`), (b) no afirme `fully_validated_aeat: true` cuando el presupuesto
    recalculado desde los términos dice lo contrario y (c) no omita supuestos bloqueantes que los
    términos sí introducen. Un informe sin `trust_budget` (formato anterior) sigue siendo válido;
    el recalculado es el que cuenta.
    """
    rec = recommendation_from_json(raw)
    check = validate_recommendation(rec)
    declared_raw = raw.get("trust_budget")
    if declared_raw is None:
        return check
    expected = recommendation_trust_budget(rec, coverage=coverage)
    try:
        declared = trust.TrustBudget.from_json(declared_raw)
    except (KeyError, TypeError, ValueError) as error:
        check.errors.append(f"trust_budget: {error}")
        return check
    if declared.fully_validated_aeat and not expected.fully_validated_aeat:
        check.errors.append(
            "trust_budget: declara `fully_validated_aeat: true` y los términos del informe introducen "
            f"{expected.blocking_count} supuesto(s) bloqueante(s)"
        )
    missing = set(expected.blocking()) - set(declared.assumptions)
    if missing:
        check.errors.append(
            f"trust_budget: omite {len(missing)} supuesto(s) bloqueante(s) de los términos: "
            + "; ".join(sorted(f"{a.tax} [{a.category.value}] {a.context}" for a in missing))
        )
    return check


def main(argv: list[str] | None = None) -> int:
    import json
    import sys

    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("uso: python3 engine/total_burden.py <informe.json>", file=sys.stderr)
        return 2
    with open(args[0], encoding="utf-8") as handle:
        raw = json.load(handle)
    coverage = trust.load_coverage_states() or None
    check = validate_report_json(raw, coverage=coverage)
    for error in check.errors:
        print(f"ERROR: {error}")
    budget = recommendation_trust_budget(recommendation_from_json(raw), coverage=coverage)
    print(
        f"presupuesto de supuestos: {budget.assumption_count} ({budget.blocking_count} bloqueantes) · "
        f"fully_validated_aeat={str(budget.fully_validated_aeat).lower()}"
    )
    print("informe válido" if check.ok else f"informe rechazado ({len(check.errors)} errores)")
    return 0 if check.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
