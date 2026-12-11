> Module Cantabria_health_expense_deductions
> Using Fiscal_types

# W2-CB-06 — Deducciones por gastos de enfermedad: honorarios sanitarios, enfermedades raras y esclerosis lateral amiotrófica (art. 2.7)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-06`; artículos: Cantabria 2.7). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `7b9bdf9ceefe806dad3032364e98e8bd357a54ebc319b54a3a6763d441346e6d`) al implementar el bloque `catala`.

```catala-metadata
declaration scope CantabriaHealthExpenseDeduction:
  # Art. 2.7.1: «El contribuyente se podrá deducir un 10 % de los honorarios profesionales
  # abonados durante el año por la prestación de servicios sanitarios por motivo de enfermedad,
  # salud dental, embarazo y nacimiento de hijos, accidentes e invalidez, tanto propios como de
  # las personas que se incluyan en el mínimo familiar».
  input health_service_fees_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.7.1, párrafos segundo y tercero: límite de 500 euros en individual y 700 en conjunta,
  # «incrementad[o]s en 100 euros [...] cuando el contribuyente sea una persona con discapacidad y
  # acredite un grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta
  # el incremento será de 100 euros por cada contribuyente que se encuentre en dicha situación».
  input declarants_with_disability_at_least_65 content integer
  # Art. 2.7.1, párrafo final: «Que la base liquidable del periodo, después de las reducciones por
  # mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485
  # euros en tributación conjunta».
  input taxpayer_income_minus_allowance content money
  internal applicable_cap content money
  internal income_limit_met content boolean
  internal deduction_before_cap content decimal
  output health_expense_deduction content money

declaration scope CantabriaRareDiseaseExpenseDeduction:
  # Art. 2.7.2: «El contribuyente se podrá deducir un 20 % de los gastos [...] relacionados con el
  # diagnóstico y tratamiento de una enfermedad de las denominadas «raras»», con un límite anual
  # de 1.000 euros en individual y 1.200 en conjunta y prorrateo por partes iguales entre los dos
  # contribuyentes declarantes con derecho.
  input rare_disease_expenses_paid content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 2.7.2: «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta
  # deducción [...] su importe se prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_with_right_for_same_expenses content integer
  # Art. 2.7.2, párrafo final: mismo requisito de base liquidable que el apartado 1.
  input taxpayer_income_minus_allowance content money
  internal applicable_cap content money
  internal income_limit_met content boolean
  internal prorated_deduction content decimal
  output rare_disease_expense_deduction content money

declaration scope CantabriaAlsExpenseDeduction:
  # Art. 2.7.3: «El contribuyente se podrá deducir un 50 % de los gastos [...] relacionados con el
  # diagnóstico y tratamiento de la esclerosis lateral amiotrófica», con un límite anual de 2.000
  # euros y prorrateo por partes iguales entre los dos contribuyentes declarantes con derecho. El
  # apartado no exige límite de base liquidable.
  input als_expenses_paid content money
  # Art. 2.7.3: «Cuando dos contribuyentes declarantes tengan derecho [...] su importe se
  # prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_with_right_for_same_expenses content integer
  internal prorated_deduction content decimal
  output als_expense_deduction content money
```
