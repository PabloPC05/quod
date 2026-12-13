> Module Iva_retail_trader

# W4-IVR-05 — Recargo de equivalencia: ámbito y concepto de comerciante minorista

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/iva_regimenes.json`, ticket `W4-IVR-05`; artículos: LIVA 148, LIVA 149). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `85fa84ca389cc845898bb364cb9c59a7cf8dc7093b8f0efb35fa0697f9094747`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration IvaRetailTraderExclusionCause:
  # Arts. 148 y 149; RIVA 59.1: causas por las que no se es comerciante minorista, en el
  # orden del texto. `GoodsNotDeliveredHabitually` es la primera mitad del art. 149.uno.1.º,
  # párrafo primero, y `ActivityNotListedByTheMinisterialOrder` la tercera condición del
  # art. 148.uno (ADR 027 §2).
  -- MerchantCompany
  -- NotAllMembersAreIndividuals
  -- ProductsTransformedByTheTaxpayer
  -- SalesToFinalConsumersBelowEightyPercent
  -- ActivityNotListedByTheMinisterialOrder
  -- GoodsNotDeliveredHabitually

declaration scope IvaRetailTraderCondition:
  # Arts. 148 y 149; RIVA 54 y 59.1: concepto de comerciante minorista.
  input is_individual_or_income_attribution_entity content boolean
  input all_members_are_individuals content boolean
  input activity_is_in_a_sector_determined_by_regulation content boolean
  input habitually_delivers_movable_or_livestock_goods content boolean
  input goods_have_been_manufactured_elaborated_or_transformed content boolean
  input sales_to_public_entities_or_final_consumers content money
  input total_sales_of_those_goods content money
  input no_commercial_activity_in_the_prior_year content boolean
  input applies_objective_estimate_with_signs_indices_and_modules content boolean
  output eighty_percent_requirement_met content boolean
  output retail_trader content boolean
  output exclusion_causes content list of IvaRetailTraderExclusionCause
```
