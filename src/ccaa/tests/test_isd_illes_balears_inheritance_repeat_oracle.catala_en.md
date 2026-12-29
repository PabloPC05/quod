> Using Isd_illes_balears_inheritance_repeat

# W8-IB-09 · ISD 2026 · Illes Balears · Sucesiones · transmisiones consecutivas

ADR 084 · CCAA_ILLES_BALEARS 31

Se admite el aniversario duodécimo y se excluye el día siguiente. Se comprueba el importe
satisfecho tanto en la segunda transmisión como en las posteriores con sustitución acreditada.

La primera transmisión carece de pago previo. En la tercera se aportan agregados los dos pagos
anteriores de 820,15 € y 429,90 €.

```catala
#[test]
declaration scope Test_W8IB09_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Negative_Oracle:
  definition result.prior_paid_tax equals -$0.01
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB09_FirstTransfer_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_FirstTransfer_Oracle:
  definition result.prior_paid_tax equals $0.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB09_Cent_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Cent_Oracle:
  definition result.prior_paid_tax equals $0.01
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.01)
  assertion (result.repeat_reduction_exact = 0.01)

#[test]
declaration scope Test_W8IB09_BeforeAnniversary_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_BeforeAnniversary_Oracle:
  definition result.prior_paid_tax equals $820.15
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-06-29|
  assertion (result.repeat_reduction = $820.15)
  assertion (result.repeat_reduction_exact = 820.15)

#[test]
declaration scope Test_W8IB09_SecondAtAnniversary_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_SecondAtAnniversary_Oracle:
  definition result.prior_paid_tax equals $820.15
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $820.15)
  assertion (result.repeat_reduction_exact = 820.15)

#[test]
declaration scope Test_W8IB09_AfterAnniversary_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_AfterAnniversary_Oracle:
  definition result.prior_paid_tax equals $820.15
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-07-01|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB09_ThirdWithReplacement_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_ThirdWithReplacement_Oracle:
  definition result.prior_paid_tax equals $1,250.05
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2016-02-29|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $1,250.05)
  assertion (result.repeat_reduction_exact = 1250.05)

#[test]
declaration scope Test_W8IB09_SameDay_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_SameDay_Oracle:
  definition result.prior_paid_tax equals $800.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2026-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $800.00)
  assertion (result.repeat_reduction_exact = 800.0)

#[test]
declaration scope Test_W8IB09_UnrelatedAssets_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_UnrelatedAssets_Oracle:
  definition result.prior_paid_tax equals $820.15
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals false
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB09_OtherHeir_Oracle:
  result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_OtherHeir_Oracle:
  definition result.prior_paid_tax equals $820.15
  definition result.descendant equals false
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)
```
