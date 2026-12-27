> Using Withholdings_2025

Frontera Oracle del pago fraccionado del art. 110 RIRPF: `u = $100.00` de rendimiento neto
del período. Los casos existentes prueban `u - $0.01`, `u` y `u + $0.01`, además del caso `0`;
el porcentaje aplicable es el 20 %.

# Oracle ciego 2025: tipos fijos y pagos fraccionados

Tipos contrastados con el artículo 101 LIRPF; el pago fraccionado se calcula al 20 % del
rendimiento neto del período, según el artículo 110 RIRPF.

```catala
#[test]
declaration scope FixedWithholdingsOracle_2025:
  output movable_capital content Withholdings_2025.FixedWithholdings2025
  output professional_general content Withholdings_2025.FixedWithholdings2025
  output professional_start content Withholdings_2025.FixedWithholdings2025
  output urban_lease content Withholdings_2025.FixedWithholdings2025

scope FixedWithholdingsOracle_2025:
  definition movable_capital equals output of Withholdings_2025.FixedWithholdings2025 with {
    -- income_class: Withholdings_2025.WithholdingIncomeClass2025.MovableCapitalIncome
    -- capital_gain_not_computed_under_art_94_1_a: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- payer_net_turnover: $0.00
    -- payment_on_account_art_92_8: false
    -- pork_or_poultry_fattening_livestock: false
    -- prior_year_arts_works_gross_income: $0.00
    -- prior_year_economic_and_employment_gross_income: $0.00
    -- professional_seven_percent_rate_applies: false
    -- seven_percent_intellectual_property_rate_applies: false
  }
  assertion movable_capital.withholding_rate = 19%

  definition professional_general equals output of Withholdings_2025.FixedWithholdings2025 with {
    -- income_class: Withholdings_2025.WithholdingIncomeClass2025.ProfessionalActivity
    -- capital_gain_not_computed_under_art_94_1_a: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- payer_net_turnover: $0.00
    -- payment_on_account_art_92_8: false
    -- pork_or_poultry_fattening_livestock: false
    -- prior_year_arts_works_gross_income: $0.00
    -- prior_year_economic_and_employment_gross_income: $0.00
    -- professional_seven_percent_rate_applies: false
    -- seven_percent_intellectual_property_rate_applies: false
  }
  assertion professional_general.withholding_rate = 15%

  definition professional_start equals output of Withholdings_2025.FixedWithholdings2025 with {
    -- income_class: Withholdings_2025.WithholdingIncomeClass2025.ProfessionalActivity
    -- capital_gain_not_computed_under_art_94_1_a: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- payer_net_turnover: $0.00
    -- payment_on_account_art_92_8: false
    -- pork_or_poultry_fattening_livestock: false
    -- prior_year_arts_works_gross_income: $0.00
    -- prior_year_economic_and_employment_gross_income: $0.00
    -- professional_seven_percent_rate_applies: true
    -- seven_percent_intellectual_property_rate_applies: false
  }
  assertion professional_start.withholding_rate = 7%

  definition urban_lease equals output of Withholdings_2025.FixedWithholdings2025 with {
    -- income_class: Withholdings_2025.WithholdingIncomeClass2025.UrbanPropertyLease
    -- capital_gain_not_computed_under_art_94_1_a: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- payer_net_turnover: $0.00
    -- payment_on_account_art_92_8: false
    -- pork_or_poultry_fattening_livestock: false
    -- prior_year_arts_works_gross_income: $0.00
    -- prior_year_economic_and_employment_gross_income: $0.00
    -- professional_seven_percent_rate_applies: false
    -- seven_percent_intellectual_property_rate_applies: false
  }
  assertion urban_lease.withholding_rate = 19%
```

