> Using Bizkaia_business_income
> Using Fiscal_types

# Oracle W2-BI-05 — rendimiento de actividades y afectación (arts. 25–26 NF 13/2013)

Los rendimientos irregulares se integran al 60 % cuando la generación supera dos años y al 50 % si supera cinco años o son notoriamente irregulares. El límite anual de 300.000 euros se aplica a la cuantía con integración reducida; el exceso integra al 100 %. La reducción de inicio del 10 % (15 % si mujer) se prueba aparte.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI05_Operations_Zero:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Operations_Zero:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = true
  assertion result.net_business_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Operations_599999_99:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Operations_599999_99:
  definition result.volume_of_operations_previous_year equals $599,999.99
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = true
  assertion result.net_business_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Operations_600000:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Operations_600000:
  definition result.volume_of_operations_previous_year equals $600,000.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = true
  assertion result.net_business_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Operations_600000_01:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Operations_600000_01:
  definition result.volume_of_operations_previous_year equals $600,000.01
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = false
  assertion result.net_business_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Primary_Sector_Exclusion:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Primary_Sector_Exclusion:
  definition result.volume_of_operations_previous_year equals $100,000.00
  definition result.primary_sector_activity equals true
  definition result.business_income_items equals []
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = false
  assertion result.net_business_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Irregular_Zero:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Irregular_Zero:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.IrregularBusinessIncome -- net_amount: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Irregular_300000_Minus_Cent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Irregular_300000_Minus_Cent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.IrregularBusinessIncome -- net_amount: $299,999.99 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $150,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Irregular_300000:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Irregular_300000:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.IrregularBusinessIncome -- net_amount: $300,000.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $150,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Irregular_300000_Plus_Cent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Irregular_300000_Plus_Cent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.IrregularBusinessIncome -- net_amount: $300,000.01 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $150,000.01

#[test]
declaration scope Test_Bizkaia_W2BI05_Integration_60_Percent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Integration_60_Percent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.IrregularBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $6,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Integration_50_Percent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Integration_50_Percent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.IrregularBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $5,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Ordinary_Income_Without_Reduction:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Ordinary_Income_Without_Reduction:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.OrdinaryBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: true }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $10,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Startup_Ten_Percent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Startup_Ten_Percent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.OrdinaryBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: true }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 1
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $9,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Startup_Woman_Fifteen_Percent:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Startup_Woman_Fifteen_Percent:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.OrdinaryBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: true }]
  definition result.taxpayer_is_woman equals true
  definition result.first_positive_period_ordinal equals 1
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.net_business_income = $8,500.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Former_Employer_Exclusion:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Former_Employer_Exclusion:
  definition result.volume_of_operations_previous_year equals $0.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.OrdinaryBusinessIncome -- net_amount: $10,000.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: true }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 1
  definition result.more_than_half_of_income_from_former_employer equals true
  assertion result.net_business_income = $10,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Affected_Asset_Normal:
  output result scope Bizkaia_business_income.BizkaiaAffectedAssets
scope Test_Bizkaia_W2BI05_Affected_Asset_Normal:
  definition result.asset_acquisition_value equals $100,000.00
  definition result.accumulated_depreciation equals $20,000.00
  definition result.normal_estimation_modality equals true
  definition result.years_since_affectation equals 4
  definition result.reinvested_in_new_assets equals false
  definition result.sold_before_three_years_from_the_affectation equals false
  assertion result.asset_book_value = $80,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Affected_Asset_Simplified:
  output result scope Bizkaia_business_income.BizkaiaAffectedAssets
scope Test_Bizkaia_W2BI05_Affected_Asset_Simplified:
  definition result.asset_acquisition_value equals $100,000.00
  definition result.accumulated_depreciation equals $20,000.00
  definition result.normal_estimation_modality equals false
  definition result.years_since_affectation equals 4
  definition result.reinvested_in_new_assets equals false
  definition result.sold_before_three_years_from_the_affectation equals false
  assertion result.asset_book_value = $80,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Affected_Asset_Sold_Early_No_Reinvestment:
  output result scope Bizkaia_business_income.BizkaiaAffectedAssets
scope Test_Bizkaia_W2BI05_Affected_Asset_Sold_Early_No_Reinvestment:
  definition result.asset_acquisition_value equals $100,000.00
  definition result.accumulated_depreciation equals $20,000.00
  definition result.normal_estimation_modality equals false
  definition result.years_since_affectation equals 2
  definition result.reinvested_in_new_assets equals false
  definition result.sold_before_three_years_from_the_affectation equals true
  assertion result.asset_book_value = $100,000.00

#[test]
declaration scope Test_Bizkaia_W2BI05_Negative_Money:
  output result scope Bizkaia_business_income.BizkaiaBusinessIncome
scope Test_Bizkaia_W2BI05_Negative_Money:
  definition result.volume_of_operations_previous_year equals -$1.00
  definition result.primary_sector_activity equals false
  definition result.business_income_items equals [Bizkaia_business_income.BizkaiaBusinessIncomeItem { -- kind: Bizkaia_business_income.BizkaiaBusinessIncomeKind.OrdinaryBusinessIncome -- net_amount: -$100.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: true }]
  definition result.taxpayer_is_woman equals false
  definition result.first_positive_period_ordinal equals 0
  definition result.more_than_half_of_income_from_former_employer equals false
  assertion result.simplified_modality_applicable = true
  assertion result.net_business_income = -$100.00
```
