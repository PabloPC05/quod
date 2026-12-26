> Using Ss_reta_contribution

> Using Ss_contribution_quota

# Tests (Coder) — W4-SS-04 RETA: tramo de la tabla, base de cotización elegida y cuota mensual

Fronteras de tramo ($0, valor inmediatamente inferior/al punto/inmediatamente superior al umbral de tabla), requisito de 90 días, base elegida dentro del intervalo, alta de oficio y listas vacías/singleton.

```catala
#[test]
declaration scope Test_Reta_Bracket_At_Zero:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Reta_Bracket_At_Zero:
  definition result.monthly_average_net_income equals $0.00
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $1,000.00 -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: -$1,000.00 -- bracket_ceiling: Present content $0.00 -- minimum_contribution_base: $100.00 -- maximum_contribution_base: $199.99 }]
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.minimum_contribution_base = $100.00

#[test]
declaration scope Test_Reta_Reduced_Bracket_At_Threshold:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Reta_Reduced_Bracket_At_Threshold:
  definition result.monthly_average_net_income equals -$0.01
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $300.00 -- maximum_contribution_base: $1,000.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: -$1,000.00 -- bracket_ceiling: Present content -$0.01 -- minimum_contribution_base: $100.00 -- maximum_contribution_base: $299.00 }]
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.maximum_contribution_base = $299.00

#[test]
declaration scope Test_Reta_General_Bracket_One_Cent_Above_Zero:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Reta_General_Bracket_One_Cent_Above_Zero:
  definition result.monthly_average_net_income equals $0.01
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: -$1,000.00 -- bracket_ceiling: Present content -$0.01 -- minimum_contribution_base: $100.00 -- maximum_contribution_base: $199.00 }]
  definition result.general_regime_minimum_contribution_base equals $0.00
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.minimum_contribution_base = $200.00

#[test]
declaration scope Test_Reta_Group_7_Minimum_At_90_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Reta_Group_7_Minimum_At_90_Days:
  definition result.chosen_contribution_base equals $250.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.general_regime_group_7_minimum_base equals $300.00
  definition result.first_general_table_bracket_minimum_base equals $250.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $300.00
  assertion result.minimum_base_raised_to_group_7 = true

#[test]
declaration scope Test_Reta_Contribution_Base_Just_Below_90_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Reta_Contribution_Base_Just_Below_90_Days:
  definition result.chosen_contribution_base equals $250.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.general_regime_group_7_minimum_base equals $300.00
  definition result.first_general_table_bracket_minimum_base equals $250.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 89
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $250.00
  assertion result.minimum_base_raised_to_group_7 = false

#[test]
declaration scope Test_Reta_Group_7_Minimum_At_91_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Reta_Group_7_Minimum_At_91_Days:
  definition result.chosen_contribution_base equals $250.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.general_regime_group_7_minimum_base equals $300.00
  definition result.first_general_table_bracket_minimum_base equals $250.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 91
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $300.00

#[test]
declaration scope Test_Reta_Ex_Officio_Base:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Reta_Ex_Officio_Base:
  definition result.chosen_contribution_base equals $400.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $200.00 -- maximum_contribution_base: $500.00 }
  definition result.general_regime_group_7_minimum_base equals $300.00
  definition result.first_general_table_bracket_minimum_base equals $250.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $400.00

#[test]
declaration scope Test_Reta_Quota_Empty_Rates:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota
scope Test_Reta_Quota_Empty_Rates:
  definition result.contribution_base equals $0.00
  definition result.contingency_rates equals []
  assertion result.monthly_quota = $0.00
  assertion result.monthly_quota_by_contingency = []

#[test]
declaration scope Test_Reta_Quota_Single_Rate:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota
scope Test_Reta_Quota_Single_Rate:
  definition result.contribution_base equals $1,000.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 5% -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota = $150.00
  assertion result.monthly_quota_by_contingency = [$150.00]

#[test]
declaration scope Test_Reta_Quota_Preserves_Negative_Base_Sign:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota
scope Test_Reta_Quota_Preserves_Negative_Base_Sign:
  definition result.contribution_base equals -$1,000.00
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 5% -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota = -$150.00
  assertion result.monthly_quota_by_contingency = [-$150.00]

#[test]
declaration scope Test_Reta_Quota_Single_Rounding_Across_Types:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota
scope Test_Reta_Quota_Single_Rounding_Across_Types:
  definition result.contribution_base equals $0.03
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: CommonContingencies -- employer_rate: 10% -- employee_rate: 10% -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota = $0.01
  assertion result.monthly_quota_by_contingency = [$0.01]
```
