> Using Navarre_double_taxation_deduction

# Tests de frontera — W2-NA-39

Se prueban la base general o del ahorro nula como divisor cero y dinero negativo en la cuota, impuesto extranjero y rentas extranjeras.

```catala
#[test]
declaration scope Test_W2NA39_BaseGeneralCero:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction

scope Test_W2NA39_BaseGeneralCero:
  definition result.net_tax_liability equals $500.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.foreign_tax_paid equals $100.00
  definition result.foreign_income_general equals $2,000.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2NA39_BasesCero:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction

scope Test_W2NA39_BasesCero:
  definition result.net_tax_liability equals $500.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.foreign_tax_paid equals $100.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA39_Negativos:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction

scope Test_W2NA39_Negativos:
  definition result.net_tax_liability equals -$50.00
  definition result.general_taxable_base equals -$100.00
  definition result.savings_taxable_base equals $0.00
  definition result.foreign_tax_paid equals -$10.00
  definition result.foreign_income_general equals -$20.00
  definition result.foreign_income_savings equals -$5.00
  assertion result.double_taxation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA39_DeduccionAcotada:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction

scope Test_W2NA39_DeduccionAcotada:
  definition result.net_tax_liability equals $500.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.foreign_tax_paid equals $100.00
  definition result.foreign_income_general equals $2,000.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $100.00
```
