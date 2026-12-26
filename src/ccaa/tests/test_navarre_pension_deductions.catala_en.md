> Using Navarre_pension_deductions

# Tests de frontera — W2-NA-40

Cada umbral de `$15,400.00`, `$21,619.59` y `$30,800.00` se prueba en `u-0.01`, `u` y `u+0.01`, además de cero. Los casos con días cero y dinero negativo ejercitan las dos clases de borde declaradas.

```catala
#[test]
declaration scope Test_W2NA40_T0_Below:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T0_Below:
  definition result.widowhood_pension_annual_amount equals $15,399.99
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.01
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T0_At:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T0_At:
  definition result.widowhood_pension_annual_amount equals $15,400.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T0_Above:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T0_Above:
  definition result.widowhood_pension_annual_amount equals $15,400.01
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T0_Zero:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T0_Zero:
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T1_Below:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T1_Below:
  definition result.widowhood_pension_annual_amount equals $1,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $20,619.58
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.01
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T1_At:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T1_At:
  definition result.widowhood_pension_annual_amount equals $1,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $20,619.59
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T1_Above:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T1_Above:
  definition result.widowhood_pension_annual_amount equals $1,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $20,619.60
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T1_Zero:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T1_Zero:
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_T2_Below:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T2_Below:
  definition result.widowhood_pension_annual_amount equals $1,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $29,799.99
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.01
  assertion result.income_limit = $30,800.00
```

```catala
#[test]
declaration scope Test_W2NA40_T2_At:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T2_At:
  definition result.widowhood_pension_annual_amount equals $1,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $29,800.00
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $30,800.00
```

```catala
#[test]
declaration scope Test_W2NA40_T2_Above:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T2_Above:
  definition result.widowhood_pension_annual_amount equals $1,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $29,800.01
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $30,800.00
```

```catala
#[test]
declaration scope Test_W2NA40_T2_Zero:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_T2_Zero:
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $30,800.00
```

```catala
#[test]
declaration scope Test_W2NA40_DivisoresCeroYDineroNegativo:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_DivisoresCeroYDineroNegativo:
  definition result.widowhood_pension_annual_amount equals -$1.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals -$2.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 0
  definition result.days_in_tax_period equals 0
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_W2NA40_AnticipoYPatrimonio:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_AnticipoYPatrimonio:
  definition result.widowhood_pension_annual_amount equals $10,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals true
  assertion result.pension_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA40_ProrateoIncompatibilidad:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions

scope Test_W2NA40_ProrateoIncompatibilidad:
  definition result.widowhood_pension_annual_amount equals $10,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $0.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 182
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $2,707.40
```
```catala
#[test]
declaration scope Test_W2NA40_Ordinary_Pension_Not_Above_Minimum:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_W2NA40_Ordinary_Pension_Not_Above_Minimum:
  definition result.widowhood_pension_annual_amount equals $14,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14,000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
```
```catala
#[test]
declaration scope Test_W2NA40_SOVI_Does_Not_Use_Ordinary_Minimum_Gate:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_W2NA40_SOVI_Does_Not_Use_Ordinary_Minimum_Gate:
  definition result.widowhood_pension_annual_amount equals $15,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $15,400.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals true
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $400.00
```
