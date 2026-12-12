> Module Navarre_capital_income

# W2-NA-09 — Rendimientos del capital: normas generales y rendimiento neto (arts. 20, 21 y 22)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-09`; artículos: CCAA_NAVARRA 20, CCAA_NAVARRA 21, CCAA_NAVARRA 22). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Las 1 líneas de sub-scope de la spec van comentadas en este esqueleto: el Coder
pega la `catala-metadata` congelada **completa y sin cambios** (huella
`4925742ecda98ce5aecd521c4fe9f0ff15539e9f7400396ddb55b69e6daef7f8`) al escribir el bloque `catala` que alimenta esos
sub-scopes. La interfaz pública (`input`/`output`) ya está expuesta para que el Oracle
escriba sus tests en paralelo.

```catala-metadata
declaration scope NavarreCapitalIncomeGross:
  # Art. 20: contraprestaciones por la puesta a disposición de elementos patrimoniales no
  # afectos a actividades económicas.
  input patrimonial_consideration content money
  input assets_affected_to_business_activity content boolean
  input income_comes_from_transmission content boolean
  # Art. 21: valoración de las retribuciones no dinerarias del capital por precio de mercado.
  input market_price_of_goods_or_services content money
  output capital_income_gross content money
  output in_kind_capital_income content money

declaration scope NavarreCapitalIncomeNet:
  # Art. 22: rendimiento neto = íntegro menos gastos deducibles.
  input capital_income_gross content money
  input deductible_expenses content money
  # [sub-scope de la spec congelada; lo declara el Coder] gross_scope scope NavarreCapitalIncomeGross
  internal net_amount content decimal
  output net_capital_income content money
```
