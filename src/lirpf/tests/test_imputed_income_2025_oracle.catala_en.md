> Using Imputed_income_2025

# Oracle ciego 2025: artículo 85 LIRPF

Casos calculados desde el artículo 85 fijado en `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`.

```catala
#[test]
declaration scope ImputedIncomeOracle_2025:
  output ordinary content Imputed_income_2025.ImputedRealEstateIncome2025
  output revised content Imputed_income_2025.ImputedRealEstateIncome2025
  output missing_cadastral_value content Imputed_income_2025.ImputedRealEstateIncome2025
  output zero_days content Imputed_income_2025.ImputedRealEstateIncome2025
  output excluded content Imputed_income_2025.ImputedRealEstateIncome2025

scope ImputedIncomeOracle_2025:
  definition ordinary equals output of Imputed_income_2025.ImputedRealEstateIncome2025 with {
    -- is_urban_estate: true
    -- is_rustic_estate_with_non_essential_constructions: false
    -- affected_to_economic_activity: false
    -- generates_capital_income: false
    -- is_habitual_dwelling: false
    -- is_non_built_land: false
    -- under_construction_or_not_susceptible_of_use: false
    -- cadastral_value: Present content $100,000.00
    -- cadastral_value_notified: true
    -- value_verified_by_administration: $0.00
    -- acquisition_or_consideration_value: $100,000.00
    -- periods_since_collective_valuation_in_force: Present content 11
    -- imputed_days: 183
    -- tax_period_days: 365
    -- is_shared_use_right: false
    -- shared_use_right_annual_days: 0
    -- shared_use_right_acquisition_price: $0.00
  }
  # DA 55.ª LIRPF (períodos 2023 a 2025): con 11 períodos la valoración colectiva
  # entró en vigor en 2014 (2025 - 11), a partir del 1-1-2012, así que el tipo
  # aplicable es el 1,1 % y no el 2 % general del art. 85.1. Valor esperado
  # corregido de $1,002.74 a $551.51 (100.000 × 1,1 % × 183/365) por esta
  # disposición, que este oracle ciego no tenía en cuenta al calcularlo solo
  # desde el artículo 85.
  assertion ordinary.imputed_real_estate_income = $551.51

  definition revised equals output of Imputed_income_2025.ImputedRealEstateIncome2025 with {
    -- is_urban_estate: true
    -- is_rustic_estate_with_non_essential_constructions: false
    -- affected_to_economic_activity: false
    -- generates_capital_income: false
    -- is_habitual_dwelling: false
    -- is_non_built_land: false
    -- under_construction_or_not_susceptible_of_use: false
    -- cadastral_value: Present content $100,000.00
    -- cadastral_value_notified: true
    -- value_verified_by_administration: $0.00
    -- acquisition_or_consideration_value: $100,000.00
    -- periods_since_collective_valuation_in_force: Present content 10
    -- imputed_days: 365
    -- tax_period_days: 365
    -- is_shared_use_right: false
    -- shared_use_right_annual_days: 0
    -- shared_use_right_acquisition_price: $0.00
  }
  assertion revised.imputed_real_estate_income = $1,100.00

  definition missing_cadastral_value equals output of Imputed_income_2025.ImputedRealEstateIncome2025 with {
    -- is_urban_estate: true
    -- is_rustic_estate_with_non_essential_constructions: false
    -- affected_to_economic_activity: false
    -- generates_capital_income: false
    -- is_habitual_dwelling: false
    -- is_non_built_land: false
    -- under_construction_or_not_susceptible_of_use: false
    -- cadastral_value: Absent
    -- cadastral_value_notified: false
    -- value_verified_by_administration: $0.00
    -- acquisition_or_consideration_value: $200,000.00
    -- periods_since_collective_valuation_in_force: Absent
    -- imputed_days: 365
    -- tax_period_days: 365
    -- is_shared_use_right: false
    -- shared_use_right_annual_days: 0
    -- shared_use_right_acquisition_price: $0.00
  }
  assertion missing_cadastral_value.imputed_real_estate_income = $1,100.00

  definition zero_days equals output of Imputed_income_2025.ImputedRealEstateIncome2025 with {
    -- is_urban_estate: true
    -- is_rustic_estate_with_non_essential_constructions: false
    -- affected_to_economic_activity: false
    -- generates_capital_income: false
    -- is_habitual_dwelling: false
    -- is_non_built_land: false
    -- under_construction_or_not_susceptible_of_use: false
    -- cadastral_value: Present content $100,000.00
    -- cadastral_value_notified: true
    -- value_verified_by_administration: $0.00
    -- acquisition_or_consideration_value: $100,000.00
    -- periods_since_collective_valuation_in_force: Present content 11
    -- imputed_days: 0
    -- tax_period_days: 365
    -- is_shared_use_right: false
    -- shared_use_right_annual_days: 0
    -- shared_use_right_acquisition_price: $0.00
  }
  assertion zero_days.imputed_real_estate_income = $0.00

  definition excluded equals output of Imputed_income_2025.ImputedRealEstateIncome2025 with {
    -- is_urban_estate: true
    -- is_rustic_estate_with_non_essential_constructions: false
    -- affected_to_economic_activity: false
    -- generates_capital_income: false
    -- is_habitual_dwelling: true
    -- is_non_built_land: false
    -- under_construction_or_not_susceptible_of_use: false
    -- cadastral_value: Present content $100,000.00
    -- cadastral_value_notified: true
    -- value_verified_by_administration: $0.00
    -- acquisition_or_consideration_value: $100,000.00
    -- periods_since_collective_valuation_in_force: Present content 11
    -- imputed_days: 365
    -- tax_period_days: 365
    -- is_shared_use_right: false
    -- shared_use_right_annual_days: 0
    -- shared_use_right_acquisition_price: $0.00
  }
  assertion excluded.imputed_real_estate_income = $0.00
```
