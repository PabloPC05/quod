> Module Iva_prorrata_general
> Using Fiscal_types

# W4-IVA-09 — Regla de prorrata: aplicación, clases y prorrata general

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-09`; artículos: LIVA 102, LIVA 103, LIVA 104). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7e9bbd2edd0748a5c0ad3f3752f5a7c83cd85d94c5f71fcd1afd8251426a11c1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaProrrataApplicability:
  # Art. 102.uno y 102.dos: cuándo procede la regla de prorrata.
  input carries_out_operations_granting_deduction content boolean
  input carries_out_operations_not_granting_deduction content boolean
  input operation_is_self_consumption_of_stocks_or_under_article_9_one_d content boolean
  output prorrata_rule_applies content boolean
  output full_deduction_applies content boolean

declaration scope IvaProrrataClass:
  # Art. 103.uno y 103.dos: prorrata general o prorrata especial.
  input taxpayer_opts_for_special_prorrata content boolean
  input general_prorrata_deduction_total content money
  input special_prorrata_deduction_total content money
  output special_prorrata_applies content boolean
  output general_exceeds_special_by_ten_percent_or_more content boolean

declaration scope IvaGeneralProrrataPercentage:
  # Art. 104.dos, 104.tres y 104.cuatro: porcentaje de deducción de la prorrata
  # general, redondeado en la unidad superior.
  input operations_granting_deduction_amount content money
  input operations_not_granting_deduction_amount content money
  input consideration_to_taxable_base_adjustment_granting content money
  input consideration_to_taxable_base_adjustment_not_granting content money
  input operations_not_computable_amount content money
  internal numerator_amount content money
  internal denominator_amount content money
  internal prorrata_fraction content decimal
  output deduction_percentage content optional of integer
  output deduction_percentage_defined content boolean

declaration scope IvaProrrataDeductionAmount:
  # Art. 104.uno: cuotas deducibles del periodo con el porcentaje de prorrata.
  input supported_quotas_amount content money
  input non_deductible_quotas_under_articles_95_and_96 content money
  input deduction_percentage content integer
  internal deducible_quotas_amount content money
  internal deduction_share content decimal
  output deductible_amount content money
```
