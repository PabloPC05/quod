> Using Differential_deductions_2025
> Using Fiscal_types

# Tests de frontera — `Differential_deductions` (W1-17: arts. 79 a 81 bis LIRPF y 60 y 60 bis RIRPF)

Cubre la deducción por doble imposición internacional del art. 80, la deducción por maternidad del art. 81 (con su incremento por gastos de custodia y el abono anticipado del art. 81.4) y las deducciones por familia numerosa o personas con discapacidad a cargo del art. 81 bis (con el límite de cotizaciones del apartado 2 y el abono anticipado del apartado 3).

Fronteras probadas, cada una en `0`, `u - 0.01`, `u` y `u + 0.01` cuando el importe tiene céntimos:

| Umbral | Artículo | Tests |
| :--- | :--- | :--- |
| `$0` | arts. 80.1, 81 y 81 bis | sin rentas extranjeras, sin meses, sin requisitos |
| `$150.00` | art. 81.3, párrafo segundo | incremento del mes de los 30 días cotizados |
| `$600.00` | art. 81 bis.1 c), párrafo segundo | incremento por hijo que excede del mínimo |
| `$1,000.00` | art. 81.2 | incremento por gastos de custodia |
| `$1,200.00` | arts. 81.1, 81 bis.1 a), b), c) y d) y 81 bis.2 | importe anual y límite de cotizaciones |
| `$2,400.00` | art. 81 bis.1 c), párrafo primero | familia numerosa de categoría especial |
| `$8,000.00` | art. 81 bis.1 d) | rentas anuales del cónyuge |

Los tres umbrales del backlog del ticket (`$0`, `$1,200.00` y `$2,400.00`) coinciden con el texto legal; el texto fija además `$150.00`, `$600.00`, `$1,000.00` y `$8,000.00`, que se prueban aquí. En los importes que son una fracción entera del anual (1.200 euros en 12 meses, 600 en 12 meses) no existe un valor `u - 0.01` alcanzable: la cuantía depende de meses enteros. Esos umbrales se prueban con los meses de frontera (`0`, `11` y `12`) y con el límite de cotizaciones, que sí es una magnitud con céntimos.

## 1. Deducción por doble imposición internacional (art. 80)

El *scope* se invoca una vez por tipo de renta gravada en el extranjero (decisión 4 de
`Differential_deductions`). Para aislar el tipo medio del reparto del art. 80.2, los casos sintéticos le pasan
`total_gross_tax` igual a `income_type_gross_tax`, de modo que la proporción entre cuotas íntegras vale la
unidad, y una base liquidable sin reducciones (`positive_income_components` igual a la base imponible), de
modo que la parte gravada en el extranjero coincide con `foreign_income`. El ejemplo oficial del Manual
Práctico de Renta 2025, capítulo 18, se reproduce completo en `test_golden_aeat.catala_en.md` §4.

Fronteras de esta sección:

| Frontera | Artículo | Tests |
| :--- | :--- | :--- |
| Deducción de la letra a) igual y a un céntimo del límite de la letra b) | art. 80.1 | `..._Below_Rate_Limit`, `..._At_Rate_Limit`, `..._Above_Rate_Limit` |
| Dos decimales del tipo medio: truncamiento frente a redondeo | art. 80.2 | `..._Rate_Truncated_To_Two_Decimals` |
| Base liquidable `$0` y cuota íntegra total `$0` | art. 80.2 | `..._Zero_Taxable_Base`, `..._Zero_Total_Gross_Tax` |
| Componentes positivos de la base imponible `$0` | art. 80.1 b) | `..._Zero_Positive_Income_Components` |

```catala
#[test]
declaration scope Test_W117_Double_Taxation_No_Foreign_Income_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Below_Rate_Limit_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_At_Rate_Limit_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Above_Rate_Limit_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Rate_Truncated_To_Two_Decimals_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Savings_Rate_Applied_Separately_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Proportional_Foreign_Base_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Zero_Taxable_Base_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Zero_Total_Gross_Tax_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

#[test]
declaration scope Test_W117_Double_Taxation_Zero_Positive_Income_Components_2025:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025
```

