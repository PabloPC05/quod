> Using Alava_employment_income

# W2-VI-02 · Integración del rendimiento íntegro del trabajo

ADR 081 · CCAA_ALAVA 18 · CCAA_ALAVA 19 · CCAA_ALAVA 20

```catala
#[test]
declaration scope Test_Alava_02_Zero_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Zero_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals []
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $0.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Ordinary_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Ordinary_Oracle:
  definition result.ordinary_employment_income equals $100.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Ordinary
      -- gross_amount: $50.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $150.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Negative_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Negative_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Ordinary
      -- gross_amount: -$1.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $0.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_IrregularCapZero_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_IrregularCapZero_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $0.00
      -- generation_period_years: 3.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $0.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_BenefitCapZero_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_BenefitCapZero_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $0.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $0.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_IrregularCapBelow_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_IrregularCapBelow_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $299,999.99
      -- generation_period_years: 3.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $179,999.99)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_BenefitCapBelow_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_BenefitCapBelow_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $299,999.99
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $209,999.99)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_IrregularCapAt_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_IrregularCapAt_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $300,000.00
      -- generation_period_years: 3.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $180,000.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_BenefitCapAt_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_BenefitCapAt_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $300,000.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $210,000.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_IrregularCapAbove_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_IrregularCapAbove_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $300,000.01
      -- generation_period_years: 3.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $180,000.01)
  assertion (result.reduced_integration_excess = $0.01)

#[test]
declaration scope Test_Alava_02_BenefitCapAbove_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_BenefitCapAbove_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $300,000.01
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $210,000.01)
  assertion (result.reduced_integration_excess = $0.01)

#[test]
declaration scope Test_Alava_02_Period2Below_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Period2Below_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 1.99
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Premium2Below_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Premium2Below_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 1.99
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Option2Below_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Option2Below_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 1.99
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Period2At_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Period2At_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 2.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Premium2At_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Premium2At_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 2.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Option2At_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Option2At_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 2.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Period2Above_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Period2Above_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 2.01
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Premium2Above_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Premium2Above_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 2.01
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Option2Above_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Option2Above_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 2.01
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Period5Below_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Period5Below_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 4.99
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Premium5Below_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Premium5Below_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 4.99
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Option5Below_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Option5Below_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 4.99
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Period5At_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Period5At_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 5.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Premium5At_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Premium5At_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 5.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Option5At_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Option5At_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 5.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Period5Above_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Period5Above_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 5.01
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $50.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Premium5Above_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Premium5Above_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 5.01
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $25.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Option5Above_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Option5Above_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $100.00
      -- generation_period_years: 5.01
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $50.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_NoPeriod_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_NoPeriod_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_RecentPremium_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_RecentPremium_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Recurring_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Recurring_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 6.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Notorious_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Notorious_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $50.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_ContractBefore_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_ContractBefore_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 6.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_ContractAt_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_ContractAt_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 6.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $25.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_ContractAfter_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_ContractAfter_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 6.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $25.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_OptionSimple_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_OptionSimple_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 6.0
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 6
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $700.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_OptionHeld_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_OptionHeld_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 6.0
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 6
      -- held_three_years: true
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $700.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_OptionOffered_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_OptionOffered_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 6.0
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 6
      -- held_three_years: false
      -- uniform_offer: true
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $700.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_OptionDouble_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_OptionDouble_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 6.0
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 6
      -- held_three_years: true
      -- uniform_offer: true
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $500.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_OptionAnnual_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_OptionAnnual_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.StockOption
      -- gross_amount: $1,000.00
      -- generation_period_years: 6.0
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: true
      -- generation_years_for_limit: 6
      -- held_three_years: true
      -- uniform_offer: true
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: false
      -- disability_or_dependency: false
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $100.00
  assertion (result.gross_employment_income = $1,000.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_CapitalShort_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_CapitalShort_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_CapitalLong_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_CapitalLong_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $70.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Subsequent_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Subsequent_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
      -- notoriously_irregular: false
      -- periodic_or_recurring: false
      -- granted_annually: false
      -- generation_years_for_limit: 0
      -- held_three_years: false
      -- uniform_offer: false
      -- first_benefit_for_contingency: false
      -- first_contribution_more_than_two_years_ago: true
      -- disability_or_dependency: true
      -- employer_premiums_imputed: false
      -- insurance_contract_date: Absent
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_RegularContract_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_RegularContract_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 1.0
      -- regular_contract_over_eight_years: true
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $25.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_Disability_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_Disability_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredDisability
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_QualifiedDisability_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_QualifiedDisability_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredDisability
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: true
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $25.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_UnallocatedDisability_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_UnallocatedDisability_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredDisability
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- insurance_contract_date: Present content |1994-12-31|
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: true
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_UnallocatedRetirement_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_UnallocatedRetirement_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- insurance_contract_date: Present content |1994-12-31|
      -- premium_age_years: 6.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $60.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_UnallocatedRecent_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_UnallocatedRecent_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100.00
      -- generation_period_years: 0.0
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
      -- insurance_contract_date: Present content |1994-12-31|
      -- premium_age_years: 2.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $100.00)
  assertion (result.reduced_integration_excess = $0.00)

#[test]
declaration scope Test_Alava_02_SingleRounding_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_SingleRounding_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $0.01
      -- generation_period_years: 6.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $0.01
      -- generation_period_years: 6.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $0.01)
  assertion (result.reduced_integration_excess = $0.00)

# a) 200000 × 0.50 + 100000 × 0.60 + 100000 = 260000.  b) + c) 150000 × 0.25 + 100000 × 0.60 + 50000 × 0.70 + 150000 = 282500.
#[test]
declaration scope Test_Alava_02_BothCapsAndPriority_Oracle:
  result scope Alava_employment_income.AlavaEmploymentGrossIncome

scope Test_Alava_02_BothCapsAndPriority_Oracle:
  definition result.ordinary_employment_income equals $0.00
  definition result.employment_income_items equals [
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $200,000.00
      -- generation_period_years: 3.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.CapitalBenefit
      -- gross_amount: $200,000.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $100,000.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 3.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.Irregular
      -- gross_amount: $200,000.00
      -- generation_period_years: 6.0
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
      -- premium_age_years: 0.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    };
    Alava_employment_income.AlavaEmploymentIncomeItem {
      -- kind: Alava_employment_income.AlavaEmploymentIncomeKind.InsuredRetirement
      -- gross_amount: $150,000.00
      -- generation_period_years: 0.0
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
      -- premium_age_years: 6.0
      -- regular_contract_over_eight_years: false
      -- disability_degree_qualifies: false
    }
  ]
  definition result.regulatory_limit_per_generation_year equals $0.00
  assertion (result.gross_employment_income = $542,500.00)
  assertion (result.reduced_integration_excess = $250,000.00)
```
