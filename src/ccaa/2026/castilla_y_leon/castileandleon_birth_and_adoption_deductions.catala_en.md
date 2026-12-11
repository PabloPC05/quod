> Module CastileAndLeon_birth_and_adoption_deductions
> Using Fiscal_types

# W2-CL-04 — Deducción por nacimiento o adopción de hijos: importe general, medio rural y discapacidad

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/castilla_y_leon.json`, ticket `W2-CL-04`; artículos: Castilla y León 4.1, Castilla y León 4.2, Castilla y León 4.3). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7c27a027a778b5699dcbd7e92211eaab74d7e1069fb94f7942df0a011f996410`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CastileAndLeonNewChild:
  # Art. 10.2.b): número de orden del hijo nacido o adoptado, computando los restantes hijos
  # de cualquiera de los progenitores que convivan con el contribuyente a la fecha de
  # devengo. Un hijo fallecido antes del devengo no se computa (Manual de Renta 2025, «Por
  # nacimiento o adopción de hijos»).
  data birth_order content integer
  # Art. 4.3: grado de discapacidad igual o superior al 33 % del nacido o adoptado. La lista
  # incluye también al hijo de un período anterior cuyo grado de discapacidad se reconozca en
  # este período antes de que cumpla cinco años (art. 4.3, párrafo segundo).
  data disability_level content Fiscal_types.DisabilityLevel
  # Manual de Renta 2025: si el hijo nacido en el período fallece antes de la fecha de
  # devengo, no se computa a efectos de número de orden pero da derecho a 1.010 euros.
  data died_before_accrual_date content boolean
  # Art. 10.3.c): si se optó por el Bono Nacimiento de la Junta de Castilla y León y se
  # concedió, no hay derecho a la deducción por ese hijo (Manual de Renta 2025: la
  # incompatibilidad se determina «por cada hijo por quien se perciba»).
  data public_birth_aid_received content boolean

declaration scope CastileAndLeonBirthOrAdoptionDeduction:
  # Art. 4.1: 1.010 euros por el primer hijo, 1.475 por el segundo y 2.351 por el tercero y
  # sucesivos, por cada hijo nacido o adoptado en el período impositivo que genere el derecho
  # a la aplicación del mínimo por descendiente.
  input born_or_adopted_children content list of CastileAndLeonNewChild
  # Art. 4.2: en municipios o entidades locales menores cuya población no exceda de 5.000
  # habitantes, 1.420, 2.070 y 3.300 euros según el orden del hijo.
  input municipality_population content integer
  # Art. 10.3.a): cuando ambos progenitores o adoptantes tengan derecho, el importe se
  # prorratea por partes iguales en la declaración de cada uno.
  input taxpayers_sharing_deduction content integer
  internal rural_municipality content boolean
  internal child_amounts content list of money
  internal total_amount content money
  # Art. 4.1 a 4.3, por hijo y antes del prorrateo del art. 10.3.a): el art. 4.4.a) y b) se
  # calculan sobre «la cantidad que corresponda por aplicación de alguno de los apartados
  # anteriores», y esta salida es la que consume el ticket de los partos múltiples.
  output birth_or_adoption_deduction_per_child content list of money
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money
```
