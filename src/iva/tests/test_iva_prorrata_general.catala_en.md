> Using Iva_prorrata_general

# Tests (Coder) — W4-IVA-09 Regla de prorrata: aplicación, clases y prorrata general (LIVA 102, 103 y 104)

Cubre los cuatro `scope` del módulo: la procedencia de la regla y la deducción íntegra del
art. 102 (`IvaProrrataApplicability`), las dos modalidades del art. 103 (`IvaProrrataClass`), el
porcentaje de la prorrata general de los apartados dos a cuatro del art. 104
(`IvaGeneralProrrataPercentage`) y su aplicación a las cuotas soportadas del apartado uno
(`IvaProrrataDeductionAmount`).

Umbrales del backlog, con sus tres literales cada uno:

- **0 %.** El art. 104.dos con numerador nulo (`$0.00` de operaciones que originan derecho) da una
  fracción de `0` y un porcentaje del `0 por ciento`; un céntimo en el numerador
  (`$0.01` sobre `$10,000.00`) ya da el `0,01 por ciento`, cuyo techo es `1`. El 0 % del
  art. 103.dos.2.º se prueba con un montante especial de `$0.00`: cualquier diferencia positiva
  excede en más del 10 por ciento y dos montantes nulos no activan la prorrata especial.
- **10 %.** El art. 103.dos.2.º se prueba sobre un montante especial de `$1,000.00`: `$1,099.99`
  (9,99 %) no llega, `$1,100.00` (10 % exacto) ya obliga a la prorrata especial y `$1,100.01`
  también, porque el precepto dice «en un 10 por ciento o más».
- **100 %.** El art. 104.dos da el 100 por ciento cuando todo el denominador origina el derecho a
  deducir; `$9,999.00` sobre `$10,000.00` (99,99 %) sube al `100` por el techo de la «unidad
  superior», y el mismo 100 se obtiene cuando el agregado no computable del art. 104.tres hace que
  el cociente pase de la unidad y se acote en `[0, 1]`.

Las fronteras del techo del art. 104.dos se fijan además en el porcentaje exacto y en el céntimo
siguiente, como exige el ADR 014 §2: `$6,300.00` sobre `$10,000.00` es un 63,00 por ciento y se
queda en `63`, mientras que `$63,000.10` sobre `$100,000.00` es un 63,0001 por ciento y sube a
`64`. Los divisores del ticket (`operations_not_granting_deduction_amount` y
`operations_not_computable_amount` y `operations_not_computable_granting_amount`) se prueban en `$0.00`, y el suelo de `$0` de cada sumando con
un ajuste negativo del art. 104.cuatro.

## 1. Artículo 102 — procedencia de la regla de prorrata y deducción íntegra

```catala
#[test]
declaration scope Test_Iva_Prorrata_102_Uno_Concurren_Las_Dos_Clases:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Iva_Prorrata_102_Uno_Concurren_Las_Dos_Clases:
  definition result.carries_out_operations_granting_deduction equals true
  definition result.carries_out_operations_not_granting_deduction equals true
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals false
  assertion result.prorrata_rule_applies = true
  assertion result.full_deduction_applies = false

#[test]
declaration scope Test_Iva_Prorrata_102_Uno_Solo_Operaciones_Con_Derecho:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Iva_Prorrata_102_Uno_Solo_Operaciones_Con_Derecho:
  definition result.carries_out_operations_granting_deduction equals true
  definition result.carries_out_operations_not_granting_deduction equals false
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals true
  assertion result.prorrata_rule_applies = false
  assertion result.full_deduction_applies = false

#[test]
declaration scope Test_Iva_Prorrata_102_Uno_Solo_Operaciones_Sin_Derecho:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Iva_Prorrata_102_Uno_Solo_Operaciones_Sin_Derecho:
  definition result.carries_out_operations_granting_deduction equals false
  definition result.carries_out_operations_not_granting_deduction equals true
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals false
  assertion result.prorrata_rule_applies = false
  assertion result.full_deduction_applies = false

#[test]
declaration scope Test_Iva_Prorrata_102_Uno_Sin_Operaciones:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Iva_Prorrata_102_Uno_Sin_Operaciones:
  definition result.carries_out_operations_granting_deduction equals false
  definition result.carries_out_operations_not_granting_deduction equals false
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals false
  assertion result.prorrata_rule_applies = false
  assertion result.full_deduction_applies = false

#[test]
declaration scope Test_Iva_Prorrata_102_Dos_Autoconsumo_De_Existencias:
  output result scope Iva_prorrata_general.IvaProrrataApplicability

scope Test_Iva_Prorrata_102_Dos_Autoconsumo_De_Existencias:
  definition result.carries_out_operations_granting_deduction equals true
  definition result.carries_out_operations_not_granting_deduction equals true
  definition result.operation_is_self_consumption_of_stocks_or_under_article_9_one_d equals true
  assertion result.prorrata_rule_applies = true
  assertion result.full_deduction_applies = true
```

