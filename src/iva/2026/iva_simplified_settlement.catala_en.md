> Module Iva_simplified_settlement

# W4-IVR-02 — Régimen simplificado: cuota devengada por módulos, cuotas soportadas deducibles, cuota mínima y periodificación

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-02`; artículos: LIVA 123). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6de9961d7c4b8bc00279d70b3778fab2f32669cd6b235ec1c16b03590e76d30a`) al implementar el bloque `catala`.

```catala-metadata
declaration scope IvaSimplifiedAnnualSettlement:
  # Art. 123.uno y RIVA 38: cuota anual del régimen simplificado por índices y módulos.
  input accrued_vat_and_retail_surcharge_from_modules content money
  input input_vat_on_current_operations content money
  input input_vat_on_travel_hospitality_and_restaurants content money
  input activity_is_carried_out_in_determined_premises content boolean
  input input_vat_on_agricultural_compensations_paid content money
  input effective_use_share_of_common_acquisitions content decimal
  input vat_on_intra_community_acquisitions content money
  input vat_on_reverse_charge_operations content money
  input vat_on_fixed_asset_disposals content money
  input input_vat_on_fixed_assets content money
  input minimum_amount_fixed_by_the_minister content money
  internal hard_to_justify_input_vat content money
  internal deductible_input_vat_on_current_operations content money
  internal accrued_vat_from_article_123_operations content money
  internal settlement_result_before_the_minimum content money
  output deductible_input_vat content money
  output settlement_result content money
  output amount_to_be_paid content money

declaration scope IvaSimplifiedInstalmentPayments:
  # Art. 39 RIVA: ingreso a cuenta en las tres primeras declaraciones-liquidaciones.
  input annual_settlement_result content money
  input ministerial_instalment_share content decimal
  input instalments_already_made content integer
  output instalment_amount content money
  output final_declaration_amount content money
```
