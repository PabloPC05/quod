> Using Withholdings_2025

# Tests de frontera W1-18 — retenciones, ingresos a cuenta y pagos fraccionados

Cubre los tres *scopes* del módulo `Withholdings` y el cálculo del límite excluyente del art. 81
RIRPF. Los umbrales se toman del texto legal fijado en `sources/lirpf_35_2006/2025/`, no
de los orientativos del backlog: $0, $12,450.00, $20,200.00, $35,200.00, $60,000.00 y $300,000.00
(escala del art. 85.1 RIRPF), $15,876.00 (cuadro del art. 81.1), $22,000.00 —que no aparece en
ninguno de los preceptos modelados— $33,007.20 (arts. 86.1 y 110.3.d), $100,000.00 (art. 101.2),
$15,000.00 y el 75 por ciento (art. 101.3), el 70 por ciento (art. 109.2), $9,000.00, $10,000.00,
$11,000.00 y $12,000.00 (cuadro del art. 110.3.c) y $660.14 (límite del art. 110.3.d).


## 1. Límite cuantitativo excluyente del art. 81 RIRPF (`WithholdingExclusionLimit`)

```catala
#[test]
declaration scope Test_Exclusion_Situacion_1_0_Descendientes_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_1_0_Descendientes_2025:
  definition result.taxpayer_situation equals SingleWidowedDivorcedOrLegallySeparated
  definition result.descendants_entitled_to_allowance equals 0
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Absent
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_1_1_Descendiente_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_1_1_Descendiente_2025:
  definition result.taxpayer_situation equals SingleWidowedDivorcedOrLegallySeparated
  definition result.descendants_entitled_to_allowance equals 1
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $17,644.00
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_1_2_Descendientes_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_1_2_Descendientes_2025:
  definition result.taxpayer_situation equals SingleWidowedDivorcedOrLegallySeparated
  definition result.descendants_entitled_to_allowance equals 2
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $18,694.00
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_2_0_Descendientes_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_2_0_Descendientes_2025:
  definition result.taxpayer_situation equals SpouseIncomeUpTo1500Euros
  definition result.descendants_entitled_to_allowance equals 0
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $17,197.00
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_2_1_Descendiente_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_2_1_Descendiente_2025:
  definition result.taxpayer_situation equals SpouseIncomeUpTo1500Euros
  definition result.descendants_entitled_to_allowance equals 1
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $18,130.00
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_2_2_Descendientes_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_2_2_Descendientes_2025:
  definition result.taxpayer_situation equals SpouseIncomeUpTo1500Euros
  definition result.descendants_entitled_to_allowance equals 2
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $19,262.00
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_3_0_Descendientes_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_3_0_Descendientes_2025:
  definition result.taxpayer_situation equals OtherSituations
  definition result.descendants_entitled_to_allowance equals 0
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $15,876.00
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_3_1_Descendiente_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_3_1_Descendiente_2025:
  definition result.taxpayer_situation equals OtherSituations
  definition result.descendants_entitled_to_allowance equals 1
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $16,342.00
```

```catala
#[test]
declaration scope Test_Exclusion_Situacion_3_2_Descendientes_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Situacion_3_2_Descendientes_2025:
  definition result.taxpayer_situation equals OtherSituations
  definition result.descendants_entitled_to_allowance equals 2
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $16,867.00
```

```catala
#[test]
declaration scope Test_Exclusion_Pension_Incremento_600_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Pension_Incremento_600_2025:
  definition result.taxpayer_situation equals OtherSituations
  definition result.descendants_entitled_to_allowance equals 0
  definition result.recipient_receives_public_pension equals true
  definition result.recipient_receives_unemployment_benefit equals false
  assertion result.exclusion_limit = Present content $16,476.00
```

```catala
#[test]
declaration scope Test_Exclusion_Desempleo_Incremento_1200_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Desempleo_Incremento_1200_2025:
  definition result.taxpayer_situation equals OtherSituations
  definition result.descendants_entitled_to_allowance equals 0
  definition result.recipient_receives_public_pension equals false
  definition result.recipient_receives_unemployment_benefit equals true
  assertion result.exclusion_limit = Present content $17,076.00
```

