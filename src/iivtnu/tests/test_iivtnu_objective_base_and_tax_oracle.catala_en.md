> Using Iivtnu_objective_base_and_tax

# W7-PLV-02 · Método objetivo, elección y cuota

Oracle ciego. ADR 079 y ADR 003 §3.d. Contrato congelado
`416880ef7e5b9f16ae598a7b4dd5f060c64add7284a1074cae1459ed24685abc`.

- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2136-2166`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2168-2174`
- `sources/trlrhl_2_2004/2026/enero/BOE-A-2004-4214.enero-c66771591f14.md:2142-2172`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2202-2226`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2176-2200`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2228-2244`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2262-2276`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2280-2286`
- `sources/trlrhl_2_2004/2026/BOE-A-2004-4214.md:2058-2068`

## Tres versiones del artículo 107.4

En cada fila se contrasta el máximo legal con un coeficiente de ordenanza de 0,41. Con suelo de 12.000 €, cada centésima equivale a 120 € en las filas de uno o más años y a 60 € en el período de seis meses.

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear00_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear00_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 6
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.08
  assertion result.objective_base = $960.00
  assertion result.minimum_base = $960.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $960.00
  assertion result.gross_tax = $288.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $288.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear01_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear01_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear02_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear02_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear03_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear03_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 36
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear04_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear04_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear05_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear05_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear06_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear06_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear07_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear07_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear08_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear08_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear09_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear09_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear10_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear10_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear11_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear11_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear12_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear12_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear13_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear13_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear14_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear14_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 168
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear15_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear15_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear16_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear16_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear17_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear17_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear18_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear18_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear19_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear19_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_JanuaryYear20_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_JanuaryYear20_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear00_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear00_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 6
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.075
  assertion result.objective_base = $900.00
  assertion result.minimum_base = $900.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $900.00
  assertion result.gross_tax = $270.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $270.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear01_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear01_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear02_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear02_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear03_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear03_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 36
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear04_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear04_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear05_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear05_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear06_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear06_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear07_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear07_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear08_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear08_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear09_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear09_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear10_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear10_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear11_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear11_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear12_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear12_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear13_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear13_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear14_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear14_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 168
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear15_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear15_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear16_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear16_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear17_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear17_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear18_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear18_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear19_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear19_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterimYear20_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterimYear20_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.4
  assertion result.applicable_coefficient = 0.4
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear00_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear00_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 6
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.085
  assertion result.objective_base = $1,020.00
  assertion result.minimum_base = $1,020.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,020.00
  assertion result.gross_tax = $306.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear01_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear01_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 12
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear02_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear02_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear03_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear03_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 36
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear04_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear04_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear05_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear05_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear06_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear06_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear07_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear07_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear08_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear08_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear09_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear09_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.25
  assertion result.objective_base = $3,000.00
  assertion result.minimum_base = $3,000.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,000.00
  assertion result.gross_tax = $900.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $900.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear10_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear10_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear11_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear11_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear12_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear12_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear13_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear13_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear14_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear14_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 168
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear15_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear15_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear16_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear16_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear17_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear17_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear18_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear18_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear19_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear19_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_DecemberYear20_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecemberYear20_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.3
  assertion result.applicable_coefficient = 0.3
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00
```

## Víspera, día y día siguiente

Se usa el décimo año para separar las tres tablas. Se incluyen ambos extremos del ejercicio. Los devengos de otros ejercicios quedan fuera de la interfaz.