```catala
scope Test_W117_Double_Taxation_No_Foreign_Income_2025:
  # Art. 80.1: sin rentas obtenidas y gravadas en el extranjero no hay deducción.
  definition deduction.foreign_tax_paid equals $0
  definition deduction.net_tax_liability equals $0
  definition deduction.total_gross_tax equals $0
  definition deduction.income_type_gross_tax equals $0
  definition deduction.taxable_base equals $0
  definition deduction.positive_income_components equals $0
  definition deduction.foreign_income equals $0
  assertion deduction.foreign_taxed_taxable_base = $0
  assertion deduction.effective_average_tax_rate = Absent
  assertion deduction.effective_rate_limit = $0
  assertion deduction.international_double_taxation_deduction = $0

scope Test_W117_Double_Taxation_Below_Rate_Limit_2025:
  # Art. 80.2 con una sola cuota íntegra: tipo medio 190 / 1.000 = 19,00 %, que se
  # devuelve como la fracción 0,19. Límite de la letra b) = 0,19 * 1.000 = 190.
  # El impuesto satisfecho en el extranjero, 189,99, es la menor de las cantidades.
  definition deduction.foreign_tax_paid equals $189.99
  definition deduction.net_tax_liability equals $190.00
  definition deduction.total_gross_tax equals $190.00
  definition deduction.income_type_gross_tax equals $190.00
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $1,000.00
  definition deduction.foreign_income equals $1,000.00
  assertion deduction.foreign_taxed_taxable_base = $1,000.00
  assertion deduction.effective_average_tax_rate = Present content 0.19
  assertion deduction.effective_rate_limit = $190.00
  assertion deduction.international_double_taxation_deduction = $189.99

scope Test_W117_Double_Taxation_At_Rate_Limit_2025:
  definition deduction.foreign_tax_paid equals $190.00
  definition deduction.net_tax_liability equals $190.00
  definition deduction.total_gross_tax equals $190.00
  definition deduction.income_type_gross_tax equals $190.00
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $1,000.00
  definition deduction.foreign_income equals $1,000.00
  assertion deduction.effective_rate_limit = $190.00
  assertion deduction.international_double_taxation_deduction = $190.00

scope Test_W117_Double_Taxation_Above_Rate_Limit_2025:
  # Por encima del límite se deduce el límite del tipo medio efectivo.
  definition deduction.foreign_tax_paid equals $190.01
  definition deduction.net_tax_liability equals $190.00
  definition deduction.total_gross_tax equals $190.00
  definition deduction.income_type_gross_tax equals $190.00
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $1,000.00
  definition deduction.foreign_income equals $1,000.00
  assertion deduction.effective_rate_limit = $190.00
  assertion deduction.international_double_taxation_deduction = $190.00

scope Test_W117_Double_Taxation_Rate_Truncated_To_Two_Decimals_2025:
  # Art. 80.2: el tipo se expresa con dos decimales y el ejemplo oficial del Manual
  # lo trunca (ADR 003 §3.e.1 y §3.e.6). 190,05 / 1.000 = 19,005 %: truncado es
  # 19,00 % (fracción 0,19) y redondeado habría sido 19,01 % (0,1901). El céntimo de
  # diferencia se ve en el límite de la letra b): 190,00 y no 190,10.
  definition deduction.foreign_tax_paid equals $500.00
  definition deduction.net_tax_liability equals $190.05
  definition deduction.total_gross_tax equals $190.05
  definition deduction.income_type_gross_tax equals $190.05
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $1,000.00
  definition deduction.foreign_income equals $1,000.00
  assertion deduction.effective_average_tax_rate = Present content 0.19
  assertion deduction.effective_rate_limit = $190.00
  assertion deduction.international_double_taxation_deduction = $190.00

scope Test_W117_Double_Taxation_Savings_Rate_Applied_Separately_2025:
  # Art. 80.2: se diferencia el tipo de las rentas del ahorro. 200 / 1.000 = 20,00 %
  # aplicado a 500 de base liquidable gravada en el extranjero = 100.
  definition deduction.foreign_tax_paid equals $300.00
  definition deduction.net_tax_liability equals $200.00
  definition deduction.total_gross_tax equals $200.00
  definition deduction.income_type_gross_tax equals $200.00
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $1,000.00
  definition deduction.foreign_income equals $500.00
  assertion deduction.foreign_taxed_taxable_base = $500.00
  assertion deduction.effective_average_tax_rate = Present content 0.2
  assertion deduction.effective_rate_limit = $100.00
  assertion deduction.international_double_taxation_deduction = $100.00

scope Test_W117_Double_Taxation_Proportional_Foreign_Base_2025:
  # Art. 80.1 b) y Manual, B.3: la parte de base liquidable gravada en el extranjero
  # es una parte proporcional de la base liquidable, no la renta extranjera entera,
  # cuando los componentes positivos de la base imponible superan la base liquidable.
  # 1.000 * 1.000 / 2.000 = 500, y 500 al tipo medio 500 / 1.000 = 50,00 % = 250.
  definition deduction.foreign_tax_paid equals $800.00
  definition deduction.net_tax_liability equals $500.00
  definition deduction.total_gross_tax equals $500.00
  definition deduction.income_type_gross_tax equals $500.00
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $2,000.00
  definition deduction.foreign_income equals $1,000.00
  assertion deduction.foreign_taxed_taxable_base = $500.00
  assertion deduction.effective_average_tax_rate = Present content 0.5
  assertion deduction.effective_rate_limit = $250.00
  assertion deduction.international_double_taxation_deduction = $250.00

scope Test_W117_Double_Taxation_Zero_Taxable_Base_2025:
  # Base liquidable nula: el art. 80.2 no prevé la división y la ley no fija un
  # tipo medio, así que es `Absent` y el límite de la letra b) es $0 (D-5).
  definition deduction.foreign_tax_paid equals $50.00
  definition deduction.net_tax_liability equals $0
  definition deduction.total_gross_tax equals $100.00
  definition deduction.income_type_gross_tax equals $100.00
  definition deduction.taxable_base equals $0
  definition deduction.positive_income_components equals $400.00
  definition deduction.foreign_income equals $0
  assertion deduction.foreign_taxed_taxable_base = $0
  assertion deduction.effective_average_tax_rate = Absent
  assertion deduction.effective_rate_limit = $0
  assertion deduction.international_double_taxation_deduction = $0

scope Test_W117_Double_Taxation_Zero_Total_Gross_Tax_2025:
  # Sin cuota íntegra total no existe la proporción con la que el art. 80.2 reparte
  # la cuota líquida: el tipo medio es `Absent`, no `0.0` (ADR 003 §3.e.4).
  definition deduction.foreign_tax_paid equals $50.00
  definition deduction.net_tax_liability equals $0
  definition deduction.total_gross_tax equals $0
  definition deduction.income_type_gross_tax equals $0
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $1,000.00
  definition deduction.foreign_income equals $1,000.00
  assertion deduction.foreign_taxed_taxable_base = $1,000.00
  assertion deduction.effective_average_tax_rate = Absent
  assertion deduction.effective_rate_limit = $0
  assertion deduction.international_double_taxation_deduction = $0

scope Test_W117_Double_Taxation_Zero_Positive_Income_Components_2025:
  # Sin componentes positivos en la base imponible no hay renta integrada en la base
  # liquidable y la proporción del art. 80.1 b) no se puede formar: la parte gravada
  # en el extranjero y el límite de la letra b) son $0, y la deducción es $0.
  definition deduction.foreign_tax_paid equals $50.00
  definition deduction.net_tax_liability equals $100.00
  definition deduction.total_gross_tax equals $100.00
  definition deduction.income_type_gross_tax equals $100.00
  definition deduction.taxable_base equals $1,000.00
  definition deduction.positive_income_components equals $0
  definition deduction.foreign_income equals $0
  assertion deduction.foreign_taxed_taxable_base = $0
  assertion deduction.effective_average_tax_rate = Present content 0.1
  assertion deduction.effective_rate_limit = $0
  assertion deduction.international_double_taxation_deduction = $0
```