```catala
#[test]
declaration scope Test_Exclusion_Pension_Y_Desempleo_1800_2025:
  output result scope Withholdings_2025.WithholdingExclusionLimit2025

scope Test_Exclusion_Pension_Y_Desempleo_1800_2025:
  definition result.taxpayer_situation equals OtherSituations
  definition result.descendants_entitled_to_allowance equals 0
  definition result.recipient_receives_public_pension equals true
  definition result.recipient_receives_unemployment_benefit equals true
  assertion result.exclusion_limit = Present content $17,676.00
```

## 2. Tipo de retención del trabajo (`EmploymentWithholdingRate`)

### 2.1 Límites de la escala del art. 85.1 RIRPF

```catala
#[test]
declaration scope Test_Tipo_Base_0_00_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_0_00_2025:
  definition result.withholding_rate_base equals $0.00
  definition result.total_remuneration equals $12,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $0.00
  assertion result.withholding_rate = 0.0
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Tipo_Base_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_0_01_2025:
  definition result.withholding_rate_base equals $0.01
  definition result.total_remuneration equals $12,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $0.00
  assertion result.withholding_rate = 0.0
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Tipo_Base_12450_Menos_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_12450_Menos_0_01_2025:
  definition result.withholding_rate_base equals $12,449.99
  definition result.total_remuneration equals $12,449.99
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $2,365.50
  assertion result.withholding_rate = 0.19
  assertion result.withholding_amount = $2,365.50
```

```catala
#[test]
declaration scope Test_Tipo_Base_12450_00_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_12450_00_2025:
  definition result.withholding_rate_base equals $12,450.00
  definition result.total_remuneration equals $12,450.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $2,365.50
  assertion result.withholding_rate = 0.19
  assertion result.withholding_amount = $2,365.50
```

```catala
#[test]
declaration scope Test_Tipo_Base_12450_Mas_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_12450_Mas_0_01_2025:
  definition result.withholding_rate_base equals $12,450.01
  definition result.total_remuneration equals $12,450.01
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $2,365.50
  assertion result.withholding_rate = 0.19
  assertion result.withholding_amount = $2,365.50
```

```catala
#[test]
declaration scope Test_Tipo_Base_20200_Menos_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_20200_Menos_0_01_2025:
  definition result.withholding_rate_base equals $20,199.99
  definition result.total_remuneration equals $20,199.99
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $4,225.50
  assertion result.withholding_rate = 0.2092
  assertion result.withholding_amount = $4,225.84
```

```catala
#[test]
declaration scope Test_Tipo_Base_20200_00_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_20200_00_2025:
  definition result.withholding_rate_base equals $20,200.00
  definition result.total_remuneration equals $20,200.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $4,225.50
  assertion result.withholding_rate = 0.2092
  assertion result.withholding_amount = $4,225.84
```

```catala
#[test]
declaration scope Test_Tipo_Base_20200_Mas_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_20200_Mas_0_01_2025:
  definition result.withholding_rate_base equals $20,200.01
  definition result.total_remuneration equals $20,200.01
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $4,225.50
  assertion result.withholding_rate = 0.2092
  assertion result.withholding_amount = $4,225.84
```

```catala
#[test]
declaration scope Test_Tipo_Base_35200_Menos_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_35200_Menos_0_01_2025:
  definition result.withholding_rate_base equals $35,199.99
  definition result.total_remuneration equals $35,199.99
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $8,725.50
  assertion result.withholding_rate = 0.2479
  assertion result.withholding_amount = $8,726.08
```

```catala
#[test]
declaration scope Test_Tipo_Base_35200_00_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_35200_00_2025:
  definition result.withholding_rate_base equals $35,200.00
  definition result.total_remuneration equals $35,200.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $8,725.50
  assertion result.withholding_rate = 0.2479
  assertion result.withholding_amount = $8,726.08
```

```catala
#[test]
declaration scope Test_Tipo_Base_35200_Mas_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_35200_Mas_0_01_2025:
  definition result.withholding_rate_base equals $35,200.01
  definition result.total_remuneration equals $35,200.01
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $8,725.50
  assertion result.withholding_rate = 0.2479
  assertion result.withholding_amount = $8,726.08
```

