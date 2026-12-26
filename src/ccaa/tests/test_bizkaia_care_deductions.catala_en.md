# Tests Coder — W2-BI-21

Umbrales: $250.00, $500.00, $1,500.00, $200.00, 183 días, 67 %, 85 %, 12 meses, 9 meses, 50 %. Clases: zero_divisor.


> Using Bizkaia_care_deductions
> Using Fiscal_types

## Artículo 83 bis — mínimo de 183 días, importe fijo y prorrateo

```catala
#[test]
declaration scope Test_W2BI21_83bis_Dias_182:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Dias_182:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 182
  # Art. 83 bis.3.a): el contrato o su extinción requiere 183 días; se comprueban 182, el umbral exacto y el día siguiente.
  assertion result.care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83bis_Dias_183:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Dias_183:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 183
  # Art. 83 bis.3.a): el contrato o su extinción requiere 183 días; se comprueban 182, el umbral exacto y el día siguiente.
  assertion result.care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2BI21_83bis_Dias_184:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Dias_184:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 184
  # Art. 83 bis.3.a): el contrato o su extinción requiere 183 días; se comprueban 182, el umbral exacto y el día siguiente.
  assertion result.care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2BI21_83bis_Profesional_false:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Profesional_false:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals true
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 200
  # Art. 83 bis.4: los 500 euros solo corresponden a personas cuidadas de las letras b) y c).
  assertion result.care_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2BI21_83bis_Profesional_true:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Profesional_true:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals true
  definition result.person_under_care_is_within_letters_b_or_c equals true
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 200
  # Art. 83 bis.4: los 500 euros solo corresponden a personas cuidadas de las letras b) y c).
  assertion result.care_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2BI21_83bis_Divisor_0:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Divisor_0:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.taxpayers_sharing_the_deduction equals 0
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 365
  # Art. 83 bis.1-2: prorrateo igual; divisor cero no produce importe atribuible (ADR 076 criterio del ticket W2-BI-19 aplicado al reparto legal).
  assertion result.care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83bis_Divisor_2:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Divisor_2:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.taxpayers_sharing_the_deduction equals 2
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 365
  # Art. 83 bis.1-2: prorrateo igual; divisor cero no produce importe atribuible (ADR 076 criterio del ticket W2-BI-19 aplicado al reparto legal).
  assertion result.care_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2BI21_83bis_Divisor_3:
  output result scope Bizkaia_care_deductions.BizkaiaCareDeduction
scope Test_W2BI21_83bis_Divisor_3:
  definition result.indefinite_home_employee_contract equals true
  definition result.professional_caregiver equals false
  definition result.person_under_care_is_within_letters_b_or_c equals false
  definition result.taxpayers_sharing_the_deduction equals 3
  definition result.lives_with_a_child_under_twelve equals true
  definition result.lives_with_a_disabled_or_dependent_relative equals false
  definition result.taxpayer_or_spouse_has_recognised_disability_or_dependency equals false
  definition result.taxpayer_or_spouse_earns_employment_or_business_income equals true
  definition result.contract_or_termination_days equals 365
  # Art. 83 bis.1-2: prorrateo igual; divisor cero no produce importe atribuible (ADR 076 criterio del ticket W2-BI-19 aplicado al reparto legal).
  assertion result.care_deduction = $83.33
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Jornada_66_99pct:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Jornada_66_99pct:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 66.99%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.3: el porcentaje de jornada reducida no puede superar el 67 %; el prorrateo usa la reducción efectiva de jornada.
  assertion result.reincorporation_deduction = $495.15
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Jornada_67pct:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Jornada_67pct:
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
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.3: el porcentaje de jornada reducida no puede superar el 67 %; el prorrateo usa la reducción efectiva de jornada.
  assertion result.reincorporation_deduction = $495.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Jornada_67_01pct:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Jornada_67_01pct:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 67.01%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.3: el porcentaje de jornada reducida no puede superar el 67 %; el prorrateo usa la reducción efectiva de jornada.
  assertion result.reincorporation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Reincorporacion_84_99pct:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Reincorporacion_84_99pct:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 84.99%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.3: reincorporación desde el 85 % de jornada.
  assertion result.reincorporation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Reincorporacion_85pct:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Reincorporacion_85pct:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.3: reincorporación desde el 85 % de jornada.
  assertion result.reincorporation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Reincorporacion_85_01pct:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Reincorporacion_85_01pct:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 85.01%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.3: reincorporación desde el 85 % de jornada.
  assertion result.reincorporation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Dias_0:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Dias_0:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 0
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.4: prorrateo por días sobre el año; el supuesto anual de 365 días y su día contiguo se contrastan.
  assertion result.reincorporation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Dias_182:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Dias_182:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 182
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.4: prorrateo por días sobre el año; el supuesto anual de 365 días y su día contiguo se contrastan.
  assertion result.reincorporation_deduction = $373.97
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Dias_183:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Dias_183:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 183
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.4: prorrateo por días sobre el año; el supuesto anual de 365 días y su día contiguo se contrastan.
  assertion result.reincorporation_deduction = $376.03
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Dias_365:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Dias_365:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.4: prorrateo por días sobre el año; el supuesto anual de 365 días y su día contiguo se contrastan.
  assertion result.reincorporation_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Dias_366:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Dias_366:
  definition result.years_of_pause equals 1
  definition result.taxpayer_is_woman equals true
  definition result.multiple_birth_or_adoption equals false
  definition result.reduced_jornada_percentage equals 50%
  definition result.reincorporation_jornada_percentage equals 85%
  definition result.pause_days_in_the_period equals 366
  definition result.days_in_the_year equals 365
  definition result.minor_is_under_age equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.parents_coexisting_with_the_minor equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.twelve_months_without_paid_activity equals true
  definition result.reincorporated_within_the_window equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.4: prorrateo por días sobre el año; el supuesto anual de 365 días y su día contiguo se contrastan.
  assertion result.reincorporation_deduction = $752.05
```

