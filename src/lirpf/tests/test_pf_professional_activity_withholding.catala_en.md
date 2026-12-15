> Using Pf_professional_activity_withholding

# Tests de frontera — RIRPF 75.1.c) y RIRPF 95.1 (W4-PF-03)

Los umbrales de este ticket son tipos y un índice de período, no importes: 15 % y 7 % del art.
95.1, 2,8 % del cruce del período de inicio con la reducción del párrafo final (7 % × 40 %) y los
índices 0, 1, 2 y 3 del período de inicio (`docs/ADR/028-arbitraje-ss-pf-is.md` §5.2 y §5.3). El
único umbral en dinero es `$0` de la base, que se prueba en `$0` y en `$0.01`, y el importe negativo
literal `-$1,234.56` cubre la clase de borde `negative_money`.

El tipo general y el del párrafo cuarto llegan por la entrada `withholding_rate`, que fija W1-18
(`Withholdings.FixedWithholdings`): los casos de Ceuta y Melilla fuera del tramo de inicio le pasan
la fracción ya reducida (15 % × 40 % = 6 %, es decir `0.06`). El 7 por ciento de inicio nace en el
módulo, y con él su reducción (`0.028`). El `0.076` no es un tipo de este artículo —es 19 % × 40 %, el
19 por ciento de otras clases de renta de W1-18— y ningún caso lo usa.

## Art. 95.1, párrafo primero: tipo general del 15 por ciento (umbral 15 %)

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_General_Fifteen_Percent:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_General_Fifteen_Percent:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 3
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.00
```

## Art. 95.1: un solo redondeo al céntimo sobre la base

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_General_Rate_Rounding_To_Cent:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_General_Rate_Rounding_To_Cent:
  definition result.gross_income_paid equals $1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $185.18
```

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_General_Rate_Rounds_Half_Cent_Up:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_General_Rate_Rounds_Half_Cent_Up:
  definition result.gross_income_paid equals $1,234.57
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $1,234.57
  assertion result.withholding_amount = $185.19
```

## Art. 95.1, párrafo segundo: el período de inicio (índice 0) va al 7 por ciento

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_Zero:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_Zero:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $70.00
```

## Art. 95.1, párrafo segundo: primer período siguiente (índice 1), todavía al 7 por ciento

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_One:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_One:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $70.00
```

## Art. 95.1, párrafo segundo: segundo período siguiente (índice 2), último al 7 por ciento

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_Two:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_Two:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 2
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $70.00
```

## Art. 95.1, párrafo segundo: tercer período siguiente (índice 3), vuelve el 15 por ciento

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_Three_Returns_To_General:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Period_Index_Three_Returns_To_General:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 3
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.00
```

## Art. 95.1, párrafo segundo: un índice negativo queda fuera del tramo de inicio (ADR 028 §5.2)

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Period_Negative_Index_Falls_Outside:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Period_Negative_Index_Falls_Outside:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals -1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.00
```

## Art. 95.1, párrafo segundo: el 7 por ciento de inicio también redondea una sola vez

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Rate_Rounding_To_Cent:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Rate_Rounding_To_Cent:
  definition result.gross_income_paid equals $1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $86.42
```

## Art. 95.1, párrafo final: 7 % × 40 % = 2,8 % en el período de inicio (umbral 2,8 %)

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Ceuta_And_Melilla_Twenty_Eight_Per_Mille:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Ceuta_And_Melilla_Twenty_Eight_Per_Mille:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $28.00
```

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Ceuta_And_Melilla_Rounding_To_Cent:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Ceuta_And_Melilla_Rounding_To_Cent:
  definition result.gross_income_paid equals $1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 2
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $1,234.56
  assertion result.withholding_amount = $34.57
```

## Art. 95.1, párrafo final: el 7 por ciento de inicio desplaza al 6 por ciento de W1-18

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Start_Up_Rate_Prevails_Over_Reduced_General_Rate:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Start_Up_Rate_Prevails_Over_Reduced_General_Rate:
  # Tipo de entrada ya reducido de W1-18 para una actividad profesional en Ceuta y Melilla:
  # 15 % × 40 % = 6 %, es decir `0.06` (art. 95.1, párrafo final). El período de inicio lo
  # desplaza al 7 % × 40 % = 0,028: 1.000,00 × 0,028 = 28,00.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.06
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $28.00
```

