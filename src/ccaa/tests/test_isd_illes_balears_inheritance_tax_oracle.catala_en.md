> Using Isd_illes_balears_inheritance_tax

# W8-IB-16 · ISD 2026 · Illes Balears · Sucesiones · líquida e ingreso

Arts. 37 y 39. La líquida se agota al aplicar las deducciones estatales. Los pagos a cuenta y las liquidaciones parciales se restan después y pueden dejar un importe a ingresar negativo.

```catala
#[test]
declaration scope Test_IB16_Negative_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_Negative_Oracle:
  definition result.tax_after_bonuses equals -$0.01
  definition result.state_deductions equals $0.00
  definition result.partial_assessments equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_IB16_Zero_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_Zero_Oracle:
  definition result.tax_after_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.partial_assessments equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_IB16_Cent_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_Cent_Oracle:
  definition result.tax_after_bonuses equals $0.01
  definition result.state_deductions equals $0.00
  definition result.partial_assessments equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $0.01
  assertion result.tax_payable = $0.01
```

```catala
#[test]
declaration scope Test_IB16_PartialAndAdvance_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_PartialAndAdvance_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.state_deductions equals $100.00
  definition result.partial_assessments equals $300.00
  definition result.payments_on_account equals $50.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $550.00
```

```catala
#[test]
declaration scope Test_IB16_Overdeduction_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_Overdeduction_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.state_deductions equals $1,000.01
  definition result.partial_assessments equals $50.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$50.00
```

```catala
#[test]
declaration scope Test_IB16_PaymentsBelow_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_PaymentsBelow_Oracle:
  definition result.tax_after_bonuses equals $150.00
  definition result.state_deductions equals $50.00
  definition result.partial_assessments equals $50.00
  definition result.payments_on_account equals $49.99
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $0.01
```

```catala
#[test]
declaration scope Test_IB16_PaymentsEqual_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_PaymentsEqual_Oracle:
  definition result.tax_after_bonuses equals $150.00
  definition result.state_deductions equals $50.00
  definition result.partial_assessments equals $50.00
  definition result.payments_on_account equals $50.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_IB16_PaymentsAbove_Oracle:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_IB16_PaymentsAbove_Oracle:
  definition result.tax_after_bonuses equals $150.00
  definition result.state_deductions equals $50.00
  definition result.partial_assessments equals $50.00
  definition result.payments_on_account equals $50.01
  assertion result.net_tax = $100.00
  assertion result.tax_payable = -$0.01
```
