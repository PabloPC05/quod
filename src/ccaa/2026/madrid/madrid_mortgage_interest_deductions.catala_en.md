> Module Madrid_mortgage_interest_deductions

# W2-M-12 — Deducción por el incremento de los costes de la financiación ajena de la vivienda habitual y por intereses de préstamos de jóvenes menores de 30 años (arts. 10 y 12)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-12`; artículos: CCAA_MADRID 10, CCAA_MADRID 12). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `db63784b286be9dce5235afc9fb82beeddd14575e5e79a20a6f07c4b129e27cc`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration scope MadridMortgageCostIncreaseDeduction:
  # Art. 10: 25 % del exceso de intereses sobre los que resultarían del euríbor
  # de diciembre de 2022, con el límite de 300 euros anuales y precio de
  # adquisición igual o inferior a 390.000,00 euros. El art. 10.4 la declara
  # incompatible con la deducción del art. 12.
  input interest_paid content money
  input interest_at_december_2022_euribor content money
  input acquisition_price content money
  input articles_10_to_13_bis_income_limit_met content boolean
  input article_12_deduction_applied content boolean
  internal excess_interest content decimal
  internal deduction_amount content decimal
  output mortgage_cost_increase_deduction content money

declaration scope MadridYoungMortgageInterestDeduction:
  # Art. 12: 25 % de los intereses satisfechos, con el límite de 1.031 euros
  # anuales, por los intereses devengados hasta el mes anterior a aquel en que
  # el contribuyente cumpla los treinta años.
  input taxpayer_age content integer
  input interest_paid content money
  internal deduction_amount content decimal
  output young_mortgage_interest_deduction content money
```
