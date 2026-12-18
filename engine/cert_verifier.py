"""Verificador de certificados de optimización (*small trusted kernel*, inspirado en Rattle/AnTT).

El solver de la Oleada 7 (búsqueda discreta, rejillas, Brent, podas) no es de confianza: puede
tener fallos o intentar colar un resultado. Ninguna recomendación sale sin un certificado que este
módulo, pequeño, de funciones puras y solo stdlib, comprueba por su cuenta:

1. cada palanca está en su dominio legal y no choca con otra aplicada;
2. ``cash_cost_cents <= available_liquidity_cents``;
3. la carga total de baseline y candidato, **reevaluada** con el evaluador Catala que se pasa por
   callback, coincide al céntimo con lo declarado, y el candidato la reduce estrictamente;
4. se cumplen las reglas de publicación de ``engine/total_burden.py`` (totales completos, términos
   ``fuera_de_alcance`` declarados, procedencias mezcladas con desglose).

No importa nada del solver. Solo confía en ``total_burden`` (contrato de la carga total) y en el
evaluador que recibe. Cualquier incoherencia o excepción rechaza (falla cerrado); ``verified`` solo
se rellena cuando ``ok`` es verdadero, para que nadie consuma cifras sin verificar.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Mapping

import total_burden as tb

# Códigos de rechazo. Un resultado puede llevar varios; ``ok`` solo si no lleva ninguno.
MALFORMED = "certificado_malformado"
NO_LEVERS = "sin_palancas"
LEVER_DUPLICATE = "palanca_repetida"
LEVER_UNKNOWN = "palanca_desconocida"
LEVER_DOMAIN_TAMPERED = "dominio_de_palanca_alterado"
LEVER_OUT_OF_DOMAIN = "palanca_fuera_de_dominio"
LEVER_INCOMPATIBLE = "palancas_incompatibles"
LIQUIDITY = "liquidez_insuficiente"
EVALUATOR_ERROR = "evaluador_fallido"
TERMS_SUM_MISMATCH = "terminos_no_suman_el_total"
TOTAL_MISMATCH = "total_declarado_no_coincide"
SAVING_MISMATCH = "ahorro_declarado_no_coincide"
NOT_IMPROVING = "la_carga_total_no_baja"
INCOMPLETE_TOTAL = "total_incompleto"
OUT_OF_SCOPE_UNDECLARED = "fuera_de_alcance_no_declarado"
PROVENANCE_MIX = "procedencias_mezcladas_sin_desglose"
PUBLICATION_RULE = "regla_de_publicacion"

# Fragmento estable de cada error de ``total_burden.validate_recommendation`` -> código.
_PUBLICATION_CODES = (
    ("faltan términos", INCOMPLETE_TOTAL),
    ("términos repetidos", INCOMPLETE_TOTAL),
    ("sin declararlo", OUT_OF_SCOPE_UNDECLARED),
    ("mezcla procedencias", PROVENANCE_MIX),
    ("ninguna palanca", NO_LEVERS),
)


@dataclass(frozen=True)
class LeverDomain:
    """Dominio legal de una palanca: rango cerrado, valores discretos opcionales e incompatibilidades."""

    min_value: int
    max_value: int
    allowed_values: tuple[int, ...] = ()  # si no está vacío, solo valen estos
    incompatible_with: tuple[str, ...] = ()


@dataclass(frozen=True)
class AppliedLever:
    name: str
    value: int  # céntimos para importes; 0/1 para palancas de sí/no
    domain: LeverDomain


@dataclass(frozen=True)
class OptimizationCertificate:
    baseline: tb.Scenario
    candidate: tb.Scenario
    levers: tuple[AppliedLever, ...]
    cash_cost_cents: int
    available_liquidity_cents: int
    declared_baseline_total_cents: int
    declared_candidate_total_cents: int
    declared_saving_cents: int
    provenance_breakdown_shown: bool = False
    affected_out_of_scope: tuple[tb.Tax, ...] = ()


@dataclass(frozen=True)
class VerifiedBreakdown:
    baseline_total_cents: int
    candidate_total_cents: int
    saving_cents: int
    delta_by_tax_cents: Mapping[str, int]  # candidato - baseline, solo términos cuantificados
    baseline_by_provenance: Mapping[str, int]
    candidate_by_provenance: Mapping[str, int]


@dataclass(frozen=True)
class VerificationResult:
    ok: bool
    codes: tuple[str, ...]
    messages: tuple[str, ...]
    verified: VerifiedBreakdown | None = None


# Evaluador de la carga total: (escenario, palancas aplicadas) -> céntimos. El baseline se evalúa con ().
Evaluator = Callable[[tb.Scenario, tuple[AppliedLever, ...]], int]


def _is_int(x: object) -> bool:
    return type(x) is int  # excluye bool y float


def _malformed(cert: OptimizationCertificate) -> list[str]:
    bad = [f"`{n}` no es un entero" for n in (
        "cash_cost_cents", "available_liquidity_cents", "declared_baseline_total_cents",
        "declared_candidate_total_cents", "declared_saving_cents") if not _is_int(getattr(cert, n))]
    for side in (cert.baseline, cert.candidate):
        if not isinstance(side, tb.Scenario):
            return bad + ["baseline y candidato deben ser `Scenario`"]
        bad += [f"importe no entero en {t.tax.value}" for t in side.terms if t.amount_cents is not None and not _is_int(t.amount_cents)]
    for lever in cert.levers:
        if not isinstance(lever, AppliedLever) or not isinstance(lever.domain, LeverDomain):
            bad.append("palanca que no es `AppliedLever` con `LeverDomain`")
        elif not isinstance(lever.name, str) or not lever.name.strip():
            bad.append("palanca sin nombre")
        elif not all(_is_int(v) for v in (lever.value, lever.domain.min_value, lever.domain.max_value, *lever.domain.allowed_values)):
            bad.append(f"palanca `{lever.name}` con valores no enteros")
    if _is_int(cert.cash_cost_cents) and cert.cash_cost_cents < 0:
        bad.append("coste de caja negativo")
    if not isinstance(cert.provenance_breakdown_shown, bool):
        bad.append("`provenance_breakdown_shown` no es booleano")
    return bad


def _check_levers(levers: tuple[AppliedLever, ...], catalog: Mapping[str, LeverDomain] | None, add) -> None:
    names = [lv.name for lv in levers]
    if not levers:
        add(NO_LEVERS, "el certificado no aplica ninguna palanca")
    for name in sorted({n for n in names if names.count(n) > 1}):
        add(LEVER_DUPLICATE, f"palanca `{name}` aplicada más de una vez")
    for lv in levers:
        dom = lv.domain
        if catalog is not None:
            if lv.name not in catalog:
                add(LEVER_UNKNOWN, f"palanca `{lv.name}` fuera del catálogo legal de confianza")
                continue
            if dom != catalog[lv.name]:
                add(LEVER_DOMAIN_TAMPERED, f"el dominio declarado de `{lv.name}` difiere del catálogo")
            dom = catalog[lv.name]
        if not dom.min_value <= lv.value <= dom.max_value or (dom.allowed_values and lv.value not in dom.allowed_values):
            add(LEVER_OUT_OF_DOMAIN, f"palanca `{lv.name}`={lv.value} fuera de su dominio legal")
        for other in levers:
            if other.name != lv.name and other.name in dom.incompatible_with:
                add(LEVER_INCOMPATIBLE, f"`{lv.name}` es incompatible con `{other.name}`")


def _evaluate(evaluate: Evaluator, scenario: tb.Scenario, levers: tuple[AppliedLever, ...], add) -> int | None:
    try:
        total = evaluate(scenario, levers)
    except Exception as exc:  # noqa: BLE001 - el evaluador no es de confianza: cualquier fallo rechaza
        add(EVALUATOR_ERROR, f"el evaluador falló en `{scenario.name}`: {exc!r}")
        return None
    if not _is_int(total):
        add(EVALUATOR_ERROR, f"el evaluador devolvió un valor no entero en `{scenario.name}`: {total!r}")
        return None
    return total


def verify_certificate(
    cert: OptimizationCertificate,
    evaluate_total_burden_cents: Evaluator,
    *,
    legal_levers: Mapping[str, LeverDomain] | None = None,
) -> VerificationResult:
    """Comprueba el certificado por su cuenta. ``legal_levers`` (opcional) es el catálogo de confianza
    de dominios: si se pasa, el dominio que declara el solver debe coincidir con él."""
    found: dict[str, list[str]] = {}

    def add(code: str, message: str) -> None:
        found.setdefault(code, []).append(message)

    def result() -> VerificationResult:
        msgs = tuple(m for ms in found.values() for m in ms)
        return VerificationResult(not found, tuple(found), msgs)

    try:
        bad = _malformed(cert)
        if bad:
            for m in bad:
                add(MALFORMED, m)
            return result()
        _check_levers(cert.levers, legal_levers, add)
        if cert.cash_cost_cents > cert.available_liquidity_cents:
            add(LIQUIDITY, f"coste de caja {cert.cash_cost_cents} > liquidez disponible {cert.available_liquidity_cents}")
        rec = tb.Recommendation(cert.baseline, cert.candidate, tuple(lv.name for lv in cert.levers),
                                cert.provenance_breakdown_shown, cert.affected_out_of_scope)
        for error in tb.validate_recommendation(rec).errors:
            add(next((c for frag, c in _PUBLICATION_CODES if frag in error), PUBLICATION_RULE), error)
        sides = ((cert.baseline, (), cert.declared_baseline_total_cents), (cert.candidate, cert.levers, cert.declared_candidate_total_cents))
        evaluated = []
        for scenario, levers, declared in sides:
            if scenario.total_cents() != declared:
                add(TERMS_SUM_MISMATCH, f"`{scenario.name}`: los términos suman {scenario.total_cents()} y se declara {declared}")
            total = _evaluate(evaluate_total_burden_cents, scenario, levers, add)
            if total is not None and total != declared:
                add(TOTAL_MISMATCH, f"`{scenario.name}`: declarado {declared}, reevaluado {total}")
            evaluated.append(total)
        base, cand = evaluated
        if base is not None and cand is not None:
            if cert.declared_saving_cents != base - cand:
                add(SAVING_MISMATCH, f"ahorro declarado {cert.declared_saving_cents}, reevaluado {base - cand}")
            if not cand < base:
                add(NOT_IMPROVING, f"la carga total no baja: candidato {cand} >= baseline {base}")
    except (AttributeError, TypeError, ValueError) as exc:
        add(MALFORMED, f"certificado ilegible: {exc!r}")
        return result()
    if found:
        return result()
    delta = {t.value: (cert.candidate.by_tax()[t].amount_cents or 0) - (cert.baseline.by_tax()[t].amount_cents or 0)
             for t in tb.Tax if cert.candidate.by_tax()[t].provenance is not tb.Provenance.FUERA_DE_ALCANCE
             and cert.baseline.by_tax()[t].provenance is not tb.Provenance.FUERA_DE_ALCANCE}
    return VerificationResult(True, (), (), VerifiedBreakdown(
        base, cand, base - cand, delta,  # type: ignore[arg-type]  # no son None si no hay códigos
        tb.provenance_breakdown(cert.baseline), tb.provenance_breakdown(cert.candidate)))


# --- Serialización: el certificado viaja como JSON; ``report`` sigue total_burden_report.schema.json ---

def _term_dict(t: tb.ObjectiveTerm) -> dict:
    out: dict = {"tax": t.tax.value, "provenance": t.provenance.value, "amount_cents": t.amount_cents}
    if t.catala:
        c = t.catala
        out["catala"] = {"module": c.module, "scope": c.scope, "output": c.output,
                         "coverage_state": c.coverage_state, "golden_cases": list(c.golden_cases)}
    if t.parameter:
        p = t.parameter
        out["parameter"] = {"kind": p.kind, "value": p.value, "unit": p.unit, "source": p.source}
    if t.out_of_scope_reason:
        out["out_of_scope_reason"] = t.out_of_scope_reason
    return out


def certificate_to_json(cert: OptimizationCertificate) -> dict:
    scen = lambda s: {"name": s.name, "terms": [_term_dict(t) for t in s.terms]}  # noqa: E731
    return {
        "report": {"baseline": scen(cert.baseline), "candidate": scen(cert.candidate),
                   "levers": [lv.name for lv in cert.levers],
                   "provenance_breakdown_shown": cert.provenance_breakdown_shown,
                   "affected_out_of_scope": [t.value for t in cert.affected_out_of_scope]},
        "levers": [{"name": lv.name, "value": lv.value,
                    "domain": {"min": lv.domain.min_value, "max": lv.domain.max_value,
                               "allowed": list(lv.domain.allowed_values),
                               "incompatible_with": list(lv.domain.incompatible_with)}} for lv in cert.levers],
        "cash_cost_cents": cert.cash_cost_cents,
        "available_liquidity_cents": cert.available_liquidity_cents,
        "declared": {"baseline_total_cents": cert.declared_baseline_total_cents,
                     "candidate_total_cents": cert.declared_candidate_total_cents,
                     "saving_cents": cert.declared_saving_cents},
    }


def certificate_from_json(raw: dict) -> OptimizationCertificate:
    rec = tb.recommendation_from_json(raw["report"])
    levers = tuple(
        AppliedLever(l["name"], l["value"], LeverDomain(l["domain"]["min"], l["domain"]["max"],
                     tuple(l["domain"]["allowed"]), tuple(l["domain"]["incompatible_with"])))
        for l in raw["levers"])
    d = raw["declared"]
    return OptimizationCertificate(
        rec.baseline, rec.candidate, levers, raw["cash_cost_cents"], raw["available_liquidity_cents"],
        d["baseline_total_cents"], d["candidate_total_cents"], d["saving_cents"],
        rec.provenance_breakdown_shown, rec.affected_out_of_scope)