```catala
#[test]
declaration scope Test_W2BI21_83quater_50_49_99pct:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_50_49_99pct:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 49.99%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.1: la jornada completa no puede ser inferior al 50 % de la jornada legal.
  assertion result.care_pause_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83quater_50_50pct:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_50_50pct:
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
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.1: la jornada completa no puede ser inferior al 50 % de la jornada legal.
  assertion result.care_pause_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2BI21_83quater_50_50_01pct:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_50_50_01pct:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 50.01%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 1
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.1: la jornada completa no puede ser inferior al 50 % de la jornada legal.
  assertion result.care_pause_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2BI21_83quater_Divisor_0:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_Divisor_0:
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
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.1: prorrateo por partes iguales, con divisor cero fuera del dominio.
  assertion result.care_pause_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83quater_Divisor_2:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_Divisor_2:
  definition result.years_of_pause equals 1
  definition result.multiple_birth_or_adoption equals false
  definition result.worked_jornada_percentage equals 50%
  definition result.taxpayer_is_man equals true
  definition result.person_is_descendant_or_adopted equals true
  definition result.minor_is_under_four equals true
  definition result.full_jornada_share_of_the_legal_jornada equals 50%
  definition result.pause_days_in_the_period equals 365
  definition result.days_in_the_year equals 365
  definition result.taxpayers_sharing_the_deduction equals 2
  definition result.nine_months_registered_in_the_eighteen_previous_months equals true
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.1: prorrateo por partes iguales, con divisor cero fuera del dominio.
  assertion result.care_pause_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_No_Es_Mujer:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_No_Es_Mujer:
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
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 ter.3: el porcentaje de jornada reducida no puede superar el 67 %; el prorrateo usa la reducción efectiva de jornada.
  assertion result.reincorporation_deduction = $0.00

#[test]
declaration scope Test_W2BI21_83quater_No_Es_Hombre:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_No_Es_Hombre:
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
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.1: la jornada completa no puede ser inferior al 50 % de la jornada legal.
  assertion result.care_pause_deduction = $0.00

#[test]
declaration scope Test_W2BI21_83quater_Menor_4_No_Cumplido:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_Menor_4_No_Cumplido:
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
  definition result.descendant_assimilation_by_tutela_acogimiento_or_guarda equals true
  # Art. 83 quater.1: la jornada completa no puede ser inferior al 50 % de la jornada legal.
  assertion result.care_pause_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Menor_Mayoria_Edad:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Menor_Mayoria_Edad:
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
  # Art. 83 ter.1: el descendiente/adoptado debe ser menor de edad.
  assertion result.reincorporation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI21_83ter_Asimilacion_Tutela:
  output result scope Bizkaia_care_deductions.BizkaiaReincorporationDeduction
scope Test_W2BI21_83ter_Asimilacion_Tutela:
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
  # Art. 83 ter.6: la asimilación formalizada extiende la condición de descendiente.
  assertion result.reincorporation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2BI21_83quater_Asimilacion_Acogimiento:
  output result scope Bizkaia_care_deductions.BizkaiaCarePauseDeduction
scope Test_W2BI21_83quater_Asimilacion_Acogimiento:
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
  # Art. 83 quater.5: la asimilación formalizada extiende la condición de descendiente.
  assertion result.care_pause_deduction = $200.00
```