```catala
#[test]
declaration scope Test_W7PLV02_Date0101_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date0101_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-01|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Date0102_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date0102_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-02|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Date0126_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date0126_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-26|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Date0129_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date0129_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-29|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Date1130_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date1130_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Date1202_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date1202_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-02|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Date1230_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date1230_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Date1231_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Date1231_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

## Meses completos

Las tres tablas anteriores incluyen todos los aniversarios. En el período central se prueban ambos vecinos de cada aniversario. El mes 239 conserva el coeficiente de 19 años y el 241 sigue en 20.

```catala
#[test]
declaration scope Test_W7PLV02_Month000_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month000_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 0
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.0000
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month001_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month001_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 1
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.0125
  assertion result.objective_base = $150.00
  assertion result.minimum_base = $150.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $150.00
  assertion result.gross_tax = $45.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $45.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month002_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month002_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 2
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.0250
  assertion result.objective_base = $300.00
  assertion result.minimum_base = $300.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $300.00
  assertion result.gross_tax = $90.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $90.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month010_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month010_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 10
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.1250
  assertion result.objective_base = $1,500.00
  assertion result.minimum_base = $1,500.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,500.00
  assertion result.gross_tax = $450.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $450.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month011_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month011_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 11
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.1375
  assertion result.objective_base = $1,650.00
  assertion result.minimum_base = $1,650.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,650.00
  assertion result.gross_tax = $495.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $495.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month013_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month013_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 13
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month023_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month023_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 23
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 1
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month025_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month025_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 25
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month035_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month035_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 35
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month037_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month037_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 37
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month047_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month047_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 47
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 3
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month049_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month049_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 49
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month059_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month059_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 59
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month061_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month061_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 61
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month071_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month071_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 71
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month073_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month073_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 73
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month083_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month083_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 83
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month085_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month085_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 85
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month095_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month095_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 95
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month097_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month097_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 97
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month107_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month107_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 107
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month109_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month109_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 109
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month119_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month119_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 119
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month121_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month121_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 121
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month131_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month131_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 131
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month133_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month133_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 133
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month143_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month143_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 143
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month145_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month145_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 145
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month155_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month155_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 155
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month157_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month157_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 157
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month167_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month167_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 167
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month169_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month169_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 169
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month179_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month179_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 179
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 14
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month181_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month181_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 181
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month191_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month191_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 191
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month193_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month193_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 193
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month203_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month203_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 203
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month205_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month205_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 205
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month215_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month215_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 215
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month217_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month217_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 217
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month227_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month227_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 227
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month229_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month229_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 229
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month239_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month239_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 239
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Month241_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Month241_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 241
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.4
  assertion result.applicable_coefficient = 0.4
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ThirtyYears_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ThirtyYears_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 360
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.4
  assertion result.applicable_coefficient = 0.4
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00
```

```catala
#[test]
declaration scope Test_W7PLV02_BelowAnnualCap_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_BelowAnnualCap_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 11
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 0
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = (1.1 / 12.0)
  assertion result.objective_base = $1,100.00
  assertion result.minimum_base = $1,100.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,100.00
  assertion result.gross_tax = $330.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $330.00
