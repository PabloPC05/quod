> Module Lis_loss_offset
> Using Fiscal_types

# W4-IS-05 — Compensación de bases imponibles negativas: límite del 70 por ciento y umbral del millón

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/sociedades.json`, ticket `W4-IS-05`; artículos: LIS 26). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `203586b7ed5241dab9b32061f572686908cdbbb8bc2fee4829665ff65777e7a9`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LisNegativeBaseCarryforward:
  # Art. 26.1: base imponible negativa de un período anterior pendiente de compensación.
  data generation_tax_year content integer
  data pending_amount content money

declaration scope LisLossOffset:
  # Art. 26.1 a 26.4: compensación de bases imponibles negativas de períodos anteriores.
  input prior_taxable_base content money
  input pending_negative_bases content list of LisNegativeBaseCarryforward
  input tax_period_days content integer
  input entity_is_newly_created content boolean
  input positive_base_periods_as_new_entity content integer
  input period_is_entity_extinction content boolean
  input debt_waiver_income content money
  input ownership_acquired_after_period_end content boolean
  input acquirer_prior_participation_below_25_percent content boolean
  input entity_inactive_three_months_before_acquisition content boolean
  input entity_is_asset_holding content boolean
  internal total_pending_negative_bases content money
  internal seventy_percent_limit content money
  internal million_euro_limit content money
  internal applicable_offset_limit content money
  output offset_limit_applies content boolean
  output applied_loss_offset content money
  output remaining_negative_bases content list of LisNegativeBaseCarryforward
```
