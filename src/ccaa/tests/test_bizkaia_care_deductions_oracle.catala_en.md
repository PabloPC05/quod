> Using Bizkaia_care_deductions

# Oracle ciego — W2-BI-21 (Bizkaia, arts. 83 bis, 83 ter y 83 quater)

Los valores se calculan desde el texto oficial fijado en `sources/ccaa/2026/bizkaia/NF-13-2013.md`,
líneas 2322–2394, y la interfaz congelada. Cada importe fijo, prorrateo, porcentaje y condición se
comprueba en su frontera. Para importes: 0, u−0,01, u y u+0,01; para porcentajes: 0, u−1 punto,
u y u+1 punto; para condiciones booleanas se prueban ambos estados. Las deducciones fraccionarias
se calculan como importe legal × fracción de año × porcentaje aplicable y se redondean al céntimo.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI21_Care_250_Contract_182_Days:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction

scope Test_Bizkaia_W2BI21_Care_250_Contract_182_Days:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.contract_or_termination_days equals 182
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  assertion result.care_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_250_Contract_183_Days:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction

scope Test_Bizkaia_W2BI21_Care_250_Contract_183_Days:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.contract_or_termination_days equals 183
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  assertion result.care_deduction = $250.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_250_Contract_184_Days:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction

scope Test_Bizkaia_W2BI21_Care_250_Contract_184_Days:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.contract_or_termination_days equals 184
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  assertion result.care_deduction = $250.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_500_Professional_Eligible:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction

scope Test_Bizkaia_W2BI21_Care_500_Professional_Eligible:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals true
  definition result.person_under_care_is_within_letters_b_or_c equals true
  definition result.contract_or_termination_days equals 183
  definition result.taxpayers_sharing_the_deduction equals 2
  definition result.lives_with_a_child_under_twelve equals false
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals true
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  assertion result.care_deduction = $250.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_500_Not_Professional_Eligible_Person:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction

scope Test_Bizkaia_W2BI21_Care_500_Not_Professional_Eligible_Person:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals true
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.contract_or_termination_days equals 183
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  assertion result.care_deduction = $250.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Zero_Sharing_Divisor:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction

scope Test_Bizkaia_W2BI21_Care_Zero_Sharing_Divisor:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.contract_or_termination_days equals 183
  definition result.taxpayers_sharing_the_deduction equals 0
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  assertion result.care_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Zero_Years:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Zero_Years:
  definition result.years_of_pause equals 0
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 67%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_67_Percent:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_67_Percent:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 67%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $495.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_66_Percent:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_66_Percent:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 66%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $510.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_68_Percent_Ineligible:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_68_Percent_Ineligible:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 68%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_84_Percent:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_84_Percent:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 67%
  definition result.reincorporation_jornada_percentage equals 84%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_85_Percent:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_85_Percent:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 67%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $495.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_86_Percent:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_86_Percent:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 67%
  definition result.reincorporation_jornada_percentage equals 86%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $495.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Multiple_Birth_Half_Share:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Multiple_Birth_Half_Share:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals true
  definition result.reduced_jornada_percentage equals 67%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 2
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $371.25

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Nine_Months_Not_Met:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Nine_Months_Not_Met:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 0%
  definition result.reincorporation_jornada_percentage equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals false
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Twelve_Months_Not_Met:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Twelve_Months_Not_Met:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 0%
  definition result.reincorporation_jornada_percentage equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals false
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Zero_Parents_Divisor:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Zero_Parents_Divisor:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 0%
  definition result.reincorporation_jornada_percentage equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 0
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_200_Zero_Years:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_200_Zero_Years:
  definition result.years_of_pause equals 0
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 50%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_50_Percent_Minimum:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_50_Percent_Minimum:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 50%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $100.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_49_Percent_Full_Jornada:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_49_Percent_Full_Jornada:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 49%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_51_Percent_Full_Jornada:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_51_Percent_Full_Jornada:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 51%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $100.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_67_Percent_Zero_Reduction:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_67_Percent_Zero_Reduction:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 67%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $66.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_Zero_Sharing_Divisor:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_Zero_Sharing_Divisor:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 50%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 0
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Full_Year_1500:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Full_Year_1500:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 0%
  definition result.reincorporation_jornada_percentage equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $1,500.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Multiple_Full_Year:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Multiple_Full_Year:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals true
  definition result.reduced_jornada_percentage equals 0%
  definition result.reincorporation_jornada_percentage equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $2,250.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Zero_Contract_Days:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Zero_Contract_Days:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.contract_or_termination_days equals 0
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  assertion result.care_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_Full_Cessation_200:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_Full_Cessation_200:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 0%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $200.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_Nine_Months_Not_Met:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_Nine_Months_Not_Met:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 0%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals false
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI21_Reincorporation_Not_Woman:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction

scope Test_Bizkaia_W2BI21_Reincorporation_Not_Woman:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals false
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 67%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_Not_Man:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_Not_Man:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals false
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 50%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI21_Care_Pause_Minor_Not_Under_Four:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction

scope Test_Bizkaia_W2BI21_Care_Pause_Minor_Not_Under_Four:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals false
  definition result.full_jornada_share_of_the_legal_jornada equals 50%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  assertion result.care_pause_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2BI21_83ter_Adult:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_Oracle_W2BI21_83ter_Adult:
  definition result.taxpayer_is_woman equals true
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 0%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.minor_is_under_age equals false
  definition result.person_is_descendant_or_adopted equals true
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals false
  # El artículo 83 ter.1 exige que descendiente o adoptado sea menor de edad.
  assertion result.reincorporation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W2BI21_83ter_TutelageAssimilation:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_Oracle_W2BI21_83ter_TutelageAssimilation:
  definition result.taxpayer_is_woman equals true
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 0%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals false
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.6 equipara el vínculo formalizado a descendiente; 1.500 euros anuales.
  assertion result.reincorporation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_W2BI21_83quater_FosterAssimilation:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_Oracle_W2BI21_83quater_FosterAssimilation:
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals false
  definition result.minor_is_under_four equals true
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 0%
  definition result.full_jornada_share_of_the_legal_jornada equals 100%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.5 equipara el vínculo formalizado a descendiente; 200 euros anuales.
  assertion result.care_pause_deduction = $200.00
```
