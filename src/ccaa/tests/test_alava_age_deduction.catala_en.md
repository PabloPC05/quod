> Using Alava_age_deduction

# W2-VI-11 · Edad y opción incompatible por viudedad · Coder

```catala
#[test]
declaration scope Test_VI11_age_0:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_0:
  definition result.birth_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age_64:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_64:
  definition result.birth_date equals |1962-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age_65:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_65:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age_66:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_66:
  definition result.birth_date equals |1960-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age_74:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_74:
  definition result.birth_date equals |1952-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age_75:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_75:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $714.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age_76:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_76:
  definition result.birth_date equals |1950-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $714.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_birthday_65_14:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_birthday_65_14:
  definition result.birth_date equals |1961-06-15|
  definition result.accrual_date equals |2026-06-14|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_birthday_65_15:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_birthday_65_15:
  definition result.birth_date equals |1961-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_birthday_65_16:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_birthday_65_16:
  definition result.birth_date equals |1961-06-15|
  definition result.accrual_date equals |2026-06-16|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_birthday_75_14:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_birthday_75_14:
  definition result.birth_date equals |1951-06-15|
  definition result.accrual_date equals |2026-06-14|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_birthday_75_15:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_birthday_75_15:
  definition result.birth_date equals |1951-06-15|
  definition result.accrual_date equals |2026-06-15|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $714.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_birthday_75_16:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_birthday_75_16:
  definition result.birth_date equals |1951-06-15|
  definition result.accrual_date equals |2026-06-16|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $714.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_0:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_0:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_19999_99:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_19999_99:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $19,999.99
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_20000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_20000:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_20000_01:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_20000_01:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.01
  assertion result.age_deduction = ($1 * (393.0 - 0.0393 * 0.01))
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_25000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_25000:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $25,000.00
  assertion result.age_deduction = $196.50
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_29999_99:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_29999_99:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $29,999.99
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_30000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_30000:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $30,000.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age65_30000_01:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age65_30000_01:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $30,000.01
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_0:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_0:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $714.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_19999_99:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_19999_99:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $19,999.99
  assertion result.age_deduction = $714.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_20000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_20000:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.00
  assertion result.age_deduction = $714.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_20000_01:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_20000_01:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.01
  assertion result.age_deduction = ($1 * (714.0 - 0.0714 * 0.01))
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_25000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_25000:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $25,000.00
  assertion result.age_deduction = $357.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_29999_99:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_29999_99:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $29,999.99
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_30000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_30000:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $30,000.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age75_30000_01:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age75_30000_01:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $30,000.01
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_widow_0:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_0:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_VI11_widow_19999_99:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_19999_99:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $19,999.99
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_VI11_widow_20000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_20000:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_VI11_widow_20000_01:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_20000_01:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.01
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = ($1 * (200.0 - 0.0200 * 0.01))
```

```catala
#[test]
declaration scope Test_VI11_widow_25000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_25000:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $25,000.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_VI11_widow_29999_99:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_29999_99:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $29,999.99
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_widow_30000:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_30000:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $30,000.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_widow_30000_01:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow_30000_01:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $30,000.01
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_age:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $22,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.compensatory_pension_and_alimony_reduction equals $5,000.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_widow:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_widow:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $22,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.compensatory_pension_and_alimony_reduction equals $5,000.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals true
  assertion result.age_deduction_base = $20,000.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $100.00
```

```catala
#[test]
declaration scope Test_VI11_conviction:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_conviction:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $22,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.compensatory_pension_and_alimony_reduction equals $5,000.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals true
  definition result.elect_widowhood_if_both equals true
  assertion result.age_deduction_base = $20,000.00
  assertion result.age_deduction = $393.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_first_euro_fraction_age65:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_first_euro_fraction_age65:
  definition result.birth_date equals |1961-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.15
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.15
  assertion result.age_deduction = $392.99
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_first_euro_fraction_age75:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_first_euro_fraction_age75:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.15
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.15
  assertion result.age_deduction = $713.99
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_first_euro_fraction_widow:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_first_euro_fraction_widow:
  definition result.birth_date equals |1971-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $20,000.15
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $20,000.15
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $200.00
```

```catala
#[test]
declaration scope Test_VI11_age_only:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_age_only:
  definition result.birth_date equals |1951-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $31,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $6,000.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals true
  assertion result.age_deduction_base = $25,000.00
  assertion result.age_deduction = $357.00
  assertion result.widowhood_deduction = $0.00
```

```catala
#[test]
declaration scope Test_VI11_negative:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_negative:
  definition result.birth_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals (-$5,000.00)
  definition result.savings_tax_base equals $21,000.00
  definition result.compensatory_pension_and_alimony_reduction equals (-$50.00)
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $21,000.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $180.00
```

```catala
#[test]
declaration scope Test_VI11_conviction_only:
  output result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_VI11_conviction_only:
  definition result.birth_date equals |2026-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals true
  definition result.elect_widowhood_if_both equals false
  assertion result.age_deduction_base = $0.00
  assertion result.age_deduction = $0.00
  assertion result.widowhood_deduction = $0.00
```
