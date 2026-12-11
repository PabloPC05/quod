> Module Cantabria_childcare_deductions
> Using Fiscal_types

# W2-CB-03 — Deducción por gastos de guardería y su variante en municipios en riesgo de despoblamiento (arts. 2.8 y 2.11.2)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/cantabria.json`, ticket `W2-CB-03`; artículos: Cantabria 2.8, Cantabria 2.11.2). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `dafa51332e2577edab988c92e9d46c96d2169edac48e2be45bd60c5980b8fbfc`) al implementar el bloque `catala`.

```catala-metadata
declaration structure CantabriaChildcareExpense:
  # Art. 2.8 y 2.11.2: gastos de guardería de un hijo menor de tres años. Se entrega un elemento
  # por hijo porque el límite de 300 (600) euros anuales es por hijo y se reparte entre los
  # contribuyentes con derecho en proporción a lo satisfecho por cada uno.
  data deductible_expense content money
  # Gasto total del mismo hijo entre todos los contribuyentes con derecho. Precondición del
  # llamador: > 0 cuando el elemento existe, porque es el divisor del prorrateo.
  data total_deductible_expense_for_child content money

declaration scope CantabriaChildcareDeduction:
  # Art. 2.8: «El contribuyente se podrá deducir un 15 por ciento en los gastos de guardería de
  # los hijos biológicos o adoptados con un límite de 300 euros anuales por hijo menor de tres
  # años. En caso de tributación individual, se prorrateará la deducción según los gastos
  # justificados por cada contribuyente, sin que pueda superar conjuntamente la cantidad máxima
  # de deducción».
  input children content list of CantabriaChildcareExpense
  # Art. 2.8, párrafo segundo: la base son las cantidades justificadas con factura y satisfechas
  # por medios distintos del efectivo. El Manual 2025 añade que, si el hijo cumple tres años
  # durante el ejercicio, la deducción alcanza hasta el día del cumpleaños y se prorratea el mes
  # en que se produce: esa acotación de la base la aplica el llamador.
  internal rate_and_shared_cap content decimal
  internal deduction_amount content decimal
  output childcare_deduction content money

declaration scope CantabriaDepopulationChildcareDeduction:
  # Art. 2.11.2: «Si la vivienda habitual del contribuyente se encuentra situada en municipios
  # afectados por riesgo de despoblamiento, se podrá deducir un 30 % en los gastos de guardería
  # de los hijos o adoptados con un límite de 600 euros anuales por hijo menor de tres años».
  input children content list of CantabriaChildcareExpense
  # Art. 2.11.2 y Manual 2025: sobre la base del art. 2.11, con prorrateo entre los
  # contribuyentes con derecho «sin que supere conjuntamente la cantidad máxima de deducción
  # (600 euros anuales), salvo el caso de matrimonio en gananciales que podrán deducirse al 50
  # por 100 cada uno».
  input residence_in_depopulation_municipality content boolean
  internal rate_and_shared_cap content decimal
  internal deduction_amount content decimal
  output depopulation_childcare_deduction content money
```
