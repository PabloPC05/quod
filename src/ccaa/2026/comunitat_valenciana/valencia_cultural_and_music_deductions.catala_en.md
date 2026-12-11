> Module Valencia_cultural_and_music_deductions
> Using Fiscal_types

# W2-CV-18 — Deducción por abonos culturales y por gastos de fomento y formación musical (art. 4.Uno.x, 4.Uno.ae)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-18`; artículos: Valencia 4.Uno.x, Valencia 4.Uno.ae). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2d15251179111a9473bf4ffe31a6b602d449ade54e4e7c6fba10096382503f0b`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaCulturalVoucherDeduction:
  # Art. 4.Uno.x): «Los contribuyentes con rentas inferiores a 50.000 € podrán deducirse el 21 %
  # de las cantidades satisfechas por la adquisición de abonos culturales ... La base máxima de la
  # deducción a estos efectos será de 165 € por periodo impositivo».
  input culture_voucher_amount content money
  # «se entenderá por renta del contribuyente que adquiera los abonos culturales la suma de su
  # base liquidable general y de su base liquidable del ahorro».
  input combined_taxable_base content money
  internal deductible_voucher_amount content money
  output cultural_voucher_deduction content money

declaration scope ValenciaMusicalEducationDeduction:
  # Art. 4.Uno.ae): «Por las cantidades satisfechas en el período impositivo para sufragar los
  # siguientes gastos vinculados con el fomento y formación musicales, con el límite de 150 euros».
  input musical_expenses_amount content money
  # Número 2.º: «La suma de la base liquidable general y de la base liquidable del ahorro no debe
  # superar 60.000 euros en tributación individual o 78.000 euros en caso de tributación conjunta.
  # El límite de deducción se aplicará a los contribuyentes cuya suma ... sea inferior a 54.000
  # euros en tributación individual, o inferior a 72.000 euros en tributación conjunta».
  input high_income_limit_met content boolean
  input high_income_deduction_coefficient content decimal
  # Número 3.º: «El límite de deducción se establecerá por contribuyente ... Cuando dos
  # contribuyentes declarantes tengan derecho ... la base de la deducción se prorrateará entre
  # ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  internal deductible_musical_amount content money
  output musical_education_deduction content money
```
