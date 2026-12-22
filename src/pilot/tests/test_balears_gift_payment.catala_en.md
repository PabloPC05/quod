> Using Balears_gift_payment

# Pruebas de CCAA_ILLES_BALEARS:2026:art-55

```catala
#[test]
declaration scope Test_BalearsGiftPayment_1:
  output result scope Balears_gift_payment.BalearsGiftPayment

scope Test_BalearsGiftPayment_1:
  definition result.net_charge equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.payment = $0.00

#[test]
declaration scope Test_BalearsGiftPayment_2:
  output result scope Balears_gift_payment.BalearsGiftPayment

scope Test_BalearsGiftPayment_2:
  definition result.net_charge equals $75.00
  definition result.payments_on_account equals $0.00
  assertion result.payment = $75.00

#[test]
declaration scope Test_BalearsGiftPayment_3:
  output result scope Balears_gift_payment.BalearsGiftPayment

scope Test_BalearsGiftPayment_3:
  definition result.net_charge equals $100.00
  definition result.payments_on_account equals $35.00
  assertion result.payment = $65.00

#[test]
declaration scope Test_BalearsGiftPayment_4:
  output result scope Balears_gift_payment.BalearsGiftPayment

scope Test_BalearsGiftPayment_4:
  definition result.net_charge equals $99.99
  definition result.payments_on_account equals $99.98
  assertion result.payment = $0.01

#[test]
declaration scope Test_BalearsGiftPayment_5:
  output result scope Balears_gift_payment.BalearsGiftPayment

scope Test_BalearsGiftPayment_5:
  definition result.net_charge equals $100.00
  definition result.payments_on_account equals $100.00
  assertion result.payment = $0.00
```
