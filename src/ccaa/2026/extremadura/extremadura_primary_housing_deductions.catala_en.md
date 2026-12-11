> Module Extremadura_primary_housing_deductions
> Using Fiscal_types

# W2-EX-05 — Deducciones por adquisición de vivienda para jóvenes y víctimas del terrorismo y por arrendamiento de vivienda habitual

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/extremadura.json`, ticket `W2-EX-05`; artículos: Extremadura 8, Extremadura 9). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `894da3891f242f3980d26f7bba6f5ef6ab380ee5557d6523d97edff446ead81c`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ExtremaduraYoungOrTerrorismVictimHousingDeduction:
  # Art. 8.1: 6 % de las cantidades satisfechas en el período impositivo por la adquisición o
  # rehabilitación de una vivienda protegida con precio máximo legal, excluida la parte
  # correspondiente a intereses. Art. 8.4: el porcentaje es del 10 % si la vivienda está en un
  # municipio o entidad local menor de menos de 3.000 habitantes.
  input housing_acquisition_or_rehabilitation_amounts content money
  # Art. 8.1 y 8.4: la vivienda está calificada como protegida con precio máximo legal (art.
  # 13.1.g), salvo que se aplique el porcentaje incrementado del 10 %.
  input protected_housing_with_maximum_legal_price content boolean
  # Art. 8.1.b) y art. 61.3.ª LIRPF: menos de 36 años a la fecha de devengo.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 8.5: víctimas del terrorismo o, en su defecto y por ese orden, su cónyuge o pareja de
  # hecho o los hijos que vinieran conviviendo con ellas.
  input victim_of_terrorism_or_affected_person content boolean
  # Art. 8.1.a) y c) y art. 13.1.f): residencia habitual en Extremadura y primera vivienda.
  input residence_in_extremadura content boolean
  input first_housing content boolean
  # Art. 8.1.d) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  internal article_12_bis_applies content boolean
  internal taxpayer_age content integer
  internal age_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction_base content money
  internal coefficient content decimal
  output young_or_terrorism_victim_housing_deduction content money

declaration scope ExtremaduraPrimaryResidenceRentDeduction:
  # Art. 9.1: 30 % de las cantidades satisfechas en el período impositivo por el alquiler de la
  # vivienda habitual, con el límite de 1.000 euros anuales. Art. 9.2: el límite es de 1.500
  # euros si la vivienda está en el medio rural. Es una sola deducción con el límite
  # incrementado, no dos acumulables (Manual práctico de Renta 2025).
  input rent_amounts_paid content money
  # Art. 9.1.a) 1.ª y art. 61.3.ª LIRPF: menos de 36 años cumplidos a la fecha del devengo; en
  # tributación conjunta basta uno de los cónyuges o el padre o la madre.
  input taxpayer_birth_date content date
  input accrual_date content date
  # Art. 9.1.a) 2.ª y 3.ª: familia numerosa, ascendiente separado legalmente o sin vínculo
  # matrimonial con dos hijos, o discapacidad igual o superior al 65 % (o incapacitación o
  # curatela representativa).
  input large_family_or_single_parent_with_two_children content boolean
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  input judicial_incapacitation_or_representative_curatorship content boolean
  # Art. 9.1.b) a e): arrendamiento de la vivienda habitual en Extremadura con el impuesto
  # satisfecho o exento, ausencia de derecho a deducción por inversión en vivienda habitual y no
  # titularidad de otra vivienda a menos de 75 kilómetros.
  input rental_in_extremadura_and_tax_justified content boolean
  input no_housing_investment_deduction_right content boolean
  input no_other_dwelling_within_75_km content boolean
  # Art. 9.1.f) y 12 bis: suma de las bases imponibles general y del ahorro y su límite.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input municipality_population content integer
  input large_family_title content boolean
  input single_parent_with_two_children content boolean
  # Art. 9.3: cuando dos o más contribuyentes tengan derecho respecto de los mismos bienes.
  input taxpayers_sharing_deduction content integer
  internal article_12_bis_applies content boolean
  internal taxpayer_age content integer
  internal subjective_requirement_met content boolean
  internal income_limit_met content boolean
  internal maximum_deduction content money
  internal prorated_maximum_deduction content money
  internal coefficient content decimal
  output primary_residence_rent_deduction content money
```
