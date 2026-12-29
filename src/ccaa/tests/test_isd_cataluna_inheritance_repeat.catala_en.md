> Using Isd_cataluna_inheritance_repeat

# W8-CT-17 · Pruebas de CataloniaIsdInheritanceRepeat

```catala
#[test]
declaration scope Test_W8CT17_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_AmountZero:
  definition result.prior_paid_tax equals $0.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_AmountBelow:
  definition result.prior_paid_tax equals -$0.01
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_AmountAt:
  definition result.prior_paid_tax equals $0.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_AmountAbove:
  definition result.prior_paid_tax equals $0.01
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $40.00
  assertion result.repeat_reduction_exact = 40.0

#[test]
declaration scope Test_W8CT17_Coder_NextYearZero:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_NextYearZero:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2026-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_NextYearBelow:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_NextYearBelow:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2024-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $24.00
  assertion result.repeat_reduction_exact = 24.0

#[test]
declaration scope Test_W8CT17_Coder_NextYearAt:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_NextYearAt:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-01-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $40.00
  assertion result.repeat_reduction_exact = 40.0

#[test]
declaration scope Test_W8CT17_Coder_NextYearAbove:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_NextYearAbove:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-01-02|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $40.00
  assertion result.repeat_reduction_exact = 40.0

#[test]
declaration scope Test_W8CT17_Coder_SameYear:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_SameYear:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2026-01-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $1.00
  assertion result.repeat_reduction_exact = 1.0

#[test]
declaration scope Test_W8CT17_Coder_NextDay:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_NextDay:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-01-01|
  assertion result.repeat_reduction = $40.00
  assertion result.repeat_reduction_exact = 40.0

#[test]
declaration scope Test_W8CT17_Coder_EndNextYear:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_EndNextYear:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-01-01|
  definition result.accrual_date equals |2026-12-31|
  assertion result.repeat_reduction = $40.00
  assertion result.repeat_reduction_exact = 40.0

#[test]
declaration scope Test_W8CT17_Coder_FiveYearsZero:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_FiveYearsZero:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2026-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_FiveYearsBelow:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_FiveYearsBelow:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2021-06-29|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $8.00
  assertion result.repeat_reduction_exact = 8.0

#[test]
declaration scope Test_W8CT17_Coder_FiveYearsAt:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_FiveYearsAt:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2021-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $8.00
  assertion result.repeat_reduction_exact = 8.0

#[test]
declaration scope Test_W8CT17_Coder_FiveYearsAbove:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_FiveYearsAbove:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2021-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $24.00
  assertion result.repeat_reduction_exact = 24.0

#[test]
declaration scope Test_W8CT17_Coder_TenYearsZero:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_TenYearsZero:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2026-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_TenYearsBelow:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_TenYearsBelow:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2016-06-29|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_TenYearsAt:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_TenYearsAt:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2016-06-30|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $8.00
  assertion result.repeat_reduction_exact = 8.0

#[test]
declaration scope Test_W8CT17_Coder_TenYearsAbove:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_TenYearsAbove:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2016-07-01|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $8.00
  assertion result.repeat_reduction_exact = 8.0

#[test]
declaration scope Test_W8CT17_Coder_PaidHigher:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_PaidHigher:
  definition result.prior_paid_tax equals $41.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $41.00
  assertion result.repeat_reduction_exact = 41.0

#[test]
declaration scope Test_W8CT17_Coder_Exhausted:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_Exhausted:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 100.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $1.00
  assertion result.repeat_reduction_exact = 1.0

#[test]
declaration scope Test_W8CT17_Coder_ExactRemainder:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_ExactRemainder:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.01
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $40.00
  assertion result.repeat_reduction_exact = 39.995

#[test]
declaration scope Test_W8CT17_Coder_WithoutDirectRelativeOrSpouse:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_WithoutDirectRelativeOrSpouse:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals false
  definition result.matching_or_subrogated equals true
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT17_Coder_WithoutMatchingOrSubrogated:
  output result scope Isd_cataluna_inheritance_repeat.CataloniaIsdInheritanceRepeat

scope Test_W8CT17_Coder_WithoutMatchingOrSubrogated:
  definition result.prior_paid_tax equals $1.00
  definition result.real_value equals $100.00
  definition result.other_asset_reductions equals 20.0
  definition result.direct_relative_or_spouse equals true
  definition result.matching_or_subrogated equals false
  definition result.previous_transfer_date equals |2025-12-31|
  definition result.accrual_date equals |2026-06-30|
  assertion result.repeat_reduction = $0.00
  assertion result.repeat_reduction_exact = 0.0
```
