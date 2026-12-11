> Module Valencia_health_and_sport_deductions
> Using Fiscal_types

# W2-CV-22 — Deducciones por gastos sanitarios y por deporte y actividades saludables (art. 4.Uno.ac, 4.Uno.ad)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/comunitat_valenciana.json`, ticket `W2-CV-22`; artículos: Valencia 4.Uno.ac, Valencia 4.Uno.ad). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `2565d3abade482584c94ed39a2c12e4e63b448a75dce538d7ce473290e4b6eab`) al implementar el bloque `catala`.

```catala-metadata
declaration scope ValenciaHealthExpensesDeduction:
  # Art. 4.Uno.ac), números 1 a 5: «Para el tratamiento y cuidado de las personas afectadas por
  # enfermedades crónicas de alta complejidad y las denominadas “raras”, hasta 100 euros. En el
  # supuesto de que se trate de una familia numerosa o monoparental, la deducción será de hasta
  # 150 euros»; daño cerebral adquirido o alzhéimer, las mismas cuantías; salud bucodental «el 30 %
  # de los gastos generados. El importe máximo de la deducción será de 150 euros»; salud mental, el
  # 30 % con el mismo máximo; lentes graduadas y de contacto, el 30 % con un máximo de 100 euros.
  input chronic_or_rare_disease_expense content money
  input acquired_brain_damage_or_alzheimer_expense content money
  input oral_health_expense content money
  input mental_health_expense content money
  input graduated_lenses_expense content money
  input large_or_single_parent_family content boolean
  # «Los anteriores conceptos serán compatibles entre sí» y «El límite de deducción se establecerá
  # por contribuyente».
  input high_income_limit_met content boolean
  input high_income_deduction_coefficient content decimal
  # «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción por el
  # hecho de desembolsar los gastos relacionados con los tratamientos o cuidados recibidos por
  # otras personas, la base de la deducción se prorrateará entre ellos por partes iguales».
  # Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal concept_amounts content list of decimal
  internal sharing_share content decimal
  output health_expenses_deduction content money

declaration scope ValenciaSportDeduction:
  # Art. 4.Uno.ad): «el 30 % con el límite de 150 euros de importe de la deducción»; «Si el
  # declarante es mayor de sesenta y cinco años o tiene una discapacidad igual o superior al 33 %,
  # el porcentaje de deducción será del 50 %»; «Si el declarante es mayor de setenta y cinco años o
  # tiene una discapacidad igual o superior al 65 %, el porcentaje de deducción será del 100 %»,
  # con el mismo límite de 150 euros.
  input sport_expenses_amount content money
  input taxpayer_age content integer
  input disability_level content Fiscal_types.DisabilityLevel
  input high_income_limit_met content boolean
  input high_income_deduction_coefficient content decimal
  input taxpayers_sharing_deduction content integer
  internal deduction_percentage content decimal
  internal sharing_share content decimal
  output sport_deduction content money
```