```catala
#[test]
declaration scope Test_Tipo_Base_60000_Menos_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_60000_Menos_0_01_2025:
  definition result.withholding_rate_base equals $59,999.99
  definition result.total_remuneration equals $59,999.99
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $17,901.50
  assertion result.withholding_rate = 0.2984
  assertion result.withholding_amount = $17,904.00
```

```catala
#[test]
declaration scope Test_Tipo_Base_60000_00_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_60000_00_2025:
  definition result.withholding_rate_base equals $60,000.00
  definition result.total_remuneration equals $60,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $17,901.50
  assertion result.withholding_rate = 0.2984
  assertion result.withholding_amount = $17,904.00
```

```catala
#[test]
declaration scope Test_Tipo_Base_60000_Mas_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_60000_Mas_0_01_2025:
  definition result.withholding_rate_base equals $60,000.01
  definition result.total_remuneration equals $60,000.01
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $17,901.50
  assertion result.withholding_rate = 0.2984
  assertion result.withholding_amount = $17,904.00
```

```catala
#[test]
declaration scope Test_Tipo_Base_300000_Menos_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_300000_Menos_0_01_2025:
  definition result.withholding_rate_base equals $299,999.99
  definition result.total_remuneration equals $299,999.99
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $125,901.50
  assertion result.withholding_rate = 0.4197
  assertion result.withholding_amount = $125,910.00
```

```catala
#[test]
declaration scope Test_Tipo_Base_300000_00_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_300000_00_2025:
  definition result.withholding_rate_base equals $300,000.00
  definition result.total_remuneration equals $300,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $125,901.50
  assertion result.withholding_rate = 0.4197
  assertion result.withholding_amount = $125,910.00
```

```catala
#[test]
declaration scope Test_Tipo_Base_300000_Mas_0_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Base_300000_Mas_0_01_2025:
  definition result.withholding_rate_base equals $300,000.01
  definition result.total_remuneration equals $300,000.01
  definition result.personal_and_family_allowance_for_withholding_rate equals $0.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $125,901.50
  assertion result.withholding_rate = 0.4197
  assertion result.withholding_amount = $125,910.00
```

### 2.2 Escala sobre el mínimo personal y familiar, cuota no negativa y anualidades por alimentos (art. 85)

```catala
#[test]
declaration scope Test_Tipo_Minimo_Resta_Escala_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_Resta_Escala_2025:
  definition result.withholding_rate_base equals $20,200.00
  definition result.total_remuneration equals $20,200.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $3,171.00
  assertion result.withholding_rate = 0.157
  assertion result.withholding_amount = $3,171.40
```

```catala
#[test]
declaration scope Test_Tipo_Cuota_No_Negativa_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Cuota_No_Negativa_2025:
  definition result.withholding_rate_base equals $5,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $6,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $0.00
  assertion result.withholding_rate = 0.0
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Tipo_Diferencia_Igual_A_Cero_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Diferencia_Igual_A_Cero_2025:
  definition result.withholding_rate_base equals $6,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $6,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $0.00
  assertion result.withholding_rate = 0.0
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Tipo_Anualidades_Alimentos_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Anualidades_Alimentos_2025:
  definition result.withholding_rate_base equals $30,000.00
  definition result.total_remuneration equals $30,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $5,074.80
  assertion result.withholding_rate = 0.1692
  assertion result.withholding_amount = $5,076.00
```

```catala
#[test]
declaration scope Test_Tipo_Anualidades_Con_Minimo_Por_Descendientes_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Anualidades_Con_Minimo_Por_Descendientes_2025:
  definition result.withholding_rate_base equals $30,000.00
  definition result.total_remuneration equals $30,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $6,111.00
  assertion result.withholding_rate = 0.2037
  assertion result.withholding_amount = $6,111.00
```

```catala
#[test]
declaration scope Test_Tipo_Anualidades_No_Inferiores_A_La_Base_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Anualidades_No_Inferiores_A_La_Base_2025:
  definition result.withholding_rate_base equals $30,000.00
  definition result.total_remuneration equals $30,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $6,111.00
  assertion result.withholding_rate = 0.2037
  assertion result.withholding_amount = $6,111.00
```

