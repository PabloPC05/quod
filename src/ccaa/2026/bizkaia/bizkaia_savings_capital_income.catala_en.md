> Module Bizkaia_savings_capital_income
> Using Fiscal_types

# W2-BI-08 — Capital mobiliario: rendimiento neto, bonificación del subarrendamiento e integración (arts. 38 y 39)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-08`; artículos: Bizkaia 38, Bizkaia 39). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `6f583ee2f4021f02f7ede9f6d91c5d911ebabccb542d1391ab4964ccb5a22bf8`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaMovableCapitalIncomeKind:
  -- OrdinaryMovableCapitalIncome
  -- SubleaseIncome
  -- IrregularMovableCapitalIncome

declaration structure BizkaiaMovableCapitalIncomeItem:
  data kind content BizkaiaMovableCapitalIncomeKind
  data gross_amount content money
  # Art. 39.2: solo deducibles en los rendimientos del art. 37 a) a d).
  data necessary_expenses content money
  data deterioration content money
  # Art. 39.2, párrafo segundo: arrendamiento satisfecho por el subarrendador, en la parte
  # proporcional al elemento subarrendado.
  data head_lease_expense content money
  data generation_period_years content integer
  data notoriously_irregular content boolean
  data periodic_or_recurring content boolean

declaration scope BizkaiaMovableCapitalIncome:
  input movable_capital_items content list of BizkaiaMovableCapitalIncomeItem
  internal irregular_movable_capital_share content decimal
  output net_movable_capital_income content money
  output movable_capital_bonification content money
```
