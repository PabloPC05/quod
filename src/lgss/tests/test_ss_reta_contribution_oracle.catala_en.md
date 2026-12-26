> Using Ss_reta_contribution
> Using Ss_contribution_quota

# Tests (Oracle) — W4-SS-04: tramos, bases y cuota mensual

Casos deducidos del art. 308.1.a) y b) de `sources/lgss_8_2015/2026/BOE-A-2015-11724.md` y de la
`catala-metadata` congelada en `docs/wave4_backlog/cotizaciones.json`.
Los umbrales monetarios de las tablas y los tipos son parámetros del llamador: se fijan explícitamente
en cada caso. No se atribuye al ejercicio 2026 una cifra que el texto fuente no fija.

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBracket_Zero_Uses_Reduced_Table:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Oracle_SsRetaContributionBracket_Zero_Uses_Reduced_Table:
  definition result.monthly_average_net_income equals $0.00
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $2,000.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }]
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBracket_Negative_Income_Uses_First_Reduced_Singleton:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Oracle_SsRetaContributionBracket_Negative_Income_Uses_First_Reduced_Singleton:
  definition result.monthly_average_net_income equals -$0.01
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $2,000.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }]
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_floor = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBracket_At_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Oracle_SsRetaContributionBracket_At_General_Minimum:
  definition result.monthly_average_net_income equals $1,000.00
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $2,000.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }]
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBracket_One_Cent_Below_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Oracle_SsRetaContributionBracket_One_Cent_Below_General_Minimum:
  definition result.monthly_average_net_income equals $999.99
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $2,000.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }]
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  assertion result.reduced_table_applies = true
  assertion result.applicable_bracket.bracket_ceiling = Present content $999.99
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBracket_One_Cent_Above_General_Minimum:
  output result scope Ss_reta_contribution.SsRetaContributionBracket
scope Test_Oracle_SsRetaContributionBracket_One_Cent_Above_General_Minimum:
  definition result.monthly_average_net_income equals $1,000.01
  definition result.general_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $1,000.00 -- bracket_ceiling: Absent -- minimum_contribution_base: $1,000.00 -- maximum_contribution_base: $2,000.00 }]
  definition result.reduced_table_brackets equals [Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }]
  definition result.general_regime_minimum_contribution_base equals $1,000.00
  assertion result.reduced_table_applies = false
  assertion result.applicable_bracket.bracket_floor = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBase_Chosen_Base_Clamped_And_Group7_Threshold_At_90_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Oracle_SsRetaContributionBase_Chosen_Base_Clamped_And_Group7_Threshold_At_90_Days:
  definition result.chosen_contribution_base equals $500.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }
  definition result.general_regime_group_7_minimum_base equals $800.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 90
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $800.00
  assertion result.minimum_base_raised_to_group_7 = true
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBase_Group7_Threshold_Not_Reached_89_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Oracle_SsRetaContributionBase_Group7_Threshold_Not_Reached_89_Days:
  definition result.chosen_contribution_base equals $500.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }
  definition result.general_regime_group_7_minimum_base equals $800.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 89
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $700.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBase_ExOfficio_Uses_Inspection_Fixed_Higher_Base:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Oracle_SsRetaContributionBase_ExOfficio_Uses_Inspection_Fixed_Higher_Base:
  definition result.chosen_contribution_base equals $1,500.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }
  definition result.general_regime_group_7_minimum_base equals $800.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals false
  definition result.days_registered_in_special_regime equals 0
  definition result.ex_officio_registration equals true
  assertion result.contribution_base = $1,500.00
  assertion result.minimum_base_raised_to_group_7 = false
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaContributionBase_Group7_Threshold_At_91_Days:
  output result scope Ss_reta_contribution.SsRetaContributionBase
scope Test_Oracle_SsRetaContributionBase_Group7_Threshold_At_91_Days:
  definition result.chosen_contribution_base equals $500.00
  definition result.applicable_bracket equals Ss_reta_contribution.SsRetaBracket { -- bracket_floor: $0.00 -- bracket_ceiling: Present content $999.99 -- minimum_contribution_base: $700.00 -- maximum_contribution_base: $999.99 }
  definition result.general_regime_group_7_minimum_base equals $800.00
  definition result.first_general_table_bracket_minimum_base equals $1,000.00
  definition result.autonomous_worker_under_article_305_2_b_e_or_k equals true
  definition result.days_registered_in_special_regime equals 91
  definition result.ex_officio_registration equals false
  assertion result.contribution_base = $800.00
  assertion result.minimum_base_raised_to_group_7 = true
```

```catala
#[test]
declaration scope Test_Oracle_SsRetaMonthlyQuota_One_Rate_Rounds_Once:
  output result scope Ss_reta_contribution.SsRetaMonthlyQuota
scope Test_Oracle_SsRetaMonthlyQuota_One_Rate_Rounds_Once:
  definition result.contribution_base equals $1,000.01
  definition result.contingency_rates equals [Ss_contribution_quota.SsContingencyRate { -- contingency: Ss_contribution_quota.SsSocialSecurityContingency.CommonContingencies -- employer_rate: 0.00 -- employee_rate: 0.105 -- applies_to_overtime_remuneration: false }]
  assertion result.monthly_quota_by_contingency = [$105.00]
  assertion result.monthly_quota = $105.00
```
