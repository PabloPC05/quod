> Module Valencia_ecological_and_heritage_donations
> Using Fiscal_types

# W2-CV-13 — Donaciones con finalidad ecológica y al patrimonio cultural valenciano (art. 4.Uno.p, q)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-13`; artículos: Valencia 4.Uno.p, Valencia 4.Uno.q). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `f952cc57a78aa221ee5443b70d4ea8ac09486652ddd48a7cb15e44732916744b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaEcologicalDonationsDeduction:
  # Art. 4.Uno.p): «El 20 por ciento para los primeros 250 euros y el 25 por ciento para el resto
  # del importe de las donaciones efectuadas durante el período impositivo» a favor de las
  # entidades con finalidad ecológica que el precepto enumera.
  input donation_amount content money
  # Art. 4.Dos limita al 30 por cien de la base liquidable solo «los números 2 y 3 de la letra q,
  # la letra r y la letra s»: la letra p) no tiene ese tope (ADR 005 §21).
  internal deductible_donation content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output ecological_donations_deduction content money

declaration scope ValenciaHeritageDonationsDeduction:
  # Art. 4.Uno.q), números 1 y 2: «el 20 por ciento para los primeros 250 euros y el 25 por ciento
  # para el resto del valor» de las donaciones de bienes del patrimonio cultural valenciano y de
  # las cantidades dinerarias donadas para su conservación, reparación y restauración.
  # Número 1: valor de los bienes del patrimonio cultural valenciano donados. Art. 4.Dos no lo
  # topa (ADR 005 §21).
  input in_kind_donation_value content money
  # Número 2: cantidades dinerarias donadas para la conservación, reparación y restauración.
  # Art. 4.Dos: su base no puede superar el 30 por cien de la base liquidable.
  input cash_donation_value content money
  input donations_base_limit content money
  internal deductible_donation_value content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output heritage_donations_deduction content money

declaration scope ValenciaHeritageConservationDeduction:
  # Art. 4.Uno.q).3: «Las cantidades dinerarias destinadas por las personas titulares de bienes
  # pertenecientes al patrimonio cultural valenciano ... a la conservación, reparación y
  # restauración de los citados bienes», con el mismo 20 % para los primeros 250 euros y el 25 %
  # para el resto.
  input conservation_amount content money
  input donations_base_limit content money
  internal deductible_conservation_amount content money
  internal first_bracket_amount content decimal
  internal remaining_bracket_amount content decimal
  output heritage_conservation_deduction content money
```
