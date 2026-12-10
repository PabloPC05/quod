> Module Madrid_education_deductions

# W2-M-11 — Deducción por gastos educativos y por cuidado de hijos menores de tres años, mayores dependientes y personas con discapacidad (arts. 11 y 11 bis)

Esqueleto creado por el Integrador con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/madrid.json`, ticket `W2-M-11`; artículos: CCAA_MADRID 11, CCAA_MADRID 11 bis). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

Este ticket declara sub-scopes cuyas entradas solo puede definir la implementación, así que la
`catala-metadata` congelada va aquí como texto literal (huella `24d3820ff8840273a66c6517a939a0ee4980b7445941d919a106c3ae866b3fd5`): el Coder la
pega **sin cambios** en un bloque `catala-metadata` al escribir el bloque `catala` que define esas entradas.

```text
declaration structure MadridStudentEducationExpenses:
  data schooling_and_languages_amount content money
  data school_uniform_amount content money
  data first_cycle_infant_education content boolean
  data grants_covering_expenses content money
  data taxpayers_sharing_deduction content integer

declaration scope MadridEducationExpensesDeduction:
  # Art. 11: 15 % de los gastos de escolaridad y de enseñanza de idiomas y 5 %
  # del vestuario escolar, con los límites de 412,40, 927,90 y 1.031 euros por
  # cada hijo o descendiente.
  input students content list of MadridStudentEducationExpenses
  input articles_10_to_13_bis_income_limit_met content boolean
  internal amount_per_student content list of decimal
  output education_expenses_deduction content money

declaration scope MadridHouseholdEmployeeContributionsDeduction:
  # Art. 11 bis: 25 % de las cuotas ingresadas del Sistema Especial de
  # Empleados de Hogar (40 % si el contribuyente es titular de una familia
  # numerosa), con los límites de 463,95 y 618,60 euros anuales.
  input household_employee_contributions content money
  input large_family_titleholder content boolean
  input articles_10_to_13_bis_income_limit_met content boolean
  internal deduction_amount content decimal
  output household_employee_contributions_deduction content money
```
