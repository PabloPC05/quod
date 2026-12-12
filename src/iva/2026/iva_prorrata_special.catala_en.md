> Module Iva_prorrata_special
> Using Fiscal_types

# W4-IVA-10 — Procedimiento de la prorrata general, prorrata definitiva y prorrata especial

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_nucleo.json`, ticket `W4-IVA-10`; artículos: LIVA 105, LIVA 106). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `68857143928fc85540503d29db8edfc16507fc34678a0b72f05f7f00a7df74ce`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaProvisionalProrrataPercentage:
  # Art. 105.uno, 105.dos y 105.tres: porcentaje provisional de deducción.
  input previous_year_definitive_percentage content optional of integer
  input significant_circumstances_altering_the_percentage content boolean
  input requested_provisional_percentage content optional of integer
  input activity_start_provisional_percentage content optional of integer
  output provisional_deduction_percentage content optional of integer
  output provisional_percentage_is_the_previous_definitive content boolean

declaration scope IvaDefinitiveProrrataAndRegularisation:
  # Art. 105.cuatro y 105.seis: prorrata definitiva del año natural y
  # regularización de las deducciones provisionales.
  input definitive_deduction_percentage content integer
  input provisional_percentage_applied content optional of integer
  input supported_quotas_amount content money
  input non_deductible_quotas_under_articles_95_and_96 content money
  internal deductible_quotas_amount content money
  internal definitive_share content decimal
  internal provisional_share content decimal
  output definitive_deduction_amount content money
  output provisional_regularisation_amount content money

declaration scope IvaInterruptedActivityProrrata:
  # Art. 105.cinco: interrupción de la actividad durante uno o más años.
  input last_three_years_granting_amount content money
  input last_three_years_total_amount content money
  internal fraction content decimal
  output definitive_deduction_percentage content optional of integer

declaration scope IvaSpecialProrrataDeduction:
  # Art. 106.uno y 106.dos: prorrata especial.
  input quotas_used_exclusively_in_operations_granting_deduction content money
  input quotas_used_exclusively_in_operations_not_granting_deduction content money
  input quotas_used_only_in_part_in_operations_granting_deduction content money
  input deduction_percentage content integer
  input non_deductible_quotas_under_articles_95_and_96 content money
  internal partial_share content decimal
  internal partially_deductible_amount content money
  output deductible_amount content money
```