## 2. Deducción por maternidad (arts. 81 LIRPF y 60 RIRPF)

```catala
#[test]
declaration scope Test_W117_Maternity_Full_Year_One_Child_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Eleven_Months_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_No_Months_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Two_Children_At_Two_Thousand_Four_Hundred_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Second_Child_Mid_Year_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Child_Reaching_Three_Years_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Child_Last_Day_Of_The_Window_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Adoption_Window_For_Older_Child_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Custody_Expenses_Below_Limit_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Custody_Expenses_At_Limit_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Custody_Expenses_Above_Limit_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Custody_Increment_Six_Months_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Custody_Increment_Shared_Single_Rounding_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Thirty_Day_Increase_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Shared_Between_Two_Taxpayers_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Shared_Between_Three_Taxpayers_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Child_Without_Descendants_Minimum_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Unemployment_Benefit_Only_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_No_Requirement_Met_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Advance_Payment_Requested_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Advance_Payment_Regularization_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025

#[test]
declaration scope Test_W117_Maternity_Advance_Payment_Excess_2025:
  output deduction scope Differential_deductions_2025.MaternityDeduction2025
```

```catala
scope Test_W117_Maternity_Full_Year_One_Child_2025:
  # Art. 81.1 y 81.3: 1.200 euros anuales por un hijo menor de tres años con
  # derecho al mínimo del art. 58 y alta en la Seguridad Social al nacer.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $1,200.00
  assertion deduction.maternity_custody_increment = $0
  assertion deduction.total_maternity_deduction = $1,200.00
  assertion deduction.maternity_deduction_against_final_tax_due = $1,200.00

scope Test_W117_Maternity_Eleven_Months_2025:
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 11 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $1,100.00

scope Test_W117_Maternity_No_Months_2025:
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 0 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $0
  assertion deduction.total_maternity_deduction = $0

scope Test_W117_Maternity_Two_Children_At_Two_Thousand_Four_Hundred_2025:
  # Dos hijos menores de tres años con derecho al mínimo, los dos todo el año.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }
    ; Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2025-02-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $2,400.00

scope Test_W117_Maternity_Second_Child_Mid_Year_2025:
  # Hijo nacido en agosto: cinco meses con derecho (art. 81.3).
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }
    ; Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2026-08-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 5 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $1,700.00

scope Test_W117_Maternity_Child_Reaching_Three_Years_2025:
  # Art. 81.1: la deducción dura «hasta que el menor alcance los tres años de
  # edad». La ventana se abre el 31-12-2023: a la fecha de devengo han pasado
  # exactamente tres años y el hijo ya no genera deducción.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2023-12-31| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $0

scope Test_W117_Maternity_Child_Last_Day_Of_The_Window_2025:
  # Un día después del supuesto anterior: dos años cumplidos, ventana abierta.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-01-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $1,200.00

scope Test_W117_Maternity_Adoption_Window_For_Older_Child_2025:
  # Art. 81.1, párrafo segundo: en adopción o acogimiento la deducción se practica
  # con independencia de la edad del menor durante los tres años siguientes a la
  # inscripción en el Registro Civil. entitlement_start_date es esa inscripción
  # (2024-09-01), no el nacimiento, y la ventana sigue abierta en 2026.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-09-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $1,200.00

scope Test_W117_Maternity_Custody_Expenses_Below_Limit_2025:
  # Art. 81.2: el incremento tiene como límite anual el gasto efectivo no
  # subvencionado. Con gasto 999,99 y doce meses, el incremento es 999,99.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $999.99 -- custody_expense_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_custody_increment = $999.99
  assertion deduction.total_maternity_deduction = $2,199.99

scope Test_W117_Maternity_Custody_Expenses_At_Limit_2025:
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $1,000.00 -- custody_expense_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_custody_increment = $1,000.00

scope Test_W117_Maternity_Custody_Expenses_Above_Limit_2025:
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $1,000.01 -- custody_expense_months: 12 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_custody_increment = $1,000.00

scope Test_W117_Maternity_Custody_Increment_Six_Months_2025:
  # Art. 81.3, párrafo tercero: el incremento es proporcional a los meses en que
  # coinciden los requisitos. Mil euros en seis meses son quinientos.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $5,000.00 -- custody_expense_months: 6 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_custody_increment = $500.00

scope Test_W117_Maternity_Custody_Increment_Shared_Single_Rounding_2025:
  # Divergencia D-3b del ADR 003 (§3.c): el incremento del art. 81.2 es una sola
  # magnitud —mil euros anuales por los meses en que coinciden los requisitos y
  # prorrateados por partes iguales (RIRPF 60.4)—. Dos meses y dos contribuyentes
  # dan 1.000 * 2 / 12 / 2 = 83,3333 euros, que con un solo redondeo son 83,33.
  # El cálculo anterior redondeaba primero la división por 12 (166,67) y luego la
  # del prorrateo (83,335), y daba 83,34.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 0 -- custody_expenses: $5,000.00 -- custody_expense_months: 2 -- taxpayers_sharing_deduction: 2 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_custody_increment = $83.33
  assertion deduction.total_maternity_deduction = $83.33

scope Test_W117_Maternity_Thirty_Day_Increase_2025:
  # Art. 81.3, párrafo segundo: la deducción del mes en que se completa el período
  # de 30 días cotizados se incrementa en 150 euros.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: false -- social_security_registered_later_with_30_days: true -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $1,350.00

scope Test_W117_Maternity_Shared_Between_Two_Taxpayers_2025:
  # RIRPF 60.4: varios contribuyentes con derecho respecto del mismo menor.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 2 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $600.00

scope Test_W117_Maternity_Shared_Between_Three_Taxpayers_2025:
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 3 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $400.00

scope Test_W117_Maternity_Child_Without_Descendants_Minimum_2025:
  # Art. 81.1: exige «derecho a la aplicación del mínimo por descendientes».
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: false -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $0

scope Test_W117_Maternity_Unemployment_Benefit_Only_2025:
  # Art. 81.1, primera alternativa: prestaciones del sistema de protección del
  # desempleo en el momento del nacimiento, sin alta en la Seguridad Social.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: true -- social_security_registered_at_birth: false -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $1,200.00

scope Test_W117_Maternity_No_Requirement_Met_2025:
  # Ninguna de las tres alternativas del art. 81.1 concurre.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: false -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.maternity_deduction = $0
  assertion deduction.total_maternity_deduction = $0

scope Test_W117_Maternity_Advance_Payment_Requested_2025:
  # Art. 81.4: con abono anticipado no se minora la cuota diferencial. Percibido
  # el importe íntegro, no queda nada que regularizar.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals true
  definition deduction.advance_payment_received equals $1,200.00
  assertion deduction.total_maternity_deduction = $1,200.00
  assertion deduction.maternity_deduction_against_final_tax_due = $0

scope Test_W117_Maternity_Advance_Payment_Regularization_2025:
  # RIRPF 60.5.3.º: si lo percibido es menor, se regulariza la diferencia.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals true
  definition deduction.advance_payment_received equals $900.00
  assertion deduction.maternity_deduction_against_final_tax_due = $300.00

scope Test_W117_Maternity_Advance_Payment_Excess_2025:
  # Cantidades percibidas en exceso: la regularización es negativa y se ingresa.
  definition deduction.accrual_date equals |2026-12-31|
  definition deduction.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-06-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: 12 -- custody_expenses: $0 -- custody_expense_months: 0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.advance_payment_requested equals true
  definition deduction.advance_payment_received equals $1,300.00
  assertion deduction.maternity_deduction_against_final_tax_due = -$100.00
```

