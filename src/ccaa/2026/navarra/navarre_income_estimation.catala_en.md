> Module Navarre_income_estimation

# W2-NA-03 — Estimación de rentas y operaciones vinculadas (arts. 8 y 9)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-03`; artículos: CCAA_NAVARRA 8, CCAA_NAVARRA 9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d74865da081a35df090fa7c23c20c5867b28df0505f2282ea1527cf8d02b4946`) al implementar el bloque `catala`.

```catala-metadata
declaration scope NavarreDeemedIncome:
  # Art. 8.1: presunción de retribución por el valor normal en el mercado.
  input declared_consideration content money
  input market_value content money
  # Art. 8.2: préstamos y cesión de capitales propios, al interés legal del último día del
  # período impositivo (dato del llamador: no está en el texto).
  input loan_principal content money
  input legal_interest_rate content decimal
  input loan_accrued_interest content money
  # Art. 9: valoración de operaciones vinculadas conforme al art. 28 de la Ley Foral 26/2016.
  input related_party_transaction_amount content money
  input arm_length_value content money
  internal market_value_difference content decimal
  output deemed_income content money
  output estimated_loan_interest content money
  output related_party_adjustment content money
```
