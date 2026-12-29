> Using Isd_cataluna_inheritance_repeat

# W8-CT-17 · sobreimposición decenal

El art. 631-29 compara la cuota pagada con el 50 %, 30 % o 10 % del remanente. Se distingue el año natural siguiente del aniversario y se prueban ambos lados de los cinco y diez años.

```catala
#[test]
declaration scope Test_W8CT17_LessThanYear_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_LessThanYear_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_OneYear_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_OneYear_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_OverYearSameCalendarBand_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_OverYearSameCalendarBand_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-29|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_StartOfPreviousYear_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_StartOfPreviousYear_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-01-01|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_EarlierCalendarYear_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_EarlierCalendarYear_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2024-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $30.00)
  assertion (result.repeat_reduction_exact = 30.0)
```

```catala
#[test]
declaration scope Test_W8CT17_UnderFive_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_UnderFive_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2021-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $30.00)
  assertion (result.repeat_reduction_exact = 30.0)
```

```catala
#[test]
declaration scope Test_W8CT17_Five_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Five_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2021-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $10.00)
  assertion (result.repeat_reduction_exact = 10.0)
```

```catala
#[test]
declaration scope Test_W8CT17_OverFive_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_OverFive_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2021-06-29|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $10.00)
  assertion (result.repeat_reduction_exact = 10.0)
```

```catala
#[test]
declaration scope Test_W8CT17_UnderTen_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_UnderTen_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2016-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $10.00)
  assertion (result.repeat_reduction_exact = 10.0)
```

```catala
#[test]
declaration scope Test_W8CT17_Ten_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Ten_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2016-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $10.00)
  assertion (result.repeat_reduction_exact = 10.0)
```

```catala
#[test]
declaration scope Test_W8CT17_OverTen_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_OverTen_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2016-06-29|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT17_NoTimeOrTax_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_NoTimeOrTax_Oracle:
  definition result.prior_paid_tax equals $0.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2026-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT17_NextCalendarDay_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_NextCalendarDay_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_LeapDay_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_LeapDay_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2024-02-29|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $30.00)
  assertion (result.repeat_reduction_exact = 30.0)
```

```catala
#[test]
declaration scope Test_W8CT17_NegativePaid_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_NegativePaid_Oracle:
  definition result.prior_paid_tax equals -$0.01
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT17_NoTax_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_NoTax_Oracle:
  definition result.prior_paid_tax equals $0.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT17_FirstCent_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_FirstCent_Oracle:
  definition result.prior_paid_tax equals $0.01
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_LowerPaid_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_LowerPaid_Oracle:
  definition result.prior_paid_tax equals $49.99
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_Tie_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Tie_Oracle:
  definition result.prior_paid_tax equals $50.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.00)
  assertion (result.repeat_reduction_exact = 50.0)
```

```catala
#[test]
declaration scope Test_W8CT17_HigherPaid_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_HigherPaid_Oracle:
  definition result.prior_paid_tax equals $50.01
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.01)
  assertion (result.repeat_reduction_exact = 50.01)
```

```catala
#[test]
declaration scope Test_W8CT17_NoRemainingValue_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_NoRemainingValue_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 120.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $1.00)
  assertion (result.repeat_reduction_exact = 1.0)
```

```catala
#[test]
declaration scope Test_W8CT17_FractionalRemainder_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_FractionalRemainder_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 19.988
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $50.01)
  assertion (result.repeat_reduction_exact = 50.006)
```

```catala
#[test]
declaration scope Test_W8CT17_UnprovenSubrogation_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_UnprovenSubrogation_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals false
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT17_NotDirect_Oracle:
  result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_NotDirect_Oracle:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $120.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals false
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion (result.repeat_reduction = $0.00)
  assertion (result.repeat_reduction_exact = 0.0)
```