## 3. Deducciones por familia numerosa o personas con discapacidad a cargo (arts. 81 bis LIRPF y 60 bis RIRPF)

Las cuantías de este artículo se componen en una sola cadena en `decimal` y se convierten a `money` una única vez (ADR 003 §3.c.1 y §3.c.3, divergencia D-3b). Los casos `..._Single_Rounding` y `..._Five_Months_Shared_Between_Three_Taxpayers` fijan al céntimo el importe que resulta de la regla del texto —importe anual × meses ÷ 12 ÷ cotitulares, redondeado una sola vez— en combinaciones con varios cotitulares, donde la división por 12 es exacta y la del prorrateo no lo es.

```catala
#[test]
declaration scope Test_W117_Disabled_Descendant_Full_Year_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Descendant_Limit_Below_One_Thousand_Two_Hundred_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Descendant_Limit_At_One_Thousand_Two_Hundred_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Descendant_Limit_Above_One_Thousand_Two_Hundred_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Ascendant_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Relative_Without_Family_Minimum_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Relative_Without_Disability_Level_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Relative_Shared_Between_Three_Taxpayers_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Relative_Five_Months_Shared_Between_Three_Taxpayers_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_Ten_Months_Shared_Single_Rounding_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Two_Children_Exceeding_Shared_Single_Rounding_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Special_Category_Shared_Single_Rounding_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Relative_Limit_Not_Applied_To_Benefit_Recipients_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_No_Registered_Activity_And_No_Benefits_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_General_Category_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Special_Category_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Special_Category_With_Contributions_Limit_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Special_Category_Below_Two_Thousand_Four_Hundred_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Special_Category_Above_Two_Thousand_Four_Hundred_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_No_Child_Exceeding_The_Minimum_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_One_Child_Exceeding_The_Minimum_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Two_Children_Exceeding_The_Minimum_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Separated_Ascendant_With_Two_Children_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_Income_Below_Eight_Thousand_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_Income_At_Eight_Thousand_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_Income_Above_Eight_Thousand_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_Generating_Relative_Deduction_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_Legally_Separated_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_Absent_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_With_Contributions_Limit_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Disabled_Spouse_First_Cent_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025

#[test]
declaration scope Test_W117_Large_Family_Advance_Payment_Regularization_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025
```

