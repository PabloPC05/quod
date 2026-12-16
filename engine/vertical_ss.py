"""Cotización a la Seguridad Social del hecho, calculada por los módulos de Catala.

La ruta no reimplementa la cotización: ejecuta `Ss_general_regime_contribution_base` (W4-SS-01) para
la base del art. 147 y los topes del art. 148, y `Ss_contribution_quota` (W4-SS-02) para la cuota del
art. 145 separada en aportación del empresario y del trabajador. Lo único que entra de fuera son los
**hechos** que la ley remite a la Ley de Presupuestos Generales del Estado de cada ejercicio —el tope
máximo, el salario mínimo y los tipos de cotización— y que no están en `sources/` (ADR 016 §1).

Tres decisiones que se ven en el código:

1. **Los tipos no se escriben aquí.** Llegan como una lista de contingencia y dos fracciones exactas
   en texto (`"0.236"`), con su procedencia declarada en `table_source`. Sin tabla no hay cuota: el
   resultado es `unavailable` con el motivo, nunca un cero.
2. **El régimen del hecho decide la cadena.** El Régimen General se calcula entero. El RETA no: el
   art. 308.1.c) define el rendimiento computable «incrementado en el importe de las cuotas», así que
   el rendimiento y la cuota son circulares y la cuota mensual del art. 308.1.b) la tiene que dar
   `ss_reta_contribution` (W4-SS-04), que sigue en esqueleto. Sin ella el RETA se publica
   `unavailable` con sus tickets, no con una estimación.
3. **La cotización no es un gasto deducible de la cuota.** La del trabajador ya está dentro del
   rendimiento neto del trabajo (art. 19.2.a LIRPF) y la del empresario es coste de la sociedad: por
   eso sale como flujo (`cotizacion_ss`, `counted_in_burden=False`) y no se suma otra vez.
"""

from __future__ import annotations

from dataclasses import dataclass

import vertical_catala as vc
import vertical_states as states
from vertical_facts import Case, ContingencyRateFacts, SocialSecurityFacts

LGSS = "lgss_2026"
BASE_MODULE = "Ss_general_regime_contribution_base"
QUOTA_MODULE = "Ss_contribution_quota"

CONTINGENCY_ENUM = "SsSocialSecurityContingency"
EXCLUSION_ENUM = "SsContributionBaseExclusion"

# Tickets que faltan para cerrar el RETA (docs/COVERAGE.md). Se citan en el término, no se estiman.
RETA_BLOCKERS = ("W4-SS-03", "W4-SS-04", "W4-SS-05")


@dataclass(frozen=True)
class SocialSecurity:
    """Cotización del hecho, con la base, las dos aportaciones y su evidencia."""

    regime: str
    state: states.State
    worker: str = ""
    company: str = ""
    exercise: int = 0
    monthly_base_cents: int | None = None
    monthly_computable_remuneration_cents: int | None = None
    monthly_employee_cents: int | None = None
    monthly_employer_cents: int | None = None
    annual_employee_cents: int | None = None
    annual_employer_cents: int | None = None
    annual_total_cents: int | None = None
    minimum_cap_applied: bool = False
    maximum_cap_applied: bool = False
    reason: str = ""
    blocked_by: tuple[str, ...] = ()
    evidence: tuple[states.Evidence, ...] = ()
    detail: str = ""

    @property
    def computed(self) -> bool:
        return self.state is states.State.DETERMINED

    def deductible_employment_expense_cents(self) -> int | None:
        """Art. 19.2.a LIRPF: la aportación del trabajador es gasto del rendimiento del trabajo.

        `None` cuando la cotización no está calculada: el gasto no se supone, y quien llama publica
        el hueco en vez de restar un cero.
        """
        return self.annual_employee_cents if self.computed else None

    def flows(self) -> tuple[states.Flow, ...]:
        """Caja de la cotización: aportación del trabajador y del empresario, por actor."""
        if not self.computed:
            return ()
        out: list[states.Flow] = []
        if self.annual_employee_cents and self.worker:
            out.append(
                states.Flow(
                    actor=self.worker,
                    exercise=self.exercise,
                    concept="cotizacion_ss",
                    amount_cents=self.annual_employee_cents,
                    counted_in_burden=False,
                    detail=(
                        "art. 19.2.a LIRPF: la aportación del trabajador ya está dentro del "
                        f"rendimiento neto del trabajo ({self.detail})"
                    ),
                )
            )
        if self.annual_employer_cents and self.company:
            out.append(
                states.Flow(
                    actor=self.company,
                    exercise=self.exercise,
                    concept="cotizacion_ss",
                    amount_cents=self.annual_employer_cents,
                    counted_in_burden=False,
                    detail=(
                        "art. 145.1 LGSS: aportación del empresario; es coste de la sociedad y no "
                        f"carga del socio ({self.detail})"
                    ),
                )
            )
        return tuple(out)

    def term(self, actor: str, exercise: int) -> states.Term:
        """El término de carga: nombra la cotización sin sumarla dos veces."""
        if self.state is states.State.NOT_APPLICABLE:
            return states.Term(
                tax="cotizaciones_ss",
                actor=actor,
                exercise=exercise,
                state=states.State.NOT_APPLICABLE,
                amount_cents=None,
                evidence=self.evidence,
                reason=self.reason,
                label="sin cotización en el perímetro del caso",
            )
        return states.Term(
            tax="cotizaciones_ss",
            actor=actor,
            exercise=exercise,
            state=states.State.UNAVAILABLE,
            amount_cents=None,
            evidence=self.evidence,
            reason=self.reason,
            blocked_by=self.blocked_by,
            label="cotización a la Seguridad Social (no se suma como término)",
        )

    def as_json(self) -> dict[str, object]:
        return {
            "regime": self.regime,
            "state": self.state.value,
            "monthly_base_cents": self.monthly_base_cents,
            "monthly_computable_remuneration_cents": self.monthly_computable_remuneration_cents,
            "monthly_employee_cents": self.monthly_employee_cents,
            "monthly_employer_cents": self.monthly_employer_cents,
            "annual_employee_cents": self.annual_employee_cents,
            "annual_employer_cents": self.annual_employer_cents,
            "annual_total_cents": self.annual_total_cents,
            "minimum_cap_applied": self.minimum_cap_applied,
            "maximum_cap_applied": self.maximum_cap_applied,
            "reason": self.reason,
            "blocked_by": list(self.blocked_by),
            "evidence": [item.as_json() for item in self.evidence],
            "detail": self.detail,
        }


