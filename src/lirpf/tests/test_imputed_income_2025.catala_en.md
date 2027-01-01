> Using Imputed_income_2025

# Tests de frontera — W1-10: arts. 85 a 92 LIRPF

Cada umbral del texto legal se prueba en `0`, `u - 0.01`, `u` y `u + 0.01` cuando tiene sentido aritmético: períodos 10 (art. 85.1) y 13 (DA 55.ª) de la valoración colectiva, días 14, porcentajes 50, 75, 15 y 85, y el umbral de 3.000 euros del art. 90.5. El 2 por ciento y el 1,1 por ciento del art. 85.1 son tipos, no umbrales de activación: cada hipótesis tiene su propio caso con el importe exacto.

```catala
#[test]
declaration scope Test_Art85_Urban_Two_Percent_Full_Year_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Urban_Two_Percent_Full_Year_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $2,000.00
```

```catala
#[test]
declaration scope Test_Art85_Rustic_With_Non_Essential_Constructions_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Rustic_With_Non_Essential_Constructions_2025:
  definition result.is_urban_estate equals false
  definition result.is_rustic_estate_with_non_essential_constructions equals true
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $2,000.00
```

```catala
#[test]
declaration scope Test_Art85_Collective_Valuation_Period_Zero_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Collective_Valuation_Period_Zero_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Present content 0
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $1,100.00
```

```catala
#[test]
declaration scope Test_Art85_Collective_Valuation_Period_Ten_Boundary_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Collective_Valuation_Period_Ten_Boundary_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Present content 10
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $1,100.00
```

```catala
#[test]
declaration scope Test_Art85_Collective_Valuation_Period_Eleven_Outside_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Collective_Valuation_Period_Eleven_Outside_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Present content 11
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  # DA 55.ª LIRPF (períodos 2023 a 2025): con 11 períodos la valoración colectiva
  # entró en vigor en 2014 (2025 - 11), a partir del 1-1-2012, así que el 1,1 % del
  # art. 85 también resulta de aplicación. Valor esperado corregido de $2,000.00 a
  # $1,100.00 por esta disposición (antes solo se modelaba el plazo de diez
  # períodos del art. 85.1).
  assertion result.imputed_real_estate_income = $1,100.00
```

```catala
#[test]
declaration scope Test_DA55_Collective_Valuation_Period_Thirteen_Boundary_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_DA55_Collective_Valuation_Period_Thirteen_Boundary_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  # DA 55.ª: 13 períodos = en vigor desde el 1-1-2012 (2025 - 2012), el límite de la
  # disposición; el plazo de diez períodos del art. 85.1 ya no lo cubre.
  definition result.periods_since_collective_valuation_in_force equals Present content 13
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $1,100.00
```

```catala
#[test]
declaration scope Test_DA55_Collective_Valuation_Period_Fourteen_Outside_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_DA55_Collective_Valuation_Period_Fourteen_Outside_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  # DA 55.ª: 14 períodos = en vigor en 2011 (2025 - 14), anterior al 1-1-2012: queda
  # fuera de la disposición y del plazo de diez períodos del art. 85.1, así que
  # aplica el 2 % general.
  definition result.periods_since_collective_valuation_in_force equals Present content 14
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $2,000.00
```

```catala
#[test]
declaration scope Test_Art85_Missing_Cadastral_Value_Verified_Value_Greater_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Missing_Cadastral_Value_Verified_Value_Greater_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Absent
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $120,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $660.00
```

```catala
#[test]
declaration scope Test_Art85_Missing_Cadastral_Value_Price_Greater_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Missing_Cadastral_Value_Price_Greater_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Absent
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $120,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $660.00
```

```catala
#[test]
declaration scope Test_Art85_Missing_Cadastral_Value_Tie_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Missing_Cadastral_Value_Tie_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Absent
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $120,000.00
  definition result.acquisition_or_consideration_value equals $120,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $660.00
```

```catala
#[test]
declaration scope Test_Art85_Cadastral_Value_Zero_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Cadastral_Value_Zero_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $0.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $0.00
  definition result.acquisition_or_consideration_value equals $0.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Cadastral_Value_Not_Notified_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Cadastral_Value_Not_Notified_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals false
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $550.00
```

