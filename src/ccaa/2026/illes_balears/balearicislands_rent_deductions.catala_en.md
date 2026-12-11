> Module BalearicIslands_rent_deductions
> Using Fiscal_types

# W2-IB-04 — Deducción por arrendamiento de la vivienda habitual y por el alquiler derivado del traslado temporal de residencia por motivos laborales

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/illes_balears.json`, ticket `W2-IB-04`; artículos: Illes Balears 3 bis, Illes Balears 4 quinquies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2da576e077f965cea424e35c90e20e7e57b7eb62bc34bbd8e44da3ee1aef7873`) al implementar el bloque `catala`.

```catala-metadata
declaration scope BalearicIslandsPrimaryResidenceRentDeduction:
  # Art. 3 bis.1: «el 15 % de los importes satisfechos en el periodo impositivo, con un máximo
  # de 530 euros anuales», para los contribuyentes menores de treinta y seis años y para los
  # mayores de sesenta y cinco años que no ejerzan ninguna actividad laboral o profesional.
  # La edad entra ya calculada con `Fiscal_types.CompletedAge` a la fecha de devengo (ADR 002
  # y ADR 003 §1.3): el scope no vuelve a fijar el devengo.
  input rent_paid content money
  input taxpayer_age content integer
  input taxpayer_carries_out_labour_or_professional_activity content boolean
  # Art. 3 bis.3: «Cuando el contribuyente sea menor de treinta años, tenga reconocido un grado
  # de discapacidad igual o superior al 33 % ..., o sea el padre, la madre o los padres que
  # convivan con el hijo o los hijos ... y que integren una familia numerosa ... o una familia
  # monoparental ... o un trabajador autónomo que esté dado de alta en el régimen especial ...
  # durante un mínimo de 183 días ..., se podrá deducir el 20 % de los importes satisfechos en
  # el periodo impositivo, con un máximo de 650 euros anuales».
  input enhanced_tier_circumstances_met content boolean
  # Art. 3 bis.3, párrafo segundo: «los límites de renta a que se refiere el apartado 2 de este
  # artículo se incrementarán en un 20 % y, en el caso particular de familias numerosas de
  # categoría especial, en un 30 %».
  input large_family_general_or_single_parent_category content boolean
  input large_family_special_category content boolean
  # Art. 3 bis.2: «la base imponible total del contribuyente no supere el importe de 52.800
  # euros en el caso de tributación conjunta y de 33.000 euros en el de tributación
  # individual». En conjunta solo deducen los contribuyentes que cumplan las condiciones y por
  # las cuantías efectivamente satisfechas por ellos: sin prorrateo.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 3 bis.1 a) a c): arrendamiento de la vivienda habitual con contrato de un año o más,
  # ausencia de otra vivienda en 70 quilómetros durante al menos la mitad del periodo y
  # ausencia de deducción por inversión en vivienda habitual en el mismo periodo.
  input requirements_met content boolean
  internal income_limit content decimal
  internal income_limit_met content boolean
  internal standard_tier_deduction content decimal
  internal enhanced_tier_deduction content decimal
  output primary_residence_rent_deduction content money

declaration scope BalearicIslandsJobRelocationRentDeduction:
  # Art. 4 quinquies.1: «una deducción del 15 % de los gastos satisfechos ... en concepto de
  # renta de alquiler de vivienda por razón del traslado temporal de su isla de residencia a
  # otra isla del archipiélago balear en el ámbito de una misma relación laboral por cuenta
  # ajena, con un máximo de 440 euros anuales».
  input rent_paid content money
  # Art. 4 quinquies.1, letras a) a f): vivienda ocupada efectivamente, fianza depositada en el
  # Instituto Balear de la Vivienda, identificación del arrendador, justificación documental y
  # traslado de tres años como máximo.
  input requirements_met content boolean
  # Art. 4 quinquies.1.c): «la base imponible total del contribuyente no supere la cuantía de
  # 33.000 euros en el caso de tributación individual y de 52.800 en el caso de tributación
  # conjunta».
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 4 quinquies.2: en tributación conjunta la deducción se aplica a cada contribuyente
  # que traslade su residencia; no hay prorrateo ni tope común de la unidad familiar.
  internal income_limit_met content boolean
  internal deduction_amount content decimal
  output job_relocation_rent_deduction content money
```