```

## Límites de los coeficientes

Cada coeficiente distinto se prueba por debajo, en el límite y por encima. Se contrasta también el cero municipal expreso.

```catala
#[test]
declaration scope Test_W7PLV02_ZeroCoefficient_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ZeroCoefficient_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.0
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.0
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap09Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap09Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.08
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.08
  assertion result.objective_base = $960.00
  assertion result.minimum_base = $960.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $960.00
  assertion result.gross_tax = $288.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $288.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap09At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap09At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.09
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap09Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap09Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 180
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 15
  assertion result.maximum_coefficient = 0.09
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap10Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap10Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.09
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.09
  assertion result.objective_base = $1,080.00
  assertion result.minimum_base = $1,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,080.00
  assertion result.gross_tax = $324.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $324.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap10At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap10At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap10Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap10Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 192
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.11
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 16
  assertion result.maximum_coefficient = 0.1
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap11Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap11Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap11At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap11At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.11
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap11Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap11Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 204
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.12
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 17
  assertion result.maximum_coefficient = 0.11
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap12Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap12Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.11
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.11
  assertion result.objective_base = $1,320.00
  assertion result.minimum_base = $1,320.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,320.00
  assertion result.gross_tax = $396.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $396.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap12At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap12At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.12
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap12Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap12Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 156
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.13
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 13
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap13Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap13Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.12
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.12
  assertion result.objective_base = $1,440.00
  assertion result.minimum_base = $1,440.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,440.00
  assertion result.gross_tax = $432.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $432.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap13At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap13At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.13
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap13Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap13Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 216
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.14
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 18
  assertion result.maximum_coefficient = 0.13
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap14Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap14Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.13
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.13
  assertion result.objective_base = $1,560.00
  assertion result.minimum_base = $1,560.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,560.00
  assertion result.gross_tax = $468.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $468.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap14At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap14At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.14
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap14Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap14Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 144
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.15
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 12
  assertion result.maximum_coefficient = 0.14
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap15Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap15Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.14
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.14
  assertion result.objective_base = $1,680.00
  assertion result.minimum_base = $1,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,680.00
  assertion result.gross_tax = $504.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $504.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap15At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap15At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.15
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap15Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap15Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.16
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.15
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap16Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap16Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.15
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.15
  assertion result.objective_base = $1,800.00
  assertion result.minimum_base = $1,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,800.00
  assertion result.gross_tax = $540.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $540.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap16At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap16At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.16
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap16Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap16Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 24
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.17
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 2
  assertion result.maximum_coefficient = 0.16
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap17Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap17Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.16
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.16
  assertion result.objective_base = $1,920.00
  assertion result.minimum_base = $1,920.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,920.00
  assertion result.gross_tax = $576.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $576.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap17At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap17At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.17
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap17Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap17Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 48
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.18
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 4
  assertion result.maximum_coefficient = 0.17
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap18Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap18Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.17
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.17
  assertion result.objective_base = $2,040.00
  assertion result.minimum_base = $2,040.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,040.00
  assertion result.gross_tax = $612.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap18At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap18At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.18
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap18Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap18Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 132
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.19
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 11
  assertion result.maximum_coefficient = 0.18
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap19Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap19Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.18
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.18
  assertion result.objective_base = $2,160.00
  assertion result.minimum_base = $2,160.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,160.00
  assertion result.gross_tax = $648.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $648.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap19At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap19At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.19
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap19Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap19Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 60
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.2
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 5
  assertion result.maximum_coefficient = 0.19
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap20Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap20Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.19
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.19
  assertion result.objective_base = $2,280.00
  assertion result.minimum_base = $2,280.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,280.00
  assertion result.gross_tax = $684.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $684.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap20At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap20At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.2
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap20Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap20Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 228
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.21
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 19
  assertion result.maximum_coefficient = 0.2
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap21Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap21Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.2
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.2
  assertion result.objective_base = $2,400.00
  assertion result.minimum_base = $2,400.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,400.00
  assertion result.gross_tax = $720.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $720.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap21At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap21At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.21
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap21Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap21Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 72
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.22
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 6
  assertion result.maximum_coefficient = 0.21
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap22Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap22Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.21
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.21
  assertion result.objective_base = $2,520.00
  assertion result.minimum_base = $2,520.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,520.00
  assertion result.gross_tax = $756.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $756.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap22At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap22At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.22
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap22Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap22Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.22
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap23Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap23Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.22
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.22
  assertion result.objective_base = $2,640.00
  assertion result.minimum_base = $2,640.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,640.00
  assertion result.gross_tax = $792.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $792.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap23At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap23At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap23Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap23Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 84
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.24
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 7
  assertion result.maximum_coefficient = 0.23
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap24Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap24Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.23
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.23
  assertion result.objective_base = $2,760.00
  assertion result.minimum_base = $2,760.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,760.00
  assertion result.gross_tax = $828.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $828.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap24At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap24At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.24
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap24Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap24Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 96
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.25
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 8
  assertion result.maximum_coefficient = 0.24
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap25Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap25Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.24
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.24
  assertion result.objective_base = $2,880.00
  assertion result.minimum_base = $2,880.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $2,880.00
  assertion result.gross_tax = $864.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $864.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap25At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap25At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.25
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.25
  assertion result.objective_base = $3,000.00
  assertion result.minimum_base = $3,000.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,000.00
  assertion result.gross_tax = $900.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $900.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap25Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap25Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 108
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.26
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 9
  assertion result.maximum_coefficient = 0.25
  assertion result.applicable_coefficient = 0.25
  assertion result.objective_base = $3,000.00
  assertion result.minimum_base = $3,000.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,000.00
  assertion result.gross_tax = $900.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $900.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap30Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap30Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.29
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.3
  assertion result.applicable_coefficient = 0.29
  assertion result.objective_base = $3,480.00
  assertion result.minimum_base = $3,480.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,480.00
  assertion result.gross_tax = $1,044.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,044.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap30At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap30At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.3
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.3
  assertion result.applicable_coefficient = 0.3
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap30Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap30Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-12-01|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.31
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.3
  assertion result.applicable_coefficient = 0.3
  assertion result.objective_base = $3,600.00
  assertion result.minimum_base = $3,600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $3,600.00
  assertion result.gross_tax = $1,080.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,080.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap35Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap35Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.34
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.34
  assertion result.objective_base = $4,080.00
  assertion result.minimum_base = $4,080.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,080.00
  assertion result.gross_tax = $1,224.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,224.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap35At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap35At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.35
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap35Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap35Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-27|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.36
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.35
  assertion result.applicable_coefficient = 0.35
  assertion result.objective_base = $4,200.00
  assertion result.minimum_base = $4,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,200.00
  assertion result.gross_tax = $1,260.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,260.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap40Below_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap40Below_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.39
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.4
  assertion result.applicable_coefficient = 0.39
  assertion result.objective_base = $4,680.00
  assertion result.minimum_base = $4,680.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,680.00
  assertion result.gross_tax = $1,404.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,404.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap40At_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap40At_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.4
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.4
  assertion result.applicable_coefficient = 0.4
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Cap40Above_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Cap40Above_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-01-28|
  definition result.completed_months equals 240
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.41
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 20
  assertion result.maximum_coefficient = 0.4
  assertion result.applicable_coefficient = 0.4
  assertion result.objective_base = $4,800.00
  assertion result.minimum_base = $4,800.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $4,800.00
  assertion result.gross_tax = $1,440.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $1,440.00
