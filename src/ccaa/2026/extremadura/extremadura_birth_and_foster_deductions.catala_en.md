> Module Extremadura_birth_and_foster_deductions
> Using Fiscal_types

# W2-EX-03 — Deducciones por parto o adopción múltiple, por nacimiento o adopción de descendientes y por acogimiento de menores

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-03`; artículos: Extremadura 3, Extremadura 3 bis, Extremadura 4). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `d2d3c8e845b6b66a82efe66e105a90966ba7c8f7ef4cdb53d4435e0c011fcefb`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraMultipleBirthDeduction:
  # Art. 3.1: 300 euros por cada hijo nacido o adoptado en el período impositivo en un parto o
  # adopción múltiple.
  input children_count content integer
  # Art. 3.1 y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  # Art. 3.2: cuando los hijos que dan derecho a la deducción convivan con más de un
  # contribuyente, el importe se prorratea por partes iguales.
  input taxpayers_sharing_deduction content integer
  internal article_12_bis_applies content boolean
  internal income_limit_met content boolean
  internal amount_per_child content money
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope ExtremaduraBirthOrAdoptionDeduction:
  # Art. 3 bis.1: 500 euros por el primer hijo, 1.000 por el segundo y 1.200 por el tercero y
  # siguientes, en el año del nacimiento o adopción y en los dos siguientes. Un elemento por
  # hijo cuya deducción corresponde al ejercicio, con su ordinal entre los hijos del
  # contribuyente.
  input birth_or_adoption_ordinals content list of integer
  # Art. 3 bis.2: suma de las bases imponibles general y del ahorro (no entra en la exclusión del
  # art. 12 bis, que no lo menciona).
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 3 bis.3: reparto por partes iguales cuando los hijos conviven con más de un
  # contribuyente.
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal amount_per_child content list of money
  internal total_amount content money
  internal sharing_share content decimal
  output birth_or_adoption_deduction content money

declaration scope ExtremaduraFosterCareDeduction:
  # Art. 4: 250 euros por cada menor en régimen de acogimiento familiar temporal, permanente o de
  # urgencia con convivencia de 183 días o más; 125 euros si la convivencia es inferior a 183
  # días y superior a 90. Un elemento por menor acogido con sus días de convivencia.
  input foster_care_cohabitation_days content list of integer
  # Art. 4, párrafos segundo y tercero: matrimonio o pareja de hecho que tributan
  # individualmente.
  input taxpayers_sharing_deduction content integer
  internal amount_per_minor content list of money
  internal total_amount content money
  internal sharing_share content decimal
  output foster_care_deduction content money
```