### 2.3 Reducción del párrafo tercero del art. 86.1 (inversión en vivienda habitual) y del art. 80.2 (Ceuta y Melilla)

```catala
#[test]
declaration scope Test_Tipo_Vivienda_33007_19_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Vivienda_33007_19_2025:
  definition result.withholding_rate_base equals $33,007.19
  definition result.total_remuneration equals $33,007.19
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals true
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $7,013.16
  assertion result.withholding_rate = 0.1925
  assertion result.withholding_amount = $6,353.88
```

```catala
#[test]
declaration scope Test_Tipo_Vivienda_33007_20_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Vivienda_33007_20_2025:
  definition result.withholding_rate_base equals $33,007.20
  definition result.total_remuneration equals $33,007.20
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals true
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $7,013.16
  assertion result.withholding_rate = 0.2125
  assertion result.withholding_amount = $7,014.03
```

```catala
#[test]
declaration scope Test_Tipo_Vivienda_33007_21_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Vivienda_33007_21_2025:
  definition result.withholding_rate_base equals $33,007.21
  definition result.total_remuneration equals $33,007.21
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals true
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $7,013.16
  assertion result.withholding_rate = 0.2125
  assertion result.withholding_amount = $7,014.03
```

```catala
#[test]
declaration scope Test_Tipo_Vivienda_Sin_Comunicacion_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Vivienda_Sin_Comunicacion_2025:
  definition result.withholding_rate_base equals $33,007.19
  definition result.total_remuneration equals $33,007.19
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $7,013.16
  assertion result.withholding_rate = 0.2125
  assertion result.withholding_amount = $7,014.03
```

```catala
#[test]
declaration scope Test_Tipo_Ceuta_Melilla_Reduccion_60_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Ceuta_Melilla_Reduccion_60_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $3,123.00
  assertion result.withholding_rate = 0.06248
  assertion result.withholding_amount = $1,249.60
```

```catala
#[test]
declaration scope Test_Tipo_Ceuta_Melilla_Con_Vivienda_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Ceuta_Melilla_Con_Vivienda_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals true
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $3,123.00
  assertion result.withholding_rate = 0.05448
  assertion result.withholding_amount = $1,089.60
```

### 2.4 Tipos mínimos del art. 86.2

```catala
#[test]
declaration scope Test_Tipo_Minimo_2_Por_Ciento_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_2_Por_Ciento_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $19,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals ContractUnderOneYearOrArtisticSpecialRelation
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $240.00
  assertion result.withholding_rate = 0.02
  assertion result.withholding_amount = $400.00
```

```catala
#[test]
declaration scope Test_Tipo_Minimo_2_Por_Ciento_Sin_Efecto_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_2_Por_Ciento_Sin_Efecto_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals ContractUnderOneYearOrArtisticSpecialRelation
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $3,123.00
  assertion result.withholding_rate = 0.1562
  assertion result.withholding_amount = $3,124.00
```

```catala
#[test]
declaration scope Test_Tipo_Minimo_0_8_Por_Ciento_Ceuta_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_0_8_Por_Ciento_Ceuta_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $19,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals ContractUnderOneYearOrArtisticSpecialRelation
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $240.00
  assertion result.withholding_rate = 0.008
  assertion result.withholding_amount = $160.00
```

```catala
#[test]
declaration scope Test_Tipo_Minimo_15_Por_Ciento_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_15_Por_Ciento_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $19,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals OtherSpecialDependentEmploymentRelation
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $240.00
  assertion result.withholding_rate = 0.15
  assertion result.withholding_amount = $3,000.00
```

```catala
#[test]
declaration scope Test_Tipo_Minimo_6_Por_Ciento_Ceuta_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_6_Por_Ciento_Ceuta_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $19,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals OtherSpecialDependentEmploymentRelation
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $240.00
  assertion result.withholding_rate = 0.06
  assertion result.withholding_amount = $1,200.00
```

```catala
#[test]
declaration scope Test_Tipo_Minimo_Excluido_Penados_Ceuta_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_Excluido_Penados_Ceuta_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $19,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals OtherSpecialDependentEmploymentRelation
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.penitentiary_institution_income equals true
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $240.00
  assertion result.withholding_rate = 0.0048
  assertion result.withholding_amount = $96.00
```