```catala
#[test]
declaration scope Test_Art85_Proration_One_Day_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Proration_One_Day_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 1
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $5.48
```

```catala
#[test]
declaration scope Test_Art85_Proration_Half_Year_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Proration_Half_Year_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 182
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $997.26
```

```catala
#[test]
declaration scope Test_Art85_Single_Rounding_Of_The_Coefficient_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

# Divergencia D-3a del ADR 003 (§3.c): el art. 85.1 describe un solo importe —el
# 2 por ciento del valor catastral correspondiente a los días de devengo—, así que
# el tipo y la fracción de año se componen en `decimal` y la base se multiplica una
# sola vez. Con 1.000,25 euros de base y medio año (183 de 366 días), el producto
# intermedio 1.000,25 * 2 % = 20,005 euros redondearía a 20,01 y el segundo
# producto 20,01 * 0,5 = 10,005 a 10,01; la cadena en `decimal` da 1.000,25 * 1 % =
# 10,0025 y un único redondeo de 10,00 euros.
scope Test_Art85_Single_Rounding_Of_The_Coefficient_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $1,000.25
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $1,000.25
  definition result.acquisition_or_consideration_value equals $1,000.25
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 183
  definition result.tax_period_days equals 366
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $10.00
```

```catala
#[test]
declaration scope Test_Art85_Excluded_Habitual_Dwelling_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Excluded_Habitual_Dwelling_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals true
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Excluded_Economic_Activity_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Excluded_Economic_Activity_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals true
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Excluded_Capital_Income_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Excluded_Capital_Income_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals true
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Excluded_Non_Built_Land_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Excluded_Non_Built_Land_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals true
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Excluded_Neither_Urban_Nor_Rustic_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Excluded_Neither_Urban_Nor_Rustic_2025:
  definition result.is_urban_estate equals false
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Under_Construction_No_Income_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Under_Construction_No_Income_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals true
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals false
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Shared_Use_Right_Zero_Days_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Shared_Use_Right_Zero_Days_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals true
  definition result.shared_use_right_annual_days equals 0
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Shared_Use_Right_Thirteen_Days_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Shared_Use_Right_Thirteen_Days_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals true
  definition result.shared_use_right_annual_days equals 13
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Shared_Use_Right_Fourteen_Days_Boundary_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Shared_Use_Right_Fourteen_Days_Boundary_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals true
  definition result.shared_use_right_annual_days equals 14
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $0.00
```

```catala
#[test]
declaration scope Test_Art85_Shared_Use_Right_Fifteen_Days_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Shared_Use_Right_Fifteen_Days_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Present content $100,000.00
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $100,000.00
  definition result.acquisition_or_consideration_value equals $100,000.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals true
  definition result.shared_use_right_annual_days equals 15
  definition result.shared_use_right_acquisition_price equals $0.00
  assertion result.imputed_real_estate_income = $82.19
```

```catala
#[test]
declaration scope Test_Art85_Shared_Use_Right_Without_Cadastral_Value_2025:
  output result scope Imputed_income_2025.ImputedRealEstateIncome2025

scope Test_Art85_Shared_Use_Right_Without_Cadastral_Value_2025:
  definition result.is_urban_estate equals true
  definition result.is_rustic_estate_with_non_essential_constructions equals false
  definition result.affected_to_economic_activity equals false
  definition result.generates_capital_income equals false
  definition result.is_habitual_dwelling equals false
  definition result.is_non_built_land equals false
  definition result.under_construction_or_not_susceptible_of_use equals false
  definition result.cadastral_value equals Absent
  definition result.cadastral_value_notified equals true
  definition result.value_verified_by_administration equals $0.00
  definition result.acquisition_or_consideration_value equals $0.00
  definition result.periods_since_collective_valuation_in_force equals Absent
  definition result.imputed_days equals 365
  definition result.tax_period_days equals 365
  definition result.is_shared_use_right equals true
  definition result.shared_use_right_annual_days equals 365
  definition result.shared_use_right_acquisition_price equals $50,000.00
  assertion result.imputed_real_estate_income = $550.00
```