```

## Valor del derecho y revisión colectiva

En la prueba combinada, 12.000 × 0,85 × 0,5 × 0,40 = 2.040. El valor anterior de 5.000 × 0,5 fija un mínimo de 2.500 y la base es 250.

```catala
#[test]
declaration scope Test_W7PLV02_ZeroLand_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ZeroLand_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $0.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_CentLand_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_CentLand_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $0.01
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_HalfRight_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_HalfRight_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 0.5
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $600.00
  assertion result.minimum_base = $600.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $600.00
  assertion result.gross_tax = $180.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $180.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ZeroRight_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ZeroRight_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 0.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_BelowCadastralLimit_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_BelowCadastralLimit_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.1499
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,020.12
  assertion result.minimum_base = $1,020.12
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,020.12
  assertion result.gross_tax = $306.04
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $306.04
```

```catala
#[test]
declaration scope Test_W7PLV02_CadastralLimit_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_CadastralLimit_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.15
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,020.00
  assertion result.minimum_base = $1,020.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,020.00
  assertion result.gross_tax = $306.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $306.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ReviewYear1_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ReviewYear1_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $3,000.00
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $480.00
  assertion result.minimum_base = $480.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $480.00
  assertion result.gross_tax = $144.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $144.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ReviewYear2_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ReviewYear2_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $3,000.00
  definition result.revaluation_year equals 2
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $480.00
  assertion result.minimum_base = $480.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $480.00
  assertion result.gross_tax = $144.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $144.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ReviewYear4_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ReviewYear4_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $3,000.00
  definition result.revaluation_year equals 4
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $480.00
  assertion result.minimum_base = $480.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $480.00
  assertion result.gross_tax = $144.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $144.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ReviewYear5_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ReviewYear5_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $3,000.00
  definition result.revaluation_year equals 5
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $480.00
  assertion result.minimum_base = $480.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $480.00
  assertion result.gross_tax = $144.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $144.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ReviewYear6_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ReviewYear6_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $3,000.00
  definition result.revaluation_year equals 6
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_BelowReviewLimit_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_BelowReviewLimit_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $3,000.00
  definition result.revaluation_year equals 2
  definition result.revaluation_reduction equals 0.5999
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $480.12
  assertion result.minimum_base = $480.12
  assertion result.real_method_applies = false
  assertion result.taxable_base = $480.12
  assertion result.gross_tax = $144.04
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $144.04
```

```catala
#[test]
declaration scope Test_W7PLV02_DecreasedValue_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_DecreasedValue_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $13,000.00
  definition result.revaluation_year equals 2
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_SameValue_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_SameValue_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Present content $12,000.00
  definition result.revaluation_year equals 2
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_PreviousFloor_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_PreviousFloor_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 0.5
  definition result.municipal_cadastral_reduction equals 0.15
  definition result.previous_land_value equals Present content $5,000.00
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $250.00
  assertion result.minimum_base = $250.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $250.00
  assertion result.gross_tax = $75.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $75.00
