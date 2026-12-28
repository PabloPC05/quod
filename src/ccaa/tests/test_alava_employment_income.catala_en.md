> Using Alava_employment_income

# W2-VI-02 · Integración del rendimiento íntegro del trabajo · Coder

```catala
#[test]
declaration scope Test_VI02_empty:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_empty:
  definition result.ordinary_employment_income equals $230.00
  definition result.employment_income_items equals []
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $230.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_ordinary:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_ordinary:
  definition result.ordinary_employment_income equals $230.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Ordinary
      -- gross_amount: $80.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Ordinary
      -- gross_amount: (-$100.00)
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $310.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_irregular_0:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_irregular_0:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $0.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: true
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $0.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_capital_0:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_capital_0:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $0.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: true
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: true
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $0.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_irregular_299999_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_irregular_299999_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $299,999.99
      -- generation_period_years: 0.0000
      -- notoriously_irregular: true
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $150,000.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_capital_299999_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_capital_299999_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $299,999.99
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: true
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: true
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $209,999.99
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_irregular_300000:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_irregular_300000:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $300,000.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: true
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $150,000.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_capital_300000:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_capital_300000:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $300,000.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: true
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: true
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $210,000.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_irregular_300000_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_irregular_300000_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $300,000.01
      -- generation_period_years: 0.0000
      -- notoriously_irregular: true
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $150,000.01
  assertion result.reduced_integration_excess = $0.01
```

```catala
#[test]
declaration scope Test_VI02_capital_300000_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_capital_300000_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $300,000.01
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: true
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: true
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $210,000.01
  assertion result.reduced_integration_excess = $0.01
```

```catala
#[test]
declaration scope Test_VI02_years_0:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_years_0:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_premium_0:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_premium_0:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_0:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_0:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_years_1_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_years_1_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 1.9900
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_premium_1_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_premium_1_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 1.9900
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_1_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_1_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 1.9900
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 1
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_years_2:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_years_2:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 2.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_premium_2:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_premium_2:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 2.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_2:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_2:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 2.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 2
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_years_2_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_years_2_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 2.0100
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_premium_2_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_premium_2_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 2.0100
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_2_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_2_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 2.0100
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 2
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_years_4_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_years_4_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 4.9900
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_premium_4_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_premium_4_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 4.9900
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_4_99:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_4_99:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 4.9900
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 4
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_years_5:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_years_5:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 5.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_premium_5:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_premium_5:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 5.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_5:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_5:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 5.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 5
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_years_5_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_years_5_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 5.0100
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $50.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_premium_5_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_premium_5_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 5.0100
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $25.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_5_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_5_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 5.0100
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 5
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion result.gross_employment_income = $50.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_contract_1994_12_30:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_contract_1994_12_30:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |1994-12-30|
      -- premium_age_years: 6.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $60.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_contract_1994_12_31:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_contract_1994_12_31:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |1994-12-31|
      -- premium_age_years: 6.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $25.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_contract_1995_01_01:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_contract_1995_01_01:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |1995-01-01|
      -- premium_age_years: 6.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $25.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_recurring:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_recurring:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 6.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: true
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $100.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_first_payment:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_first_payment:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: true
      -- first_contribution_more_than_two_years_ago: true
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: true
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: true
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $270.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_doubled:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_doubled:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 3.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 3
      -- held_three_years: true
      -- uniform_offer: true
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $250.00
  assertion result.gross_employment_income = $600.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_held:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_held:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 3.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 3
      -- held_three_years: true
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $250.00
  assertion result.gross_employment_income = $700.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_uniform:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_uniform:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 3.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 3
      -- held_three_years: false
      -- uniform_offer: true
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $250.00
  assertion result.gross_employment_income = $700.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_option_annual:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_option_annual:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 3.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: true
      -- generation_years_for_limit: 3
      -- held_three_years: true
      -- uniform_offer: true
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $250.00
  assertion result.gross_employment_income = $1,000.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_disability:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_disability:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredDisability
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: true
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredDisability
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredDisability
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $145.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_regular_contract:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_regular_contract:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: true
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 6.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $85.00
  assertion result.reduced_integration_excess = $0.00
```

```catala
#[test]
declaration scope Test_VI02_independent_caps:
  output result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_VI02_independent_caps:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals
    [Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: CapitalBenefit
      -- gross_amount: $100,000.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: true
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: true
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $200,000.00
      -- generation_period_years: 4.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredDisability
      -- gross_amount: $100,000.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Irregular
      -- gross_amount: $200,000.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: true
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: InsuredRetirement
      -- gross_amount: $150,000.00
      -- generation_period_years: 0.0000
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: true
      -- insurance_contract_date: Present content |2001-01-01|
      -- premium_age_years: 6.0000
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion result.gross_employment_income = $442,500.00
  assertion result.reduced_integration_excess = $150,000.00
```