```catala
#[test]
declaration scope Test_Art89_Equal_Parts_Two_Members_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Equal_Parts_Two_Members_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.income_attribution_applies = true
  assertion result.attribution_share = 0.5
  assertion result.attributed_income = $5,000.00
  assertion result.member_withholding_share = $1,000.00
```

```catala
#[test]
declaration scope Test_Art89_Pacts_Recorded_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Pacts_Recorded_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals true
  definition result.pact_attribution_share equals 0.3
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.attributed_income = $3,000.00
  assertion result.member_withholding_share = $600.00
```

```catala
#[test]
declaration scope Test_Art89_Equal_Parts_Three_Members_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Equal_Parts_Three_Members_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 3
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.attributed_income = $3,333.33
  assertion result.member_withholding_share = $666.67
```

```catala
#[test]
declaration scope Test_Art89_Equal_Parts_Single_Member_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Equal_Parts_Single_Member_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 1
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.attributed_income = $10,000.00
  assertion result.member_withholding_share = $2,000.00
```

```catala
#[test]
declaration scope Test_Art87_Agrarian_Transformation_Company_Excluded_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art87_Agrarian_Transformation_Company_Excluded_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals true
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.income_attribution_applies = false
  assertion result.attributed_income = $0.00
  assertion result.information_return_required = false
```

```catala
#[test]
declaration scope Test_Art86_Not_An_Attribution_Entity_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art86_Not_An_Attribution_Entity_2025:
  definition result.is_income_attribution_entity equals false
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.income_attribution_applies = false
  assertion result.attributed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art90_Information_Return_With_Economic_Activity_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art90_Information_Return_With_Economic_Activity_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.information_return_required = true
```

```catala
#[test]
declaration scope Test_Art90_Information_Return_Income_Zero_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art90_Information_Return_Income_Zero_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $0.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals false
  assertion result.information_return_required = false
```

```catala
#[test]
declaration scope Test_Art90_Information_Return_2999_99_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art90_Information_Return_2999_99_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $2,999.99
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals false
  assertion result.information_return_required = false
```

```catala
#[test]
declaration scope Test_Art90_Information_Return_3000_Boundary_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art90_Information_Return_3000_Boundary_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $3,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals false
  assertion result.information_return_required = false
```

```catala
#[test]
declaration scope Test_Art90_Information_Return_3000_01_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art90_Information_Return_3000_01_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $3,000.01
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals false
  assertion result.information_return_required = true
```

```catala
#[test]
declaration scope Test_Art90_Information_Return_3000_01_With_Activity_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art90_Information_Return_3000_01_With_Activity_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $3,000.01
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $0.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.information_return_required = true
```

```catala
#[test]
declaration scope Test_Art89_Foreign_Negative_Income_Capped_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Foreign_Negative_Income_Capped_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $1,000.00
  definition result.foreign_negative_income equals $1,500.00
  definition result.exercises_economic_activity equals true
  assertion result.computable_foreign_income = $0.00
```

```catala
#[test]
declaration scope Test_Art89_Foreign_Negative_Income_Zero_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Foreign_Negative_Income_Zero_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $1,000.00
  definition result.foreign_negative_income equals $0.00
  definition result.exercises_economic_activity equals true
  assertion result.computable_foreign_income = $1,000.00
```

```catala
#[test]
declaration scope Test_Art89_Foreign_Negative_Income_Equal_Positives_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Foreign_Negative_Income_Equal_Positives_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals false
  definition result.foreign_positive_income equals $1,000.00
  definition result.foreign_negative_income equals $1,000.00
  definition result.exercises_economic_activity equals true
  assertion result.computable_foreign_income = $0.00
```

