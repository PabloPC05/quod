> Module Canarias_birth_and_large_family_deductions
> Using Fiscal_types

# W2-CA-11 — Deducciones por nacimiento o adopción de hijos y por familia numerosa

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-11`; artículos: Canarias 10, Canarias 13). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `086a0ae1a3fa26cd920e29f470fdc5b6d5501c7e095a7bf29e057a63c5f729a3`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CanariasNewbornChild:
  # Art. 10.1.d): el número de orden se determina por los hijos que convivan con el
  # contribuyente a la fecha de devengo.
  data birth_order content integer
  # Art. 10.1.b): minusvalía física, psíquica o sensorial igual o superior al 65 %.
  data disability_level content Fiscal_types.DisabilityLevel
  # Art. 10.1.b): convivencia ininterrumpida desde el nacimiento o adopción hasta el final
  # del período impositivo.
  data continuous_coexistence_since_birth content boolean

declaration enumeration CanariasLargeFamilyCategory:
  -- General
  -- Special

declaration scope CanariasBirthOrAdoptionDeduction:
  # Art. 10.1.a): 265 euros por el primero o segundo hijo, 530 por el tercero, 796 por el
  # cuarto y 928 por el quinto o sucesivos; art. 10.1.b): 600 euros más por el primero o
  # segundo hijo con discapacidad igual o superior al 65 % y 1.100 por el tercero o
  # posterior.
  input newborn_children content list of CanariasNewbornChild
  # Art. 10.1.c): prorrateo por partes iguales entre los progenitores o adoptantes.
  input taxpayers_sharing_deduction content integer
  # Art. 10.2: renta no superior a 46.455 euros (61.770 en conjunta).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal child_deductions content list of decimal
  output birth_or_adoption_deduction content money

declaration scope CanariasLargeFamilyDeduction:
  # Art. 13.1: 597 euros en la categoría general y 796 en la especial; 1.326 y 1.459 euros
  # cuando un cónyuge o descendiente con derecho al mínimo personal y familiar tiene un
  # grado de minusvalía igual o superior al 65 %.
  input large_family_category content CanariasLargeFamilyCategory
  input member_with_disability_at_least_65_percent content boolean
  # Art. 13.2: «Cuando estos convivan con más de un contribuyente, el importe de la
  # deducción se prorrateará por partes iguales en la declaración de cada uno».
  input taxpayers_sharing_deduction content integer
  output large_family_deduction content money
```
