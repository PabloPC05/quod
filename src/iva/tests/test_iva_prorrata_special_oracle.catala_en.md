> Using Iva_prorrata_special

# Tests (Oracle) — W4-IVA-10, arts. 105–106 LIVA

Casos derivados de la spec congelada de `docs/wave4_backlog/iva_nucleo.json` y del texto
literal fijado en `sources/liva_37_1992/2026/BOE-A-1992-28740.md`, líneas 4429–4464.
No dependen de la implementación del módulo.

## Artículo 105 — porcentaje provisional

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_105_Previous_Definitive_Zero:
  output result scope Iva_prorrata_special.IvaProvisionalProrrataPercentage

scope Test_Oracle_W4IVA10_105_Previous_Definitive_Zero:
  definition result.previous_year_definitive_percentage equals Present content 0
  definition result.significant_circumstances_altering_the_percentage equals false
  definition result.requested_provisional_percentage equals Absent
  definition result.activity_start_provisional_percentage equals Absent
  assertion result.provisional_deduction_percentage = Present content 0
  assertion result.provisional_percentage_is_the_previous_definitive = true
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_105_Requested_Percentage_At_Zero:
  output result scope Iva_prorrata_special.IvaProvisionalProrrataPercentage

scope Test_Oracle_W4IVA10_105_Requested_Percentage_At_Zero:
  definition result.previous_year_definitive_percentage equals Present content 0
  definition result.significant_circumstances_altering_the_percentage equals true
  definition result.requested_provisional_percentage equals Present content 0
  definition result.activity_start_provisional_percentage equals Absent
  assertion result.provisional_deduction_percentage = Present content 0
  assertion result.provisional_percentage_is_the_previous_definitive = false
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_105_Requested_Percentage_At_100:
  output result scope Iva_prorrata_special.IvaProvisionalProrrataPercentage

scope Test_Oracle_W4IVA10_105_Requested_Percentage_At_100:
  definition result.previous_year_definitive_percentage equals Present content 99
  definition result.significant_circumstances_altering_the_percentage equals true
  definition result.requested_provisional_percentage equals Present content 100
  definition result.activity_start_provisional_percentage equals Absent
  assertion result.provisional_deduction_percentage = Present content 100
  assertion result.provisional_percentage_is_the_previous_definitive = false
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_105_Activity_Start_Takes_Precedence:
  output result scope Iva_prorrata_special.IvaProvisionalProrrataPercentage

scope Test_Oracle_W4IVA10_105_Activity_Start_Takes_Precedence:
  definition result.previous_year_definitive_percentage equals Present content 75
  definition result.significant_circumstances_altering_the_percentage equals true
  definition result.requested_provisional_percentage equals Present content 80
  definition result.activity_start_provisional_percentage equals Present content 100
  assertion result.provisional_deduction_percentage = Present content 100
  assertion result.provisional_percentage_is_the_previous_definitive = false
```

## Artículo 105 — prorrata definitiva y regularización

El importe sujeto al porcentaje es `1,000.00 − 0.00 = 1,000.00`. Al 0 % la deducción es
`$0.00`; al 100 % es `$1,000.00`. La regularización es el importe definitivo menos lo ya
practicado, por lo que el signo se conserva.

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_105_Final_Zero_Percent:
  output result scope Iva_prorrata_special.IvaDefinitiveProrrataAndRegularisation

scope Test_Oracle_W4IVA10_105_Final_Zero_Percent:
  definition result.definitive_deduction_percentage equals 0
  definition result.provisional_percentage_applied equals Present content 100
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  assertion result.definitive_deduction_amount = $0.00
  assertion result.provisional_regularisation_amount = -$1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_105_Final_Hundred_Percent:
  output result scope Iva_prorrata_special.IvaDefinitiveProrrataAndRegularisation

scope Test_Oracle_W4IVA10_105_Final_Hundred_Percent:
  definition result.definitive_deduction_percentage equals 100
  definition result.provisional_percentage_applied equals Present content 0
  definition result.supported_quotas_amount equals $1,000.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  assertion result.definitive_deduction_amount = $1,000.00
  assertion result.provisional_regularisation_amount = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_105_Final_One_Percent:
  output result scope Iva_prorrata_special.IvaDefinitiveProrrataAndRegularisation

scope Test_Oracle_W4IVA10_105_Final_One_Percent:
  definition result.definitive_deduction_percentage equals 1
  definition result.provisional_percentage_applied equals Present content 0
  definition result.supported_quotas_amount equals $100.00
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  assertion result.definitive_deduction_amount = $1.00
  assertion result.provisional_regularisation_amount = $1.00
```

