> Using Bizkaia_business_income

# Tests (Coder) — W2-BI-05

```catala
#[test]
declaration scope Test_W2BI05_SimplifiedVolume_599_999_99:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_SimplifiedVolume_599_999_99:
  definition result.volume_of_operations_previous_year equals $599,999.99
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 1
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = true
```

```catala
#[test]
declaration scope Test_W2BI05_SimplifiedVolume_600_000_00:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_SimplifiedVolume_600_000_00:
  definition result.volume_of_operations_previous_year equals $600,000.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 1
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = true
```

```catala
#[test]
declaration scope Test_W2BI05_SimplifiedVolume_600_000_01:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_SimplifiedVolume_600_000_01:
  definition result.volume_of_operations_previous_year equals $600,000.01
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 1
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = false
```

```catala
#[test]
declaration scope Test_W2BI05_Irregular50Cap_299_999_99:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_Irregular50Cap_299_999_99:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: IrregularBusinessIncome -- net_amount: $299,999.99 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 6
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $150,000.00
```

```catala
#[test]
declaration scope Test_W2BI05_Irregular50Cap_300_000_00:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_Irregular50Cap_300_000_00:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: IrregularBusinessIncome -- net_amount: $300,000.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 6
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $150,000.00
```

```catala
#[test]
declaration scope Test_W2BI05_Irregular50Cap_300_000_01:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_Irregular50Cap_300_000_01:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: IrregularBusinessIncome -- net_amount: $300,000.01 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 6
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $150,000.01
```

```catala
#[test]
declaration scope Test_W2BI05_NegativeMoney:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_NegativeMoney:
  definition result.volume_of_operations_previous_year equals -$1.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: OrdinaryBusinessIncome -- net_amount: -$2.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = -$2.00
  assertion result.simplified_modality_applicable = true
```


## Art. 25.4 — integración del 60 por 100

```catala
#[test]
declaration scope Test_W2BI05_Integration60Percent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_Integration60Percent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: IrregularBusinessIncome -- net_amount: $20,000.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 6
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $12,000.00
```

```catala
#[test]
declaration scope Test_W2BI05_Irregular60Cap_299_999_99:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_Irregular60Cap_299_999_99:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: IrregularBusinessIncome -- net_amount: $299,999.99 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 6
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $179,999.99
```

```catala
#[test]
declaration scope Test_W2BI05_Irregular60Cap_300_000_00:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_Irregular60Cap_300_000_00:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: IrregularBusinessIncome -- net_amount: $300,000.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 6
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $180,000.00
```

```catala
#[test]
declaration scope Test_W2BI05_Irregular60Cap_300_000_01:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_Irregular60Cap_300_000_01:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: IrregularBusinessIncome -- net_amount: $300,000.01 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 6
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $180,000.01
```


## Art. 25.5 — reducción por inicio de actividad

```catala
#[test]
declaration scope Test_W2BI05_StartupReduction10Percent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_StartupReduction10Percent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: OrdinaryBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 5
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $9,000.00
```

```catala
#[test]
declaration scope Test_W2BI05_StartupReduction15Percent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_StartupReduction15Percent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: OrdinaryBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals true
  definition result.first_positive_period_ordinal equals 5
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $8,500.00
```

```catala
#[test]
declaration scope Test_W2BI05_StartupReductionFormerEmployerException:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome

scope Test_W2BI05_StartupReductionFormerEmployerException:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: OrdinaryBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals true
  definition result.first_positive_period_ordinal equals 5
  definition result.more_than_half_of_income_from_former_employer equals true
  assertion result.net_business_income = $10,000.00
```
