> Using Alava_age_deduction

# W2-VI-11 · Edad y opción incompatible por viudedad

ADR 081 · CCAA_ALAVA 82 bis · CCAA_ALAVA 83

```catala
#[test]
declaration scope Test_Alava_11_Zero_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Zero_Oracle:
  definition result.birth_date equals |2026-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Eve65_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Eve65_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-29|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Birthday65_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Birthday65_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $393.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_After65_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_After65_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-07-01|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $393.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Eve75_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Eve75_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-29|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $393.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Birthday75_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Birthday75_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $714.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_After75_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_After75_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-07-01|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $714.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income20000Age65Below_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age65Below_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $19,999.99)
  assertion (result.age_deduction = $393.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income20000Age75Below_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age75Below_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $19,999.99)
  assertion (result.age_deduction = $714.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income20000Age40Below_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age40Below_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $19,999.99)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $200.00)

#[test]
declaration scope Test_Alava_11_Income20000Age65At_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age65At_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $20,000.00)
  assertion (result.age_deduction = $393.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income20000Age75At_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age75At_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $20,000.00)
  assertion (result.age_deduction = $714.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income20000Age40At_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age40At_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $20,000.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $200.00)

#[test]
declaration scope Test_Alava_11_Income20000Age65Above_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age65Above_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $20,000.01)
  assertion (result.age_deduction = $393.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income20000Age75Above_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age75Above_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $20,000.01)
  assertion (result.age_deduction = $714.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income20000Age40Above_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income20000Age40Above_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $20,000.01)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $200.00)

#[test]
declaration scope Test_Alava_11_Income30000Age65Below_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age65Below_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $29,999.99)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age75Below_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age75Below_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $29,999.99)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age40Below_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age40Below_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $29,999.99)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age65At_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age65At_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $30,000.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age75At_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age75At_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $30,000.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age40At_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age40At_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $30,000.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age65Above_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age65Above_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $30,000.01)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age75Above_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age75Above_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $30,000.01)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Income30000Age40Above_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Income30000Age40Above_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $30,000.01)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_WidowZero_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_WidowZero_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $0.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $200.00)

#[test]
declaration scope Test_Alava_11_WidowOnly_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_WidowOnly_Oracle:
  definition result.birth_date equals |1986-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $25,000.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $100.00)

#[test]
declaration scope Test_Alava_11_AgeOnly_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_AgeOnly_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals true
  assertion (result.age_deduction_base = $25,000.00)
  assertion (result.age_deduction = $196.50)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_UpperBand_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_UpperBand_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $23,456.78
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $23,456.78)
  assertion (result.age_deduction = $467.19)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_NegativeGeneral_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_NegativeGeneral_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $25,000.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $25,000.00)
  assertion (result.age_deduction = $357.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_ChooseAge_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_ChooseAge_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.compensatory_pension_and_alimony_reduction equals $3,000.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $25,000.00)
  assertion (result.age_deduction = $357.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_ChooseWidow_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_ChooseWidow_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $18,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.compensatory_pension_and_alimony_reduction equals $3,000.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals true
  assertion (result.age_deduction_base = $25,000.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $40.00)

#[test]
declaration scope Test_Alava_11_OnlyAgeEligible_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_OnlyAgeEligible_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $1,000.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals true
  assertion (result.age_deduction_base = $29,000.00)
  assertion (result.age_deduction = $39.30)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_Conviction_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_Conviction_Oracle:
  definition result.birth_date equals |1976-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals true
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $10,000.00)
  assertion (result.age_deduction = $0.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_ConvictionWithAge_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_ConvictionWithAge_Oracle:
  definition result.birth_date equals |1951-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_reduction equals $0.00
  definition result.widow_or_widower equals true
  definition result.final_gender_violence_conviction equals true
  definition result.elect_widowhood_if_both equals true
  assertion (result.age_deduction_base = $10,000.00)
  assertion (result.age_deduction = $714.00)
  assertion (result.widowhood_deduction = $0.00)

#[test]
declaration scope Test_Alava_11_BothBasesReduced_Oracle:
  result scope Alava_age_deduction.AlavaAgeDeduction

scope Test_Alava_11_BothBasesReduced_Oracle:
  definition result.birth_date equals |1961-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.general_tax_base equals $500.00
  definition result.savings_tax_base equals $25,000.00
  definition result.compensatory_pension_and_alimony_reduction equals $6,000.00
  definition result.widow_or_widower equals false
  definition result.final_gender_violence_conviction equals false
  definition result.elect_widowhood_if_both equals false
  assertion (result.age_deduction_base = $19,500.00)
  assertion (result.age_deduction = $393.00)
  assertion (result.widowhood_deduction = $0.00)
```
