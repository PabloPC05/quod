> Using Differential_deductions_2025

# Oracle ciego 2025: arts. 79 y 80 LIRPF

Frontera `u = $1,200.00` para la cuota neta y el límite calculado por tipo medio efectivo.
Con base liquidable y cuota íntegra iguales a `u`, el tipo medio es 100 % y el límite de
la letra b) es `u`. Se comprueba la deducción por impuesto extranjero en `0`, `u - $0.01`,
`u` y `u + $0.01`, calculada desde el artículo 80 LIRPF.

```catala
#[test]
declaration scope InternationalDoubleTaxationZero_Oracle:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

scope InternationalDoubleTaxationZero_Oracle:
  definition deduction.foreign_tax_paid equals $0.00
  definition deduction.net_tax_liability equals $1,200.00
  definition deduction.total_gross_tax equals $1,200.00
  definition deduction.income_type_gross_tax equals $1,200.00
  definition deduction.taxable_base equals $1,200.00
  definition deduction.positive_income_components equals $1,200.00
  definition deduction.foreign_income equals $1,200.00
  assertion deduction.effective_average_tax_rate = Present content 1.0
  assertion deduction.effective_rate_limit = $1,200.00
  assertion deduction.international_double_taxation_deduction = $0.00
```

```catala
#[test]
declaration scope InternationalDoubleTaxationBelow_Oracle:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

scope InternationalDoubleTaxationBelow_Oracle:
  definition deduction.foreign_tax_paid equals $1,199.99
  definition deduction.net_tax_liability equals $1,200.00
  definition deduction.total_gross_tax equals $1,200.00
  definition deduction.income_type_gross_tax equals $1,200.00
  definition deduction.taxable_base equals $1,200.00
  definition deduction.positive_income_components equals $1,200.00
  definition deduction.foreign_income equals $1,200.00
  assertion deduction.effective_average_tax_rate = Present content 1.0
  assertion deduction.effective_rate_limit = $1,200.00
  assertion deduction.international_double_taxation_deduction = $1,199.99
```

```catala
#[test]
declaration scope InternationalDoubleTaxationAt_Oracle:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

scope InternationalDoubleTaxationAt_Oracle:
  definition deduction.foreign_tax_paid equals $1,200.00
  definition deduction.net_tax_liability equals $1,200.00
  definition deduction.total_gross_tax equals $1,200.00
  definition deduction.income_type_gross_tax equals $1,200.00
  definition deduction.taxable_base equals $1,200.00
  definition deduction.positive_income_components equals $1,200.00
  definition deduction.foreign_income equals $1,200.00
  assertion deduction.effective_average_tax_rate = Present content 1.0
  assertion deduction.effective_rate_limit = $1,200.00
  assertion deduction.international_double_taxation_deduction = $1,200.00
```

```catala
#[test]
declaration scope InternationalDoubleTaxationAbove_Oracle:
  output deduction scope Differential_deductions_2025.InternationalDoubleTaxation2025

scope InternationalDoubleTaxationAbove_Oracle:
  definition deduction.foreign_tax_paid equals $1,200.01
  definition deduction.net_tax_liability equals $1,200.00
  definition deduction.total_gross_tax equals $1,200.00
  definition deduction.income_type_gross_tax equals $1,200.00
  definition deduction.taxable_base equals $1,200.00
  definition deduction.positive_income_components equals $1,200.00
  definition deduction.foreign_income equals $1,200.00
  assertion deduction.effective_average_tax_rate = Present content 1.0
  assertion deduction.effective_rate_limit = $1,200.00
  assertion deduction.international_double_taxation_deduction = $1,200.00
```
