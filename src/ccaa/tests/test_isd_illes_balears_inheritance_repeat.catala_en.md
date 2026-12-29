> Using Isd_illes_balears_inheritance_repeat

# W8-IB-09 · Pruebas del Coder · transmisiones consecutivas

```catala
#[test]
declaration scope Test_W8IB09_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_ZeroBelow:
  definition result.prior_paid_tax equals -$0.01
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_ZeroAt:
  definition result.prior_paid_tax equals $0.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_ZeroAbove:
  definition result.prior_paid_tax equals $0.01
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $0.01
  assertion result.repeat_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_Before:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_Before:
  definition result.prior_paid_tax equals $5,100.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-01-30|
  assertion result.repeat_reduction = $5,100.00
  assertion result.repeat_reduction_exact = 5100.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_At:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_At:
  definition result.prior_paid_tax equals $5,100.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $5,100.00
  assertion result.repeat_reduction_exact = 5100.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_After:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_After:
  definition result.prior_paid_tax equals $5,100.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-02-01|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_WrongOrder:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_WrongOrder:
  definition result.prior_paid_tax equals $5,100.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2026-02-01|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_SameDay:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_SameDay:
  definition result.prior_paid_tax equals $5,100.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2026-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $5,100.00
  assertion result.repeat_reduction_exact = 5100.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_NotDescendant:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_NotDescendant:
  definition result.prior_paid_tax equals $5,100.00
  definition result.descendant equals false
  definition result.matching_or_replaced_assets equals true
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB09_Coder_UnprovenReplacement:
  output result scope Isd_illes_balears_inheritance_repeat.BalearicIslandsIsdInheritanceRepeat

scope Test_W8IB09_Coder_UnprovenReplacement:
  definition result.prior_paid_tax equals $5,100.00
  definition result.descendant equals true
  definition result.matching_or_replaced_assets equals false
  definition result.prior_transfer_date equals |2014-01-31|
  definition result.accrual_date equals |2026-01-31|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0
```
