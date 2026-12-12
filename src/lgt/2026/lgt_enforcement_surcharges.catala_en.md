> Module Lgt_enforcement_surcharges

# W6-LGT-03 — Recargos del período ejecutivo: 5, 10 y 20 por ciento, incompatibilidad entre sí y compatibilidad con los intereses de demora

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave6_backlog/lgt_deuda.json`, ticket `W6-LGT-03`; artículos: LGT 28). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `9c77d191e1d98e9450e6b72aafd28e2c26870167f41d4a9074d5579ad713c3b7`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration LgtEnforcementSurchargeType:
  # Art. 28.1: los tres recargos del período ejecutivo, que son incompatibles entre sí.
  -- Executive
  -- ReducedEnforcement
  -- OrdinaryEnforcement
  -- NoEnforcementSurcharge

declaration scope LgtEnforcementSurcharge:
  # Arts. 28.1 a 28.4 y 28.6: 5, 10 y 20 por ciento sobre la totalidad de la deuda no ingresada en
  # período voluntario, con el orden de prelación y la exclusión de la asistencia mutua.
  input mutual_assistance_debt content boolean
  input unpaid_in_voluntary_period_amount content money
  input paid_before_enforcement_notice content boolean
  input paid_before_reduced_enforcement_deadline content boolean
  internal surcharge_type content LgtEnforcementSurchargeType
  output enforcement_surcharge_type content LgtEnforcementSurchargeType
  output applicable_surcharge_percentage content decimal
  output enforcement_surcharge_amount content money

declaration scope LgtEnforcementInterestCompatibility:
  # Art. 28.5 y art. 26.2.d); RGR 72.1 y 72.2: el recargo de apremio ordinario es compatible con los
  # intereses de demora, los otros dos no los devengan desde el inicio del período ejecutivo, y la
  # base de los intereses no incluye el recargo de apremio.
  input enforcement_surcharge_type content LgtEnforcementSurchargeType
  input enforcement_period_start_date content date
  input payment_date content date
  input unpaid_in_voluntary_period_amount content money
  output interest_chargeable_from_enforcement_start content boolean
  output enforcement_interest_base content money
  output enforcement_interest_start_date content date
  output enforcement_interest_end_date content date
```