## Artículo 105.cinco — tres últimos años con operaciones

Para el agregado del trienio, `1.00 / 10,000.00 × 100 = 0.01 %`, que redondeado a la
unidad superior es 1 %. Con numerador cero, el porcentaje es 0 %. Si el divisor total es
cero, la spec dispone `Absent`.

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_Interrupted_Zero_Percent:
  output result scope Iva_prorrata_special.IvaInterruptedActivityProrrata

scope Test_Oracle_W4IVA10_Interrupted_Zero_Percent:
  definition result.last_three_years_granting_amount equals $0.00
  definition result.last_three_years_total_amount equals $10,000.00
  assertion result.definitive_deduction_percentage = Present content 0
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_Interrupted_One_Cent_Above_Zero:
  output result scope Iva_prorrata_special.IvaInterruptedActivityProrrata

scope Test_Oracle_W4IVA10_Interrupted_One_Cent_Above_Zero:
  definition result.last_three_years_granting_amount equals $1.00
  definition result.last_three_years_total_amount equals $10,000.00
  assertion result.definitive_deduction_percentage = Present content 1
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_Interrupted_Hundred_Percent:
  output result scope Iva_prorrata_special.IvaInterruptedActivityProrrata

scope Test_Oracle_W4IVA10_Interrupted_Hundred_Percent:
  definition result.last_three_years_granting_amount equals $10,000.00
  definition result.last_three_years_total_amount equals $10,000.00
  assertion result.definitive_deduction_percentage = Present content 100
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_Interrupted_Zero_Divisor:
  output result scope Iva_prorrata_special.IvaInterruptedActivityProrrata

scope Test_Oracle_W4IVA10_Interrupted_Zero_Divisor:
  definition result.last_three_years_granting_amount equals $0.00
  definition result.last_three_years_total_amount equals $0.00
  assertion result.definitive_deduction_percentage = Absent
```

## Artículo 106 — prorrata especial

Las cuotas de uso exclusivo con derecho se deducen enteras; las de uso exclusivo sin derecho
no se deducen; las de uso parcial se multiplican una sola vez por el porcentaje general.
Con `$100.00` de uso exclusivo, `$500.00` sin derecho y `$200.00` de uso parcial al 33 %,
la deducción es `$100.00 + $66.00 = $166.00`.

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_106_Exclusive_And_Partial_Use:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction

scope Test_Oracle_W4IVA10_106_Exclusive_And_Partial_Use:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals $100.00
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $500.00
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals $200.00
  definition result.deduction_percentage equals 33
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  assertion result.deductible_amount = $166.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_106_Zero_Percent:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction

scope Test_Oracle_W4IVA10_106_Zero_Percent:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals $0.00
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $500.00
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals $200.00
  definition result.deduction_percentage equals 0
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  assertion result.deductible_amount = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_106_Hundred_Percent:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction

scope Test_Oracle_W4IVA10_106_Hundred_Percent:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals $100.00
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $500.00
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals $200.00
  definition result.deduction_percentage equals 100
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  assertion result.deductible_amount = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_W4IVA10_106_Negative_Quota:
  output result scope Iva_prorrata_special.IvaSpecialProrrataDeduction

scope Test_Oracle_W4IVA10_106_Negative_Quota:
  definition result.quotas_used_exclusively_in_operations_granting_deduction equals -$10.00
  definition result.quotas_used_exclusively_in_operations_not_granting_deduction equals $0.00
  definition result.quotas_used_only_in_part_in_operations_granting_deduction equals $0.00
  definition result.deduction_percentage equals 100
  definition result.non_deductible_quotas_under_articles_95_and_96 equals $0.00
  assertion result.deductible_amount = $0.00
```