```catala
scope Test_W117_Disabled_Descendant_Full_Year_2025:
  # Art. 81 bis.1 a) y 81 bis.2: 1.200 euros anuales por un descendiente con
  # discapacidad con derecho al mínimo del art. 58, con cotizaciones suficientes.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $2,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $1,200.00
  assertion deduction.disabled_ascendants_deduction = $0
  assertion deduction.large_family_and_disability_deduction = $1,200.00

scope Test_W117_Disabled_Descendant_Limit_Below_One_Thousand_Two_Hundred_2025:
  # Art. 81 bis.2: las cotizaciones son el límite de la deducción.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $1,199.99 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $1,199.99

scope Test_W117_Disabled_Descendant_Limit_At_One_Thousand_Two_Hundred_2025:
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: AtLeast65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $1,200.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $1,200.00

scope Test_W117_Disabled_Descendant_Limit_Above_One_Thousand_Two_Hundred_2025:
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $1,200.01 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $1,200.00

scope Test_W117_Disabled_Ascendant_2025:
  # Art. 81 bis.1 b): la deducción por ascendiente con discapacidad.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Ascendant -- disability_level: AtLeast65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_ascendants_deduction = $1,200.00
  assertion deduction.disabled_descendants_deduction = $0

scope Test_W117_Disabled_Relative_Without_Family_Minimum_2025:
  # Art. 81 bis.1 a) y b): exige derecho al mínimo de los arts. 58 y 59.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: false -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $0
  assertion deduction.large_family_and_disability_deduction = $0

scope Test_W117_Disabled_Relative_Without_Disability_Level_2025:
  # Sin grado de discapacidad acreditado (art. 60.3) no hay deducción.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: None -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $0

scope Test_W117_Disabled_Relative_Shared_Between_Three_Taxpayers_2025:
  # Art. 81 bis.1, párrafo séptimo: prorrateo por partes iguales.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 3 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $400.00

scope Test_W117_Disabled_Relative_Limit_Not_Applied_To_Benefit_Recipients_2025:
  # RIRPF 60 bis.1, párrafo último: el límite no se aplica a quien percibe las
  # prestaciones del párrafo séptimo del art. 81 bis.1.
  definition deduction.performs_registered_activity equals false
  definition deduction.receives_seventh_paragraph_benefits equals true
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $0 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $1,200.00

scope Test_W117_No_Registered_Activity_And_No_Benefits_2025:
  # Art. 81 bis.1, párrafo primero: sin alta ni prestaciones no hay deducción.
  definition deduction.performs_registered_activity equals false
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $1,200.00
  assertion deduction.large_family_and_disability_deduction = $0

scope Test_W117_Large_Family_General_Category_2025:
  # Art. 81 bis.1 c): 1.200 euros anuales por familia numerosa de categoría general.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: false -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $1,200.00
  assertion deduction.large_family_and_disability_deduction = $1,200.00

scope Test_W117_Large_Family_Special_Category_2025:
  # Art. 81 bis.1 c), párrafo primero: en categoría especial la deducción se
  # incrementa en un 100 por ciento. 1.200 + 1.200 = 2.400.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: true -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $2,400.00

scope Test_W117_Large_Family_Special_Category_With_Contributions_Limit_2025:
  # Art. 81 bis.2, párrafo primero: el incremento del 100 por ciento no se tiene en
  # cuenta a efectos del límite, que solo recorta la cuantía base: 500 + 1.200.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: true -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $500.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $1,700.00

scope Test_W117_Large_Family_Special_Category_Below_Two_Thousand_Four_Hundred_2025:
  # u-0,01 del máximo del art. 81 bis.1 c) en categoría especial: el límite de
  # cotizaciones del art. 81 bis.2 recorta solo la cuantía base (1.199,99) y el
  # incremento del 100 por ciento sigue siendo 1.200, así que la deducción queda
  # un céntimo por debajo de 2.400.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: true -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $1,199.99 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $2,399.99

scope Test_W117_Large_Family_Special_Category_Above_Two_Thousand_Four_Hundred_2025:
  # u+0,01: con cotizaciones por encima de 1.200 euros el límite no recorta la
  # cuantía base y la deducción se queda en el máximo legal de 2.400 euros: nunca
  # lo supera.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: true -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $2,400.01 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $2,400.00

scope Test_W117_Large_Family_No_Child_Exceeding_The_Minimum_2025:
  # Art. 81 bis.1 c), párrafo segundo: sin hijos que excedan del mínimo, no hay
  # incremento de 600 euros.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: false -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $1,200.00

scope Test_W117_Large_Family_One_Child_Exceeding_The_Minimum_2025:
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: false -- children_exceeding_minimum_number: 1 -- months_meeting_requirements: 12 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $1,800.00

scope Test_W117_Large_Family_Two_Children_Exceeding_The_Minimum_2025:
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: false -- children_exceeding_minimum_number: 2 -- months_meeting_requirements: 12 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $2,400.00

scope Test_W117_Separated_Ascendant_With_Two_Children_2025:
  # Art. 81 bis.1 c), primera parte, segundo supuesto: ascendiente separado
  # legalmente con dos hijos sin derecho a anualidades por alimentos.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: false -- separated_or_unmarried_ascendant_with_two_children: true -- special_category: false -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $1,200.00

scope Test_W117_Disabled_Spouse_Income_Below_Eight_Thousand_2025:
  # Art. 81 bis.1 d): cónyuge con discapacidad con rentas no exentas de hasta
  # 8.000 euros. Con 7.999,99 la deducción procede.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: Between33And65 -- spouse_legally_separated: false -- spouse_non_exempt_annual_income: $7,999.99 -- spouse_generates_disability_relative_deduction: false -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $1,200.00

scope Test_W117_Disabled_Spouse_Income_At_Eight_Thousand_2025:
  # El umbral es «superiores a 8.000 euros»: los 8.000 exactos no excluyen.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: AtLeast65 -- spouse_legally_separated: false -- spouse_non_exempt_annual_income: $8,000.00 -- spouse_generates_disability_relative_deduction: false -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $1,200.00

scope Test_W117_Disabled_Spouse_Income_Above_Eight_Thousand_2025:
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: Between33And65 -- spouse_legally_separated: false -- spouse_non_exempt_annual_income: $8,000.01 -- spouse_generates_disability_relative_deduction: false -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $0

scope Test_W117_Disabled_Spouse_Generating_Relative_Deduction_2025:
  # Art. 81 bis.1 d): no procede si el cónyuge genera las deducciones a) o b).
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: Between33And65 -- spouse_legally_separated: false -- spouse_non_exempt_annual_income: $0 -- spouse_generates_disability_relative_deduction: true -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $0

scope Test_W117_Disabled_Spouse_Legally_Separated_2025:
  # Art. 81 bis.1 d): «cónyuge no separado legalmente».
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: Between33And65 -- spouse_legally_separated: true -- spouse_non_exempt_annual_income: $0 -- spouse_generates_disability_relative_deduction: false -- months_meeting_requirements: 12 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 1 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $0

scope Test_W117_Disabled_Spouse_Absent_2025:
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $0
  assertion deduction.large_family_and_disability_deduction = $0

scope Test_W117_Disabled_Spouse_With_Contributions_Limit_2025:
  # Art. 81 bis.2: la deducción por el cónyuge también tiene el límite de las
  # cotizaciones devengadas.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: Between33And65 -- spouse_legally_separated: false -- spouse_non_exempt_annual_income: $0 -- spouse_generates_disability_relative_deduction: false -- months_meeting_requirements: 12 -- social_security_contributions: $600.00 -- taxpayers_sharing_deduction: 1 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $600.00

scope Test_W117_Disabled_Spouse_First_Cent_2025:
  # Frontera superior del $0 de las deducciones del art. 81 bis: con un céntimo
  # de cotizaciones devengadas el límite del art. 81 bis.2 deja la deducción en un
  # céntimo.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: Between33And65 -- spouse_legally_separated: false -- spouse_non_exempt_annual_income: $0 -- spouse_generates_disability_relative_deduction: false -- months_meeting_requirements: 12 -- social_security_contributions: $0.01 -- taxpayers_sharing_deduction: 1 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $0.01

scope Test_W117_Large_Family_Advance_Payment_Regularization_2025:
  # Art. 81 bis.3 y RIRPF 60 bis.5.3.º: con abono anticipado de 1.000 euros sobre
  # una deducción de 1.200, la cuota diferencial solo se minora en 200.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: false -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 12 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals true
  definition deduction.advance_payment_received equals $1,000.00
  assertion deduction.large_family_and_disability_deduction = $1,200.00
  assertion deduction.large_family_and_disability_deduction_against_final_tax_due = $200.00

scope Test_W117_Disabled_Relative_Five_Months_Shared_Between_Three_Taxpayers_2025:
  # Art. 81 bis.1 a) y RIRPF 60.4: 1.200 euros anuales por 5 meses son 500 euros y
  # su prorrateo entre tres contribuyentes, 166,66…, que redondeado una sola vez da
  # 166,67 (ADR 003 §3.c.1, divergencia D-3b).
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: 5 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 3 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_descendants_deduction = $166.67
  assertion deduction.large_family_and_disability_deduction = $166.67

scope Test_W117_Disabled_Spouse_Ten_Months_Shared_Single_Rounding_2025:
  # Art. 81 bis.1 d) y RIRPF 60.4: 1.200 euros anuales por 10 meses son 1.000 euros
  # y su prorrateo entre tres contribuyentes, 333,33…, que redondeado una sola vez
  # da 333,33.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals
    Present content Differential_deductions_2025.DisabledSpouse2025 { -- spouse_disability_level: Between33And65 -- spouse_legally_separated: false -- spouse_non_exempt_annual_income: $0 -- spouse_generates_disability_relative_deduction: false -- months_meeting_requirements: 10 -- social_security_contributions: $3,000.00 -- taxpayers_sharing_deduction: 3 }
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.disabled_spouse_deduction = $333.33
  assertion deduction.large_family_and_disability_deduction = $333.33

scope Test_W117_Large_Family_Two_Children_Exceeding_Shared_Single_Rounding_2025:
  # Art. 81 bis.1 c), párrafo segundo, con prorrateo por tres contribuyentes: la
  # cuantía base es 1.200 × 7/12 = 700 euros entre 3, 233,33, y el incremento por
  # dos hijos que exceden del mínimo, 600 × 7/12 × 2 = 700 euros entre 3, otros
  # 233,33. Cada cuantía se redondea una sola vez: 466,66 en total.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: false -- children_exceeding_minimum_number: 2 -- months_meeting_requirements: 7 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 3 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $466.66
  assertion deduction.large_family_and_disability_deduction = $466.66

scope Test_W117_Large_Family_Special_Category_Shared_Single_Rounding_2025:
  # Art. 81 bis.1 c), párrafo primero, con prorrateo: la cuantía base de 1.200 ×
  # 5/12 = 500 euros entre tres contribuyentes es 166,67 y el incremento del 100 por
  # ciento de la categoría especial, otro tanto sin un redondeo adicional: 333,34.
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals []
  definition deduction.large_family_situations equals
    [Differential_deductions_2025.LargeFamilySituation2025 { -- large_family_member: true -- separated_or_unmarried_ascendant_with_two_children: false -- special_category: true -- children_exceeding_minimum_number: 0 -- months_meeting_requirements: 5 -- social_security_contributions: $5,000.00 -- taxpayers_sharing_deduction: 3 }]
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0
  assertion deduction.large_family_deduction = $333.34
  assertion deduction.large_family_and_disability_deduction = $333.34
```

