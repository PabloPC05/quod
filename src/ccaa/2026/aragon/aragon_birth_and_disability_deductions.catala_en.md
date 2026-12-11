> Module Aragon_birth_and_disability_deductions
> Using Fiscal_types

# W2-AR-02 — Deducciones por nacimiento o adopción del tercer hijo y por discapacidad de los hijos

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-02`; artículos: Aragón 110-2, Aragón 110-3). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `4688210cb5ee9aea6d93a6c11ff0684f7bbce2ca824e4f55be909fac882f2314`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AragonBornOrAdoptedChild:
  # Arts. 110-2 y 110-3: hijo nacido o adoptado en el período impositivo; para el art. 110-2
  # solo llegan los hijos tercero y sucesivos.
  data disability_level content Fiscal_types.DisabilityLevel
  # Art. 110-2.c), párrafo segundo, y art. 110-3, párrafo tercero: contribuyentes con quienes
  # convive el hijo, que prorratean la deducción por partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonThirdOrLaterChildDeduction:
  # Art. 110-2.a): 500 euros por cada nacimiento o adopción del tercer hijo o sucesivos. Un
  # elemento por hijo, porque el prorrateo del apartado c) es por hijo.
  input children_from_third_onward content list of AragonBornOrAdoptedChild
  # Art. 110-2.b): suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  # Arts. 57 y 58 LIRPF: mínimo del contribuyente y mínimo por descendientes que el apartado b)
  # resta de esa suma (casillas [0511] y [0513] del Manual).
  input taxpayer_personal_allowance content money
  input descendants_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  # Arts. 160-1 y 160-2.1: el importe se incrementa un 20 por 100 cuando resulta aplicable el
  # régimen de fiscalidad diferenciada del medio rural (hecho acreditado del llamador).
  input differentiated_taxation_regime content boolean
  internal income_limit_met content boolean
  internal deduction_per_child content money
  output third_or_later_child_deduction content money

declaration scope AragonDisabledChildBirthDeduction:
  # Art. 110-3: 200 euros por cada hijo nacido o adoptado con un grado de discapacidad igual o
  # superior al 33 por 100 a la fecha de devengo.
  input children_with_disability content list of AragonBornOrAdoptedChild
  # Art. 160-2.2: 240 euros cuando resulta aplicable el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal deduction_per_child content money
  output disabled_child_birth_deduction content money
```
