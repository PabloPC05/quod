> Module LaRioja_birth_and_adoption_deduction
> Using Fiscal_types

# W2-LR-04 — Deducción por nacimiento y adopción de hijos (art. 32.1)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/la_rioja.json`, ticket `W2-LR-04`; artículos: La Rioja 32.1). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `41371515364c97a0dd360ca5baadf165a1d0c7a1516a23135fbcd2630ae1bdb7`) al implementar el bloque `catala`.

```catala-metadata
declaration structure LaRiojaBornOrAdoptedChild:
  # Art. 32.1: «Por cada hijo nacido o adoptado en el periodo impositivo, que conviva con el
  # contribuyente en la fecha de devengo del impuesto». El número de orden se cuenta como precisa el
  # Manual de Renta 2025: «para determinar número de orden de los hijos nacidos o adoptados en el año,
  # deben computarse todos los hijos del contribuyente, convivan o no con él, independientemente
  # de su edad, estado civil, lugar de residencia o cualquier otra circunstancia». Precondición:
  # >= 1.
  data child_order content integer
  # Art. 32.1, párrafo cuarto: «En caso de nacimientos o adopciones múltiples, la deducción que
  # corresponde a cada hijo se incrementará en 60 euros».
  data multiple_birth content boolean
  # Art. 32.1, párrafo tercero: «En el caso de que el número de hijos de cada progenitor dé
  # lugar a la aplicación de un importe diferente, ambos se aplicarán la deducción que
  # corresponda en función del número de hijos preexistente»: número de orden del mismo hijo
  # para el otro progenitor o adoptante. `Absent` cuando no convive con un segundo progenitor.
  data other_parent_child_order content optional of integer

declaration scope LaRiojaBirthOrAdoptionDeduction:
  # Art. 32.1.a), b) y c): 600 euros el primero, 750 el segundo y 900 el tercero y sucesivos.
  input born_or_adopted_children content list of LaRiojaBornOrAdoptedChild
  # Art. 32.1, párrafo segundo: «el importe de la deducción se practicará por mitad en la
  # declaración de cada uno de los progenitores o adoptantes, salvo que estos tributen
  # presentando una única declaración conjunta, en cuyo caso se aplicará en la misma la
  # totalidad del importe que corresponda por esta deducción».
  input filing_mode content Fiscal_types.FilingMode
  # Contribuyentes con derecho a la deducción que comparten al hijo: 2 en las declaraciones
  # individuales de los dos progenitores y 1 en la conjunta. Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  # Importe por hijo en `decimal`: la mitad corresponde a cada progenitor en la declaración
  # individual y, en la conjunta, se suman «lo que a cada uno correspondería si la declaración
  # fuera individual». Un único redondeo al convertir la lista a `money`.
  internal child_deduction_amounts content list of decimal
  output birth_or_adoption_deduction content money
```
