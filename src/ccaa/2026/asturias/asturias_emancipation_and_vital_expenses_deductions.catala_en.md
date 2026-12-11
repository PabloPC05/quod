> Module Asturias_emancipation_and_vital_expenses_deductions
> Using Fiscal_types

# W2-AS-15 — Emancipación de jóvenes y gastos vitales de los contribuyentes de hasta 35 años (arts. 14 terdecies y 14 sexdecies)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-15`; artículos: Asturias 14 terdecies, Asturias 14 sexdecies). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `133e7b8c6c5d2f59f5d4c96b1e93663c87d0f046c3dfc6c1441c29ee146918f9`) al implementar el bloque `catala`.

```catala-metadata
declaration scope AsturiasEmancipationDeduction:
  # Art. 14 terdecies.1: los contribuyentes de hasta 35 años que se emancipen durante el
  # ejercicio pueden aplicar una deducción de hasta 1.000 euros. El Manual práctico de Renta
  # 2025 concreta la lectura: es el 100 por ciento de los gastos directamente vinculados a
  # la emancipación —mobiliario, transporte, arrendamiento o adquisición de vivienda—, con
  # un importe máximo de 1.000 euros por contribuyente, y se aplica también en el ejercicio
  # en que se cumplen los 36 años si la emancipación y los gastos son anteriores al
  # cumplimiento de esa edad, de modo que la condición de edad se mide a la fecha de la
  # emancipación (`taxpayer_age_at_emancipation`). Art. 14 terdecies.3: se aplica una única
  # vez, en el ejercicio de la primera emancipación. Art. 14 terdecies.4: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta.
  input emancipation_expenses content money
  input taxpayer_age_at_emancipation content integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal annual_cap content money
  output emancipation_deduction content money

declaration scope AsturiasVitalExpensesDeduction:
  # Art. 14 sexdecies.1: el importe de las cantidades satisfechas en el ejercicio en
  # concepto de gastos de vivienda y suministros, educativos, de transporte y movilidad, en
  # tecnología, deportivos y culturales, para los contribuyentes de hasta 35 años cuya base
  # imponible no resulte superior a 28.000 euros anuales. Art. 14 sexdecies.2: el importe
  # máximo es de 2.000 euros hasta 25 años, 1.500 entre 26 y 30 años y 1.000 entre 30 y 35
  # años. El Manual práctico de Renta 2025 resuelve el solape del tramo de 30 años y la
  # movilidad de tramos dentro del ejercicio: el requisito de edad se refiere a la fecha del
  # hecho que da derecho a la deducción, quien se encuentre en dos tramos durante el
  # ejercicio aplica el importe máximo de mayor cuantía y en tributación conjunta el límite
  # se aplica a cada contribuyente y no por declaración. Las tres precisiones se satisfacen
  # recibiendo la menor edad cumplida del contribuyente en el período.
  input vital_expenses content money
  input youngest_completed_age_in_period content integer
  input general_tax_base content money
  input savings_tax_base content money
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output vital_expenses_deduction content money
```
