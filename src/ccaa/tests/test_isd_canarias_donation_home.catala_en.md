> Using Isd_canarias_donation_home
> Using Fiscal_types

# W8-CA-11 · Coder · ADR 083 · ISD 2026 · Canarias · Donaciones · vivienda, construcción o rehabilitación

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA11_Negative.
declaration scope Reject_CA11_Negative:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Reject_CA11_Negative:
  definition result.donation_amount equals -$0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true

#[test]
declaration scope Test_CA11_Zero:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Zero:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Cent:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Cent:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01

#[test]
declaration scope Test_CA11_NoneZero:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_NoneZero:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_NoneBelow:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_NoneBelow:
  definition result.donation_amount equals $24,039.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $20,433.99

#[test]
declaration scope Test_CA11_NoneAt:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_NoneAt:
  definition result.donation_amount equals $24,040.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $20,434.00

#[test]
declaration scope Test_CA11_NoneAbove:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_NoneAbove:
  definition result.donation_amount equals $24,040.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $20,434.00

#[test]
declaration scope Test_CA11_NoneBalance:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_NoneBalance:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $23,990.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $42.50

#[test]
declaration scope Test_CA11_NoneExhausted:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_NoneExhausted:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $24,041.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Between33And65Zero:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Between33And65Zero:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Between33And65Below:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Between33And65Below:
  definition result.donation_amount equals $25,241.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $22,717.79

#[test]
declaration scope Test_CA11_Between33And65At:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Between33And65At:
  definition result.donation_amount equals $25,242.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $22,717.80

#[test]
declaration scope Test_CA11_Between33And65Above:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Between33And65Above:
  definition result.donation_amount equals $25,242.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $22,717.80

#[test]
declaration scope Test_CA11_Between33And65Balance:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Between33And65Balance:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $25,192.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $45.00

#[test]
declaration scope Test_CA11_Between33And65Exhausted:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Between33And65Exhausted:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $25,243.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_AtLeast65Zero:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_AtLeast65Zero:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_AtLeast65Below:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_AtLeast65Below:
  definition result.donation_amount equals $26,443.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $25,121.79

#[test]
declaration scope Test_CA11_AtLeast65At:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_AtLeast65At:
  definition result.donation_amount equals $26,444.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $25,121.80

#[test]
declaration scope Test_CA11_AtLeast65Above:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_AtLeast65Above:
  definition result.donation_amount equals $26,444.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $25,121.80

#[test]
declaration scope Test_CA11_AtLeast65Balance:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_AtLeast65Balance:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $26,394.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $47.50

#[test]
declaration scope Test_CA11_AtLeast65Exhausted:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_AtLeast65Exhausted:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $26,445.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Age0:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Age0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_Age34:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Age34:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_Age35:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Age35:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Age36:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Age36:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Missing_from_ascendant_or_foster_parent:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Missing_from_ascendant_or_foster_parent:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals false
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Missing_purpose_in_public_deed:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Missing_purpose_in_public_deed:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals false
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Missing_first_home:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Missing_first_home:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals false
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Missing_fully_applied_to_limit:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Missing_fully_applied_to_limit:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals false
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Missing_home_retention_met:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Missing_home_retention_met:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals false
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_PurchasePrior:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_PurchasePrior:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2026-08-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_StartPrior:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_StartPrior:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2026-08-30|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-07-31|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_PurchaseSame:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_PurchaseSame:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2026-08-31|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_StartSame:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_StartSame:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2026-08-31|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-07-31|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_PurchaseBefore:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_PurchaseBefore:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-27|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_StartBefore:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_StartBefore:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-27|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-07-31|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_PurchaseAt:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_PurchaseAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_StartAt:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_StartAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-07-31|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_PurchaseAfter:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_PurchaseAfter:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-03-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_StartAfter:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_StartAfter:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-03-01|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-07-31|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_CompletionAbsent:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_CompletionAbsent:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_CompletionBefore:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_CompletionBefore:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2029-02-27|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_CompletionAt:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_CompletionAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2029-02-28|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_CompletionAfter:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_CompletionAfter:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2029-03-01|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_Interrupted:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Interrupted:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-02-29|
  definition result.no_attributable_interruption equals false
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA11_InvalidCompletion.
declaration scope Reject_CA11_InvalidCompletion:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Reject_CA11_InvalidCompletion:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-08-31|
  definition result.purchase_or_start_date equals |2027-02-28|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2027-01-31|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA11_Degree0:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Degree0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals
    let degree equals 0% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-01|
  definition result.purchase_or_start_date equals |2026-04-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_Degree32_99:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Degree32_99:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals
    let degree equals 32.99% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-01|
  definition result.purchase_or_start_date equals |2026-04-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_Degree33:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Degree33:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals
    let degree equals 33% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-01|
  definition result.purchase_or_start_date equals |2026-04-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $90.00

#[test]
declaration scope Test_CA11_Degree33_01:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Degree33_01:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals
    let degree equals 33.01% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-01|
  definition result.purchase_or_start_date equals |2026-04-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $90.00

#[test]
declaration scope Test_CA11_Degree64_99:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Degree64_99:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals
    let degree equals 64.99% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-01|
  definition result.purchase_or_start_date equals |2026-04-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $90.00

#[test]
declaration scope Test_CA11_Degree65:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Degree65:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals
    let degree equals 65% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-01|
  definition result.purchase_or_start_date equals |2026-04-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $95.00

#[test]
declaration scope Test_CA11_Degree65_01:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_Degree65_01:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals
    let degree equals 65.01% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-01|
  definition result.purchase_or_start_date equals |2026-04-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $95.00

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA11_RetentionBefore:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_RetentionBefore:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-02-01|
  definition result.purchase_or_start_date equals |2026-06-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals
    |2031-06-29| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_CA11_RetentionAt:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_RetentionAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-02-01|
  definition result.purchase_or_start_date equals |2026-06-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals
    |2031-06-30| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.first_home_donation_reduction = $85.00

#[test]
declaration scope Test_CA11_RetentionAfter:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift

scope Test_CA11_RetentionAfter:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-02-01|
  definition result.purchase_or_start_date equals |2026-06-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals
    |2031-07-01| >= (Date.add_round_down of |2026-06-30|, 5 year)
  assertion result.first_home_donation_reduction = $85.00
```
