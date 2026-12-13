> Module Lsc_interim_dividend
> Using Fiscal_types

# W4-LSC-04 — Cantidades a cuenta de dividendos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave4_backlog/lsc.json`, ticket `W4-LSC-04`; artículos: LSC 277). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `55b3fc10da2d23664696a571f0a8c837d9270bdc4f227326d7943d41215496fc`) al implementar el bloque `catala`.

```catala-metadata
declaration scope LscInterimDividendMaximum:
  # Art. 277.b): la cantidad a distribuir a cuenta no podrá exceder de la cuantía de los
  # resultados obtenidos desde el fin del último ejercicio, deducidas las pérdidas procedentes de
  # ejercicios anteriores, las cantidades con las que deban dotarse las reservas obligatorias por
  # ley o por disposición estatutaria y la estimación del impuesto a pagar sobre dichos
  # resultados. La cuantía no se acota en `$0`: se publica con su signo y el suelo recae solo
  # sobre el exceso de la cantidad a cuenta. `mandatory_reserve_endowment` es la suma de la
  # reserva legal del art. 274.1 y las estatutarias (ADR 030 §4.2 y §4.3).
  input results_since_last_financial_year_end content money
  input prior_years_losses content money
  input mandatory_reserve_endowment content money
  input estimated_tax_payable content money
  internal amounts_deductible_from_results content money
  output interim_dividend_maximum content money

declaration scope LscInterimDividendRequirement:
  # Art. 277.a) y 277.b): la distribución a cuenta exige acuerdo de la junta general o de los
  # administradores, estado contable de liquidez suficiente y no exceder el máximo del art. 277.b).
  input interim_dividend_amount content money
  input interim_dividend_maximum content money
  input agreed_by_general_meeting_or_directors content boolean
  input sufficient_liquidity_statement content boolean
  internal excess_over_maximum content money
  output interim_dividend_admissible content boolean
  output interim_dividend_excess content money
```
