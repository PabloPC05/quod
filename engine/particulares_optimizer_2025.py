"""Optimizador de producción para la ruta IRPF 2025 validada de particulares.

La evaluación ejecuta únicamente scopes de los once módulos IRPF 2025 que la matriz
``docs/COVERAGE.md`` acredita como ``validado_aeat`` (11/11 de la cadena Renta WEB Open).
Los hechos no incluidos en esos scopes se mantienen fuera del alcance.
"""

from __future__ import annotations

from datetime import date
from typing import Any, Mapping

import aeat_evidence_registry as registry
import levers as lv
import solver
import total_burden as tb
import trust_budget as trust
import vertical_catala as vc
import vertical_irpf_2025 as v25

LIRPF = "lirpf_2025"
CCAA = "ccaa_2025"
VALIDATED_MODULES = (
    "Employment_net_2025", "Minimo_personal_2025", "Tax_bases_integration_2025",
    "Tax_base_reductions_2025", "Joint_filing_2025", "State_gross_tax_2025",
    "State_deductions_2025", "Galicia_scale_2025", "Galicia_minimum_2025",
    "Madrid_scale_2025", "Madrid_minimum_2025",
)
REGIONS = {
    "GA": ("Galicia_scale_2025", "GaliciaGeneralScale2025", "Galicia_minimum_2025", "GaliciaTaxpayerAllowance2025"),
    "MD": ("Madrid_scale_2025", "MadridGeneralScale2025", "Madrid_minimum_2025", "MadridTaxpayerPersonalAllowance2025"),
}


def _selected_backend(backend: str):
    if backend == "python":
        return vc
    if backend == "c":
        import bridge

        return bridge
    raise ValueError("backend debe ser 'c' o 'python'")


def _money_cents(value: Any) -> int:
    # ``vertical_catala.money`` and ``bridge.money`` take and return integer céntimos.
    return int(getattr(value, "value", value))


def _cases_for(module: str, scope: str, golden_registry: registry.GoldenRegistry) -> tuple[str, ...]:
    refs = tuple(case.ref for case in golden_registry.cases if case.ref.startswith("rwo_2025_")
                 if any(verdict.ok for verdict in golden_registry.verify((case.ref,), module=module, scope=scope)))
    if not refs:
        raise ValueError(f"no hay golden oficial ejecutable de tests/golden_aeat/ para {module}.{scope}")
    return refs


def _sources(region: str, *, full_chain: bool = False) -> tuple[tb.CatalaSource, tb.CatalaSource]:
    golden_registry = registry.default_registry()
    scale, scale_scope, minimum, minimum_scope = REGIONS[region]
    # Las cuotas se forman con scopes validados; cada término cita un scope de salida contrastado.
    state_module, state_scope = (
        ("State_deductions_2025", "StateNetTaxLiability2025") if full_chain
        else ("State_gross_tax_2025", "StateGrossTax2025")
    )
    regional_module, regional_scope = (
        ("Minimo_personal_2025", "TaxpayerPersonalAllowance2025") if full_chain else (scale, scale_scope)
    )
    return (
        tb.CatalaSource(state_module, state_scope, "state_gross_tax", trust.VALIDATED_STATE,
                        _cases_for(state_module, state_scope, golden_registry)),
        tb.CatalaSource(regional_module, regional_scope, "regional_general_gross_tax", trust.VALIDATED_STATE,
                        _cases_for(regional_module, regional_scope, golden_registry)),
    )


def _objective_model(region: str, *, full_chain: bool = False) -> solver.ObjectiveModel:
    state, regional = _sources(region, full_chain=full_chain)
    terms = [
        tb.ObjectiveTerm(tb.Tax.IRPF_ESTATAL, tb.Provenance.CATALA, 0, catala=state),
        tb.ObjectiveTerm(tb.Tax.IRPF_AUTONOMICO, tb.Provenance.CATALA, 0, catala=regional),
    ]
    for tax in tb.Tax:
        if tax not in (tb.Tax.IRPF_ESTATAL, tb.Tax.IRPF_AUTONOMICO):
            terms.append(tb.ObjectiveTerm(tax, tb.Provenance.FUERA_DE_ALCANCE, None,
                                          out_of_scope_reason="fuera de la ruta IRPF 2025 validada"))
    return solver.ObjectiveModel(tuple(terms))