```catala
#[test]
declaration scope Test_Tipo_Minimo_Excluido_Discapacidad_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Minimo_Excluido_Discapacidad_2025:
  definition result.withholding_rate_base equals $20,000.00
  definition result.total_remuneration equals $20,000.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $19,000.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals OtherSpecialDependentEmploymentRelation
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals true
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $240.00
  assertion result.withholding_rate = 0.012
  assertion result.withholding_amount = $240.00
```

### 2.5 Límite excluyente del art. 81.1 aplicado al tipo de retención

```catala
#[test]
declaration scope Test_Tipo_Limite_Art_81_15875_99_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Limite_Art_81_15875_99_2025:
  definition result.withholding_rate_base equals $15,875.99
  definition result.total_remuneration equals $15,875.99
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Present content $15,876.00
  assertion result.withholding_quota = $2,133.24
  assertion result.withholding_rate = 0.0
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Tipo_Limite_Art_81_15876_00_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Limite_Art_81_15876_00_2025:
  definition result.withholding_rate_base equals $15,876.00
  definition result.total_remuneration equals $15,876.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Present content $15,876.00
  assertion result.withholding_quota = $2,133.24
  assertion result.withholding_rate = 0.0
  assertion result.withholding_amount = $0.00
```

```catala
#[test]
declaration scope Test_Tipo_Limite_Art_81_15876_01_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Limite_Art_81_15876_01_2025:
  definition result.withholding_rate_base equals $15,876.01
  definition result.total_remuneration equals $15,876.01
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Present content $15,876.00
  assertion result.withholding_quota = $2,133.24
  assertion result.withholding_rate = 0.1344
  assertion result.withholding_amount = $2,133.74
```

```catala
#[test]
declaration scope Test_Tipo_Sin_Limite_Art_81_2025:
  output result scope Withholdings_2025.EmploymentWithholdingRate2025

scope Test_Tipo_Sin_Limite_Art_81_2025:
  definition result.withholding_rate_base equals $15,876.00
  definition result.total_remuneration equals $15,876.00
  definition result.personal_and_family_allowance_for_withholding_rate equals $5,550.00
  definition result.judicial_food_annuities_for_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  definition result.housing_investment_deduction_communicated equals false
  definition result.employment_relation_kind equals NoMinimumRate
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.penitentiary_institution_income equals false
  definition result.special_employment_relation_with_disability equals false
  definition result.withholding_exclusion_limit equals Absent
  assertion result.withholding_quota = $2,133.24
  assertion result.withholding_rate = 0.1344
  assertion result.withholding_amount = $2,133.73
```

## 3. Tipos fijos de retención (`FixedWithholdings`)

```catala
#[test]
declaration scope Test_Fijos_Administradores_99999_99_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Administradores_99999_99_2025:
  definition result.income_class equals EmploymentBoardMembership
  definition result.payer_net_turnover equals $99,999.99
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Administradores_100000_00_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Administradores_100000_00_2025:
  definition result.income_class equals EmploymentBoardMembership
  definition result.payer_net_turnover equals $100,000.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.35
```

```catala
#[test]
declaration scope Test_Fijos_Administradores_100000_01_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Administradores_100000_01_2025:
  definition result.income_class equals EmploymentBoardMembership
  definition result.payer_net_turnover equals $100,000.01
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.35
```

```catala
#[test]
declaration scope Test_Fijos_Obras_14999_99_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Obras_14999_99_2025:
  definition result.income_class equals LiteraryArtisticOrScientificWorks
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $14,999.99
  definition result.prior_year_economic_and_employment_gross_income equals $10,000.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.07
```

```catala
#[test]
declaration scope Test_Fijos_Obras_15000_00_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Obras_15000_00_2025:
  definition result.income_class equals LiteraryArtisticOrScientificWorks
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $15,000.00
  definition result.prior_year_economic_and_employment_gross_income equals $10,000.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Obras_15000_01_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Obras_15000_01_2025:
  definition result.income_class equals LiteraryArtisticOrScientificWorks
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $15,000.01
  definition result.prior_year_economic_and_employment_gross_income equals $10,000.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Obras_75_Por_Ciento_Superado_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Obras_75_Por_Ciento_Superado_2025:
  definition result.income_class equals LiteraryArtisticOrScientificWorks
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $14,000.00
  definition result.prior_year_economic_and_employment_gross_income equals $18,666.66
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.07
```

