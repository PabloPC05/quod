> Module Aragon_childcare_deduction
> Using Fiscal_types

# W2-AR-11 — Deducción por gastos de guardería de hijos menores de 3 años

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-11`; artículos: Aragón 110-17). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `eb13deb91accaee243a242bc4c8bd3b73f06b4f591992f4baccaf93e426e8148`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AragonChildcareExpense:
  # Art. 110-17.1: cantidades satisfechas por este declarante por la custodia del hijo menor de 3
  # años en guarderías o centros de educación infantil.
  data custody_expense content money
  # Art. 110-17.3: en el período impositivo en el que el niño cumple los 3 años el límite es de
  # 125 euros (150 con el régimen de fiscalidad diferenciada).
  data child_turns_three_in_period content boolean
  # Art. 110-17.2: contribuyentes con quienes convive el hijo, que prorratean la deducción por
  # partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonChildcareDeduction:
  # Art. 110-17.1.a): solo llegan los descendientes que dan derecho al mínimo por descendientes
  # del art. 58 LIRPF.
  input descendants content list of AragonChildcareExpense
  # Art. 110-17.1.b): suma de las bases liquidables general y del ahorro y base imponible del
  # ahorro.
  input general_taxable_base content money
  input savings_taxable_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 160-2.7: los límites se incrementan un 20 por 100 con el régimen de fiscalidad
  # diferenciada del medio rural.
  input differentiated_taxation_regime content boolean
  internal income_limit_met content boolean
  internal maximum_deduction_per_child content money
  internal deduction_per_child content money
  output childcare_deduction content money
```
