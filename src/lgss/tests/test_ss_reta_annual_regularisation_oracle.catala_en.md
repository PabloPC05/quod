> Using Ss_reta_annual_regularisation
> Using Ss_reta_contribution
> Using Ss_contribution_quota

# Tests (Oracle) — W4-SS-05: regularización anual RETA

Casos deducidos de LGSS art. 308.1.c), reglas 3.ª a 6.ª, en la fuente fijada por el backlog.
Los importes de tramo y tipos se declaran como parámetros de entrada, ya que el artículo remite a
las tablas y tipos fijados para cada ejercicio.

```catala
#[test]
declaration scope Test_Oracle_SsRetaDefinitiveContributionBase_Annual_Income_Distributed_Over_12_Months:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Oracle_SsRetaDefinitiveContributionBase_Annual_Income_Distributed_Over_12_Months:
  definition result.annual_net_computable_income equals $12,000.00
  definition result.months_of_the_regularised_period equals 12
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $2,000.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $800.00
  assertion result.definitive_contribution_base = $1,000.00
  assertion result.minimum_base_of_group_7_applied = false
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaDefinitiveContributionBase_Undeclared_Income_Uses_Group7_Minimum:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Oracle_SsRetaDefinitiveContributionBase_Undeclared_Income_Uses_Group7_Minimum:
  definition result.annual_net_computable_income equals -$0.01
  definition result.months_of_the_regularised_period equals 12
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $2,000.00 }
  definition result.income_tax_return_filed_with_declared_income equals false
  definition result.general_regime_group_7_minimum_base equals $800.00
  assertion result.definitive_contribution_base = $800.00
  assertion result.minimum_base_of_group_7_applied = true
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaDefinitiveContributionBase_Eleven_Months:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Oracle_SsRetaDefinitiveContributionBase_Eleven_Months:
  definition result.annual_net_computable_income equals $12,000.00
  definition result.months_of_the_regularised_period equals 11
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $2,000.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $800.00
  assertion result.definitive_contribution_base = $1,090.91
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaDefinitiveContributionBase_Thirteen_Months:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Oracle_SsRetaDefinitiveContributionBase_Thirteen_Months:
  definition result.annual_net_computable_income equals $12,000.00
  definition result.months_of_the_regularised_period equals 13
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $2,000.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $800.00
  assertion result.definitive_contribution_base = $923.08
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaAnnualRegularisation_Equal_Provisional_And_Definitive_Quotas:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Oracle_SsRetaAnnualRegularisation_Equal_Provisional_And_Definitive_Quotas:
  definition result.provisional_contribution_base equals $1,000.00
  definition result.provisional_quota equals $100.00
  definition result.definitive_contribution_base equals $1,000.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 0.00 -- employee_rate: 0.10 -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = $0.00
  assertion result.amount_due = $0.00
  assertion result.refund_due = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaAnnualRegularisation_Provisional_Quota_Lower_Than_Definitive:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Oracle_SsRetaAnnualRegularisation_Provisional_Quota_Lower_Than_Definitive:
  definition result.provisional_contribution_base equals $800.00
  definition result.provisional_quota equals $80.00
  definition result.definitive_contribution_base equals $1,000.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 0.00 -- employee_rate: 0.10 -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = $240.00
  assertion result.amount_due = $240.00
  assertion result.refund_due = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaAnnualRegularisation_Provisional_Quota_Higher_Than_Definitive:
  output result scope Ss_reta_annual_regularisation.SsRetaAnnualRegularisation
scope Test_Oracle_SsRetaAnnualRegularisation_Provisional_Quota_Higher_Than_Definitive:
  definition result.provisional_contribution_base equals $1,200.00
  definition result.provisional_quota equals $120.00
  definition result.definitive_contribution_base equals $1,000.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 0.00 -- employee_rate: 0.10 -- applies_to_overtime_remuneration: false }]
  definition result.months_of_the_regularised_period equals 12
  definition result.provisional_quota_paid_in_the_voluntary_period equals true
  assertion result.regularisation_difference = -$240.00
  assertion result.amount_due = $0.00
  assertion result.refund_due = $240.00
```

```catala
# ADR 068 §5 rejects zero and negative periods with an assertion; the executable boundary is 1 month.
#[test]
declaration scope Test_Oracle_SsRetaDefinitiveContributionBase_Minimum_Valid_One_Month_Period:
  output result scope Ss_reta_annual_regularisation.SsRetaDefinitiveContributionBase
scope Test_Oracle_SsRetaDefinitiveContributionBase_Minimum_Valid_One_Month_Period:
  definition result.annual_net_computable_income equals $0.00
  definition result.months_of_the_regularised_period equals 1
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $500.00 -- maximum_contribution_base: $2,000.00 }
  definition result.income_tax_return_filed_with_declared_income equals true
  definition result.general_regime_group_7_minimum_base equals $800.00
  assertion result.definitive_contribution_base = $500.00
```