```

```catala
#[test]
declaration scope Test_W7PLV02_NoFloorBinding_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_NoFloorBinding_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 0.5
  definition result.municipal_cadastral_reduction equals 0.15
  definition result.previous_land_value equals Present content $3,000.00
  definition result.revaluation_year equals 1
  definition result.revaluation_reduction equals 0.6
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $204.00
  assertion result.minimum_base = $204.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $204.00
  assertion result.gross_tax = $61.20
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $61.20
```

## Mínimo y elección

La base objetiva es 1.200. Se compara sin redondear incluso cuando hay una diferencia de una milésima. La pérdida de un céntimo llega en euros decimales desde el método real.

```catala
#[test]
declaration scope Test_W7PLV02_RealBelow_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_RealBelow_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 1199.99
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,199.99
  assertion result.real_method_applies = true
  assertion result.taxable_base = $1,199.99
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_RealJustBelow_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_RealJustBelow_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 1199.999
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = true
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_RealEqual_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_RealEqual_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 1200.0
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_RealJustAbove_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_RealJustAbove_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 1200.001
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_RealAbove_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_RealAbove_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 1200.01
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_NoRequest_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_NoRequest_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 500.0
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $500.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_NoProof_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_NoProof_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Present content 500.0
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $500.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_Indeterminate_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_Indeterminate_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_UnprovenLoss_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_UnprovenLoss_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Present content (decimal of (-$0.01))
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ProvenLoss_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ProvenLoss_Oracle:
  definition result.subject_to_iivtnu equals false
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content (decimal of (-$0.01))
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ZeroIncrease_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ZeroIncrease_Oracle:
  definition result.subject_to_iivtnu equals false
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 0.0
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $0.00
  assertion result.minimum_base = $0.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

## Objetiva con fracciones de céntimo

Sobre 100,04 al 10 %, la objetiva exacta de 10,004 supera el incremento de 10,003. Ambas bases se presentan como 10,00. En la segunda prueba, 100,16 × 0,10 × 0,30 = 3,0048.

