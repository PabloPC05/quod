> Module Catalonia_widowhood_and_celiac_deductions
> Using Fiscal_types

# W2-CT-04 — Deducción por viudedad y deducción por enfermedad celiaca (arts. 612-2 y 612-15)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cataluna.json`, ticket `W2-CT-04`; artículos: Cataluña 612-2, Cataluña 612-15). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4bb8f5a6ecccecb24acd164a151f04327c89a1532485f94670061a96e104db1c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CataloniaWidowhoodDeduction:
  # Art. 612-2.1 del Decreto Legislativo 1/2024: 150 euros para quien queda viudo durante
  # el ejercicio, aplicables en ese ejercicio y en los dos inmediatamente posteriores.
  # Art. 612-2.2: 300 euros si tiene a su cargo uno o más descendientes que computen a
  # efectos del mínimo por descendientes, siempre que mantengan los requisitos.
  input years_since_widowhood content integer
  input dependent_descendants_computing_for_allowance content boolean
  internal deduction_applies content boolean
  internal general_amount content money
  internal with_dependent_descendants_amount content money
  output widowhood_deduction content money

declaration scope CataloniaCeliacDeduction:
  # Art. 612-15.1: 250 euros «por cada persona integrante de su unidad familiar que tenga
  # enfermedad celiaca diagnosticada». Art. 612-15.2: la unidad familiar a estos efectos
  # son el contribuyente, su cónyuge y las personas que den derecho al mínimo por
  # ascendientes o descendientes de la normativa estatal, que el llamador ya cuenta.
  # Vigencia (ADR 005 §10): la disposición final 8.2 de la Ley 11/2026 condiciona la entrada
  # en vigor del art. 612-15 a que el Gobierno no haya aprobado el 31 de diciembre de 2026 el
  # sistema específico de ayudas que compense el sobrecoste alimentario de la enfermedad
  # celiaca. El llamador entrega el hecho y, si es falso, la deducción es $0: así una
  # deducción nula por vigencia se distingue de una deducción nula por falta de personas
  # celiacas.
  input celiac_deduction_in_force content boolean
  input celiac_family_members content integer
  # Art. 612-15.3: «su importe se distribuirá por partes iguales» entre los contribuyentes
  # con derecho por razón de una misma persona. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal total_amount content money
  # El reparto se arrastra en `decimal` y se redondea una sola vez (ADR 003 §3.c.1).
  internal prorated_amount content decimal
  output celiac_deduction content money
```