```catala
#[test]
declaration scope Test_Art89_Foreign_Convention_No_Limit_2025:
  output result scope Imputed_income_2025.IncomeAttributionRegime2025

scope Test_Art89_Foreign_Convention_No_Limit_2025:
  definition result.is_income_attribution_entity equals true
  definition result.is_agrarian_transformation_company equals false
  definition result.entity_total_income equals $10,000.00
  definition result.members_count equals 2
  definition result.attribution_pacts_recorded equals false
  definition result.pact_attribution_share equals 0.5
  definition result.withholding_on_entity_income equals $2,000.00
  definition result.country_has_convention_with_information_exchange_clause equals true
  definition result.foreign_positive_income equals $1,000.00
  definition result.foreign_negative_income equals $1,500.00
  definition result.exercises_economic_activity equals true
  assertion result.computable_foreign_income = -$500.00
```

```catala
#[test]
declaration scope Test_Art91_Participation_Zero_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Participation_Zero_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.5
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art91_Participation_49_99_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Participation_49_99_2025:
  definition result.entity_participation equals 0.4999
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.5
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art91_Participation_50_Boundary_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Participation_50_Boundary_2025:
  definition result.entity_participation equals 0.5
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.5
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $100,000.00
```

```catala
#[test]
declaration scope Test_Art91_Participation_50_01_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Participation_50_01_2025:
  definition result.entity_participation equals 0.5001
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.5
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $100,000.00
```

```catala
#[test]
declaration scope Test_Art91_Tax_Paid_74999_99_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Tax_Paid_74999_99_2025:
  definition result.entity_participation equals 0.5
  definition result.taxes_paid_by_non_resident_entity equals $74,999.99
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.5
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $100,000.00
```

```catala
#[test]
declaration scope Test_Art91_Tax_Paid_75000_Boundary_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Tax_Paid_75000_Boundary_2025:
  definition result.entity_participation equals 0.5
  definition result.taxes_paid_by_non_resident_entity equals $75,000.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.5
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art91_Tax_Paid_75000_01_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Tax_Paid_75000_01_2025:
  definition result.entity_participation equals 0.5
  definition result.taxes_paid_by_non_resident_entity equals $75,000.01
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.5
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art91_Total_Income_No_Means_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Total_Income_No_Means_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $200,000.00
```

```catala
#[test]
declaration scope Test_Art91_Group_Means_Accredited_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Group_Means_Accredited_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals true
  definition result.positive_income_from_sources_art_91_3 equals $40,000.00
  definition result.positive_income_from_source_art_91_3_i equals $10,000.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $40,000.00
```

```catala
#[test]
declaration scope Test_Art91_Own_Means_De_Minimis_Below_14999_99_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Own_Means_De_Minimis_Below_14999_99_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $100,000.00
  definition result.entity_has_material_and_personal_means equals true
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $14,999.99
  definition result.positive_income_from_source_art_91_3_i equals $2,000.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $2,000.00
```

```catala
#[test]
declaration scope Test_Art91_Own_Means_De_Minimis_15000_Boundary_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Own_Means_De_Minimis_15000_Boundary_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $100,000.00
  definition result.entity_has_material_and_personal_means equals true
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $15,000.00
  definition result.positive_income_from_source_art_91_3_i equals $2,000.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $15,000.00
```

```catala
#[test]
declaration scope Test_Art91_Own_Means_De_Minimis_Above_15000_01_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Own_Means_De_Minimis_Above_15000_01_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $100,000.00
  definition result.entity_has_material_and_personal_means equals true
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $15,000.01
  definition result.positive_income_from_source_art_91_3_i equals $2,000.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $15,000.01
```

```catala
#[test]
declaration scope Test_Art91_Source_I_Always_Imputed_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Source_I_Always_Imputed_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $100,000.00
  definition result.entity_has_material_and_personal_means equals true
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $7,500.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $7,500.00
```

```catala
#[test]
declaration scope Test_Art91_De_Minimis_Zero_Income_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_De_Minimis_Zero_Income_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals true
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art91_Proportional_To_Participation_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Proportional_To_Participation_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals true
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $100,000.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.3
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $30,000.00
```

```catala
#[test]
declaration scope Test_Art91_Capped_At_Total_Income_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_Capped_At_Total_Income_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals true
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $300,000.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $200,000.00
```

