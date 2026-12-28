> Using Iivtnu_real_increase

# W7-PLV-01 · Coder · ADR 079

```catala
#[test]
declaration scope Test_PLV1_Land:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_Land:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (100.000000)
  assertion result.real_increase = Present content ($100.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_NotUrban:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_NotUrban:
  definition result.urban_or_special_land equals false
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (100.000000)
  assertion result.real_increase = Present content ($100.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_NoTransfer:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_NoTransfer:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals false
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (100.000000)
  assertion result.real_increase = Present content ($100.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_Excluded:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_Excluded:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals true
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (100.000000)
  assertion result.real_increase = Present content ($100.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_ExcludedAndLoss:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_ExcludedAndLoss:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals true
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $0
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (-100.000000)
  assertion result.real_increase = Present content (-$100.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_IncreaseBelow:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_IncreaseBelow:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $99.99
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (-0.010000)
  assertion result.real_increase = Present content (-$0.01)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_NoTitlesBelow:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_NoTitlesBelow:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $99.99
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals false
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (-0.010000)
  assertion result.real_increase = Present content (-$0.01)
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_IncreaseAt:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_IncreaseAt:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (0.000000)
  assertion result.real_increase = Present content ($0.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_NoTitlesAt:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_NoTitlesAt:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.00
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals false
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (0.000000)
  assertion result.real_increase = Present content ($0.00)
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_IncreaseAbove:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_IncreaseAbove:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.01
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (0.010000)
  assertion result.real_increase = Present content ($0.01)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_NoTitlesAbove:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_NoTitlesAbove:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.01
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals false
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (0.010000)
  assertion result.real_increase = Present content ($0.01)
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_Undeclared:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_Undeclared:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $0
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals false
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (-100.000000)
  assertion result.real_increase = Present content (-$100.00)
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_Assessed:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_Assessed:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Present content ($130)
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Present content ($250)
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (120.000000)
  assertion result.real_increase = Present content ($120.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_LowerAssessments:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_LowerAssessments:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Present content ($80)
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Present content ($180)
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (100.000000)
  assertion result.real_increase = Present content ($100.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_GiftAcquisition:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_GiftAcquisition:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Present content ($60)
  definition result.assessed_acquisition_value equals Present content ($55)
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (140.000000)
  assertion result.real_increase = Present content ($140.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_GiftTransfer:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_GiftTransfer:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Present content ($120)
  definition result.assessed_transfer_value equals Present content ($140)
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (40.000000)
  assertion result.real_increase = Present content ($40.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_BuiltGiftBoth:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_BuiltGiftBoth:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Present content ($80)
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Present content ($200)
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $50
  definition result.total_cadastral_value equals $200
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (0.25)
  assertion result.real_increase_exact = Present content (30.000000)
  assertion result.real_increase = Present content ($30.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_Indeterminate:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_Indeterminate:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $100
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Absent
  assertion result.real_increase_exact = Absent
  assertion result.real_increase = Absent
  assertion result.evidence_complete = false
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_SubCentIncrease:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_SubCentIncrease:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $100.01
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $25
  definition result.total_cadastral_value equals $100
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (0.25)
  assertion result.real_increase_exact = Present content (0.002500)
  assertion result.real_increase = Present content ($0.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_SubCentLoss:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_SubCentLoss:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $99.99
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $25
  definition result.total_cadastral_value equals $100
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (0.25)
  assertion result.real_increase_exact = Present content (-0.002500)
  assertion result.real_increase = Present content ($0.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_NoLand:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_NoLand:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $100
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (0.0)
  assertion result.real_increase_exact = Present content (0.000000)
  assertion result.real_increase = Present content ($0.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = true
  assertion result.subject_to_iivtnu = false

#[test]
declaration scope Test_PLV1_WholePlot:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_WholePlot:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $100
  definition result.total_cadastral_value equals $100
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (1.0)
  assertion result.real_increase_exact = Present content (100.000000)
  assertion result.real_increase = Present content ($100.00)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true

#[test]
declaration scope Test_PLV1_BelowWholePlot:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Test_PLV1_BelowWholePlot:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $99.99
  definition result.total_cadastral_value equals $100
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
  assertion result.land_share = Present content (0.9999)
  assertion result.real_increase_exact = Present content (99.990000)
  assertion result.real_increase = Present content ($99.99)
  assertion result.evidence_complete = true
  assertion result.no_increase_established = false
  assertion result.subject_to_iivtnu = true
```

## Precondiciones · ADR 079 §1

Cada caso de rechazo se ejecuta por separado con `clerk run -s Reject_…` y debe fallar por aserción.

```catala
declaration scope Reject_PLV1_ExcessShare:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Reject_PLV1_ExcessShare:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals true
  definition result.land_cadastral_value equals $100.01
  definition result.total_cadastral_value equals $100
  definition result.transfer_declared equals true
  definition result.titles_provided equals true

declaration scope Reject_PLV1_NegativeTransfer:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Reject_PLV1_NegativeTransfer:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Absent
  definition result.transfer_title_value equals -$0.01
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true

declaration scope Reject_PLV1_NegativeAssessment:
  output result scope Iivtnu_real_increase.IivtnuRealIncrease

scope Reject_PLV1_NegativeAssessment:
  definition result.urban_or_special_land equals true
  definition result.ownership_or_enjoyment_transfer equals true
  definition result.statutory_exclusion equals false
  definition result.acquisition_title_value equals $100
  definition result.acquisition_isd_value equals Absent
  definition result.assessed_acquisition_value equals Present content (-$0.01)
  definition result.transfer_title_value equals $200
  definition result.transfer_isd_value equals Absent
  definition result.assessed_transfer_value equals Absent
  definition result.includes_building equals false
  definition result.land_cadastral_value equals $0
  definition result.total_cadastral_value equals $0
  definition result.transfer_declared equals true
  definition result.titles_provided equals true
```
