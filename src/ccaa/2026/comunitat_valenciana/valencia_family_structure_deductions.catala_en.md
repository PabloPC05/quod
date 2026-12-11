> Module Valencia_family_structure_deductions
> Using Fiscal_types

# W2-CV-05 — Deducciones por nacimiento múltiple, discapacidad del nacido y familia numerosa o monoparental (art. 4.Uno.b, c, d)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-05`; artículos: Valencia 4.Uno.b, Valencia 4.Uno.c, Valencia 4.Uno.d). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `45cb5cb06d0875c774edcd2766bbce67a37cce3d1897745e48cd8b33715418c2`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaMultipleBirthDeduction:
  # Art. 4.Uno.b): «Por nacimiento o adopción múltiples ... como consecuencia de parto múltiple
  # o de dos o más adopciones constituidas en la misma fecha: 246 euros».
  input multiple_birth_or_adoption_events content integer
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  # «Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción,
  # su importe se prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope ValenciaDisabledChildBirthDeduction:
  # Art. 4.Uno.c): «246 euros, cuando sea el único hijo o hija, o persona menor de edad acogida o
  # con delegación de guarda con fines de adopción por el contribuyente que padezca dicha
  # discapacidad» y «303 euros, cuando conviva con otra persona que dé derecho a la aplicación de
  # esta deducción».
  input disabled_children_count content integer
  input another_person_generating_the_deduction content boolean
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output disabled_child_birth_deduction content money

declaration scope ValenciaLargeOrSingleParentFamilyDeduction:
  # Art. 4.Uno.d): «330 euros, cuando se trate de familia numerosa o monoparental de categoría
  # general» y «660 euros, cuando se trate de ... categoría especial». Párrafo primero del
  # apartado cuatro para la general y párrafo segundo para la especial.
  input large_or_single_parent_family_title content boolean
  input special_category content boolean
  input general_income_limit_met content boolean
  input special_category_income_limit_met content boolean
  # Art. 4.Cinco.1 para la categoría general y Cinco.2 para la especial.
  input deduction_amount_coefficient content decimal
  input special_category_deduction_coefficient content decimal
  # «Cuando más de un contribuyente declarante del impuesto tenga derecho a la aplicación de
  # esta deducción, su importe se prorrateará entre ellos por partes iguales».
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output large_or_single_parent_family_deduction content money
```