# --------------------------------------------------------------------------- #
# Ejecución
# --------------------------------------------------------------------------- #


def assess(case: Case) -> SocialSecurity:
    """Cotización del hecho: la cadena del régimen que declara `case.social_security`."""
    facts = case.social_security
    if facts is None:
        return SocialSecurity(
            regime="",
            state=states.State.UNAVAILABLE,
            worker=case.person.id,
            company=case.company.id,
            exercise=case.exercise,
            reason=(
                "no constan los hechos de cotización (régimen, base y tabla de tipos): el gasto del "
                "art. 19.2.a LIRPF no se supone"
            ),
            blocked_by=("hechos",),
            evidence=(
                states.Evidence(
                    kind="hecho",
                    reference="case.social_security",
                    detail="los hechos no declaran régimen de cotización, base ni tipos",
                ),
            ),
        )
    if facts.regime == "ninguna":
        return SocialSecurity(
            regime="ninguna",
            state=states.State.NOT_APPLICABLE,
            worker=case.person.id,
            company=case.company.id,
            exercise=case.exercise,
            reason=(
                "los hechos declaran que el perímetro no tiene cotización a la Seguridad Social: "
                "no hay base ni tipo que aplicar, y no se publica un cero"
            ),
            evidence=(
                states.Evidence(
                    kind="hecho",
                    reference="case.social_security.regime",
                    detail="régimen declarado: ninguno",
                ),
            ),
        )
    if facts.regime == "reta":
        return _reta(case, facts)
    if facts.regime != "general":
        raise ValueError(
            f"régimen de cotización desconocido: {facts.regime!r} (general, reta o ninguna)"
        )
    return _general(case, facts)


def _money_or_none(cents: int | None):
    return None if cents is None else vc.money(cents)


def _rates(facts: SocialSecurityFacts) -> tuple[ContingencyRateFacts, ...]:
    """Normaliza la tabla declarada: `ContingencyRateFacts` o la tupla del contrato.

    El hecho se declara como `(etiqueta de contingencia, tipo del empresario, tipo del trabajador,
    entra en horas extraordinarias)`; los dos tipos van en texto para no pasar por `float`. Se
    aceptan las dos formas para que quien llama no tenga que importar una clase del motor.
    """
    out: list[ContingencyRateFacts] = []
    for item in facts.contingency_rates:
        if isinstance(item, ContingencyRateFacts):
            out.append(item)
            continue
        try:
            contingency, employer_rate, employee_rate, overtime = item
        except (TypeError, ValueError) as error:  # contrato roto: se dice, no se adivina
            raise ValueError(
                "contingency_rates: cada tipo se declara como (contingencia, tipo empresario, "
                f"tipo trabajador, entra en horas extra); llegó {item!r}"
            ) from error
        out.append(
            ContingencyRateFacts(
                contingency=str(contingency),
                employer_rate=str(employer_rate),
                employee_rate=str(employee_rate),
                applies_to_overtime_remuneration=bool(overtime),
            )
        )
    return tuple(out)