```catala
#[test]
declaration scope Test_Fijos_Obras_75_Por_Ciento_No_Superado_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Obras_75_Por_Ciento_No_Superado_2025:
  definition result.income_class equals LiteraryArtisticOrScientificWorks
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $14,000.00
  definition result.prior_year_economic_and_employment_gross_income equals $18,666.67
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Atrasos_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Atrasos_2025:
  definition result.income_class equals EmploymentArrearsPriorYears
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Capital_Mobiliario_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Capital_Mobiliario_2025:
  definition result.income_class equals MovableCapitalIncome
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Cursos_15_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Cursos_15_2025:
  definition result.income_class equals CoursesConferencesAndSeminars
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Cursos_Con_Volumen_Bajo_Sigue_15_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Cursos_Con_Volumen_Bajo_Sigue_15_2025:
  definition result.income_class equals CoursesConferencesAndSeminars
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $1,000.00
  definition result.prior_year_economic_and_employment_gross_income equals $1,200.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Profesional_15_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Profesional_15_2025:
  definition result.income_class equals ProfessionalActivity
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Profesional_7_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Profesional_7_2025:
  definition result.income_class equals ProfessionalActivity
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals true
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.07
```

```catala
#[test]
declaration scope Test_Fijos_Agricola_2_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Agricola_2_2025:
  definition result.income_class equals AgriculturalOrLivestockActivity
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.02
```

```catala
#[test]
declaration scope Test_Fijos_Agricola_Engorde_1_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Agricola_Engorde_1_2025:
  definition result.income_class equals AgriculturalOrLivestockActivity
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals true
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.01
```

```catala
#[test]
declaration scope Test_Fijos_Forestal_2_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Forestal_2_2025:
  definition result.income_class equals ForestryActivity
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.02
```

```catala
#[test]
declaration scope Test_Fijos_Empresarial_Objetiva_1_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Empresarial_Objetiva_1_2025:
  definition result.income_class equals BusinessActivityUnderObjectiveEstimation
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.01
```

```catala
#[test]
declaration scope Test_Fijos_Instituciones_Inversion_Colectiva_19_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Instituciones_Inversion_Colectiva_19_2025:
  definition result.income_class equals CollectiveInvestmentTransferGain
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Instituciones_Inversion_Colectiva_Sin_Retencion_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Instituciones_Inversion_Colectiva_Sin_Retencion_2025:
  definition result.income_class equals CollectiveInvestmentTransferGain
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.0
```

```catala
#[test]
declaration scope Test_Fijos_Montes_Publicos_19_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Montes_Publicos_19_2025:
  definition result.income_class equals PublicForestryUsufructGain
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Derechos_Suscripcion_19_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Derechos_Suscripcion_19_2025:
  definition result.income_class equals SubscriptionRightsTransferGain
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Premios_19_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Premios_19_2025:
  definition result.income_class equals GamesPrizes
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Arrendamiento_Urbano_19_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Arrendamiento_Urbano_19_2025:
  definition result.income_class equals UrbanPropertyLease
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Propiedad_Industrial_19_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Propiedad_Industrial_19_2025:
  definition result.income_class equals IndustrialPropertyTechnicalAssistanceAndMovablePropertyLease
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Propiedad_Intelectual_15_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Propiedad_Intelectual_15_2025:
  definition result.income_class equals IntellectualPropertyRights
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.15
```

```catala
#[test]
declaration scope Test_Fijos_Propiedad_Intelectual_7_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Propiedad_Intelectual_7_2025:
  definition result.income_class equals IntellectualPropertyRights
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals true
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.07
```

```catala
#[test]
declaration scope Test_Fijos_Imagen_24_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Imagen_24_2025:
  definition result.income_class equals ImageExploitationRights
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.24
```

