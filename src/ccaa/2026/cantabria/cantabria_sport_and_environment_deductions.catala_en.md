> Module Cantabria_sport_and_environment_deductions
> Using Fiscal_types

# W2-CB-17 — Deducción para fomentar el ejercicio físico y la práctica deportiva y deducción por compromiso medioambiental (arts. 2.18 y 2.20)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-17`; artículos: Cantabria 2.18, Cantabria 2.20). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `dfab9ac7ca869b0837a1154913e20667fab8c839e748c10a078a2526a2e9aeb1`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaSportDeduction:
  # Art. 2.18: «El contribuyente se podrá deducir el 30 % de los gastos del contribuyente, del
  # cónyuge y de aquellas personas que den derecho a la aplicación del mínimo personal y familiar
  # en servicios relativos al ejercicio físico y la práctica deportiva. El límite máximo de esta
  # deducción será 150 euros anuales».
  input sport_and_physical_activity_expenses_paid content money
  # Art. 2.18: «Cuando varios contribuyentes tengan derecho a la aplicación de esta deducción, las
  # cantidades satisfechas y el límite de la misma se prorratearán por partes iguales».
  # Precondición: >= 1.
  input taxpayers_with_right_to_the_deduction content integer
  # Art. 2.18, párrafo final: «Que la base liquidable del periodo, después de las reducciones por
  # mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485
  # euros en tributación conjunta».
  input taxpayer_income_minus_allowance content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal prorated_deduction content decimal
  output sport_deduction content money

declaration scope CantabriaEnvironmentalCommitmentDeduction:
  # Art. 2.20: «El contribuyente podrá deducirse hasta un máximo de 100 euros por realización de
  # actuaciones medioambientales [...]. El límite de esta deducción será el importe satisfecho por
  # la citada tasa, con un máximo de 100 euros. En el caso de que varios propietarios o
  # arrendatarios de la vivienda tuviesen derecho a la deducción se prorrateará entre todos ellos».
  input waste_collection_fee_paid content money
  # Art. 2.20: número de propietarios o arrendatarios de la vivienda con derecho a la deducción,
  # que es el divisor del prorrateo. Precondición: >= 1.
  input taxpayers_with_right_to_the_deduction content integer
  internal prorated_deduction content decimal
  output environmental_commitment_deduction content money
```
