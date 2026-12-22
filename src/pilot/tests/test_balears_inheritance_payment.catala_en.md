> Using Balears_inheritance_payment

# Pruebas de CCAA_ILLES_BALEARS:2026:art-39

```catala
#[test]
declaration scope Test_BalearsInheritancePayment_1:
  output result scope Balears_inheritance_payment.BalearsInheritancePayment

scope Test_BalearsInheritancePayment_1:
  definition result.net_charge equals $100.00
  definition result.partial_settlements equals $0.00
  definition result.other_payments equals $0.00
  assertion result.payable = $100.00

#[test]
declaration scope Test_BalearsInheritancePayment_2:
  output result scope Balears_inheritance_payment.BalearsInheritancePayment

scope Test_BalearsInheritancePayment_2:
  definition result.net_charge equals $100.00
  definition result.partial_settlements equals $30.00
  definition result.other_payments equals $0.00
  assertion result.payable = $70.00

#[test]
declaration scope Test_BalearsInheritancePayment_3:
  output result scope Balears_inheritance_payment.BalearsInheritancePayment

scope Test_BalearsInheritancePayment_3:
  definition result.net_charge equals $100.00
  definition result.partial_settlements equals $0.00
  definition result.other_payments equals $30.00
  assertion result.payable = $70.00

#[test]
declaration scope Test_BalearsInheritancePayment_4:
  output result scope Balears_inheritance_payment.BalearsInheritancePayment

scope Test_BalearsInheritancePayment_4:
  definition result.net_charge equals $100.00
  definition result.partial_settlements equals $30.00
  definition result.other_payments equals $69.99
  assertion result.payable = $0.01

#[test]
declaration scope Test_BalearsInheritancePayment_5:
  output result scope Balears_inheritance_payment.BalearsInheritancePayment

scope Test_BalearsInheritancePayment_5:
  definition result.net_charge equals $100.00
  definition result.partial_settlements equals $30.00
  definition result.other_payments equals $70.00
  assertion result.payable = $0.00

#[test]
declaration scope Test_BalearsInheritancePayment_6:
  output result scope Balears_inheritance_payment.BalearsInheritancePayment

scope Test_BalearsInheritancePayment_6:
  definition result.net_charge equals $0.00
  definition result.partial_settlements equals $0.00
  definition result.other_payments equals $0.00
  assertion result.payable = $0.00
```