```catala
#[test]
declaration scope Test_Fijos_Imagen_Ingreso_A_Cuenta_19_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Imagen_Ingreso_A_Cuenta_19_2025:
  definition result.income_class equals ImageExploitationRights
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.payment_on_account_art_92_8 equals true
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Administradores_14_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Administradores_14_2025:
  definition result.income_class equals EmploymentBoardMembership
  definition result.payer_net_turnover equals $150,000.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.14
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Administradores_7_6_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Administradores_7_6_2025:
  definition result.income_class equals EmploymentBoardMembership
  definition result.payer_net_turnover equals $99,999.99
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.076
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Profesional_6_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Profesional_6_2025:
  definition result.income_class equals ProfessionalActivity
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.06
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Agricola_0_8_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Agricola_0_8_2025:
  definition result.income_class equals AgriculturalOrLivestockActivity
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.008
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Empresarial_Objetiva_0_4_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Empresarial_Objetiva_0_4_2025:
  definition result.income_class equals BusinessActivityUnderObjectiveEstimation
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.004
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Arrendamiento_7_6_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Arrendamiento_7_6_2025:
  definition result.income_class equals UrbanPropertyLease
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.076
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Premios_Sin_Reduccion_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Premios_Sin_Reduccion_2025:
  definition result.income_class equals GamesPrizes
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.19
```

```catala
#[test]
declaration scope Test_Fijos_Ceuta_Imagen_Sin_Reduccion_2025:
  output result scope Withholdings_2025.FixedWithholdings2025

scope Test_Fijos_Ceuta_Imagen_Sin_Reduccion_2025:
  definition result.income_class equals ImageExploitationRights
  definition result.payer_net_turnover equals $0.00
  definition result.prior_year_arts_works_gross_income equals $0.00
  definition result.prior_year_economic_and_employment_gross_income equals $0.00
  definition result.seven_percent_intellectual_property_rate_applies equals false
  definition result.professional_seven_percent_rate_applies equals false
  definition result.pork_or_poultry_fattening_livestock equals false
  definition result.capital_gain_not_computed_under_art_94_1_a equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.payment_on_account_art_92_8 equals false
  assertion result.withholding_rate = 0.24
```

## 4. Pago fraccionado del Modelo 130 (`QuarterlyInstallmentsMod130`)

### 4.1 Obligación de efectuar pago fraccionado (art. 109)

```catala
#[test]
declaration scope Test_M130_Porcentaje_69_99_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Porcentaje_69_99_2025:
  definition result.professional_activity equals true
  definition result.prior_year_withheld_income_percentage equals 0.6999
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

```catala
#[test]
declaration scope Test_M130_Porcentaje_70_00_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Porcentaje_70_00_2025:
  definition result.professional_activity equals true
  definition result.prior_year_withheld_income_percentage equals 0.7
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = false
  assertion result.installment_payment = $0.00
```

```catala
#[test]
declaration scope Test_M130_Porcentaje_70_01_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Porcentaje_70_01_2025:
  definition result.professional_activity equals true
  definition result.prior_year_withheld_income_percentage equals 0.7001
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = false
  assertion result.installment_payment = $0.00
```

```catala
#[test]
declaration scope Test_M130_Inicio_Actividad_Periodo_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Inicio_Actividad_Periodo_2025:
  definition result.professional_activity equals true
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.8
  definition result.activity_started_during_period equals true
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = false
  assertion result.installment_payment = $0.00
```

```catala
#[test]
declaration scope Test_M130_Inicio_Actividad_Periodo_Insuficiente_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Inicio_Actividad_Periodo_Insuficiente_2025:
  definition result.professional_activity equals true
  definition result.prior_year_withheld_income_percentage equals 0.9
  definition result.current_period_withheld_income_percentage equals 0.6
  definition result.activity_started_during_period equals true
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

### 4.2 Importe del fraccionamiento (art. 110)

```catala
#[test]
declaration scope Test_M130_Rendimiento_Neto_Cero_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Rendimiento_Neto_Cero_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $0.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $0.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $0.00
```