## 2. Artículo 103 — prorrata especial: opción del sujeto pasivo y exceso del 10 por ciento

```catala
#[test]
declaration scope Test_Iva_Prorrata_103_Opcion_Expresa:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Iva_Prorrata_103_Opcion_Expresa:
  definition result.taxpayer_opts_for_special_prorrata equals true
  definition result.general_prorrata_deduction_total equals $0.00
  definition result.special_prorrata_deduction_total equals $0.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = true

#[test]
declaration scope Test_Iva_Prorrata_103_Diez_Por_Ciento_Nueve_Con_Noventa_Y_Nueve:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Iva_Prorrata_103_Diez_Por_Ciento_Nueve_Con_Noventa_Y_Nueve:
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $1,099.99
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = false

#[test]
declaration scope Test_Iva_Prorrata_103_Diez_Por_Ciento_Exacto:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Iva_Prorrata_103_Diez_Por_Ciento_Exacto:
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $1,100.00
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true

#[test]
declaration scope Test_Iva_Prorrata_103_Diez_Por_Ciento_Cero_Con_Uno:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Iva_Prorrata_103_Diez_Por_Ciento_Cero_Con_Uno:
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $1,100.01
  definition result.special_prorrata_deduction_total equals $1,000.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true

#[test]
declaration scope Test_Iva_Prorrata_103_Cero_Por_Ciento_Montante_Un_Centimo:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Iva_Prorrata_103_Cero_Por_Ciento_Montante_Un_Centimo:
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $0.01
  definition result.special_prorrata_deduction_total equals $0.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = true
  assertion result.special_prorrata_applies = true

#[test]
declaration scope Test_Iva_Prorrata_103_Cero_Por_Ciento_Dos_Montantes_Nulos:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Iva_Prorrata_103_Cero_Por_Ciento_Dos_Montantes_Nulos:
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals $0.00
  definition result.special_prorrata_deduction_total equals $0.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = false

#[test]
declaration scope Test_Iva_Prorrata_103_Montante_General_Negativo:
  output result scope Iva_prorrata_general.IvaProrrataClass

scope Test_Iva_Prorrata_103_Montante_General_Negativo:
  definition result.taxpayer_opts_for_special_prorrata equals false
  definition result.general_prorrata_deduction_total equals -$1,234.56
  definition result.special_prorrata_deduction_total equals $0.00
  assertion result.general_exceeds_special_by_ten_percent_or_more = false
  assertion result.special_prorrata_applies = false
```

## 3. Artículo 104.dos, 104.tres y 104.cuatro — porcentaje de la prorrata general

```catala
#[test]
declaration scope Test_Iva_Prorrata_104_Cien_Por_Ciento:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Cien_Por_Ciento:
  definition result.operations_granting_deduction_amount equals $10,000.00
  definition result.operations_not_granting_deduction_amount equals $0.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 100

#[test]
declaration scope Test_Iva_Prorrata_104_Cien_Por_Ciento_Nueve_Con_Noventa_Y_Nueve:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Cien_Por_Ciento_Nueve_Con_Noventa_Y_Nueve:
  definition result.operations_granting_deduction_amount equals $9,999.00
  definition result.operations_not_granting_deduction_amount equals $1.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 100

#[test]
declaration scope Test_Iva_Prorrata_104_Cero_Por_Ciento:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Cero_Por_Ciento:
  definition result.operations_granting_deduction_amount equals $0.00
  definition result.operations_not_granting_deduction_amount equals $10,000.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 0

#[test]
declaration scope Test_Iva_Prorrata_104_Cero_Por_Ciento_Un_Centimo:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Cero_Por_Ciento_Un_Centimo:
  definition result.operations_granting_deduction_amount equals $0.01
  definition result.operations_not_granting_deduction_amount equals $9,999.99
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 1

#[test]
declaration scope Test_Iva_Prorrata_104_Denominador_Cero:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Denominador_Cero:
  definition result.operations_granting_deduction_amount equals $0.00
  definition result.operations_not_granting_deduction_amount equals $0.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = false
  assertion result.deduction_percentage = Absent

#[test]
declaration scope Test_Iva_Prorrata_104_Porcentaje_Entero_Exacto_Sesenta_Y_Tres:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Porcentaje_Entero_Exacto_Sesenta_Y_Tres:
  definition result.operations_granting_deduction_amount equals $6,300.00
  definition result.operations_not_granting_deduction_amount equals $3,700.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 63

#[test]
declaration scope Test_Iva_Prorrata_104_Porcentaje_Un_Centimo_Por_Encima_Del_Entero:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Porcentaje_Un_Centimo_Por_Encima_Del_Entero:
  definition result.operations_granting_deduction_amount equals $63,000.10
  definition result.operations_not_granting_deduction_amount equals $36,999.90
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 64

#[test]
declaration scope Test_Iva_Prorrata_104_No_Computable_Resta_Del_Denominador:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_No_Computable_Resta_Del_Denominador:
  definition result.operations_granting_deduction_amount equals $10,000.00
  definition result.operations_not_granting_deduction_amount equals $5,000.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $3,000.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 84

#[test]
declaration scope Test_Iva_Prorrata_104_Ajuste_De_La_Base_Imponible:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Ajuste_De_La_Base_Imponible:
  definition result.operations_granting_deduction_amount equals $1,000.00
  definition result.operations_not_granting_deduction_amount equals $1,000.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $500.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 60

#[test]
declaration scope Test_Iva_Prorrata_104_Ajuste_Negativo_Se_Acota_En_Cero:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Ajuste_Negativo_Se_Acota_En_Cero:
  definition result.operations_granting_deduction_amount equals $2,000.00
  definition result.operations_not_granting_deduction_amount equals $2,000.00
  definition result.consideration_to_taxable_base_adjustment_granting equals -$1,234.56
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $0.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 50

#[test]
declaration scope Test_Iva_Prorrata_104_Fraccion_Por_Encima_De_La_Unidad:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Fraccion_Por_Encima_De_La_Unidad:
  definition result.operations_granting_deduction_amount equals $10,000.00
  definition result.operations_not_granting_deduction_amount equals $0.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $1,000.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 100

#[test]
declaration scope Test_Iva_Prorrata_104_Denominador_Anulado_Por_El_No_Computable:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_Denominador_Anulado_Por_El_No_Computable:
  definition result.operations_granting_deduction_amount equals $1,000.00
  definition result.operations_not_granting_deduction_amount equals $0.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $5,000.00
  definition result.operations_not_computable_granting_amount equals $0.00
  assertion result.deduction_percentage_defined = false
  assertion result.deduction_percentage = Absent
```


