> Using Bizkaia_employment_income
> Using Fiscal_types

# Tests de frontera — `Bizkaia_employment_income` (W2-BI-03)

Umbrales comprobados: 300.000 euros y los porcentajes del 50, 60 y 70 por 100.

```catala
#[test]
declaration scope Test_BI_Employment_300k_0:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_300k_0:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $0.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 0.000
```

```catala
#[test]
declaration scope Test_BI_Employment_300k_1:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_300k_1:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $299,999.99 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 209999.993
```

```catala
#[test]
declaration scope Test_BI_Employment_300k_2:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_300k_2:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $300,000.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 210000.000
```

```catala
#[test]
declaration scope Test_BI_Employment_300k_3:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_300k_3:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $300,000.01 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 210000.010
```

```catala
#[test]
declaration scope Test_BI_Employment_50pct_0:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_50pct_0:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $0.00 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 0.000
```

```catala
#[test]
declaration scope Test_BI_Employment_50pct_1:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_50pct_1:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $299,999.99 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 149999.995
```

```catala
#[test]
declaration scope Test_BI_Employment_50pct_2:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_50pct_2:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $300,000.00 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 150000.000
```

```catala
#[test]
declaration scope Test_BI_Employment_50pct_3:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_50pct_3:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $300,000.01 -- generation_period_years: 6 -- notoriously_irregular: true -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 150000.010
```

```catala
#[test]
declaration scope Test_BI_Employment_60pct_0:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_60pct_0:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 0.000
```

```catala
#[test]
declaration scope Test_BI_Employment_60pct_1:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_60pct_1:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $299,999.99 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 179999.994
```

```catala
#[test]
declaration scope Test_BI_Employment_60pct_2:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_60pct_2:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $300,000.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 180000.000
```

```catala
#[test]
declaration scope Test_BI_Employment_60pct_3:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_60pct_3:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: IrregularEmploymentIncome -- gross_amount: $300,000.01 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 180000.010
```

```catala
#[test]
declaration scope Test_BI_Employment_70pct_0:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_70pct_0:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $0.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 0.000
```

```catala
#[test]
declaration scope Test_BI_Employment_70pct_1:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_70pct_1:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $299,999.99 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 209999.993
```

```catala
#[test]
declaration scope Test_BI_Employment_70pct_2:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_70pct_2:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $300,000.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 210000.000
```

```catala
#[test]
declaration scope Test_BI_Employment_70pct_3:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_70pct_3:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals true
  definition result.premiums_more_than_two_years_ago equals true
  definition result.premiums_more_than_five_years_ago equals true
  definition result.more_than_eight_years_since_first_premium equals true
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $300,000.01 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.integrating_amount = 210000.010
```

```catala
#[test]
declaration scope Test_BI_Employment_Empty:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_Empty:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals []
  assertion result.gross_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_BI_Employment_Singleton:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_Singleton:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: $100.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.gross_employment_income = $100.00
```

```catala
#[test]
declaration scope Test_BI_Employment_Negative:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome

scope Test_BI_Employment_Negative:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $300,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: CapitalFormBenefit -- gross_amount: -$1.00 -- generation_period_years: 1 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: false }]
  assertion result.gross_employment_income = $0.00
```

```catala

#[test]
declaration scope Test_BI03_Stock_Option_Generation_Limit:
  output result scope Bizkaia_employment_income.BizkaiaEmploymentGrossIncome
scope Test_BI03_Stock_Option_Generation_Limit:
  definition result.taxpayer_age equals 40
  definition result.first_contribution_more_than_two_years_ago equals false
  definition result.premiums_more_than_two_years_ago equals false
  definition result.premiums_more_than_five_years_ago equals false
  definition result.more_than_eight_years_since_first_premium equals false
  definition result.disability_degree_qualifies equals false
  definition result.regulatory_limit_per_generation_year equals $10,000.00
  definition result.employment_income_items equals [Bizkaia_employment_income.BizkaiaEmploymentIncomeItem { -- kind: StockOptionExercise -- gross_amount: $100,000.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false -- stock_option_exercise: true }]
  assertion result.integrating_amount = 70000.000
  assertion result.gross_employment_income = $70,000.00
```
