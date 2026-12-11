> Module Aragon_support_classes_and_autonomy_training_deductions
> Using Fiscal_types

# W2-AR-12 — Deducciones por clases de apoyo o refuerzo y por formación para la autonomía y la vida independiente

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-12`; artículos: Aragón 110-21, Aragón 110-22). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `b24ded83d5dba4283f58865418716447d3f5214ed4095351b06d65c577c81013`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AragonDescendantTrainingExpense:
  # Arts. 110-21.1 y 110-22.1: cantidades destinadas por este declarante al pago de las clases de
  # apoyo o refuerzo o de las actividades de formación para la autonomía del descendiente.
  data deductible_expense content money
  # Arts. 110-21.3 y 110-22.3: ayudas percibidas que cubren total o parcialmente esos gastos; la
  # deducción resultante se minora, por cada descendiente, en esa cantidad.
  data public_aid_for_same_expenses content money

declaration scope AragonSupportClassesDeduction:
  # Art. 110-21.4: solo llegan los descendientes que dan derecho al mínimo por descendientes del
  # art. 58 LIRPF, con el gasto y la ayuda atribuidos a este declarante.
  input descendants content list of AragonDescendantTrainingExpense
  # Art. 110-21.2: suma de las bases imponibles general y del ahorro, que fija el tramo del
  # límite por descendiente y el acceso a la deducción.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 110-21.5: concepto de familia numerosa de la Ley 40/2003, de 18 de noviembre.
  input large_family_title content boolean
  internal income_sum content money
  internal access_limit_met content boolean
  internal maximum_deduction_per_descendant content money
  internal coefficient content decimal
  output support_classes_deduction content money

declaration scope AragonAutonomyTrainingDeduction:
  # Art. 110-22.1: descendientes menores de edad con discapacidad igual o superior al 65 por
  # 100; la lista llega ya depurada por el llamador.
  input descendants content list of AragonDescendantTrainingExpense
  # Art. 110-22.2: mismos tramos y límites de renta que el art. 110-21.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 110-22.5: concepto de familia numerosa de la Ley 40/2003, de 18 de noviembre.
  input large_family_title content boolean
  internal income_sum content money
  internal access_limit_met content boolean
  internal maximum_deduction_per_descendant content money
  internal coefficient content decimal
  output autonomy_training_deduction content money
```