```catala
#[test]
declaration scope Test_W7PLV02_ExactObjectiveChoice_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ExactObjectiveChoice_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 10.003
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $100.04
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $10.00
  assertion result.minimum_base = $10.00
  assertion result.real_method_applies = true
  assertion result.taxable_base = $10.00
  assertion result.gross_tax = $3.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $3.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ExactObjectiveTax_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ExactObjectiveTax_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $100.16
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $10.02
  assertion result.minimum_base = $10.02
  assertion result.real_method_applies = false
  assertion result.taxable_base = $10.02
  assertion result.gross_tax = $3.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $3.00
```

## Tipo y bonificación mortis causa

Se cambia una sola condición local cada vez. En la última prueba el incremento de 0,016 × 0,30 da 0,0048 de íntegra. Reutilizar la base publicada de 0,02 alteraría la cuota.

```catala
#[test]
declaration scope Test_W7PLV02_ZeroRate_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ZeroRate_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.0
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_BelowRateLimit_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_BelowRateLimit_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.2999
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $359.88
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $359.88
```

```catala
#[test]
declaration scope Test_W7PLV02_NoOrdinance_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_NoOrdinance_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ZeroRebate_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ZeroRebate_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.0
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_BelowRebateLimit_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_BelowRebateLimit_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.9499
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $341.96
  assertion result.net_tax = $18.04
```

```catala
#[test]
declaration scope Test_W7PLV02_HomeOptional_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_HomeOptional_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.95
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $342.00
  assertion result.net_tax = $18.00
```

```catala
#[test]
declaration scope Test_W7PLV02_HomeRequired_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_HomeRequired_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals true
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.95
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_HabitualHome_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_HabitualHome_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals true
  definition result.ordinance_requires_habitual_home equals true
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.95
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $342.00
  assertion result.net_tax = $18.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ExcludedRelative_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ExcludedRelative_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.95
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_FailedLocalCondition_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_FailedLocalCondition_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Present content 0.95
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_InterVivos_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_InterVivos_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals false
  definition result.real_increase_exact equals Absent
  definition result.real_method_requested equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.95
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $1,200.00
  assertion result.real_method_applies = false
  assertion result.taxable_base = $1,200.00
  assertion result.gross_tax = $360.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $360.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ExactRebate_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ExactRebate_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 0.33
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals true
  definition result.qualifying_relative equals true
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals true
  definition result.inheritance_rebate_rate equals Present content 0.95
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $0.33
  assertion result.real_method_applies = true
  assertion result.taxable_base = $0.33
  assertion result.gross_tax = $0.10
  assertion result.inheritance_rebate = $0.09
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W7PLV02_ExactGross_Oracle:
  output result scope Iivtnu_objective_base_and_tax.IivtnuObjectiveBaseAndTax

scope Test_W7PLV02_ExactGross_Oracle:
  definition result.subject_to_iivtnu equals true
  definition result.evidence_complete equals true
  definition result.real_increase_exact equals Present content 0.016
  definition result.real_method_requested equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.completed_months equals 120
  definition result.land_cadastral_value equals $12,000.00
  definition result.right_value_share equals 1.0
  definition result.municipal_cadastral_reduction equals 0.0
  definition result.previous_land_value equals Absent
  definition result.revaluation_year equals 0
  definition result.revaluation_reduction equals 0.0
  definition result.municipal_coefficient equals 0.1
  definition result.municipal_rate equals 0.3
  definition result.mortis_causa_transfer equals false
  definition result.qualifying_relative equals false
  definition result.habitual_home equals false
  definition result.ordinance_requires_habitual_home equals false
  definition result.ordinance_conditions_met equals false
  definition result.inheritance_rebate_rate equals Absent
  assertion result.generation_years = 10
  assertion result.maximum_coefficient = 0.12
  assertion result.applicable_coefficient = 0.1
  assertion result.objective_base = $1,200.00
  assertion result.minimum_base = $0.02
  assertion result.real_method_applies = true
  assertion result.taxable_base = $0.02
  assertion result.gross_tax = $0.00
  assertion result.inheritance_rebate = $0.00
  assertion result.net_tax = $0.00
```
