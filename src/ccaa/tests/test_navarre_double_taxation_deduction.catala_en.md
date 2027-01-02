> Using Navarre_double_taxation_deduction

# Tests de frontera — W2-NA-39

Se prueban la base general o del ahorro nula como divisor cero y dinero negativo en la cuota, impuesto extranjero y rentas extranjeras.

```catala
#[test]
declaration scope Test_W2NA39_BaseGeneralCero:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction

scope Test_W2NA39_BaseGeneralCero:
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $500.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.foreign_tax_paid equals $100.00
  definition result.foreign_income_general equals $2,000.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA39_BasesCero:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction

scope Test_W2NA39_BasesCero:
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $500.00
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
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals -$50.00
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
  definition result.savings_net_tax_liability equals $0.00
  definition result.general_net_tax_liability equals $500.00
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.foreign_tax_paid equals $100.00
  definition result.foreign_income_general equals $2,000.00
  definition result.foreign_income_savings equals $0.00
  assertion result.double_taxation_deduction = $100.00
```
```catala
#[test]
declaration scope Test_W2NA39_Separate_Savings_Rate:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_W2NA39_Separate_Savings_Rate:
  definition result.foreign_tax_paid equals $500.00
  definition result.general_net_tax_liability equals $0.00
  definition result.savings_net_tax_liability equals $500.00
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $200.00
  assertion result.double_taxation_deduction = $100.00
  assertion result.effective_average_tax_rate = Present content 0.5
```

# Regresión precedencia `of` (art. 67.2 LF Navarra): el suelo $0 de la cuota líquida en
# `effective_average_tax_rate` debe aplicar a la SUMA (general + ahorro), no solo a la parte
# general. Con el agrupamiento anterior, `Money.max of $0.00, A + B` se leía como
# `(Money.max of $0.00, A) + B`: con cuota líquida general negativa (devolución) y ahorro
# positiva, el tipo resultante era mayor que el legal.

```catala
#[test]
declaration scope Test_W2NA39_Negative_General_Net_Tax:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_W2NA39_Negative_General_Net_Tax:
  # Art. 67.2: tipo medio efectivo = 100 × cuota líquida / base liquidable.
  # Cuota líquida total = −100 + 500 = 400; base total = 1.000 + 1.000 = 2.000.
  # Tipo correcto: 100 × 400 / 2.000 = 20% → 0.20.
  # Con el agrupamiento anterior: max(0, −100) + 500 = 500 → 100 × 500 / 2.000 = 25% → 0.25.
  definition result.foreign_tax_paid equals $0.00
  definition result.general_net_tax_liability equals -$100.00
  definition result.savings_net_tax_liability equals $500.00
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  assertion result.effective_average_tax_rate = Present content 0.2
```

```catala
#[test]
declaration scope Test_W2NA39_Negative_Total_Net_Tax:
  output result scope Navarre_double_taxation_deduction.NavarreDoubleTaxationDeduction
scope Test_W2NA39_Negative_Total_Net_Tax:
  # Cuota líquida total negativa: −300 + 100 = −200 → suelo $0 → tipo 0.
  # Con el agrupamiento anterior: max(0, −300) + 100 = 100 → tipo 100 × 100 / 2.000 = 5% → 0.05.
  definition result.foreign_tax_paid equals $0.00
  definition result.general_net_tax_liability equals -$300.00
  definition result.savings_net_tax_liability equals $100.00
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.foreign_income_general equals $0.00
  definition result.foreign_income_savings equals $0.00
  assertion result.effective_average_tax_rate = Present content 0.0
```
