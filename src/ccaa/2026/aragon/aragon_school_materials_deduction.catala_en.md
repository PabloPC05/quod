> Module Aragon_school_materials_deduction
> Using Fiscal_types

# W2-AR-08 — Deducción por adquisición de libros de texto y material escolar

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-08`; artículos: Aragón 110-11). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `e9b741e753c2fedf98be5d6886e757ab0886b6801147813cb85739dbd4918cef`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AragonSchoolMaterialsExpense:
  # Art. 110-11.1 y 110-11.6: cantidades destinadas por este declarante a libros de texto y
  # material escolar del descendiente. La deducción es el 100 % del gasto (Manual práctico de
  # Renta 2025, Aragón), así que la base es el gasto ya atribuido, no un porcentaje.
  data deductible_expense content money
  # Art. 110-11.3: becas y ayudas percibidas que cubren total o parcialmente esos gastos; la
  # deducción resultante se minora, por cada descendiente, en esa cantidad.
  data public_scholarship_for_same_expenses content money

declaration scope AragonSchoolMaterialsDeduction:
  # Art. 110-11.4: solo llegan los descendientes que dan derecho al mínimo por descendientes del
  # art. 58 LIRPF, con el gasto y la beca atribuidos a este declarante.
  input descendants content list of AragonSchoolMaterialsExpense
  # Art. 110-11.2 y 110-11.5: suma de las bases imponibles general y del ahorro, que fija el
  # tramo del límite por descendiente y el acceso a la deducción.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 110-11.2.1.b) y 2.2.b): condición legal de familia numerosa (Ley 40/2003).
  input large_family_title content boolean
  # Art. 160-2.6: los límites por descendiente se incrementan un 20 por 100 con el régimen de
  # fiscalidad diferenciada del medio rural.
  input differentiated_taxation_regime content boolean
  internal income_sum content money
  internal access_limit_met content boolean
  internal maximum_deduction_per_descendant content money
  output school_materials_deduction content money
```