```catala
#[test]
declaration scope QuarterlyInstallmentsMod130Oracle_2025:
  output zero content Withholdings_2025.QuarterlyInstallmentsMod1302025
  output below content Withholdings_2025.QuarterlyInstallmentsMod1302025
  output at content Withholdings_2025.QuarterlyInstallmentsMod1302025
  output above content Withholdings_2025.QuarterlyInstallmentsMod1302025

scope QuarterlyInstallmentsMod130Oracle_2025:
  definition zero equals output of Withholdings_2025.QuarterlyInstallmentsMod1302025 with {
    -- economic_activity_net_income_for_period: $0.00
    -- professional_activity: true
    -- activity_started_during_period: false
    -- current_period_withheld_income_percentage: 0.00
    -- destines_amounts_to_housing_with_financing: false
    -- employment_income_with_art_88_1_communication: false
    -- foreseeable_gross_income_for_tax_period: $0.00
    -- housing_construction_or_extension: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- previous_installments_without_prior_year_minoracion: $0.00
    -- prior_year_net_income: $13,000.00
    -- prior_year_withheld_income_percentage: 0.00
    -- retentions_and_payments_on_account_for_period: $0.00
    -- two_or_more_activities_in_different_ordinals: false
    -- voluntary_higher_percentage: Absent
  }
  assertion zero.installment_payment = $0.00

  definition below equals output of Withholdings_2025.QuarterlyInstallmentsMod1302025 with {
    -- economic_activity_net_income_for_period: $99.99
    -- professional_activity: true
    -- activity_started_during_period: false
    -- current_period_withheld_income_percentage: 0.00
    -- destines_amounts_to_housing_with_financing: false
    -- employment_income_with_art_88_1_communication: false
    -- foreseeable_gross_income_for_tax_period: $0.00
    -- housing_construction_or_extension: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- previous_installments_without_prior_year_minoracion: $0.00
    -- prior_year_net_income: $13,000.00
    -- prior_year_withheld_income_percentage: 0.00
    -- retentions_and_payments_on_account_for_period: $0.00
    -- two_or_more_activities_in_different_ordinals: false
    -- voluntary_higher_percentage: Absent
  }
  assertion below.installment_payment = $20.00

  definition at equals output of Withholdings_2025.QuarterlyInstallmentsMod1302025 with {
    -- economic_activity_net_income_for_period: $100.00
    -- professional_activity: true
    -- activity_started_during_period: false
    -- current_period_withheld_income_percentage: 0.00
    -- destines_amounts_to_housing_with_financing: false
    -- employment_income_with_art_88_1_communication: false
    -- foreseeable_gross_income_for_tax_period: $0.00
    -- housing_construction_or_extension: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- previous_installments_without_prior_year_minoracion: $0.00
    -- prior_year_net_income: $13,000.00
    -- prior_year_withheld_income_percentage: 0.00
    -- retentions_and_payments_on_account_for_period: $0.00
    -- two_or_more_activities_in_different_ordinals: false
    -- voluntary_higher_percentage: Absent
  }
  assertion at.installment_payment = $20.00

  definition above equals output of Withholdings_2025.QuarterlyInstallmentsMod1302025 with {
    -- economic_activity_net_income_for_period: $100.01
    -- professional_activity: true
    -- activity_started_during_period: false
    -- current_period_withheld_income_percentage: 0.00
    -- destines_amounts_to_housing_with_financing: false
    -- employment_income_with_art_88_1_communication: false
    -- foreseeable_gross_income_for_tax_period: $0.00
    -- housing_construction_or_extension: false
    -- income_obtained_in_ceuta_or_melilla_with_deduction: false
    -- previous_installments_without_prior_year_minoracion: $0.00
    -- prior_year_net_income: $13,000.00
    -- prior_year_withheld_income_percentage: 0.00
    -- retentions_and_payments_on_account_for_period: $0.00
    -- two_or_more_activities_in_different_ordinals: false
    -- voluntary_higher_percentage: Absent
  }
  assertion above.installment_payment = $20.00
```