def evaluate_irpf_2025_validated(case: Any, *, backend: str = "c") -> Mapping[tb.Tax, int]:
    """Evalúa las cuotas íntegras estatal y autonómica con módulos Catala IRPF 2025 validados.

    Acepta una captura Renta WEB Open registrada o los hechos normalizados que acepta
    ``vertical_irpf_2025``. No ejecuta módulos de mínimos estatales ni de deducciones.
    """
    chosen = _selected_backend(backend)
    data = v25._inputs(case)
    region = str(data["region"]).strip().upper()
    if region not in REGIONS:
        raise ValueError(f"territorio IRPF 2025 no soportado: {region!r}")
    birth: date = data["birth_date"]
    accrual: date = data.get("accrual_date", date(2025, 12, 31))
    money = chosen.money
    zero = money(0)
    enum = lambda module, cls, label: chosen.enum(getattr(chosen.module(module, LIRPF), cls), label)
    try:
        expenses = chosen.run(
            "Employment_net_2025", "DeductibleEmploymentExpenses2025", LIRPF,
            gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
            social_security_contributions=money(data["social_security_cents"]), passive_rights_deductions=zero,
            orphan_school_contributions=zero, union_fees=zero, professional_college_fees=zero,
            legal_defence_expenses=zero, disability_level=enum("Fiscal_types", "DisabilityLevel", "None"),
            active_worker=chosen.boolean(data["gross_employment_cents"] > 0),
            requires_assistance_or_reduced_mobility=chosen.boolean(False),
            unemployed_registered_at_employment_office=chosen.boolean(False),
            relocation_requires_change_of_residence=chosen.boolean(False), relocation_period_offset=chosen.option(None),
        )
        employment_reduction = chosen.run(
            "Employment_net_2025", "EmploymentIncomeReduction2025", LIRPF,
            gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
            expenses_excluding_other_expenses=expenses.expenses_excluding_other_expenses,
            non_employment_income_excluding_exempt=money(data["savings_income_cents"]),
        )
        employment = chosen.run(
            "Employment_net_2025", "NetEmploymentIncome2025", LIRPF,
            gross_employment_income=money(data["gross_employment_cents"]), irregular_work_reduction=zero,
            deductible_employment_expenses=expenses.deductible_employment_expenses,
            employment_income_reduction=employment_reduction.employment_income_reduction,
        )
        general = chosen.run(
            "Tax_bases_integration_2025", "GeneralTaxBase2025", LIRPF,
            net_employment_income=employment.net_employment_income, net_real_estate_income=zero,
            net_general_movable_capital_income=zero, business_net_income_after_reductions=zero,
            imputed_real_estate_income=zero, cfc_imputed_income=zero, image_rights_imputed_income=zero,
            tax_haven_iic_imputed_income=zero, corporate_transparency_imputed_income=zero,
            excess_related_party_income=zero, general_capital_gain_or_loss=zero,
            pending_capital_losses_from_prior_years=zero,
        )
        savings = chosen.run(
            "Tax_bases_integration_2025", "SavingsTaxBase2025", LIRPF,
            net_movable_capital_income=money(data["savings_income_cents"]), excess_related_party_income=zero,
            savings_capital_gain_or_loss=zero, pending_movable_capital_income_loss_from_prior_years=zero,
            pending_savings_capital_loss_from_prior_years=zero,
        )
        filing_mode = enum("Fiscal_types", "FilingMode", data["filing_mode"])
        family = enum("Joint_filing_2025", "FamilyUnitModality2025", data["family_unit_modality"])
        lives_with_parent = chosen.boolean(data["lives_with_parent_of_a_member_child"])
        joint = chosen.run(
            "Joint_filing_2025", "JointFilingReduction2025", LIRPF,
            filing_mode=filing_mode, family_unit_modality=family, general_tax_base=general.general_tax_base,
            savings_tax_base=savings.savings_tax_base, lives_with_parent_of_a_member_child=lives_with_parent,
        )
        taxable = chosen.run(
            "Tax_base_reductions_2025", "TaxableBases2025", LIRPF,
            general_tax_base=general.general_tax_base, savings_tax_base=savings.savings_tax_base,
            filing_mode=filing_mode,
            family_unit_modality=enum("Joint_filing", "FamilyUnitModality", data["family_unit_modality"]),
            lives_with_parent_of_a_member_child=lives_with_parent,
            prevision_social_reduction=money(data["pension_reduction_cents"]), disability_plan_reduction=zero,
            protected_patrimony_reduction=zero, compensatory_pension_and_alimony_reduction=zero,
            professional_athletes_mutuality_reduction=zero,
        )
        scale, scale_scope, minimum, minimum_scope = REGIONS[region]
        regional_minimum = chosen.run(
            minimum, minimum_scope, CCAA,
            taxpayer_birth_date=chosen.date(birth.year, birth.month, birth.day),
            accrual_date=chosen.date(accrual.year, accrual.month, accrual.day),
        )
        state_minimum = chosen.run(
            "Minimo_personal_2025", "TaxpayerPersonalAllowance2025", LIRPF,
            taxpayer_birth_date=chosen.date(birth.year, birth.month, birth.day),
            accrual_date=chosen.date(accrual.year, accrual.month, accrual.day),
        )
        state_allowance = state_minimum.taxpayer_personal_allowance
        regional_allowance = regional_minimum.regional_taxpayer_personal_allowance
        state_gross = chosen.run(
            "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
            general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
            state_personal_and_family_allowance=state_allowance, food_annuities_to_children=zero,
            children_entitled_to_descendants_allowance=chosen.boolean(False),
        )
        state_net = chosen.run(
            "State_deductions_2025", "StateNetTaxLiability2025", LIRPF,
            state_gross_tax=state_gross.state_gross_tax,
            article_68_1_deduction=zero,
            article_68_2_to_68_5_deductions=zero,
        )
        regional_split = chosen.run(
            "State_gross_tax_2025", "StateGrossTax2025", LIRPF,
            general_taxable_base=taxable.general_taxable_base, savings_taxable_base=taxable.savings_taxable_base,
            state_personal_and_family_allowance=regional_allowance, food_annuities_to_children=zero,
            children_entitled_to_descendants_allowance=chosen.boolean(False),
        )
        regional_gross = chosen.run(
            scale, scale_scope, CCAA, general_taxable_base=taxable.general_taxable_base,
            minimum_in_general_base=regional_split.minimum_in_general_base,
        )
        return {
            tb.Tax.IRPF_ESTATAL: _money_cents(state_net.state_net_tax_liability),
            tb.Tax.IRPF_AUTONOMICO: _money_cents(regional_gross.regional_general_gross_tax)
            + _money_cents(state_gross.savings_base_gross_tax),
        }
    finally:
        if backend == "c" and hasattr(chosen, "free"):
            chosen.free()


