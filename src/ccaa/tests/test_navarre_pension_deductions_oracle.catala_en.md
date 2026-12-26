> Using Navarre_pension_deductions

# Tests (Oracle) — Navarra W2-NA-38..40

**Oracle ciego.** Las expectativas se calcularon desde los artículos fijados del TRLFIRPF de Navarra y las interfaces congeladas de `docs/wave2_backlog/navarra.json`.

## W2-NA-40 — art. 68

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Widowhood_Minimum_Gap:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Widowhood_Minimum_Gap:
  # Minimum annual amount 14,000 minus 15,400 is a negative difference of 1,400; deduction amount is its absolute shortfall.
  definition result.widowhood_pension_annual_amount equals $10000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals true
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $1,400.00
  assertion result.income_limit = $21,619.59
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Retirement_Below_Reference:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Retirement_Below_Reference:
  # 15,400 - 15,000 = 400.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15000.00
  definition result.minimum_annual_pension_amount equals $14000.00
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
  assertion result.pension_deduction = $400.00
  assertion result.income_limit = $21,619.59
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Reference_Threshold_Zero:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Reference_Threshold_Zero:
  # At the 15,400 reference amount the difference is zero.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15400.00
  definition result.minimum_annual_pension_amount equals $14000.00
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
declaration scope Test_Oracle_Navarre_W2NA40_Family_Income_Limit:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Family_Income_Limit:
  # Family unit selects 30,800 as the limit; pension shortfall is 400.
  definition result.widowhood_pension_annual_amount equals $15000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals true
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $1,400.00
  assertion result.income_limit = $30,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Income_Limit_At_Individual:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Income_Limit_At_Individual:
  # The minimum pension amount is 14,000; 14,000 + 6,219.59 + 1,400 = 21,619.59.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15000.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals true
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $6219.59
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $1,400.00
  assertion result.income_limit = $21,619.59
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Income_Limit_Over_Individual:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Income_Limit_Over_Individual:
  # Excess over 21,619.59 is 0.41, reducing 400 by 0.41.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15000.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals true
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $6220.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $1,399.59
  assertion result.income_limit = $21,619.59
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Family_Income_Limit_At:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Family_Income_Limit_At:
  # 15,000 + 15,400 + 400 = 30,800; deduction is eliminated only by inclusion of the deduction itself.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15000.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $15400.00
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $400.00
  assertion result.income_limit = $30,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Wealth_Tax_Excludes:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Wealth_Tax_Excludes:
  # Obligation to file wealth tax disallows deduction.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15000.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals true
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals true
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Advance_Paid_Excludes:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Advance_Paid_Excludes:
  # Advance payment means no deduction against differential tax.
  definition result.widowhood_pension_annual_amount equals $10000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals true
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals true
  assertion result.pension_deduction = $0.00
  assertion result.income_limit = $21,619.59
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Proration_Half_Year:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Proration_Half_Year:
  # 400 × 182 / 365 = 199.452054..., rounded once to 199.45.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15000.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 182
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $199.45
  assertion result.income_limit = $21,619.59
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Zero_Divisor:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Zero_Divisor:
  # Zero period and zero entitled days must not divide by zero.
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15000.00
  definition result.minimum_annual_pension_amount equals $14000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals true
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $0.00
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
declaration scope Test_Oracle_Navarre_W2NA40_Negative_Pension:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Negative_Pension:
  # Negative money input exercises the statutory nonnegative deduction floor.
  definition result.widowhood_pension_annual_amount equals -$100.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14000.00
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
declaration scope Test_Oracle_Navarre_W2NA40_Reference_Below:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Reference_Below:
  definition result.widowhood_pension_annual_amount equals $15,399.99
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
  assertion result.pension_deduction = $0.01
  assertion result.income_limit = $21,619.59
```

## Fronteras declaradas de W2-NA-40

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Reference_Above:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Reference_Above:
  definition result.widowhood_pension_annual_amount equals $0.00
  definition result.retirement_pension_annual_amount equals $15,400.01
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
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Individual_Limit_Under:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Individual_Limit_Under:
  definition result.widowhood_pension_annual_amount equals $15,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14,000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $6,219.58
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $400.00
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Individual_Limit_Over:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Individual_Limit_Over:
  definition result.widowhood_pension_annual_amount equals $15,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14,000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $6,219.60
  definition result.family_unit_limit_applies equals false
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $399.99
  assertion result.income_limit = $21,619.59
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Family_Limit_Under:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Family_Limit_Under:
  definition result.widowhood_pension_annual_amount equals $15,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14,000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $15,399.99
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $400.00
  assertion result.income_limit = $30,800.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Family_Limit_Over:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Family_Limit_Over:
  definition result.widowhood_pension_annual_amount equals $15,000.00
  definition result.retirement_pension_annual_amount equals $0.00
  definition result.minimum_annual_pension_amount equals $14,000.00
  definition result.gender_gap_and_maternity_complements equals $0.00
  definition result.is_sovi_pension equals false
  definition result.has_right_to_minimum_complements equals false
  definition result.concurrent_pensions_amount equals $0.00
  definition result.other_income_excluding_pensions equals $15,400.01
  definition result.family_unit_limit_applies equals true
  definition result.obliged_to_file_wealth_tax equals false
  definition result.days_entitled_to_pension equals 365
  definition result.days_in_tax_period equals 365
  definition result.social_guaranteed_income_days equals 0
  definition result.advance_payment_received equals false
  assertion result.pension_deduction = $399.99
  assertion result.income_limit = $30,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA40_Ordinary_Pension_Not_Above_Minimum:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_Ordinary_Pension_Not_Above_Minimum:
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
declaration scope Test_Oracle_Navarre_W2NA40_SOVI_Does_Not_Use_Ordinary_Minimum_Gate:
  output result scope Navarre_pension_deductions.NavarrePensionDeductions
scope Test_Oracle_Navarre_W2NA40_SOVI_Does_Not_Use_Ordinary_Minimum_Gate:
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