## Art. 95.1, párrafo final: el tipo ya reducido de W1-18 se consume tal cual fuera del tramo

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Reduced_General_Rate_Passes_Through:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Reduced_General_Rate_Passes_Through:
  # Fuera del tramo de inicio y fuera de Ceuta y Melilla: el scope consume el tipo de entrada
  # tal cual, 15 % × 40 % = 0,06. 1.000,00 × 0,06 = 60,00.
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.06
  definition result.tax_periods_since_activity_start equals 4
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.06
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $60.00
```

## Art. 95.1, párrafo cuarto: el 7 por ciento de W1-18 (hecho del pagador) se consume tal cual

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Seven_Percent_From_Withholdings_Passes_Through:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Seven_Percent_From_Withholdings_Passes_Through:
  definition result.gross_income_paid equals $2,000.00
  definition result.withholding_rate equals 0.07
  definition result.tax_periods_since_activity_start equals 5
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = $2,000.00
  assertion result.withholding_amount = $140.00
```

## Art. 95.1, párrafo segundo: haber ejercido antes impide el 7 por ciento de inicio

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Prior_Professional_Activity_Blocks_Start_Up_Rate:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Prior_Professional_Activity_Blocks_Start_Up_Rate:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.00
```

## Art. 95.1, párrafo tercero: sin comunicación al pagador no hay 7 por ciento de inicio

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Missing_Communication_Blocks_Start_Up_Rate:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Missing_Communication_Blocks_Start_Up_Rate:
  definition result.gross_income_paid equals $1,000.00
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $1,000.00
  assertion result.withholding_amount = $150.00
```

## Art. 95.1: frontera `$0` de la base de retención

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Zero_Base:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Zero_Base:
  definition result.gross_income_paid equals $0
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 3
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $0
  assertion result.withholding_amount = $0
```

## Art. 95.1: frontera `$0 + 0.01` de la base de retención

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_One_Cent_Base:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_One_Cent_Base:
  definition result.gross_income_paid equals $0.01
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 3
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = $0.01
  assertion result.withholding_amount = $0
```

## Art. 95.1: la base conserva el signo, al tipo general (ADR 028 §5.1)

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Negative_Income_General_Rate:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Negative_Income_General_Rate:
  definition result.gross_income_paid equals -$1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 3
  definition result.professional_activity_exercised_in_year_before_start equals true
  definition result.start_up_conditions_communicated_to_payer equals false
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.15
  assertion result.withholding_base = -$1,234.56
  assertion result.withholding_amount = -$185.18
```

## Art. 95.1: la base conserva el signo, al 7 por ciento de inicio (ADR 028 §5.1)

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Negative_Income_Start_Up_Rate:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Negative_Income_Start_Up_Rate:
  definition result.gross_income_paid equals -$1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 0
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals false
  assertion result.applicable_withholding_rate = 0.07
  assertion result.withholding_base = -$1,234.56
  assertion result.withholding_amount = -$86.42
```

## Art. 95.1 y párrafo final: la base negativa conserva el signo al 2,8 por ciento de inicio

```catala
#[test]
declaration scope Test_Pf_professional_activity_withholding_Negative_Income_Start_Up_Ceuta_And_Melilla:
  output result scope Pf_professional_activity_withholding.PfProfessionalActivityWithholding

scope Test_Pf_professional_activity_withholding_Negative_Income_Start_Up_Ceuta_And_Melilla:
  definition result.gross_income_paid equals -$1,234.56
  definition result.withholding_rate equals 0.15
  definition result.tax_periods_since_activity_start equals 1
  definition result.professional_activity_exercised_in_year_before_start equals false
  definition result.start_up_conditions_communicated_to_payer equals true
  definition result.income_obtained_in_ceuta_or_melilla_with_deduction equals true
  assertion result.applicable_withholding_rate = 0.028
  assertion result.withholding_base = -$1,234.56
  assertion result.withholding_amount = -$34.57
```
