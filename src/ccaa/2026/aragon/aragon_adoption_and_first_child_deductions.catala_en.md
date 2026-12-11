> Module Aragon_adoption_and_first_child_deductions
> Using Fiscal_types

# W2-AR-03 — Deducciones por adopción internacional y por el primer y segundo hijo en municipios de menos de 10.000 habitantes

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/aragon.json`, ticket `W2-AR-03`; artículos: Aragón 110-4, Aragón 110-16). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `5852d42801090bfe1e1d1e834087de9a007c788815a05b9fa30dcd91a7f4c452`) al implementar el bloque `catala`.

```catala-metadata
declaration structure AragonBirthOrAdoptionChild:
  # Art. 110-16.1.a): 100 euros por el primer hijo y 150 por el segundo (200 y 300 con el
  # límite de renta). Art. 110-4.1: 600 euros por cada hijo adoptado (720 con el régimen de
  # fiscalidad diferenciada).
  data birth_ordinal content integer
  # Arts. 110-4.3 y 110-16.1.b): contribuyentes con quienes convive el hijo, que prorratean la
  # deducción por partes iguales. Precondición: entero >= 1.
  data taxpayers_sharing_deduction content integer

declaration scope AragonInternationalAdoptionDeduction:
  # Art. 110-4.1: 600 euros por cada hijo adoptado en el período impositivo en una adopción
  # internacional (resolución judicial constitutiva).
  input adopted_children content list of AragonBirthOrAdoptionChild
  # Art. 160-2.3: 720 euros cuando resulta aplicable el régimen de fiscalidad diferenciada.
  input differentiated_taxation_regime content boolean
  internal deduction_per_child content money
  output international_adoption_deduction content money

declaration scope AragonFirstAndSecondChildRuralDeduction:
  # Art. 110-16.1.a): hijos primeros y segundos nacidos o adoptados en el período impositivo.
  input born_or_adopted_children content list of AragonBirthOrAdoptionChild
  # Art. 110-16.2: residencia en el año del nacimiento y en el anterior en municipios aragoneses
  # de población de derecho inferior a 10.000 habitantes (hecho del llamador).
  input resided_in_small_municipality content boolean
  # Art. 110-16.1.a), párrafo segundo: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal deduction_per_child content money
  output first_and_second_child_rural_deduction content money
```