```catala
#[test]
declaration scope Test_M130_Cuota_General_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Cuota_General_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

```catala
#[test]
declaration scope Test_M130_Pagos_Anteriores_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Pagos_Anteriores_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $1,500.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $500.00
```

```catala
#[test]
declaration scope Test_M130_Ceuta_Melilla_60_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Ceuta_Melilla_60_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $800.00
```

```catala
#[test]
declaration scope Test_M130_Retenciones_Periodo_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Retenciones_Periodo_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $300.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,700.00
```

### 4.3 Minoración por rendimientos netos del ejercicio anterior (art. 110.3.c)

```catala
#[test]
declaration scope Test_M130_Minoracion_8999_99_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_8999_99_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $8,999.99
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,900.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_9000_00_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_9000_00_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $9,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,900.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_9000_01_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_9000_01_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $9,000.01
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,925.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_10000_00_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_10000_00_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $10,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,925.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_10000_01_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_10000_01_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $10,000.01
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,950.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_11000_00_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_11000_00_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $11,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,950.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_11000_01_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_11000_01_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $11,000.01
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,975.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_12000_00_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_12000_00_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $12,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,975.00
```

```catala
#[test]
declaration scope Test_M130_Minoracion_12000_01_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Minoracion_12000_01_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $12,000.01
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

### 4.4 Deducción por inversión en vivienda habitual del pago fraccionado (art. 110.3.d)

```catala
#[test]
declaration scope Test_M130_Vivienda_33007_19_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Vivienda_33007_19_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,007.19
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $1,800.00
```

```catala
#[test]
declaration scope Test_M130_Vivienda_33007_20_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Vivienda_33007_20_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,007.20
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

```catala
#[test]
declaration scope Test_M130_Vivienda_33007_21_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Vivienda_33007_21_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,007.21
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

```catala
#[test]
declaration scope Test_M130_Vivienda_Limite_660_14_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Vivienda_Limite_660_14_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $100,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $19,339.86
```

```catala
#[test]
declaration scope Test_M130_Vivienda_Excluida_Dos_Actividades_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Vivienda_Excluida_Dos_Actividades_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals true
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

```catala
#[test]
declaration scope Test_M130_Vivienda_Excluida_Rendimientos_Trabajo_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Vivienda_Excluida_Rendimientos_Trabajo_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals true
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

```catala
#[test]
declaration scope Test_M130_Vivienda_Excluida_Construccion_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Vivienda_Excluida_Construccion_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals true
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

### 4.5 Porcentajes superiores y límites del importe a ingresar (arts. 110.4 y 111.1)

```catala
#[test]
declaration scope Test_M130_Porcentaje_Superior_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Porcentaje_Superior_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 0.25
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,500.00
```

```catala
#[test]
declaration scope Test_M130_Porcentaje_Inferior_Ignorado_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Porcentaje_Inferior_Ignorado_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $0.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Present content 0.15
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $2,000.00
```

```catala
#[test]
declaration scope Test_M130_Sin_Cantidad_A_Ingresar_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Sin_Cantidad_A_Ingresar_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $1,000.00
  definition result.prior_year_net_income equals $20,000.00
  definition result.previous_installments_without_prior_year_minoracion equals $0.00
  definition result.retentions_and_payments_on_account_for_period equals $500.00
  definition result.foreseeable_gross_income_for_tax_period equals $40,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals false
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $0.00
```

```catala
#[test]
declaration scope Test_M130_Combinado_2025:
  output result scope Withholdings_2025.QuarterlyInstallmentsMod1302025

scope Test_M130_Combinado_2025:
  definition result.professional_activity equals false
  definition result.prior_year_withheld_income_percentage equals 0.5
  definition result.current_period_withheld_income_percentage equals 0.5
  definition result.activity_started_during_period equals false
  definition result.economic_activity_net_income_for_period equals $10,000.00
  definition result.prior_year_net_income equals $9,500.00
  definition result.previous_installments_without_prior_year_minoracion equals $200.00
  definition result.retentions_and_payments_on_account_for_period equals $100.00
  definition result.foreseeable_gross_income_for_tax_period equals $33,000.00
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  definition result.voluntary_higher_percentage equals Absent
  definition result.destines_amounts_to_housing_with_financing equals true
  definition result.two_or_more_activities_in_different_ordinals equals false
  definition result.employment_income_with_art_88_1_communication equals false
  definition result.housing_construction_or_extension equals false
  assertion result.installment_obliged = true
  assertion result.installment_payment = $225.00
```
