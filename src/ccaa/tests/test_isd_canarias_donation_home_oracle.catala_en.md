> Using Isd_canarias_donation_home
> Using Fiscal_types

# W8-CA-11 · Oracle · Donaciones · vivienda, construcción o rehabilitación

BOC-j-2009-90008, arts. 26 ter. ADR 083, §§ 1, 2 y 7.

A las tres bandas de discapacidad les corresponden máximos de 20.434 €, 22.717,80 € y 25.121,80 €. Se descuenta la base consumida antes de aplicar el porcentaje. El semestre comienza en la primera entrega y el bienio en el inicio de obra. El llamador acredita la permanencia desde la compra o el fin de las obras.

## Primera vivienda y límites por discapacidad

```catala
#[test]
declaration scope Test_W8_CA_11_Band0Zero_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band0Zero_Oracle:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Band0Below_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band0Below_Oracle:
  definition result.donation_amount equals $24,039.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $20,433.99

#[test]
declaration scope Test_W8_CA_11_Band0At_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band0At_Oracle:
  definition result.donation_amount equals $24,040.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $20,434.00

#[test]
declaration scope Test_W8_CA_11_Band0Above_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band0Above_Oracle:
  definition result.donation_amount equals $24,040.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $20,434.00

#[test]
declaration scope Test_W8_CA_11_Band0Consumed_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band0Consumed_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $24,040.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Band1Zero_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band1Zero_Oracle:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Band1Below_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band1Below_Oracle:
  definition result.donation_amount equals $25,241.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $22,717.79

#[test]
declaration scope Test_W8_CA_11_Band1At_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band1At_Oracle:
  definition result.donation_amount equals $25,242.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $22,717.80

#[test]
declaration scope Test_W8_CA_11_Band1Above_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band1Above_Oracle:
  definition result.donation_amount equals $25,242.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $22,717.80

#[test]
declaration scope Test_W8_CA_11_Band1Consumed_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band1Consumed_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $25,242.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Band2Zero_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band2Zero_Oracle:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Band2Below_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band2Below_Oracle:
  definition result.donation_amount equals $26,443.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $25,121.79

#[test]
declaration scope Test_W8_CA_11_Band2At_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band2At_Oracle:
  definition result.donation_amount equals $26,444.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $25,121.80

#[test]
declaration scope Test_W8_CA_11_Band2Above_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band2Above_Oracle:
  definition result.donation_amount equals $26,444.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $25,121.80

#[test]
declaration scope Test_W8_CA_11_Band2Consumed_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Band2Consumed_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $26,444.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Cent_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Cent_Oracle:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01

# Base ya consumida rectificada a 24.039,99 €.
#[test]
declaration scope Test_W8_CA_11_CorrectedBalance_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_CorrectedBalance_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals ($24,040.00 + (-$0.01))
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.01

#[test]
declaration scope Test_W8_CA_11_SeveralDonors_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_SeveralDonors_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $20,000.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $3,434.00

#[test]
declaration scope Test_W8_CA_11_BelowAge_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_BelowAge_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_11_AtAge_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_AtAge_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_AboveAge_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_AboveAge_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Unrelated_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Unrelated_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals false
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_NoPurpose_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_NoPurpose_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals false
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_OtherHome_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_OtherHome_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals false
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_PartialUse_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_PartialUse_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals false
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_SaleBeforeFiveYears_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_SaleBeforeFiveYears_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals false
  assertion result.first_home_donation_reduction = $0.00

# Acogimiento permanente acreditado conforme al art. 24 bis.5.
#[test]
declaration scope Test_W8_CA_11_FosterParent_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_FosterParent_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $9,000.00

# Se acredita el cumplimiento de los cinco años desde la compra.
#[test]
declaration scope Test_W8_CA_11_FiveYears_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_FiveYears_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 32
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_11_BeforeSixMonths_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_BeforeSixMonths_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-29|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_11_AfterSixMonths_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_AfterSixMonths_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-10-01|
  definition result.construction_or_rehabilitation equals false
  definition result.completion_date equals Absent
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00
```

## Inicio y final de construcción o rehabilitación

```catala
#[test]
declaration scope Test_W8_CA_11_BeforeTwoYears_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_BeforeTwoYears_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-09-29|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_11_TwoYears_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_TwoYears_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-09-30|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $8,500.00

#[test]
declaration scope Test_W8_CA_11_AfterTwoYears_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_AfterTwoYears_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-10-01|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_LateStart_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_LateStart_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-10-01|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-09-30|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_Interrupted_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_Interrupted_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-09-30|
  definition result.no_attributable_interruption equals false
  definition result.home_retention_met equals true
  assertion result.first_home_donation_reduction = $0.00

#[test]
declaration scope Test_W8_CA_11_NotRetained_Oracle:
  output result scope Isd_canarias_donation_home.IsdCanariasHomeGift
scope Test_W8_CA_11_NotRetained_Oracle:
  definition result.donation_amount equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant_or_foster_parent equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.purpose_in_public_deed equals true
  definition result.first_home equals true
  definition result.fully_applied_to_limit equals true
  definition result.first_donation_date equals |2026-03-31|
  definition result.purchase_or_start_date equals |2026-09-30|
  definition result.construction_or_rehabilitation equals true
  definition result.completion_date equals Present content |2028-09-30|
  definition result.no_attributable_interruption equals true
  definition result.home_retention_met equals false
  assertion result.first_home_donation_reduction = $0.00
```
