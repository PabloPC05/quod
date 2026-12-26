> Using Ss_reta_annual_regularisation

> Using Ss_reta_contribution

> Using Ss_contribution_quota

# Tests (Coder) — W4-SS-05 RETA: bases definitivas y regularización anual de la cotización

Fronteras cubiertas: suelo de $0, período mínimo válido de un mes y divisor de 12 meses, diferencia a ingresar, a devolver, neutral dentro del tramo y deuda no ingresada en período voluntario.

```catala
#[test]
declaration scope Test_Reta_Definitive_Base_One_Month:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Reta_Definitive_Base_One_Month:
  definition result.annual_net_computable_income equals $0.00
  definition result.months_of_the_regularised_period equals 1
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $300.00
  assertion result.definitive_contribution_base = $200.00
  assertion result.minimum_base_of_group_7_applied = false

#[test]
declaration scope Test_Reta_Definitive_Base_Annual_Divided_By_Twelve:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Reta_Definitive_Base_Annual_Divided_By_Twelve:
  definition result.annual_net_computable_income equals $3,000.00
  definition result.months_of_the_regularised_period equals 12
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $300.00
  assertion result.definitive_contribution_base = $250.00

#[test]
declaration scope Test_Reta_Definitive_Base_Proportional_Below_Bracket:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Reta_Definitive_Base_Proportional_Below_Bracket:
  definition result.annual_net_computable_income equals $1,200.00
  definition result.months_of_the_regularised_period equals 12
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $300.00
  assertion result.definitive_contribution_base = $200.00

#[test]
declaration scope Test_Reta_Definitive_Base_Proportional_Above_Bracket:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Reta_Definitive_Base_Proportional_Above_Bracket:
  definition result.annual_net_computable_income equals $7,200.00
  definition result.months_of_the_regularised_period equals 12
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $300.00
  assertion result.definitive_contribution_base = $500.00

#[test]
declaration scope Test_Reta_Definitive_Base_No_Income_Return:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Reta_Definitive_Base_No_Income_Return:
  definition result.annual_net_computable_income equals -$1,000.00
  definition result.months_of_the_regularised_period equals 12
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.income_tax_return_filed_with_declared_income equals false
  definition result.general_regime_group_7_minimum_base equals $300.00
  assertion result.definitive_contribution_base = $300.00
  assertion result.minimum_base_of_group_7_applied = true

#[test]
declaration scope Test_Reta_Regularisation_Amount_Due:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Reta_Regularisation_Amount_Due:
  definition result.provisional_contribution_base equals $200.00
  definition result.provisional_quota equals $20.00
  definition result.definitive_contribution_base equals $300.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 0% -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = $120.00
  assertion result.amount_due = $120.00
  assertion result.refund_due = $0.00

#[test]
declaration scope Test_Reta_Regularisation_One_Cent_Refund:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Reta_Regularisation_One_Cent_Refund:
  definition result.provisional_contribution_base equals $1.00
  definition result.provisional_quota equals $0.01
  definition result.definitive_contribution_base equals $0.00
  definition result.contingency_rates equals []
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = -$0.12
  assertion result.amount_due = $0.00
  assertion result.refund_due = $0.12

#[test]
declaration scope Test_Reta_Regularisation_Refund:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Reta_Regularisation_Refund:
  definition result.provisional_contribution_base equals $400.00
  definition result.provisional_quota equals $40.00
  definition result.definitive_contribution_base equals $300.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 0% -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = -$120.00
  assertion result.amount_due = $0.00
  assertion result.refund_due = $120.00

#[test]
declaration scope Test_Reta_Regularisation_Neutral:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Reta_Regularisation_Neutral:
  definition result.provisional_contribution_base equals $300.00
  definition result.provisional_quota equals $30.00
  definition result.definitive_contribution_base equals $300.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 0% -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = $0.00
  assertion result.amount_due = $0.00
  assertion result.refund_due = $0.00

#[test]
declaration scope Test_Reta_Regularisation_Debt_Not_Refunded:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Reta_Regularisation_Debt_Not_Refunded:
  definition result.provisional_contribution_base equals $400.00
  definition result.provisional_quota equals $40.00
  definition result.definitive_contribution_base equals $300.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 0% -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals false
  assertion result.refund_due = $0.00

#[test]
declaration scope Test_Reta_Regularisation_Quota_Preserves_Negative_Base_Sign:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Reta_Regularisation_Quota_Preserves_Negative_Base_Sign:
  definition result.provisional_contribution_base equals $0.00
  definition result.provisional_quota equals $0.00
  definition result.definitive_contribution_base equals -$10.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 5% -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 1
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = -$1.50
  assertion result.refund_due = $1.50

#[test]
declaration scope Test_Reta_Regularisation_Annual_Single_Rounding_Across_Types:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Reta_Regularisation_Annual_Single_Rounding_Across_Types:
  definition result.provisional_contribution_base equals $0.00
  definition result.provisional_quota equals $0.00
  definition result.definitive_contribution_base equals $0.03
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 10% -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = $0.07
  assertion result.amount_due = $0.07
```