def _general(case: Case, facts: SocialSecurityFacts) -> SocialSecurity:
    """Régimen General: art. 148.3 con 19.2 (tope mínimo), 147 (base) y 145 (cuota)."""
    missing: list[str] = []
    if facts.entitled_monthly_remuneration_cents is None:
        missing.append("remuneración mensual a la que se tiene derecho (art. 147.1)")
    if facts.actually_received_monthly_remuneration_cents is None:
        missing.append("remuneración mensual efectivamente percibida (art. 147.1)")
    if facts.maximum_contribution_base_cents is None:
        missing.append("tope máximo de la base (art. 148.2, Ley de Presupuestos)")
    if facts.monthly_interprofessional_wage_cents is None and facts.minimum_base_from_budget_law_cents is None:
        missing.append(
            "salario mínimo interprofesional o tope mínimo de la Ley de Presupuestos (art. 148.3 con 19.2)"
        )
    if not facts.contingency_rates:
        missing.append("tipos de cotización por contingencia (art. 145.1)")
    if not facts.table_source.strip():
        missing.append(
            "procedencia de la tabla de bases y tipos: no consta en sources/ (ADR 016 §1) y sin ella "
            "la cuota no se publica"
        )
    if missing:
        return SocialSecurity(
            regime="general",
            state=states.State.UNAVAILABLE,
            worker=case.person.id,
            company=case.company.id,
            exercise=case.exercise,
            reason="sin cotización calculable: " + "; ".join(missing),
            blocked_by=("hechos",),
            evidence=(
                states.Evidence(
                    kind="hecho",
                    reference="case.social_security",
                    detail="faltan hechos de la cotización del art. 147-148 LGSS",
                ),
            ),
        )
    if facts.contributed_months < 0:
        raise ValueError("los meses cotizados no pueden ser negativos")

    base_module = vc.module(BASE_MODULE, LGSS)

    minimum = vc.run(
        BASE_MODULE,
        "SsGeneralRegimeMinimumContributionBase",
        LGSS,
        minimum_interprofessional_wage=vc.money(facts.monthly_interprofessional_wage_cents or 0),
        minimum_base_fixed_by_the_budget_law=vc.option(
            _money_or_none(facts.minimum_base_from_budget_law_cents)
        ),
    )
    minimum_run = vc.reading(
        BASE_MODULE,
        "SsGeneralRegimeMinimumContributionBase",
        minimum,
        "minimum_contribution_base",
    )

    excluded = vc.array(
        [
            base_module.SsExcludedRemuneration(
                amount=vc.money(cents),
                exclusion_reason=vc.enum(base_module.SsContributionBaseExclusion, label),
            )
            for cents, label in facts.excluded_remunerations_cents
        ]
    )
    remuneration = vc.run(
        BASE_MODULE,
        "SsGeneralRegimeComputableRemuneration",
        LGSS,
        entitled_monthly_remuneration=vc.money(facts.entitled_monthly_remuneration_cents or 0),
        actually_received_monthly_remuneration=vc.money(
            facts.actually_received_monthly_remuneration_cents or 0
        ),
        non_monthly_remunerations=vc.array(
            [vc.money(cents) for cents in facts.non_monthly_remunerations_cents]
        ),
        excluded_remunerations=excluded,
    )
    computable_run = vc.reading(
        BASE_MODULE,
        "SsGeneralRegimeComputableRemuneration",
        remuneration,
        "monthly_computable_remuneration",
    )
    overtime_run = vc.reading(
        BASE_MODULE, "SsGeneralRegimeComputableRemuneration", remuneration, "overtime_remuneration"
    )

    base = vc.run(
        BASE_MODULE,
        "SsGeneralRegimeContributionBase",
        LGSS,
        monthly_computable_remuneration=remuneration.monthly_computable_remuneration,
        minimum_contribution_base=minimum.minimum_contribution_base,
        maximum_contribution_base=vc.money(facts.maximum_contribution_base_cents or 0),
    )
    base_run = vc.reading(
        BASE_MODULE, "SsGeneralRegimeContributionBase", base, "contribution_base"
    )

    quota_module = vc.module(QUOTA_MODULE, LGSS)
    rates = vc.array(
        [
            quota_module.SsContingencyRate(
                contingency=vc.enum(quota_module.SsSocialSecurityContingency, rate.contingency),
                employer_rate=vc.decimal(rate.employer_rate),
                employee_rate=vc.decimal(rate.employee_rate),
                applies_to_overtime_remuneration=vc.boolean(
                    rate.applies_to_overtime_remuneration
                ),
            )
            for rate in _rates(facts)
        ]
    )
    quota = vc.run(
        QUOTA_MODULE,
        "SsGeneralRegimeContributionQuota",
        LGSS,
        contribution_base=base.contribution_base,
        overtime_remuneration=remuneration.overtime_remuneration,
        contingency_rates=rates,
    )
    employer_run = vc.reading(
        QUOTA_MODULE, "SsGeneralRegimeContributionQuota", quota, "employer_contribution"
    )
    employee_run = vc.reading(
        QUOTA_MODULE, "SsGeneralRegimeContributionQuota", quota, "employee_contribution"
    )
    total_run = vc.reading(
        QUOTA_MODULE, "SsGeneralRegimeContributionQuota", quota, "total_contribution"
    )

    months = facts.contributed_months
    employee_month = int(employee_run.value or 0)
    employer_month = int(employer_run.value or 0)
    total_month = int(total_run.value or 0)
    official = "oficial" if facts.table_is_official else "NO oficial"
    detail = (
        f"base del art. 148 de {int(base_run.value or 0) / 100:.2f} con la tabla declarada "
        f"({official}): {facts.table_source}"
    )
    return SocialSecurity(
        regime="general",
        state=states.State.DETERMINED,
        worker=case.person.id,
        company=case.company.id,
        exercise=case.exercise,
        monthly_base_cents=int(base_run.value or 0),
        monthly_computable_remuneration_cents=int(computable_run.value or 0),
        monthly_employee_cents=employee_month,
        monthly_employer_cents=employer_month,
        annual_employee_cents=employee_month * months,
        annual_employer_cents=employer_month * months,
        annual_total_cents=total_month * months,
        minimum_cap_applied=bool(base.minimum_cap_applied.value),
        maximum_cap_applied=bool(base.maximum_cap_applied.value),
        reason=(
            "la cotización del hecho está calculada por W4-SS-01 y W4-SS-02 y ya está dentro del "
            "rendimiento neto del trabajo (art. 19.2.a LIRPF) y del coste de la sociedad: se publica "
            "como flujo y no se suma otra vez. La cuota marginal de una revisión de la base (G-05) "
            "sigue sin calcularse, así que no se suma un total con esta partida"
        ),
        evidence=(
            employee_run.evidence("art. 145.1: aportación del trabajador (gasto del art. 19.2.a)"),
            employer_run.evidence("art. 145.1: aportación del empresario (coste de la sociedad)"),
            base_run.evidence("art. 148.1 a 148.3: base acotada entre sus dos topes"),
            minimum_run.evidence("art. 148.3 con art. 19.2: tope mínimo de la base"),
            computable_run.evidence("art. 147.1 y 147.2: remuneración computable del mes"),
        ),
        detail=detail,
    )


