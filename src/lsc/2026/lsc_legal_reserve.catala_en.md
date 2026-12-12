> Module Lsc_legal_reserve
> Using Fiscal_types

# W4-LSC-02 — Reserva legal: dotación, disponibilidad y condición tras la reducción de capital

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-02`; artículos: LSC 274, LSC 326). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `db474e4e1e1883a4de7d134e08ca531336d1ac43c20ec9f2cdcfc9d9e83aff6f`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LscLegalReserveEndowment:
  # Art. 274.1: una cifra igual al diez por ciento del beneficio del ejercicio se destinará a la
  # reserva legal hasta que esta alcance, al menos, el veinte por ciento del capital social.
  input profit_of_the_year content money
  input share_capital content money
  input legal_reserve_balance content money
  internal reserve_ceiling content money
  internal reserve_amount_missing_from_ceiling content money
  output legal_reserve_endowment content money
  output legal_reserve_ceiling content money
  output legal_reserve_reaches_ceiling content boolean

declaration scope LscLegalReserveAvailability:
  # Art. 274.2: la reserva legal, mientras no supere el límite del veinte por ciento del
  # capital, solo podrá destinarse a la compensación de pérdidas cuando no existan otras
  # reservas disponibles suficientes para ese fin.
  input share_capital content money
  input legal_reserve_balance content money
  input available_reserves content money
  input losses_to_be_offset content money
  internal reserve_ceiling content money
  internal available_reserves_shortfall content money
  output legal_reserve_within_ceiling content boolean
  output available_reserves_required content money
  output legal_reserve_usable_for_losses content money

declaration scope LscLegalReserveAfterCapitalReduction:
  # Art. 326: para que la sociedad pueda repartir dividendos una vez reducido el capital será
  # preciso que la reserva legal alcance el diez por ciento del nuevo capital.
  input new_share_capital content money
  input legal_reserve_balance content money
  internal required_legal_reserve content money
  output legal_reserve_required_after_reduction content money
  output legal_reserve_condition_met content boolean
```