def _lever_specs(case: Any, levers: Any) -> tuple[lv.LeverSpec, ...]:
    data = v25._inputs(case)
    net = int(data["gross_employment_cents"]) - int(data["social_security_cents"]) - 20_000
    out = []
    for name in levers:
        if name == "pension_plan_contribution":
            out.append(lv.pension_plan_contribution(net_work_and_activity_income_cents=max(0, net)))
        elif name == "joint_filing":
            out.append(lv.joint_filing())
        else:
            raise ValueError(f"palanca IRPF 2025 no soportada: {name!r}")
    return tuple(out)


def _evaluate_for(case: Any, backend: str, names: tuple[str, ...]):
    base = v25._inputs(case)

    def evaluate(assignment: Mapping[str, int]) -> Mapping[tb.Tax, int]:
        current = dict(base)
        if assignment.get("pension_plan_contribution", 0):
            current["pension_reduction_cents"] += assignment["pension_plan_contribution"]
        if "joint_filing" in names:
            if assignment.get("joint_filing", 0):
                current["filing_mode"] = "Joint"
                current["family_unit_modality"] = "SpousesModality"
            else:
                current["filing_mode"] = "Individual"
                current["family_unit_modality"] = "NotInFamilyUnit"
        return evaluate_irpf_2025_validated(current, backend=backend)

    return evaluate


def _solve(case: Any, *, levers: Any, backend: str, full_chain: bool):
    data = v25._inputs(case)
    region = str(data["region"]).strip().upper()
    if region not in REGIONS:
        raise ValueError(f"territorio IRPF 2025 no soportado: {region!r}")
    names = tuple(levers)
    specs = _lever_specs(data, names)
    model = _objective_model(region, full_chain=full_chain)
    evaluate = _evaluate_for(data, backend, names)
    return solver.solve_in_production(
        model, evaluate, specs,
        available_liquidity_cents=int(data.get("available_liquidity_cents", 150_000)),
    )


def optimize_irpf_2025_in_production(case: Any, levers=("pension_plan_contribution",), *, backend: str = "c"):
    """Busca y certifica una mejora con matriz y ``GoldenRegistry`` reales del repositorio."""
    return _solve(case, levers=levers, backend=backend, full_chain=False)


def optimize_irpf_2025_full_chain_in_production(case: Any, levers=("pension_plan_contribution",), *, backend: str = "c"):
    """Ejecuta y certifica la cadena completa 11/11 (incluidos mínimos y deducciones estatales validados)."""
    return _solve(case, levers=levers, backend=backend, full_chain=True)