def _reta(case: Case, facts: SocialSecurityFacts) -> SocialSecurity:
    """RETA: el rendimiento computable y la cuota son circulares y la cuota no tiene módulo."""
    monthly = (
        f" El rendimiento neto mensual medio declarado es "
        f"{facts.monthly_average_net_income_cents / 100:.2f}, pero el art. 308.1.c) lo define "
        "incrementado en las cuotas de la Seguridad Social y esas cuotas son el resultado."
        if facts.monthly_average_net_income_cents is not None
        else ""
    )
    return SocialSecurity(
        regime="reta",
        state=states.State.UNAVAILABLE,
        worker=case.person.id,
        company=case.company.id,
        exercise=case.exercise,
        reason=(
            "art. 308.1 LGSS: la base elegida y la cuota mensual del RETA las publica "
            "`ss_reta_contribution` (W4-SS-04), que sigue en esqueleto, y la regularización anual, "
            "`ss_reta_annual_regularisation` (W4-SS-05); el rendimiento computable del art. 308.1.c) "
            "exige esas mismas cuotas, así que la cotización no se publica y no se pone un cero."
            + monthly
        ),
        blocked_by=RETA_BLOCKERS,
        evidence=(
            states.Evidence(
                kind="cobertura",
                reference="docs/COVERAGE.md: W4-SS-04 y W4-SS-05",
                detail=(
                    "los módulos del RETA están en esqueleto (solo `catala-metadata`): no hay scope "
                    "que ejecutar"
                ),
            ),
        ),
    )
