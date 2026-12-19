"""Verificador de certificados de optimización (*small trusted kernel*, inspirado en Rattle/AnTT).

El solver de la Oleada 7 (búsqueda discreta, rejillas, Brent, podas) no es de confianza: puede
tener fallos o intentar colar un resultado. Ninguna recomendación sale sin un certificado que este
módulo, pequeño, de funciones puras y solo stdlib, comprueba por su cuenta:

1. cada palanca está en su dominio legal y no choca con otra aplicada;
2. ``cash_cost_cents <= available_liquidity_cents``;
3. la carga de baseline y candidato, **reevaluada impuesto a impuesto** con el evaluador Catala que
   se pasa por callback (devuelve ``Mapping[Tax, int]``), coincide al céntimo con lo declarado en
   cada término cuantificado y en el total, y el candidato la reduce estrictamente; el desglose
   ``delta_by_tax_cents`` sale solo de los importes reevaluados, nunca del certificado;
4. (opcional, ``coverage=`` o ``golden_registry=``) los módulos Catala citados figuran como
   ``validado_aeat`` en la matriz real de ``docs/COVERAGE.md`` y sus referencias ``golden_cases``
   se acreditan de forma positiva contra ``engine/aeat_evidence_registry.py`` (por defecto el
   registro real de ``tests/golden_aeat/``: existe, es oficial, ejecuta aserciones y cubre el
   módulo y el *scope*);
5. se cumplen las reglas de publicación de ``engine/total_burden.py`` (totales completos, términos
   ``fuera_de_alcance`` declarados, procedencias mezcladas con desglose).

No importa nada del solver. Solo confía en ``total_burden`` (contrato de la carga total) y en el
evaluador que recibe. Cualquier incoherencia o excepción rechaza (falla cerrado); ``verified`` solo
se rellena cuando ``ok`` es verdadero, para que nadie consuma cifras sin verificar.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Mapping

import aeat_evidence_registry as registry
import total_burden as tb
import trust_budget as trust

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
EVALUATOR_BREAKDOWN = "evaluador_desglose_incompleto"
TAX_MISMATCH = "impuesto_declarado_no_coincide"
COVERAGE_NOT_VALIDATED = "cobertura_no_validada"
GOLDEN_EVIDENCE_UNVERIFIED = "evidencia_aeat_no_verificada"
CANDIDATE_NOT_WINNER = "certificado_de_otro_escenario"
BASELINE_NOT_BOUND = "certificado_de_otro_baseline"
TOTAL_NOT_OPTIMUM = "total_distinto_del_optimo"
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


# Evaluador independiente: (escenario, palancas aplicadas) -> céntimos **por impuesto**. El baseline se
# evalúa con (). Debe devolver exactamente los impuestos cuantificados del escenario (todos los que no
# son ``fuera_de_alcance``), con claves ``tb.Tax`` y valores enteros; cualquier otra forma rechaza.
Evaluator = Callable[[tb.Scenario, tuple[AppliedLever, ...]], Mapping[tb.Tax, int]]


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


def _quantified_taxes(scenario: tb.Scenario) -> set[tb.Tax]:
    return {t.tax for t in scenario.terms if t.provenance is not tb.Provenance.FUERA_DE_ALCANCE}


def _evaluate(evaluate: Evaluator, scenario: tb.Scenario, levers: tuple[AppliedLever, ...], add) -> dict[tb.Tax, int] | None:
    """Reevalúa por impuesto; ``None`` (con su código) si el evaluador falla o devuelve algo que no es el desglose exacto."""
    try:
        raw = evaluate(scenario, levers)
    except Exception as exc:  # noqa: BLE001 - el evaluador no es de confianza: cualquier fallo rechaza
        add(EVALUATOR_ERROR, f"el evaluador falló en `{scenario.name}`: {exc!r}")
        return None
    if not isinstance(raw, Mapping):
        add(EVALUATOR_ERROR, f"el evaluador no devolvió un desglose por impuesto en `{scenario.name}`: {raw!r}")
        return None
    bad_keys = [k for k in raw if not isinstance(k, tb.Tax)]
    if bad_keys:
        add(EVALUATOR_ERROR, f"el evaluador devolvió claves que no son `Tax` en `{scenario.name}`: {bad_keys!r}")
        return None
    bad_values = [k.value for k, v in raw.items() if not _is_int(v)]
    if bad_values:
        add(EVALUATOR_ERROR, f"el evaluador devolvió importes no enteros en `{scenario.name}`: {', '.join(sorted(bad_values))}")
        return None
    expected = _quantified_taxes(scenario)
    missing, extra = expected - set(raw), set(raw) - expected
    if missing or extra:
        detail = [f"omite {', '.join(sorted(t.value for t in missing))}"] if missing else []
        detail += [f"añade {', '.join(sorted(t.value for t in extra))} (no cuantificado)"] if extra else []
        add(EVALUATOR_BREAKDOWN, f"el desglose del evaluador en `{scenario.name}` no es el de sus términos cuantificados: {'; '.join(detail)}")
        return None
    return dict(raw)


def _check_coverage(cert: OptimizationCertificate, coverage: Mapping[str, str], add) -> None:
    """Cruza el estado que declara cada término Catala con la matriz real: manda lo que dice la matriz."""
    seen: set[tuple[str, str]] = set()
    for scenario in (cert.baseline, cert.candidate):
        for term in scenario.terms:
            if term.provenance is not tb.Provenance.CATALA or term.catala is None:
                continue
            module, declared = term.catala.module, term.catala.coverage_state
            if (module, declared) in seen:
                continue
            seen.add((module, declared))
            live = coverage.get(module)
            if live is None:
                add(COVERAGE_NOT_VALIDATED, f"`{module}` no figura en docs/COVERAGE.md: sin estado declarado no hay validación")
            elif live != trust.VALIDATED_STATE:
                add(COVERAGE_NOT_VALIDATED,
                    f"`{module}` figura como `{live}` en docs/COVERAGE.md y el certificado lo declara `{declared}`")
            elif declared != trust.VALIDATED_STATE:
                add(COVERAGE_NOT_VALIDATED,
                    f"`{module}` figura como `{live}` en docs/COVERAGE.md pero el certificado lo declara `{declared}`")


def _check_golden_evidence(
    cert: OptimizationCertificate,
    golden_registry: registry.GoldenRegistry,
    add,
) -> None:
    """Verifica positivamente contra ``tests/golden_aeat/`` todo término Catala que declare ``validado_aeat``."""
    seen: set[tuple[str, str, tuple[str, ...]]] = set()
    for scenario in (cert.baseline, cert.candidate):
        for term in scenario.terms:
            if term.provenance is not tb.Provenance.CATALA or term.catala is None:
                continue
            if term.catala.coverage_state != trust.VALIDATED_STATE:
                continue
            module, scope = term.catala.module, term.catala.scope
            cases = tuple(c.strip() for c in term.catala.golden_cases if c and c.strip())
            key = (module, scope, cases)
            if key in seen:
                continue
            seen.add(key)
            where = f"{module}.{scope}" if scope else module
            if not cases:
                add(
                    GOLDEN_EVIDENCE_UNVERIFIED,
                    f"`{where}` declara `{trust.VALIDATED_STATE}` pero no cita ningún caso de contraste oficial identificable",
                )
                continue
            verdicts = golden_registry.verify(cases, module=module, scope=scope)
            if any(v.ok for v in verdicts):
                continue
            rejected = "; ".join(v.reason for v in verdicts)
            add(
                GOLDEN_EVIDENCE_UNVERIFIED,
                f"`{where}` declara `{trust.VALIDATED_STATE}` pero ninguna referencia acredita validación AEAT ({rejected})",
            )


def verify_certificate(
    cert: OptimizationCertificate,
    evaluate_total_burden_cents: Evaluator,
    *,
    legal_levers: Mapping[str, LeverDomain] | None = None,
    coverage: Mapping[str, str] | None = None,
    golden_registry: registry.GoldenRegistry | None = None,
) -> VerificationResult:
    """Comprueba el certificado por su cuenta. ``legal_levers`` (opcional) es el catálogo de confianza
    de dominios: si se pasa, el dominio que declara el solver debe coincidir con él. ``coverage``
    (opcional, p. ej. ``trust_budget.load_coverage_states()``) es la matriz real de
    ``docs/COVERAGE.md``: si se pasa, todo módulo Catala citado debe figurar en ella como
    ``validado_aeat`` (un mapa vacío, p. ej. matriz ausente, rechaza todo término Catala) y sus
    ``golden_cases`` se verifican contra ``golden_registry`` (por defecto el registro real de
    ``tests/golden_aeat/``). Si solo se pasa ``golden_registry``, se comprueba igualmente la
    evidencia AEAT de cada término que declare ``validado_aeat``."""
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
        if coverage is not None:
            _check_coverage(cert, coverage, add)
        if coverage is not None or golden_registry is not None:
            reg = golden_registry if golden_registry is not None else registry.default_registry()
            _check_golden_evidence(cert, reg, add)
        if cert.cash_cost_cents > cert.available_liquidity_cents:
            add(LIQUIDITY, f"coste de caja {cert.cash_cost_cents} > liquidez disponible {cert.available_liquidity_cents}")
        rec = tb.Recommendation(cert.baseline, cert.candidate, tuple(lv.name for lv in cert.levers),
                                cert.provenance_breakdown_shown, cert.affected_out_of_scope)
        for error in tb.validate_recommendation(rec).errors:
            add(next((c for frag, c in _PUBLICATION_CODES if frag in error), PUBLICATION_RULE), error)
        sides = ((cert.baseline, (), cert.declared_baseline_total_cents), (cert.candidate, cert.levers, cert.declared_candidate_total_cents))
        evaluated: list[dict[tb.Tax, int] | None] = []
        for scenario, levers, declared in sides:
            if scenario.total_cents() != declared:
                add(TERMS_SUM_MISMATCH, f"`{scenario.name}`: los términos suman {scenario.total_cents()} y se declara {declared}")
            by_tax = _evaluate(evaluate_total_burden_cents, scenario, levers, add)
            if by_tax is not None:
                for term in scenario.terms:  # cada impuesto cuantificado, al céntimo
                    if term.provenance is not tb.Provenance.FUERA_DE_ALCANCE and term.amount_cents != by_tax[term.tax]:
                        add(TAX_MISMATCH, f"`{scenario.name}`/{term.tax.value}: declarado {term.amount_cents}, reevaluado {by_tax[term.tax]}")
                total = sum(by_tax.values())
                if total != declared:
                    add(TOTAL_MISMATCH, f"`{scenario.name}`: declarado {declared}, reevaluado {total}")
            evaluated.append(by_tax)
        base_by_tax, cand_by_tax = evaluated
        if base_by_tax is not None and cand_by_tax is not None:
            base, cand = sum(base_by_tax.values()), sum(cand_by_tax.values())
            if cert.declared_saving_cents != base - cand:
                add(SAVING_MISMATCH, f"ahorro declarado {cert.declared_saving_cents}, reevaluado {base - cand}")
            if not cand < base:
                add(NOT_IMPROVING, f"la carga total no baja: candidato {cand} >= baseline {base}")
    except (AttributeError, TypeError, ValueError) as exc:
        add(MALFORMED, f"certificado ilegible: {exc!r}")
        return result()
    if found:
        return result()
    # Sin códigos: ambos desgloses reevaluados existen. El delta sale solo de ellos, nunca del certificado.
    base_by_tax, cand_by_tax = evaluated
    delta = {t.value: cand_by_tax[t] - base_by_tax[t] for t in tb.Tax if t in base_by_tax and t in cand_by_tax}
    base, cand = sum(base_by_tax.values()), sum(cand_by_tax.values())
    return VerificationResult(True, (), (), VerifiedBreakdown(
        base, cand, base - cand, delta,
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
