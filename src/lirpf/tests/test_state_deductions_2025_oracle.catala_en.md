> Using State_deductions_2025

# Oracle ciego 2025: arts. 67–70 y disposición transitoria 18.ª LIRPF

Fuentes: `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`, arts. 67–70 y DT 18.ª. Para la letra
68.3.a), se prueban los tipos 80 % hasta 250 euros, 40 % para el resto y 45 % para donación
recurrente, conforme a la regla de mecenazgo 2025 especificada para este Oracle.

```catala
#[test]
declaration scope StartupBaseWithinPatrimonyOracle_2025:
  output result scope State_deductions_2025.StartupInvestmentDeduction2025

scope StartupBaseWithinPatrimonyOracle_2025:
  definition result.subscription_amounts_paid equals $20,000.00
  definition result.amounts_with_regional_deduction equals $0.00
  definition result.entity_and_holding_requirements_failed equals false
  definition result.patrimony_at_period_start equals $100,000.00
  definition result.patrimony_at_period_end equals $120,000.00
  assertion result.startup_investment_deduction_base = $20,000.00
  assertion result.startup_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope StartupPatrimonyNoIncreaseOracle_2025:
  output result scope State_deductions_2025.StartupInvestmentDeduction2025

scope StartupPatrimonyNoIncreaseOracle_2025:
  definition result.subscription_amounts_paid equals $20,000.00
  definition result.amounts_with_regional_deduction equals $0.00
  definition result.entity_and_holding_requirements_failed equals false
  definition result.patrimony_at_period_start equals $100,000.00
  definition result.patrimony_at_period_end equals $119,999.98
  assertion result.startup_investment_deduction = $0.00
```

```catala
#[test]
declaration scope StartupRequirementsFailOracle_2025:
  output result scope State_deductions_2025.StartupInvestmentDeduction2025

scope StartupRequirementsFailOracle_2025:
  definition result.subscription_amounts_paid equals $20,000.00
  definition result.amounts_with_regional_deduction equals $0.00
  definition result.entity_and_holding_requirements_failed equals true
  definition result.patrimony_at_period_start equals $100,000.00
  definition result.patrimony_at_period_end equals $150,000.00
  assertion result.startup_investment_deduction = $0.00
```

```catala
#[test]
declaration scope DonationsFirstTierAt250Oracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsFirstTierAt250Oracle_2025:
  definition result.ley_49_2002_deduction_base equals $250.00
  definition result.ley_49_2002_effective_rate equals 0.80
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.ley_49_2002_deduction = $200.00
  assertion result.applied_deduction_base = $250.00
  assertion result.donations_deduction = $200.00
```

```catala
#[test]
declaration scope DonationsBelowFirstTierOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsBelowFirstTierOracle_2025:
  definition result.ley_49_2002_deduction_base equals $249.99
  definition result.ley_49_2002_effective_rate equals 0.80
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.ley_49_2002_deduction = $199.99
  assertion result.applied_deduction_base = $249.99
  assertion result.donations_deduction = $199.99
```

```catala
#[test]
declaration scope DonationsAboveFirstTierOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsAboveFirstTierOracle_2025:
  definition result.ley_49_2002_deduction_base equals $251.00
  definition result.ley_49_2002_effective_rate equals 0.7984063745
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.ley_49_2002_deduction = $200.40
  assertion result.applied_deduction_base = $251.00
  assertion result.donations_deduction = $200.40
```

```catala
#[test]
declaration scope DonationsJustAboveFirstTierOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsJustAboveFirstTierOracle_2025:
  definition result.ley_49_2002_deduction_base equals $250.01
  definition result.ley_49_2002_effective_rate equals 0.79998400064
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.ley_49_2002_deduction = $200.00
  assertion result.applied_deduction_base = $250.01
  assertion result.donations_deduction = $200.00
```

```catala
#[test]
declaration scope DonationsBaseLimitOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsBaseLimitOracle_2025:
  definition result.ley_49_2002_deduction_base equals $1,000.00
  definition result.ley_49_2002_effective_rate equals 0.80
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.applied_deduction_base = $100.00
  assertion result.ley_49_2002_deduction = $80.00
  assertion result.donations_deduction = $80.00
```

```catala
#[test]
declaration scope DonationsZeroOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsZeroOracle_2025:
  definition result.ley_49_2002_deduction_base equals $0.00
  definition result.ley_49_2002_effective_rate equals 0.80
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.applied_deduction_base = $0.00
  assertion result.donations_deduction = $0.00
```

```catala
#[test]
declaration scope DonationsBaseLimitBelowCentOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsBaseLimitBelowCentOracle_2025:
  definition result.ley_49_2002_deduction_base equals $99.99
  definition result.ley_49_2002_effective_rate equals 0.80
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.applied_deduction_base = $99.99
  assertion result.donations_deduction = $79.99
```

```catala
#[test]
declaration scope DonationsBaseLimitAboveCentOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsBaseLimitAboveCentOracle_2025:
  definition result.ley_49_2002_deduction_base equals $100.01
  definition result.ley_49_2002_effective_rate equals 0.80
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.applied_deduction_base = $100.00
  assertion result.donations_deduction = $80.00
```

