> Module Test_ss_reta_2026_oracle

> Using Ss_reta_contribution

> Using Ss_reta_annual_regularisation

> Using Ss_reta_reduced_quota

> Using Ss_contribution_quota

# Oracle independiente calculada desde LGSS arts. 308.1 y LETA art. 38 ter.
# Los importes de tramos, tipos, SMI y cuota de 2026 son entradas remitidas a otras normas
# o a la Ley de Presupuestos; los valores de estos casos son datos de escenario, no cifras
# atribuidas a la ley de 2026.

```catala
#[test]
declaration scope Test_RetaOracle_NegativeIncomeUsesReducedTable:
  output res content SsRetaContributionBracket

scope Test_RetaOracle_NegativeIncomeUsesReducedTable:
  definition res equals
    output of SsRetaContributionBracket with {
      -- monthly_average_net_income: -$0.01
      -- general_table_brackets: [{
        bracket_floor: $1,000.00
        bracket_ceiling: Absent
        minimum_contribution_base: $1,000.00
        maximum_contribution_base: $2,000.00
      }]
      -- reduced_table_brackets: [{
        bracket_floor: -$1,000.00
        bracket_ceiling: $999.99
        minimum_contribution_base: $500.00
        maximum_contribution_base: $999.99
      }]
      -- general_regime_minimum_contribution_base: $1,000.00
    }
  assertion (res.reduced_table_applies = true)
  assertion (res.applicable_bracket.minimum_contribution_base = $500.00)

#[test]
declaration scope Test_RetaOracle_BracketBoundaryAtGeneralMinimum:
  output res content SsRetaContributionBracket

scope Test_RetaOracle_BracketBoundaryAtGeneralMinimum:
  definition res equals
    output of SsRetaContributionBracket with {
      -- monthly_average_net_income: $1,000.00
      -- general_table_brackets: [{
        bracket_floor: $1,000.00
        bracket_ceiling: Absent
        minimum_contribution_base: $1,000.00
        maximum_contribution_base: $2,000.00
      }]
      -- reduced_table_brackets: [{
        bracket_floor: -$1,000.00
        bracket_ceiling: $999.99
        minimum_contribution_base: $500.00
        maximum_contribution_base: $999.99
      }]
      -- general_regime_minimum_contribution_base: $1,000.00
    }
  assertion (res.reduced_table_applies = false)
  assertion (res.applicable_bracket.minimum_contribution_base = $1,000.00)

#[test]
declaration scope Test_RetaOracle_ChosenBaseBelowMinimum:
  output res content SsRetaContributionBase

scope Test_RetaOracle_ChosenBaseBelowMinimum:
  definition res equals
    output of SsRetaContributionBase with {
      -- chosen_contribution_base: $499.99
      -- applicable_bracket: {
        bracket_floor: $0.00
        bracket_ceiling: Absent
        minimum_contribution_base: $500.00
        maximum_contribution_base: $1,500.00
      }
      -- general_regime_group_7_minimum_base: $700.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- autonomous_worker_under_article_305_2_b_e_or_k: false
      -- days_registered_in_special_regime: 0
      -- ex_officio_registration: false
    }
  assertion (res.contribution_base = $500.00)

#[test]
declaration scope Test_RetaOracle_ChosenBaseAtMinimum:
  output res content SsRetaContributionBase

scope Test_RetaOracle_ChosenBaseAtMinimum:
  definition res equals
    output of SsRetaContributionBase with {
      -- chosen_contribution_base: $500.00
      -- applicable_bracket: {
        bracket_floor: $0.00
        bracket_ceiling: Absent
        minimum_contribution_base: $500.00
        maximum_contribution_base: $1,500.00
      }
      -- general_regime_group_7_minimum_base: $700.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- autonomous_worker_under_article_305_2_b_e_or_k: false
      -- days_registered_in_special_regime: 0
      -- ex_officio_registration: false
    }
  assertion (res.contribution_base = $500.00)

#[test]
declaration scope Test_RetaOracle_ChosenBaseAtMaximum:
  output res content SsRetaContributionBase

scope Test_RetaOracle_ChosenBaseAtMaximum:
  definition res equals
    output of SsRetaContributionBase with {
      -- chosen_contribution_base: $1,500.00
      -- applicable_bracket: {
        bracket_floor: $0.00
        bracket_ceiling: Absent
        minimum_contribution_base: $500.00
        maximum_contribution_base: $1,500.00
      }
      -- general_regime_group_7_minimum_base: $700.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- autonomous_worker_under_article_305_2_b_e_or_k: false
      -- days_registered_in_special_regime: 0
      -- ex_officio_registration: false
    }
  assertion (res.contribution_base = $1,500.00)

#[test]
declaration scope Test_RetaOracle_ChosenBaseAboveMaximum:
  output res content SsRetaContributionBase

scope Test_RetaOracle_ChosenBaseAboveMaximum:
  definition res equals
    output of SsRetaContributionBase with {
      -- chosen_contribution_base: $1,500.01
      -- applicable_bracket: {
        bracket_floor: $0.00
        bracket_ceiling: Absent
        minimum_contribution_base: $500.00
        maximum_contribution_base: $1,500.00
      }
      -- general_regime_group_7_minimum_base: $700.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- autonomous_worker_under_article_305_2_b_e_or_k: false
      -- days_registered_in_special_regime: 0
      -- ex_officio_registration: false
    }
  assertion (res.contribution_base = $1,500.00)

# Los tipos concretos se aportan como datos externos. MEI no figura en la interfaz congelada
# SsSocialSecurityContingency/SsContingencyRate, así que no se le asigna una tasa ni se disfraza
# de otra contingencia en estos casos.
#[test]
declaration scope Test_RetaOracle_MonthlyQuotaSingleRounding:
  output res content SsRetaMonthlyQuota

scope Test_RetaOracle_MonthlyQuotaSingleRounding:
  definition res equals
    output of SsRetaMonthlyQuota with {
      -- contribution_base: $1,234.56
      -- contingency_rates: [
        { contingency: CommonContingencies; employer_rate: 0.0; employee_rate: 0.283; applies_to_overtime_remuneration: false },
        { contingency: ProfessionalContingencies; employer_rate: 0.0; employee_rate: 0.013; applies_to_overtime_remuneration: false },
        { contingency: CessationOfActivity; employer_rate: 0.0; employee_rate: 0.009; applies_to_overtime_remuneration: false },
        { contingency: VocationalTraining; employer_rate: 0.0; employee_rate: 0.001; applies_to_overtime_remuneration: false }
      ]
    }
  assertion (res.monthly_quota_by_contingency = [$349.38, $16.05, $11.11, $1.23])
  assertion (res.monthly_quota = $377.77)

#[test]
declaration scope Test_RetaOracle_DefinitiveBaseBelowBracketMinimum:
  output res content SsRetaDefinitiveContributionBase

scope Test_RetaOracle_DefinitiveBaseBelowBracketMinimum:
  definition res equals
    output of SsRetaDefinitiveContributionBase with {
      -- annual_net_computable_income: $3,000.00
      -- months_of_the_regularised_period: 12
      -- applicable_bracket: { bracket_floor: $0.00; bracket_ceiling: Absent; minimum_contribution_base: $500.00; maximum_contribution_base: $1,500.00 }
      -- income_tax_return_filed_with_declared_income: true
      -- general_regime_group_7_minimum_base: $700.00
    }
  assertion (res.definitive_contribution_base = $500.00)

#[test]
declaration scope Test_RetaOracle_DefinitiveBaseWithinBracket:
  output res content SsRetaDefinitiveContributionBase

scope Test_RetaOracle_DefinitiveBaseWithinBracket:
  definition res equals
    output of SsRetaDefinitiveContributionBase with {
      -- annual_net_computable_income: $12,000.00
      -- months_of_the_regularised_period: 12
      -- applicable_bracket: { bracket_floor: $0.00; bracket_ceiling: Absent; minimum_contribution_base: $500.00; maximum_contribution_base: $1,500.00 }
      -- income_tax_return_filed_with_declared_income: true
      -- general_regime_group_7_minimum_base: $700.00
    }
  assertion (res.definitive_contribution_base = $1,000.00)

#[test]
declaration scope Test_RetaOracle_DefinitiveBaseAboveBracketMaximum:
  output res content SsRetaDefinitiveContributionBase

scope Test_RetaOracle_DefinitiveBaseAboveBracketMaximum:
  definition res equals
    output of SsRetaDefinitiveContributionBase with {
      -- annual_net_computable_income: $24,000.00
      -- months_of_the_regularised_period: 12
      -- applicable_bracket: { bracket_floor: $0.00; bracket_ceiling: Absent; minimum_contribution_base: $500.00; maximum_contribution_base: $1,500.00 }
      -- income_tax_return_filed_with_declared_income: true
      -- general_regime_group_7_minimum_base: $700.00
    }
  assertion (res.definitive_contribution_base = $1,500.00)

#[test]
declaration scope Test_RetaOracle_NegativeAnnualIncomeKeepsMinimumBase:
  output res content SsRetaDefinitiveContributionBase

scope Test_RetaOracle_NegativeAnnualIncomeKeepsMinimumBase:
  definition res equals
    output of SsRetaDefinitiveContributionBase with {
      -- annual_net_computable_income: -$0.01
      -- months_of_the_regularised_period: 12
      -- applicable_bracket: { bracket_floor: -$1,000.00; bracket_ceiling: Absent; minimum_contribution_base: $500.00; maximum_contribution_base: $1,500.00 }
      -- income_tax_return_filed_with_declared_income: true
      -- general_regime_group_7_minimum_base: $700.00
    }
  assertion (res.definitive_contribution_base = $500.00)

# Frontera 0 de regularisation_difference: -$0.01, $0.00 y +$0.01.
#[test]
declaration scope Test_RetaOracle_RegularisationDifferenceBelowZero:
  output res content SsRetaAnnualRegularisation

scope Test_RetaOracle_RegularisationDifferenceBelowZero:
  definition res equals
    output of SsRetaAnnualRegularisation with {
      -- provisional_contribution_base: $1,000.00
      -- provisional_quota: $100.01
      -- definitive_contribution_base: $1,000.00
      -- contingency_rates: [{ contingency: CommonContingencies; employer_rate: 0.0; employee_rate: 0.1; applies_to_overtime_remuneration: false }]
      -- months_of_the_regularised_period: 1
      -- provisional_quota_paid_in_the_voluntary_period: true
    }
  assertion (res.regularisation_difference = -$0.01)
  assertion (res.amount_due = $0.00)
  assertion (res.refund_due = $0.01)

#[test]
declaration scope Test_RetaOracle_RegularisationDifferenceAtZero:
  output res content SsRetaAnnualRegularisation

scope Test_RetaOracle_RegularisationDifferenceAtZero:
  definition res equals
    output of SsRetaAnnualRegularisation with {
      -- provisional_contribution_base: $1,000.00
      -- provisional_quota: $100.00
      -- definitive_contribution_base: $1,000.00
      -- contingency_rates: [{ contingency: CommonContingencies; employer_rate: 0.0; employee_rate: 0.1; applies_to_overtime_remuneration: false }]
      -- months_of_the_regularised_period: 1
      -- provisional_quota_paid_in_the_voluntary_period: true
    }
  assertion (res.regularisation_difference = $0.00)
  assertion (res.amount_due = $0.00)
  assertion (res.refund_due = $0.00)

#[test]
declaration scope Test_RetaOracle_RegularisationDifferenceAboveZero:
  output res content SsRetaAnnualRegularisation

scope Test_RetaOracle_RegularisationDifferenceAboveZero:
  definition res equals
    output of SsRetaAnnualRegularisation with {
      -- provisional_contribution_base: $1,000.00
      -- provisional_quota: $99.99
      -- definitive_contribution_base: $1,000.00
      -- contingency_rates: [{ contingency: CommonContingencies; employer_rate: 0.0; employee_rate: 0.1; applies_to_overtime_remuneration: false }]
      -- months_of_the_regularised_period: 1
      -- provisional_quota_paid_in_the_voluntary_period: true
    }
  assertion (res.regularisation_difference = $0.01)
  assertion (res.amount_due = $0.01)
  assertion (res.refund_due = $0.00)

# La interfaz no recibe el tramo, según ADR 068 §2. El scope calcula diferencia, pero no puede
# comprobar por sí solo si la base definitiva está dentro del tramo correspondiente.
#[test]
declaration scope Test_RetaOracle_RegularisationUsesDefinitiveBase:
  output res content SsRetaAnnualRegularisation

scope Test_RetaOracle_RegularisationUsesDefinitiveBase:
  definition res equals
    output of SsRetaAnnualRegularisation with {
      -- provisional_contribution_base: $800.00
      -- provisional_quota: $80.00
      -- definitive_contribution_base: $1,000.00
      -- contingency_rates: [{ contingency: CommonContingencies; employer_rate: 0.0; employee_rate: 0.1; applies_to_overtime_remuneration: false }]
      -- months_of_the_regularised_period: 2
      -- provisional_quota_paid_in_the_voluntary_period: true
    }
  assertion (res.regularisation_difference = $40.00)
  assertion (res.amount_due = $40.00)

#[test]
declaration scope Test_RetaOracle_ReducedQuotaFirstPeriod:
  output res content SsRetaReducedQuota

scope Test_RetaOracle_ReducedQuotaFirstPeriod:
  definition res equals
    output of SsRetaReducedQuota with {
      -- registration_effective_date: 2026-01-01
      -- reference_date: 2026-12-01
      -- reduced_quota_applies: true
      -- severe_disability_gender_violence_or_terrorism_victim: false
      -- annual_net_computable_income: $20,000.00
      -- annual_minimum_interprofessional_wage: $14,000.00
      -- prior_natural_year_income_below_interprofessional_wage: false
      -- second_period_spans_two_natural_years: false
      -- monthly_reduced_quota: $80.00
      -- monthly_reduced_quota_from_twenty_fifth_month: $160.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- months_of_the_second_period_affected_by_reduction: 0
    }
  assertion (res.monthly_quota = $80.00)
  assertion (res.regularisation_applies = false)
  assertion (res.contribution_base_for_benefits = $1,000.00)

#[test]
declaration scope Test_RetaOracle_SecondPeriodIncomeBelowSMI:
  output res content SsRetaReducedQuota

scope Test_RetaOracle_SecondPeriodIncomeBelowSMI:
  definition res equals
    output of SsRetaReducedQuota with {
      -- registration_effective_date: 2025-01-01
      -- reference_date: 2026-01-01
      -- reduced_quota_applies: true
      -- severe_disability_gender_violence_or_terrorism_victim: false
      -- annual_net_computable_income: $13,999.99
      -- annual_minimum_interprofessional_wage: $14,000.00
      -- prior_natural_year_income_below_interprofessional_wage: false
      -- second_period_spans_two_natural_years: false
      -- monthly_reduced_quota: $80.00
      -- monthly_reduced_quota_from_twenty_fifth_month: $160.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- months_of_the_second_period_affected_by_reduction: 1
    }
  assertion (res.monthly_quota = $80.00)
  assertion (res.regularisation_applies = false)

#[test]
declaration scope Test_RetaOracle_SecondPeriodIncomeAtSMI:
  output res content SsRetaReducedQuota

scope Test_RetaOracle_SecondPeriodIncomeAtSMI:
  definition res equals
    output of SsRetaReducedQuota with {
      -- registration_effective_date: 2025-01-01
      -- reference_date: 2026-01-01
      -- reduced_quota_applies: true
      -- severe_disability_gender_violence_or_terrorism_victim: false
      -- annual_net_computable_income: $14,000.00
      -- annual_minimum_interprofessional_wage: $14,000.00
      -- prior_natural_year_income_below_interprofessional_wage: false
      -- second_period_spans_two_natural_years: false
      -- monthly_reduced_quota: $80.00
      -- monthly_reduced_quota_from_twenty_fifth_month: $160.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- months_of_the_second_period_affected_by_reduction: 1
    }
  assertion (res.monthly_quota = $80.00)
  assertion (res.regularisation_applies = false)

#[test]
declaration scope Test_RetaOracle_SecondPeriodIncomeAboveSMI:
  output res content SsRetaReducedQuota

scope Test_RetaOracle_SecondPeriodIncomeAboveSMI:
  definition res equals
    output of SsRetaReducedQuota with {
      -- registration_effective_date: 2025-01-01
      -- reference_date: 2026-01-01
      -- reduced_quota_applies: true
      -- severe_disability_gender_violence_or_terrorism_victim: false
      -- annual_net_computable_income: $14,000.01
      -- annual_minimum_interprofessional_wage: $14,000.00
      -- prior_natural_year_income_below_interprofessional_wage: false
      -- second_period_spans_two_natural_years: false
      -- monthly_reduced_quota: $80.00
      -- monthly_reduced_quota_from_twenty_fifth_month: $160.00
      -- first_general_table_bracket_minimum_base: $1,000.00
      -- months_of_the_second_period_affected_by_reduction: 1
    }
  assertion (res.monthly_quota = $80.00)
  assertion (res.regularisation_applies = true)

#[test]
declaration scope Test_RetaOracle_ReducedQuotaRequiresRegistrationRequest:
  output res content SsRetaReducedQuotaEligibility

scope Test_RetaOracle_ReducedQuotaRequiresRegistrationRequest:
  definition res equals
    output of SsRetaReducedQuotaEligibility with {
      -- initial_registration: true
      -- years_since_previous_registration: 3
      -- requested_at_registration: false
      -- family_member_up_to_second_degree: false
      -- member_of_consecrated_life_institute: false
      -- previously_enjoyed_reductions: false
    }
  assertion (res.reduced_quota_applies = false)
```
