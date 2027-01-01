# Tests Coder — W2-BI-23

Umbrales: 18 %, 23 %, $1,530.00, $1,955.00, $36,000.00, $68,000.00, 36 años, $3,000.00. Clases: negative_money.


> Using Bizkaia_housing_deductions
> Using Fiscal_types

## Artículo 87 — adquisición de vivienda habitual

```catala
#[test]
declaration scope Test_W2BI23_87_Edad_35:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Edad_35:
  definition result.investment_amount equals $10,000.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 35
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.4: edad inferior a 36 años elige el 23 % y el máximo anual de 1.955 euros.
  assertion result.housing_acquisition_deduction = $1,955.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Edad_36:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Edad_36:
  definition result.investment_amount equals $10,000.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.4: edad inferior a 36 años elige el 23 % y el máximo anual de 1.955 euros.
  assertion result.housing_acquisition_deduction = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Edad_37:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Edad_37:
  definition result.investment_amount equals $10,000.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 37
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.4: edad inferior a 36 años elige el 23 % y el máximo anual de 1.955 euros.
  assertion result.housing_acquisition_deduction = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Tope_Global_35999_99:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Tope_Global_35999_99:
  definition result.investment_amount equals $35,999.99
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 40
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.3: límite global de 36.000 euros deducidos a lo largo de los ejercicios.
  assertion result.housing_acquisition_deduction = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Tope_Global_36000_00:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Tope_Global_36000_00:
  definition result.investment_amount equals $36,000.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 40
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.3: límite global de 36.000 euros deducidos a lo largo de los ejercicios.
  assertion result.housing_acquisition_deduction = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Tope_Global_36000_01:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Tope_Global_36000_01:
  definition result.investment_amount equals $36,000.01
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 40
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.3: límite global de 36.000 euros deducidos a lo largo de los ejercicios.
  assertion result.housing_acquisition_deduction = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Base_67999_99:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Base_67999_99:
  definition result.investment_amount equals $8,500.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 40
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $67,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.10: suma de bases liquidables no superior a 68.000 euros.
  assertion result.housing_acquisition_deduction = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Base_68000_00:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Base_68000_00:
  definition result.investment_amount equals $8,500.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 40
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.10: suma de bases liquidables no superior a 68.000 euros.
  assertion result.housing_acquisition_deduction = $1,530.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Base_68000_01:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Base_68000_01:
  definition result.investment_amount equals $8,500.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 40
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 87.10: suma de bases liquidables no superior a 68.000 euros.
  assertion result.housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Dinero_Negativo:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Dinero_Negativo:
  definition result.investment_amount equals -$1.00
  definition result.interest_amount equals -$1.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 40
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Arts. 87.1 y 87.9 y ADR 003 §4.1: importes negativos no generan deducción.
  assertion result.housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI23_87bis_Tope_16666_66:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction
scope Test_W2BI23_87bis_Tope_16666_66:
  definition result.rehabilitation_amount equals $16,666.66
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  # Art. 87 bis: 18 % con máximo de 3.000 euros anuales.
  assertion result.rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI23_87bis_Tope_16666_67:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction
scope Test_W2BI23_87bis_Tope_16666_67:
  definition result.rehabilitation_amount equals $16,666.67
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  # Art. 87 bis: 18 % con máximo de 3.000 euros anuales.
  assertion result.rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI23_87bis_Tope_16666_68:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction
scope Test_W2BI23_87bis_Tope_16666_68:
  definition result.rehabilitation_amount equals $16,666.68
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  # Art. 87 bis: 18 % con máximo de 3.000 euros anuales.
  assertion result.rehabilitation_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI23_87bis_Sin_Requisito:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction
scope Test_W2BI23_87bis_Sin_Requisito:
  definition result.rehabilitation_amount equals $1,000.00
  definition result.exempt_subsidies equals $0.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals false
  # Art. 87 bis: requiere determinar el rendimiento neto conforme a los apartados 2 a 5 del art. 32.
  assertion result.rehabilitation_deduction = $0.00
```



```catala
#[test]
declaration scope Test_W2BI23_87_Collective_Incremented:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Collective_Incremented:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $23.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Housing_Account_Exclusion:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Housing_Account_Exclusion:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.housing_account_deposit equals true
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Reinvestment_Reduces_Global_Cap:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Reinvestment_Reduces_Global_Cap:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 36
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.housing_account_deposit equals false
  definition result.exempt_reinvestment_gain equals $10,000.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $34,200.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI23_87_Under36_Housing_Account_Exclusion:
  output result scope Bizkaia_housing_deductions.BizkaiaHousingAcquisitionDeduction
scope Test_W2BI23_87_Under36_Housing_Account_Exclusion:
  definition result.investment_amount equals $100.00
  definition result.interest_amount equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.taxpayer_age equals 35
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.housing_account_deposit equals true
  definition result.exempt_reinvestment_gain equals $0.00
  definition result.acquisition_year equals false
  definition result.prior_years_deductions equals $0.00
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 1.0
  assertion result.housing_acquisition_deduction = $18.00
```

# Regresión precedencia `of` (art. 87 bis NF Bizkaia): el suelo $0 de la base de la deducción
# por rehabilitación protegida debe aplicar a (importe rehabilitación − subvenciones exentas),
# no solo al importe de rehabilitación. Con el agrupamiento anterior,
# `Money.max of $0, A - B` se leía como `(Money.max of $0, A) - B`: con subvenciones superiores
# al importe de rehabilitación, la base quedaba negativa y la deducción salía negativa.

```catala
#[test]
declaration scope Test_W2BI23_87bis_Subsidies_Exceed_Rehabilitation:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction
scope Test_W2BI23_87bis_Subsidies_Exceed_Rehabilitation:
  # Art. 87 bis: «de las cantidades citadas se restará el importe de las subvenciones… exentas».
  # Base = max(0, 1.000 − 1.500) = 0 → deducción = min(3.000, 18% × 0) = 0.
  # Con el agrupamiento anterior: max(0, 1.000) − 1.500 = −500 → 18% × (−500) = −90 → min(3.000, −90) = −90.
  definition result.rehabilitation_amount equals $1,000.00
  definition result.exempt_subsidies equals $1,500.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  assertion result.rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI23_87bis_Subsidies_Equal_Rehabilitation:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction
scope Test_W2BI23_87bis_Subsidies_Equal_Rehabilitation:
  # Frontera: base = max(0, 1.000 − 1.000) = 0 → deducción = 0.
  definition result.rehabilitation_amount equals $1,000.00
  definition result.exempt_subsidies equals $1,000.00
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  assertion result.rehabilitation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI23_87bis_Subsidies_Below_Rehabilitation:
  output result scope Bizkaia_housing_deductions.BizkaiaProtectedRehabilitationDeduction
scope Test_W2BI23_87bis_Subsidies_Below_Rehabilitation:
  # Base = max(0, 1.000 − 999.99) = 0,01 → 18% × 0,01 = 0,0018 → redondeo único a $0.00.
  # Ambos agrupamientos dan lo mismo aquí (A − B > 0).
  definition result.rehabilitation_amount equals $1,000.00
  definition result.exempt_subsidies equals $999.99
  definition result.income_determined_under_article_32_sections_2_to_5 equals true
  assertion result.rehabilitation_deduction = $0.00
```