```catala
#[test]
declaration scope DonationsRecurring45PercentOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope DonationsRecurring45PercentOracle_2025:
  definition result.ley_49_2002_deduction_base equals $300.00
  definition result.ley_49_2002_effective_rate equals 0.45
  definition result.donations_to_foundations_and_public_utility_associations equals $0.00
  definition result.political_party_dues_and_contributions equals $0.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.ley_49_2002_deduction = $135.00
  assertion result.donations_deduction = $135.00
```

```catala
#[test]
declaration scope OtherDonationRatesOracle_2025:
  output result scope State_deductions_2025.DonationsDeduction2025

scope OtherDonationRatesOracle_2025:
  definition result.ley_49_2002_deduction_base equals $100.00
  definition result.ley_49_2002_effective_rate equals 0.00
  definition result.donations_to_foundations_and_public_utility_associations equals $100.00
  definition result.political_party_dues_and_contributions equals $100.00
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  assertion result.ley_49_2002_deduction = $0.00
  assertion result.donations_deduction = $30.00
```

```catala
#[test]
declaration scope ResidenceDeductionCapMinusCentOracle_2025:
  output result scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

scope ResidenceDeductionCapMinusCentOracle_2025:
  definition result.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition result.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.deduction_practiced_before_2013 equals true
  definition result.article_68_1_2_2012_wording_applied equals false
  definition result.amounts_paid_in_the_period equals $9,039.99
  definition result.transitional_housing_deduction_rate equals 0.075
  definition result.maximum_annual_deduction_base equals $9,040.00
  definition result.patrimony_at_period_start equals Absent
  definition result.patrimony_at_period_end equals Absent
  definition result.interest_and_financing_expenses equals Absent
  assertion result.primary_residence_transitional_deduction_base = $9,039.99
  assertion result.primary_residence_transitional_deduction = $678.00
```

```catala
#[test]
declaration scope ResidenceDeductionAtCapOracle_2025:
  output result scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

scope ResidenceDeductionAtCapOracle_2025:
  definition result.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition result.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.deduction_practiced_before_2013 equals true
  definition result.article_68_1_2_2012_wording_applied equals false
  definition result.amounts_paid_in_the_period equals $9,040.00
  definition result.transitional_housing_deduction_rate equals 0.075
  definition result.maximum_annual_deduction_base equals $9,040.00
  definition result.patrimony_at_period_start equals Absent
  definition result.patrimony_at_period_end equals Absent
  definition result.interest_and_financing_expenses equals Absent
  assertion result.primary_residence_transitional_deduction_base = $9,040.00
  assertion result.primary_residence_transitional_deduction = $678.00
```

```catala
#[test]
declaration scope ResidenceDeductionAboveCapOracle_2025:
  output result scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

scope ResidenceDeductionAboveCapOracle_2025:
  definition result.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition result.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.deduction_practiced_before_2013 equals true
  definition result.article_68_1_2_2012_wording_applied equals false
  definition result.amounts_paid_in_the_period equals $9,040.01
  definition result.transitional_housing_deduction_rate equals 0.075
  definition result.maximum_annual_deduction_base equals $9,040.00
  definition result.patrimony_at_period_start equals Absent
  definition result.patrimony_at_period_end equals Absent
  definition result.interest_and_financing_expenses equals Absent
  assertion result.primary_residence_transitional_deduction_base = $9,040.00
  assertion result.primary_residence_transitional_deduction = $678.00
```

```catala
#[test]
declaration scope ResidenceDeductionNoPriorEligibilityOracle_2025:
  output result scope State_deductions_2025.PrimaryResidenceTransitionalDeduction2025

scope ResidenceDeductionNoPriorEligibilityOracle_2025:
  definition result.housing_acquired_or_construction_amounts_paid_before_2013 equals true
  definition result.rehabilitation_or_extension_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.disability_adaptation_amounts_paid_before_2013_with_works_finished_before_2017 equals false
  definition result.deduction_practiced_before_2013 equals false
  definition result.article_68_1_2_2012_wording_applied equals false
  definition result.amounts_paid_in_the_period equals $9,040.00
  definition result.transitional_housing_deduction_rate equals 0.075
  definition result.maximum_annual_deduction_base equals $9,040.00
  definition result.patrimony_at_period_start equals Absent
  definition result.patrimony_at_period_end equals Absent
  definition result.interest_and_financing_expenses equals Absent
  assertion result.primary_residence_transitional_deduction = $0.00
```

```catala
#[test]
declaration scope StateNetLiabilityHalfOtherDeductionsOracle_2025:
  output result scope State_deductions_2025.StateNetTaxLiability2025

scope StateNetLiabilityHalfOtherDeductionsOracle_2025:
  definition result.state_gross_tax equals $500.00
  definition result.article_68_1_deduction equals $100.00
  definition result.article_68_2_to_68_5_deductions equals $200.00
  assertion result.state_net_tax_liability = $300.00
```

```catala
#[test]
declaration scope StateNetLiabilityFloorOracle_2025:
  output result scope State_deductions_2025.StateNetTaxLiability2025

scope StateNetLiabilityFloorOracle_2025:
  definition result.state_gross_tax equals $100.00
  definition result.article_68_1_deduction equals $200.00
  definition result.article_68_2_to_68_5_deductions equals $200.00
  assertion result.state_net_tax_liability = $0.00
```