## Base liquidable negativa en el art. 80 (cierre de la Oleada 1)

```catala
#[test]
declaration scope Test_Double_Taxation_Negative_Taxable_Base_2025:
  output unit scope Differential_deductions_2025.InternationalDoubleTaxation2025

scope Test_Double_Taxation_Negative_Taxable_Base_2025:
  # Pérdida de actividad en España (base liquidable general negativa por el art.
  # 50.3) con salario extranjero: no hay parte de base gravada en el extranjero ni
  # tipo medio, y la deducción es cero aunque haya cuota íntegra autonómica.
  definition unit.foreign_tax_paid equals $3,000.00
  definition unit.net_tax_liability equals $500.00
  definition unit.total_gross_tax equals $500.00
  definition unit.income_type_gross_tax equals $500.00
  definition unit.taxable_base equals -$10,000.00
  definition unit.positive_income_components equals $20,000.00
  definition unit.foreign_income equals $20,000.00
  assertion unit.foreign_taxed_taxable_base = $0.00
  assertion unit.effective_average_tax_rate = Absent
  assertion unit.international_double_taxation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Negative_Foreign_Tax_And_Income_Produce_No_Deduction_2025:
  output unit scope Differential_deductions_2025.InternationalDoubleTaxation2025

scope Test_Negative_Foreign_Tax_And_Income_Produce_No_Deduction_2025:
  definition unit.foreign_tax_paid equals -$500.00
  definition unit.net_tax_liability equals $100.00
  definition unit.total_gross_tax equals $100.00
  definition unit.income_type_gross_tax equals $100.00
  definition unit.taxable_base equals $1,000.00
  definition unit.positive_income_components equals $1,000.00
  definition unit.foreign_income equals -$1,000.00
  assertion unit.foreign_taxed_taxable_base = $0.00
  assertion unit.international_double_taxation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Negative_Maternity_Months_And_Custody_Inputs_Produce_No_Deduction_2025:
  output unit scope Differential_deductions_2025.MaternityDeduction2025

scope Test_Negative_Maternity_Months_And_Custody_Inputs_Produce_No_Deduction_2025:
  definition unit.accrual_date equals |2025-12-31|
  definition unit.children equals
    [Differential_deductions_2025.MaternityChild2025 { -- entitlement_start_date: |2024-01-01| -- entitled_to_descendants_minimum: true -- unemployment_benefit_at_birth: false -- social_security_registered_at_birth: true -- social_security_registered_later_with_30_days: false -- months_with_entitlement: -2 -- custody_expenses: -$500.00 -- custody_expense_months: -2 -- taxpayers_sharing_deduction: 1 }]
  definition unit.advance_payment_requested equals false
  definition unit.advance_payment_received equals $0.00
  assertion unit.maternity_deduction = $0.00
  assertion unit.maternity_custody_increment = $0.00
  assertion unit.total_maternity_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Negative_81bis_Contributions_And_Months_Produce_No_Deduction_2025:
  output deduction scope Differential_deductions_2025.LargeFamilyAndDisabilityDeduction2025
```

```catala
scope Test_Negative_81bis_Contributions_And_Months_Produce_No_Deduction_2025:
  definition deduction.performs_registered_activity equals true
  definition deduction.receives_seventh_paragraph_benefits equals false
  definition deduction.disabled_relatives equals
    [Differential_deductions_2025.DisabledRelative2025 { -- relative_kind: Descendant -- disability_level: Between33And65 -- entitled_to_family_minimum: true -- months_meeting_requirements: -3 -- social_security_contributions: -$900.00 -- taxpayers_sharing_deduction: 1 }]
  definition deduction.large_family_situations equals []
  definition deduction.disabled_spouse equals Absent
  definition deduction.advance_payment_requested equals false
  definition deduction.advance_payment_received equals $0.00
  assertion deduction.disabled_descendants_deduction = $0.00
  assertion deduction.large_family_and_disability_deduction = $0.00
```