```catala
#[test]
declaration scope Test_Art91_European_Entity_Exclusion_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art91_European_Entity_Exclusion_2025:
  definition result.entity_participation equals 1.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $100,000.00
  definition result.non_resident_entity_total_income equals $200,000.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 1.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals true
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $0.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.cfc_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art92_Image_Rights_Imputation_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Image_Rights_Imputation_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $12,850.00
```

```catala
#[test]
declaration scope Test_Art92_No_Prior_Consideration_Deduction_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_No_Prior_Consideration_Deduction_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals false
  assertion result.image_rights_imputed_income = $17,850.00
```

```catala
#[test]
declaration scope Test_Art92_Threshold_84999_99_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Threshold_84999_99_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $84,999.99
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $12,850.00
```

```catala
#[test]
declaration scope Test_Art92_Threshold_85000_Boundary_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Threshold_85000_Boundary_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $85,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art92_Threshold_85000_01_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Threshold_85000_01_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $85,000.01
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art92_Threshold_Zero_Employment_Income_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Threshold_Zero_Employment_Income_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $12,850.00
```

```catala
#[test]
declaration scope Test_Art92_Consideration_Zero_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Consideration_Zero_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $85,000.00
  definition result.image_rights_consideration_paid_by_entity equals $0.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art92_No_Image_Rights_Cession_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_No_Image_Rights_Cession_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals false
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art92_No_Employment_Relationship_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_No_Employment_Relationship_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals false
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art92_Cession_Not_Obtained_By_Employer_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Cession_Not_Obtained_By_Employer_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals false
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $5,000.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

Fronteras del suelo en $0 del art. 92.3. El umbral es «contraprestación obtenida = contraprestación satisfecha + ingreso a cuenta»: los cuatro puntos (`0`, `u - 0.01`, `u`, `u + 0.01`) y el contraejemplo del fuzzing.


```catala
#[test]
declaration scope Test_Art92_Minoration_Equals_Amount_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Minoration_Equals_Amount_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $17,850.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

```catala
#[test]
declaration scope Test_Art92_Minoration_Amount_Minus_0_01_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Minoration_Amount_Minus_0_01_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $17,849.99
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.01
```

```catala
#[test]
declaration scope Test_Art92_Minoration_Amount_Plus_0_01_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Minoration_Amount_Plus_0_01_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $80,000.00
  definition result.image_rights_consideration_paid_by_entity equals $15,000.00
  definition result.image_rights_payment_on_account equals $2,850.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $17,850.01
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```

Contraejemplo mínimo del fuzzing de la Wave Gate 3: un euro de contraprestación, sin ingreso a cuenta, con 99 euros obtenidos antes por el contribuyente. Antes devolvía -$98.00; el exceso no se arrastra ni resta.

```catala
#[test]
declaration scope Test_Art92_Minoration_Exceeds_Amount_2025:
  output result scope Imputed_income_2025.ImageRightsAndCFC2025

scope Test_Art92_Minoration_Exceeds_Amount_2025:
  definition result.entity_participation equals 0.0
  definition result.taxes_paid_by_non_resident_entity equals $0.00
  definition result.taxes_due_under_corporate_tax_rules equals $0.00
  definition result.non_resident_entity_total_income equals $0.00
  definition result.entity_has_material_and_personal_means equals false
  definition result.accredited_group_means_or_valid_economic_motives equals false
  definition result.positive_income_from_sources_art_91_3 equals $0.00
  definition result.positive_income_from_source_art_91_3_i equals $0.00
  definition result.participation_in_results equals 0.0
  definition result.eu_or_eea_entity_with_accredited_activity_or_iic equals false
  definition result.image_rights_ceded_or_authorised equals true
  definition result.employment_relationship_with_paying_entity equals true
  definition result.image_rights_obtained_by_employer_or_related_entity equals true
  definition result.employment_income_from_paying_entity equals $0.00
  definition result.image_rights_consideration_paid_by_entity equals $1.00
  definition result.image_rights_payment_on_account equals $0.00
  definition result.image_rights_consideration_obtained_by_taxpayer equals $99.00
  definition result.image_rights_consideration_obtained_while_taxpayer equals true
  assertion result.image_rights_imputed_income = $0.00
```