```catala
#[test]
declaration scope Test_Iva_Prorrata_104_No_Computable_Resta_Del_Numerador:
  output result scope Iva_prorrata_general.IvaGeneralProrrataPercentage

scope Test_Iva_Prorrata_104_No_Computable_Resta_Del_Numerador:
  # Numerador: 1.000,00 − 200,00 = 800,00; denominador: 2.000,00 − 200,00 = 1.800,00.
  # 100 × 800 ÷ 1.800 = 44,44…; el techo legal es 45 (sin la resta del numerador sería 56).
  definition result.operations_granting_deduction_amount equals $1,000.00
  definition result.operations_not_granting_deduction_amount equals $1,000.00
  definition result.consideration_to_taxable_base_adjustment_granting equals $0.00
  definition result.consideration_to_taxable_base_adjustment_not_granting equals $0.00
  definition result.operations_not_computable_amount equals $200.00
  definition result.operations_not_computable_granting_amount equals $200.00
  assertion result.deduction_percentage_defined = true
  assertion result.deduction_percentage = Present content 45
```

## 4. Artículo 104.uno — cuotas deducibles del período con el porcentaje de prorrata

```catala
#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Cien_Por_Ciento:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Cien_Por_Ciento:
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 100
  assertion result.deductible_amount = $1,000.00

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Cero_Por_Ciento:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Cero_Por_Ciento:
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 0
  assertion result.deductible_amount = $0.00

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Sesenta_Y_Tres_Por_Ciento:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Sesenta_Y_Tres_Por_Ciento:
  definition result.supported_quotas_amount equals $2,500.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 63
  assertion result.deductible_amount = $1,575.00

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Cuotas_No_Deducibles_Arts_95_Y_96:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Cuotas_No_Deducibles_Arts_95_Y_96:
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $250.00
  definition result.deduction_percentage equals 80
  assertion result.deductible_amount = $600.00

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Medio_Centimo:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Medio_Centimo:
  definition result.supported_quotas_amount equals $0.01
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 50
  assertion result.deductible_amount = $0.01

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Centimo_Que_No_Llega:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Centimo_Que_No_Llega:
  definition result.supported_quotas_amount equals $0.01
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 1
  assertion result.deductible_amount = $0.00

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Treinta_Y_Tres_Por_Ciento_De_Un_Euro:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Treinta_Y_Tres_Por_Ciento_De_Un_Euro:
  definition result.supported_quotas_amount equals $1.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 33
  assertion result.deductible_amount = $0.33

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_No_Deducibles_Mayores_Que_Lo_Soportado:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_No_Deducibles_Mayores_Que_Lo_Soportado:
  definition result.supported_quotas_amount equals $100.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $250.00
  definition result.deduction_percentage equals 100
  assertion result.deductible_amount = $0.00

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Porcentaje_Por_Encima_De_Cien:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Porcentaje_Por_Encima_De_Cien:
  definition result.supported_quotas_amount equals $100.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals 150
  assertion result.deductible_amount = $100.00

#[test]
declaration scope Test_Iva_Prorrata_104_Uno_Porcentaje_Negativo:
  output result scope Iva_prorrata_general.IvaProrrataDeductionAmount

scope Test_Iva_Prorrata_104_Uno_Porcentaje_Negativo:
  definition result.supported_quotas_amount equals $100.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  definition result.deduction_percentage equals -10
  assertion result.deductible_amount = $0.00
```
