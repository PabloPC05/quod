> Using Galicia_isd_inheritance_liquidation
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W7-SUC-03 · Coder · ADR 079

```catala
#[test]
declaration scope Test_SUC3_InheritanceLiving:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_InheritanceLiving:
  definition result.succession_kind equals OrdinaryInheritance
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Absent
  assertion result.present_transfer = false
  assertion result.accrual_date = Absent
  assertion result.transferor_gain_or_loss_excluded = false

#[test]
declaration scope Test_SUC3_InheritanceSameDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_InheritanceSameDay:
  definition result.succession_kind equals OrdinaryInheritance
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Present content (|2026-01-01|)
  assertion result.present_transfer = false
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_InheritanceNextDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_InheritanceNextDay:
  definition result.succession_kind equals OrdinaryInheritance
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Present content (|2026-01-02|)
  assertion result.present_transfer = false
  assertion result.accrual_date = Present content (|2026-01-02|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_InheritanceYearEnd:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_InheritanceYearEnd:
  definition result.succession_kind equals OrdinaryInheritance
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Present content (|2026-12-31|)
  assertion result.present_transfer = false
  assertion result.accrual_date = Present content (|2026-12-31|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_PresentLiving:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_PresentLiving:
  definition result.succession_kind equals PresentImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Absent
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_PresentSameDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_PresentSameDay:
  definition result.succession_kind equals PresentImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-01-01|)
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_PresentNextDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_PresentNextDay:
  definition result.succession_kind equals PresentImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-01-02|)
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_PresentYearEnd:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_PresentYearEnd:
  definition result.succession_kind equals PresentImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-12-31|)
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_DeferredLiving:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_DeferredLiving:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Absent
  assertion result.present_transfer = false
  assertion result.accrual_date = Absent
  assertion result.transferor_gain_or_loss_excluded = false

#[test]
declaration scope Test_SUC3_DeferredSameDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_DeferredSameDay:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-01-01|)
  assertion result.present_transfer = false
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_DeferredNextDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_DeferredNextDay:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-01-02|)
  assertion result.present_transfer = false
  assertion result.accrual_date = Present content (|2026-01-02|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_DeferredYearEnd:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_DeferredYearEnd:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-12-31|)
  assertion result.present_transfer = false
  assertion result.accrual_date = Present content (|2026-12-31|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_ApartacionLiving:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_ApartacionLiving:
  definition result.succession_kind equals ApartacionAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Absent
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_ApartacionSameDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_ApartacionSameDay:
  definition result.succession_kind equals ApartacionAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-01-01|)
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_ApartacionNextDay:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_ApartacionNextDay:
  definition result.succession_kind equals ApartacionAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-01-02|)
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_ApartacionYearEnd:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Test_SUC3_ApartacionYearEnd:
  definition result.succession_kind equals ApartacionAgreement
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Present content (|2026-12-31|)
  assertion result.present_transfer = true
  assertion result.accrual_date = Present content (|2026-01-01|)
  assertion result.transferor_gain_or_loss_excluded = true

#[test]
declaration scope Test_SUC3_Art9GroupIIRow1Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow1Below:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow1At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow1At:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow1Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow1Above:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow1MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow1MarginalRate:
  definition result.taxable_base equals $100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $5.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $5.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow2Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow2Below:
  definition result.taxable_base equals $49,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $49,999.99
  assertion result.theoretical_taxable_base = $49,999.99
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow2At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow2At:
  definition result.taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.00
  assertion result.theoretical_taxable_base = $50,000.00
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow2Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow2Above:
  definition result.taxable_base equals $50,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,000.01
  assertion result.theoretical_taxable_base = $50,000.01
  assertion result.gross_tax = $2,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $2,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow2MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow2MarginalRate:
  definition result.taxable_base equals $50,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $50,100.00
  assertion result.theoretical_taxable_base = $50,100.00
  assertion result.gross_tax = $2,507.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $2,507.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,507.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow3Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow3Below:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $124,999.99
  assertion result.theoretical_taxable_base = $124,999.99
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $7,750.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,750.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow3At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow3At:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $125,000.00
  assertion result.theoretical_taxable_base = $125,000.00
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $7,750.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,750.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow3Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow3Above:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $125,000.01
  assertion result.theoretical_taxable_base = $125,000.01
  assertion result.gross_tax = $7,750.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $7,750.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,750.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow3MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow3MarginalRate:
  definition result.taxable_base equals $125,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $125,100.00
  assertion result.theoretical_taxable_base = $125,100.00
  assertion result.gross_tax = $7,759.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $7,759.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,759.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow4Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow4Below:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $299,999.99
  assertion result.theoretical_taxable_base = $299,999.99
  assertion result.gross_tax = $23,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $23,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow4At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow4At:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $300,000.00
  assertion result.theoretical_taxable_base = $300,000.00
  assertion result.gross_tax = $23,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $23,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow4Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow4Above:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $300,000.01
  assertion result.theoretical_taxable_base = $300,000.01
  assertion result.gross_tax = $23,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $23,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow4MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow4MarginalRate:
  definition result.taxable_base equals $300,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $300,100.00
  assertion result.theoretical_taxable_base = $300,100.00
  assertion result.gross_tax = $23,511.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $23,511.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $23,511.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow5Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow5Below:
  definition result.taxable_base equals $799,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $799,999.99
  assertion result.theoretical_taxable_base = $799,999.99
  assertion result.gross_tax = $78,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $78,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow5At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow5At:
  definition result.taxable_base equals $800,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $800,000.00
  assertion result.theoretical_taxable_base = $800,000.00
  assertion result.gross_tax = $78,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $78,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow5Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow5Above:
  definition result.taxable_base equals $800,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $800,000.01
  assertion result.theoretical_taxable_base = $800,000.01
  assertion result.gross_tax = $78,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $78,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow5MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow5MarginalRate:
  definition result.taxable_base equals $800,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $800,100.00
  assertion result.theoretical_taxable_base = $800,100.00
  assertion result.gross_tax = $78,515.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $78,515.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $78,515.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow6Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow6Below:
  definition result.taxable_base equals $1,599,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,599,999.99
  assertion result.theoretical_taxable_base = $1,599,999.99
  assertion result.gross_tax = $198,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $198,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow6At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow6At:
  definition result.taxable_base equals $1,600,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,600,000.00
  assertion result.theoretical_taxable_base = $1,600,000.00
  assertion result.gross_tax = $198,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $198,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow6Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow6Above:
  definition result.taxable_base equals $1,600,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,600,000.01
  assertion result.theoretical_taxable_base = $1,600,000.01
  assertion result.gross_tax = $198,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $198,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,500.00

#[test]
declaration scope Test_SUC3_Art9GroupIIRow6MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIIRow6MarginalRate:
  definition result.taxable_base equals $1,600,100.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,600,100.00
  assertion result.theoretical_taxable_base = $1,600,100.00
  assertion result.gross_tax = $198,518.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $198,518.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $198,518.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow1Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow1Below:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow1At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow1At:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow1Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow1Above:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow1MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow1MarginalRate:
  definition result.taxable_base equals $100.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.gross_tax = $7.65
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $15.30
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15.30

#[test]
declaration scope Test_SUC3_Art9GroupIVRow2Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow2Below:
  definition result.taxable_base equals $7,993.45
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $7,993.45
  assertion result.theoretical_taxable_base = $7,993.45
  assertion result.gross_tax = $611.50
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $1,223.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,223.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow2At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow2At:
  definition result.taxable_base equals $7,993.46
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $7,993.46
  assertion result.theoretical_taxable_base = $7,993.46
  assertion result.gross_tax = $611.50
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $1,223.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,223.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow2Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow2Above:
  definition result.taxable_base equals $7,993.47
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $7,993.47
  assertion result.theoretical_taxable_base = $7,993.47
  assertion result.gross_tax = $611.50
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $1,223.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,223.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow2MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow2MarginalRate:
  definition result.taxable_base equals $8,093.46
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $8,093.46
  assertion result.theoretical_taxable_base = $8,093.46
  assertion result.gross_tax = $620.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $1,240.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $1,240.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow3Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow3Below:
  definition result.taxable_base equals $15,980.90
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $15,980.90
  assertion result.theoretical_taxable_base = $15,980.90
  assertion result.gross_tax = $1,290.43
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $2,580.86
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,580.86

#[test]
declaration scope Test_SUC3_Art9GroupIVRow3At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow3At:
  definition result.taxable_base equals $15,980.91
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $15,980.91
  assertion result.theoretical_taxable_base = $15,980.91
  assertion result.gross_tax = $1,290.43
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $2,580.86
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,580.86

#[test]
declaration scope Test_SUC3_Art9GroupIVRow3Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow3Above:
  definition result.taxable_base equals $15,980.92
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $15,980.92
  assertion result.theoretical_taxable_base = $15,980.92
  assertion result.gross_tax = $1,290.43
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $2,580.86
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,580.86

#[test]
declaration scope Test_SUC3_Art9GroupIVRow3MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow3MarginalRate:
  definition result.taxable_base equals $16,080.91
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $16,080.91
  assertion result.theoretical_taxable_base = $16,080.91
  assertion result.gross_tax = $1,299.78
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $2,599.56
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $2,599.56

#[test]
declaration scope Test_SUC3_Art9GroupIVRow4Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow4Below:
  definition result.taxable_base equals $23,968.35
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $23,968.35
  assertion result.theoretical_taxable_base = $23,968.35
  assertion result.gross_tax = $2,037.26
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $4,074.52
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,074.52

#[test]
declaration scope Test_SUC3_Art9GroupIVRow4At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow4At:
  definition result.taxable_base equals $23,968.36
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $23,968.36
  assertion result.theoretical_taxable_base = $23,968.36
  assertion result.gross_tax = $2,037.26
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $4,074.52
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,074.52

#[test]
declaration scope Test_SUC3_Art9GroupIVRow4Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow4Above:
  definition result.taxable_base equals $23,968.37
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $23,968.37
  assertion result.theoretical_taxable_base = $23,968.37
  assertion result.gross_tax = $2,037.26
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $4,074.52
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,074.52

#[test]
declaration scope Test_SUC3_Art9GroupIVRow4MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow4MarginalRate:
  definition result.taxable_base equals $24,068.36
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $24,068.36
  assertion result.theoretical_taxable_base = $24,068.36
  assertion result.gross_tax = $2,047.46
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $4,094.92
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,094.92

#[test]
declaration scope Test_SUC3_Art9GroupIVRow5Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow5Below:
  definition result.taxable_base equals $31,955.80
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $31,955.80
  assertion result.theoretical_taxable_base = $31,955.80
  assertion result.gross_tax = $2,851.98
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $5,703.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,703.96

#[test]
declaration scope Test_SUC3_Art9GroupIVRow5At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow5At:
  definition result.taxable_base equals $31,955.81
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $31,955.81
  assertion result.theoretical_taxable_base = $31,955.81
  assertion result.gross_tax = $2,851.98
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $5,703.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,703.96

#[test]
declaration scope Test_SUC3_Art9GroupIVRow5Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow5Above:
  definition result.taxable_base equals $31,955.82
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $31,955.82
  assertion result.theoretical_taxable_base = $31,955.82
  assertion result.gross_tax = $2,851.98
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $5,703.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,703.96

#[test]
declaration scope Test_SUC3_Art9GroupIVRow5MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow5MarginalRate:
  definition result.taxable_base equals $32,055.81
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $32,055.81
  assertion result.theoretical_taxable_base = $32,055.81
  assertion result.gross_tax = $2,863.03
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $5,726.06
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $5,726.06

#[test]
declaration scope Test_SUC3_Art9GroupIVRow6Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow6Below:
  definition result.taxable_base equals $39,943.25
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $39,943.25
  assertion result.theoretical_taxable_base = $39,943.25
  assertion result.gross_tax = $3,734.59
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $7,469.18
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,469.18

#[test]
declaration scope Test_SUC3_Art9GroupIVRow6At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow6At:
  definition result.taxable_base equals $39,943.26
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $39,943.26
  assertion result.theoretical_taxable_base = $39,943.26
  assertion result.gross_tax = $3,734.59
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $7,469.18
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,469.18

#[test]
declaration scope Test_SUC3_Art9GroupIVRow6Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow6Above:
  definition result.taxable_base equals $39,943.27
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $39,943.27
  assertion result.theoretical_taxable_base = $39,943.27
  assertion result.gross_tax = $3,734.59
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $7,469.18
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,469.18

#[test]
declaration scope Test_SUC3_Art9GroupIVRow6MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow6MarginalRate:
  definition result.taxable_base equals $40,043.26
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $40,043.26
  assertion result.theoretical_taxable_base = $40,043.26
  assertion result.gross_tax = $3,746.49
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $7,492.98
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $7,492.98

#[test]
declaration scope Test_SUC3_Art9GroupIVRow7Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow7Below:
  definition result.taxable_base equals $47,930.71
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $47,930.71
  assertion result.theoretical_taxable_base = $47,930.71
  assertion result.gross_tax = $4,685.10
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $9,370.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,370.20

#[test]
declaration scope Test_SUC3_Art9GroupIVRow7At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow7At:
  definition result.taxable_base equals $47,930.72
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $47,930.72
  assertion result.theoretical_taxable_base = $47,930.72
  assertion result.gross_tax = $4,685.10
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $9,370.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,370.20

#[test]
declaration scope Test_SUC3_Art9GroupIVRow7Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow7Above:
  definition result.taxable_base equals $47,930.73
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $47,930.73
  assertion result.theoretical_taxable_base = $47,930.73
  assertion result.gross_tax = $4,685.10
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $9,370.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,370.20

#[test]
declaration scope Test_SUC3_Art9GroupIVRow7MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow7MarginalRate:
  definition result.taxable_base equals $48,030.72
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $48,030.72
  assertion result.theoretical_taxable_base = $48,030.72
  assertion result.gross_tax = $4,697.85
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $9,395.70
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $9,395.70

#[test]
declaration scope Test_SUC3_Art9GroupIVRow8Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow8Below:
  definition result.taxable_base equals $55,918.16
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $55,918.16
  assertion result.theoretical_taxable_base = $55,918.16
  assertion result.gross_tax = $5,703.50
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $11,407.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,407.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow8At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow8At:
  definition result.taxable_base equals $55,918.17
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $55,918.17
  assertion result.theoretical_taxable_base = $55,918.17
  assertion result.gross_tax = $5,703.50
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $11,407.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,407.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow8Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow8Above:
  definition result.taxable_base equals $55,918.18
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $55,918.18
  assertion result.theoretical_taxable_base = $55,918.18
  assertion result.gross_tax = $5,703.50
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $11,407.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,407.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow8MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow8MarginalRate:
  definition result.taxable_base equals $56,018.17
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $56,018.17
  assertion result.theoretical_taxable_base = $56,018.17
  assertion result.gross_tax = $5,717.10
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $11,434.20
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $11,434.20

#[test]
declaration scope Test_SUC3_Art9GroupIVRow9Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow9Below:
  definition result.taxable_base equals $63,905.61
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $63,905.61
  assertion result.theoretical_taxable_base = $63,905.61
  assertion result.gross_tax = $6,789.79
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $13,579.58
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,579.58

#[test]
declaration scope Test_SUC3_Art9GroupIVRow9At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow9At:
  definition result.taxable_base equals $63,905.62
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $63,905.62
  assertion result.theoretical_taxable_base = $63,905.62
  assertion result.gross_tax = $6,789.79
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $13,579.58
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,579.58

#[test]
declaration scope Test_SUC3_Art9GroupIVRow9Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow9Above:
  definition result.taxable_base equals $63,905.63
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $63,905.63
  assertion result.theoretical_taxable_base = $63,905.63
  assertion result.gross_tax = $6,789.79
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $13,579.58
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,579.58

#[test]
declaration scope Test_SUC3_Art9GroupIVRow9MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow9MarginalRate:
  definition result.taxable_base equals $64,005.62
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $64,005.62
  assertion result.theoretical_taxable_base = $64,005.62
  assertion result.gross_tax = $6,804.24
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $13,608.48
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,608.48

#[test]
declaration scope Test_SUC3_Art9GroupIVRow10Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow10Below:
  definition result.taxable_base equals $71,893.06
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,893.06
  assertion result.theoretical_taxable_base = $71,893.06
  assertion result.gross_tax = $7,943.98
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $15,887.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,887.96

#[test]
declaration scope Test_SUC3_Art9GroupIVRow10At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow10At:
  definition result.taxable_base equals $71,893.07
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,893.07
  assertion result.theoretical_taxable_base = $71,893.07
  assertion result.gross_tax = $7,943.98
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $15,887.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,887.96

#[test]
declaration scope Test_SUC3_Art9GroupIVRow10Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow10Above:
  definition result.taxable_base equals $71,893.08
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,893.08
  assertion result.theoretical_taxable_base = $71,893.08
  assertion result.gross_tax = $7,943.98
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $15,887.96
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,887.96

#[test]
declaration scope Test_SUC3_Art9GroupIVRow10MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow10MarginalRate:
  definition result.taxable_base equals $71,993.07
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $71,993.07
  assertion result.theoretical_taxable_base = $71,993.07
  assertion result.gross_tax = $7,959.28
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $15,918.56
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $15,918.56

#[test]
declaration scope Test_SUC3_Art9GroupIVRow11Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow11Below:
  definition result.taxable_base equals $79,880.51
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,880.51
  assertion result.theoretical_taxable_base = $79,880.51
  assertion result.gross_tax = $9,166.06
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $18,332.12
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,332.12

#[test]
declaration scope Test_SUC3_Art9GroupIVRow11At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow11At:
  definition result.taxable_base equals $79,880.52
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,880.52
  assertion result.theoretical_taxable_base = $79,880.52
  assertion result.gross_tax = $9,166.06
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $18,332.12
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,332.12

#[test]
declaration scope Test_SUC3_Art9GroupIVRow11Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow11Above:
  definition result.taxable_base equals $79,880.53
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,880.53
  assertion result.theoretical_taxable_base = $79,880.53
  assertion result.gross_tax = $9,166.06
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $18,332.12
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,332.12

#[test]
declaration scope Test_SUC3_Art9GroupIVRow11MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow11MarginalRate:
  definition result.taxable_base equals $79,980.52
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $79,980.52
  assertion result.theoretical_taxable_base = $79,980.52
  assertion result.gross_tax = $9,182.21
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $18,364.42
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $18,364.42

#[test]
declaration scope Test_SUC3_Art9GroupIVRow12Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow12Below:
  definition result.taxable_base equals $119,757.66
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,757.66
  assertion result.theoretical_taxable_base = $119,757.66
  assertion result.gross_tax = $15,606.22
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $31,212.44
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,212.44

#[test]
declaration scope Test_SUC3_Art9GroupIVRow12At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow12At:
  definition result.taxable_base equals $119,757.67
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,757.67
  assertion result.theoretical_taxable_base = $119,757.67
  assertion result.gross_tax = $15,606.22
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $31,212.44
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,212.44

#[test]
declaration scope Test_SUC3_Art9GroupIVRow12Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow12Above:
  definition result.taxable_base equals $119,757.68
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,757.68
  assertion result.theoretical_taxable_base = $119,757.68
  assertion result.gross_tax = $15,606.22
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $31,212.44
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,212.44

#[test]
declaration scope Test_SUC3_Art9GroupIVRow12MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow12MarginalRate:
  definition result.taxable_base equals $119,857.67
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $119,857.67
  assertion result.theoretical_taxable_base = $119,857.67
  assertion result.gross_tax = $15,624.92
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $31,249.84
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $31,249.84

#[test]
declaration scope Test_SUC3_Art9GroupIVRow13Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow13Below:
  definition result.taxable_base equals $159,634.82
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,634.82
  assertion result.theoretical_taxable_base = $159,634.82
  assertion result.gross_tax = $23,063.25
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $46,126.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,126.50

#[test]
declaration scope Test_SUC3_Art9GroupIVRow13At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow13At:
  definition result.taxable_base equals $159,634.83
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,634.83
  assertion result.theoretical_taxable_base = $159,634.83
  assertion result.gross_tax = $23,063.25
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $46,126.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,126.50

#[test]
declaration scope Test_SUC3_Art9GroupIVRow13Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow13Above:
  definition result.taxable_base equals $159,634.84
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,634.84
  assertion result.theoretical_taxable_base = $159,634.84
  assertion result.gross_tax = $23,063.25
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $46,126.50
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,126.50

#[test]
declaration scope Test_SUC3_Art9GroupIVRow13MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow13MarginalRate:
  definition result.taxable_base equals $159,734.83
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $159,734.83
  assertion result.theoretical_taxable_base = $159,734.83
  assertion result.gross_tax = $23,084.50
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $46,169.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $46,169.00

#[test]
declaration scope Test_SUC3_Art9GroupIVRow14Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow14Below:
  definition result.taxable_base equals $239,389.12
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,389.12
  assertion result.theoretical_taxable_base = $239,389.12
  assertion result.gross_tax = $40,011.04
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $80,022.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,022.08

#[test]
declaration scope Test_SUC3_Art9GroupIVRow14At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow14At:
  definition result.taxable_base equals $239,389.13
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,389.13
  assertion result.theoretical_taxable_base = $239,389.13
  assertion result.gross_tax = $40,011.04
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $80,022.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,022.08

#[test]
declaration scope Test_SUC3_Art9GroupIVRow14Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow14Above:
  definition result.taxable_base equals $239,389.14
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,389.14
  assertion result.theoretical_taxable_base = $239,389.14
  assertion result.gross_tax = $40,011.04
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $80,022.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,022.08

#[test]
declaration scope Test_SUC3_Art9GroupIVRow14MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow14MarginalRate:
  definition result.taxable_base equals $239,489.13
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $239,489.13
  assertion result.theoretical_taxable_base = $239,489.13
  assertion result.gross_tax = $40,036.54
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $80,073.08
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $80,073.08

#[test]
declaration scope Test_SUC3_Art9GroupIVRow15Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow15Below:
  definition result.taxable_base equals $398,777.53
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,777.53
  assertion result.theoretical_taxable_base = $398,777.53
  assertion result.gross_tax = $80,655.08
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $161,310.16
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,310.16

#[test]
declaration scope Test_SUC3_Art9GroupIVRow15At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow15At:
  definition result.taxable_base equals $398,777.54
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,777.54
  assertion result.theoretical_taxable_base = $398,777.54
  assertion result.gross_tax = $80,655.08
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $161,310.16
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,310.16

#[test]
declaration scope Test_SUC3_Art9GroupIVRow15Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow15Above:
  definition result.taxable_base equals $398,777.55
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,777.55
  assertion result.theoretical_taxable_base = $398,777.55
  assertion result.gross_tax = $80,655.08
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $161,310.16
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,310.16

#[test]
declaration scope Test_SUC3_Art9GroupIVRow15MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow15MarginalRate:
  definition result.taxable_base equals $398,877.54
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $398,877.54
  assertion result.theoretical_taxable_base = $398,877.54
  assertion result.gross_tax = $80,684.83
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $161,369.66
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $161,369.66

#[test]
declaration scope Test_SUC3_Art9GroupIVRow16Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow16Below:
  definition result.taxable_base equals $797,555.07
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,555.07
  assertion result.theoretical_taxable_base = $797,555.07
  assertion result.gross_tax = $199,291.40
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $398,582.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,582.80

#[test]
declaration scope Test_SUC3_Art9GroupIVRow16At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow16At:
  definition result.taxable_base equals $797,555.08
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,555.08
  assertion result.theoretical_taxable_base = $797,555.08
  assertion result.gross_tax = $199,291.40
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $398,582.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,582.80

#[test]
declaration scope Test_SUC3_Art9GroupIVRow16Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow16Above:
  definition result.taxable_base equals $797,555.09
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,555.09
  assertion result.theoretical_taxable_base = $797,555.09
  assertion result.gross_tax = $199,291.40
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $398,582.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,582.80

#[test]
declaration scope Test_SUC3_Art9GroupIVRow16MarginalRate:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art9GroupIVRow16MarginalRate:
  definition result.taxable_base equals $797,655.08
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0.00
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $797,655.08
  assertion result.theoretical_taxable_base = $797,655.08
  assertion result.gross_tax = $199,325.40
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $398,650.80
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $398,650.80

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow1Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow1Below:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.10
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $13,371.60
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,371.60

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow1At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow1At:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.11
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $13,371.60
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $13,371.60

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow1Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow1Above:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.12
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $14,040.09
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $14,040.09

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow2Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow2Below:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $14,040.09
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $14,040.09

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow2At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow2At:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $14,040.09
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $14,040.09

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow2Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow2Above:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $14,709.43
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $14,709.43

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow3Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow3Below:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $14,709.43
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $14,709.43

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow3At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow3At:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.7471
  assertion result.tax_liability = $14,709.43
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $14,709.43

#[test]
declaration scope Test_SUC3_Art10GroupIIIRow3Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIIIRow3Above:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $75,000.00
  assertion result.theoretical_taxable_base = $75,000.00
  assertion result.gross_tax = $8,419.34
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_liability = $16,046.42
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $16,046.42

#[test]
declaration scope Test_SUC3_Art10GroupIVRow1Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow1Below:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.10
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $24,830.72
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $24,830.72

#[test]
declaration scope Test_SUC3_Art10GroupIVRow1At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow1At:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.11
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $24,830.72
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $24,830.72

#[test]
declaration scope Test_SUC3_Art10GroupIVRow1Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow1Above:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $402,678.12
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.1000
  assertion result.tax_liability = $26,072.26
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $26,072.26

#[test]
declaration scope Test_SUC3_Art10GroupIVRow2Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow2Below:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.42
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.1000
  assertion result.tax_liability = $26,072.26
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $26,072.26

#[test]
declaration scope Test_SUC3_Art10GroupIVRow2At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow2At:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.43
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.1000
  assertion result.tax_liability = $26,072.26
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $26,072.26

#[test]
declaration scope Test_SUC3_Art10GroupIVRow2Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow2Above:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $2,007,380.44
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.2000
  assertion result.tax_liability = $27,313.79
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $27,313.79

#[test]
declaration scope Test_SUC3_Art10GroupIVRow3Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow3Below:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.97
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.2000
  assertion result.tax_liability = $27,313.79
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $27,313.79

#[test]
declaration scope Test_SUC3_Art10GroupIVRow3At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow3At:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.98
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.2000
  assertion result.tax_liability = $27,313.79
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $27,313.79

#[test]
declaration scope Test_SUC3_Art10GroupIVRow3Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Art10GroupIVRow3Above:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $4,020,770.99
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $100,000.00
  assertion result.theoretical_taxable_base = $100,000.00
  assertion result.gross_tax = $12,415.36
  assertion result.multiplier_coefficient = 2.4000
  assertion result.tax_liability = $29,796.86
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $29,796.86

#[test]
declaration scope Test_SUC3_Age0:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Age0:
  definition result.taxable_base equals $1,700,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $14,500.00
  assertion result.group_i_deduction = $14,355.00
  assertion result.net_tax = $145.00

#[test]
declaration scope Test_SUC3_Age15:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Age15:
  definition result.taxable_base equals $1,700,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $14,500.00
  assertion result.group_i_deduction = $14,355.00
  assertion result.net_tax = $145.00

#[test]
declaration scope Test_SUC3_Age16:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Age16:
  definition result.taxable_base equals $1,700,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $14,500.00
  assertion result.group_i_deduction = $14,355.00
  assertion result.net_tax = $145.00

#[test]
declaration scope Test_SUC3_Age17:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Age17:
  definition result.taxable_base equals $1,700,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 17
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,400,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $300,000.00
  assertion result.theoretical_taxable_base = $300,000.00
  assertion result.gross_tax = $23,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $23,500.00
  assertion result.group_i_deduction = $23,265.00
  assertion result.net_tax = $235.00

#[test]
declaration scope Test_SUC3_Age20:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Age20:
  definition result.taxable_base equals $1,700,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $600,000.00
  assertion result.theoretical_taxable_base = $600,000.00
  assertion result.gross_tax = $56,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $56,500.00
  assertion result.group_i_deduction = $55,935.00
  assertion result.net_tax = $565.00

#[test]
declaration scope Test_SUC3_Age21:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Age21:
  definition result.taxable_base equals $1,700,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $700,000.00
  assertion result.theoretical_taxable_base = $700,000.00
  assertion result.gross_tax = $67,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $67,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $67,500.00

#[test]
declaration scope Test_SUC3_Age22:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Age22:
  definition result.taxable_base equals $1,700,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $700,000.00
  assertion result.theoretical_taxable_base = $700,000.00
  assertion result.gross_tax = $67,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $67,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $67,500.00

#[test]
declaration scope Test_SUC3_KinshipIBelow:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIBelow:
  definition result.taxable_base equals $1,499,999.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIAt:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIAt:
  definition result.taxable_base equals $1,500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIAbove:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIAbove:
  definition result.taxable_base equals $1,500,000.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,500,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIIBelow:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIIBelow:
  definition result.taxable_base equals $999,999.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIIAt:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIIAt:
  definition result.taxable_base equals $1,000,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIIAbove:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIIAbove:
  definition result.taxable_base equals $1,000,000.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIIIBelow:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIIIBelow:
  definition result.taxable_base equals $24,999.99
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIIIAt:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIIIAt:
  definition result.taxable_base equals $25,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_KinshipIIIAbove:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_KinshipIIIAbove:
  definition result.taxable_base equals $25,000.01
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_RemainingYearBelow:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_RemainingYearBelow:
  definition result.taxable_base equals $99,999.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_RemainingYearAt:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_RemainingYearAt:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_RemainingYearAbove:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_RemainingYearAbove:
  definition result.taxable_base equals $100,000.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_DisabilityBetween33And65Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_DisabilityBetween33And65Below:
  definition result.taxable_base equals $149,999.99
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_DisabilityBetween33And65At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_DisabilityBetween33And65At:
  definition result.taxable_base equals $150,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_DisabilityBetween33And65Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_DisabilityBetween33And65Above:
  definition result.taxable_base equals $150,000.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,000.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_DisabilityAtLeast65Below:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_DisabilityAtLeast65Below:
  definition result.taxable_base equals $299,999.99
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_DisabilityAtLeast65At:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_DisabilityAtLeast65At:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_DisabilityAtLeast65Above:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_DisabilityAtLeast65Above:
  definition result.taxable_base equals $300,000.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_WealthBelow:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_WealthBelow:
  definition result.taxable_base equals $2,300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $2,999,999.99
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $2,300,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_WealthAt:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_WealthAt:
  definition result.taxable_base equals $2,300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $3,000,000.00
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $2,300,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_WealthAbove:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_WealthAbove:
  definition result.taxable_base equals $2,300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $3,000,000.01
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,000,000.00
  assertion result.disability_reduction = $300,000.00
  assertion result.reduced_taxable_base = $1,000,000.00
  assertion result.theoretical_taxable_base = $1,000,000.00
  assertion result.gross_tax = $108,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $108,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $108,500.00

#[test]
declaration scope Test_SUC3_GroupIDisability:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_GroupIDisability:
  definition result.taxable_base equals $1,800,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $50,000
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $1,100,000.00
  assertion result.disability_reduction = $1,750,000.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_IndependentBalances:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_IndependentBalances:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $950,000
  definition result.previous_disability_reduction equals $125,000
  definition result.life_insurance_reduction equals $9,195.00
  definition result.other_compatible_reductions equals $35,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $50,000.00
  assertion result.disability_reduction = $25,000.00
  assertion result.reduced_taxable_base = $80,805.00
  assertion result.theoretical_taxable_base = $80,805.00
  assertion result.gross_tax = $4,656.35
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $4,656.35
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $4,656.35

#[test]
declaration scope Test_SUC3_Exhausted:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Exhausted:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,200,000
  definition result.previous_disability_reduction equals $200,000
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $200,000.00
  assertion result.theoretical_taxable_base = $200,000.00
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $14,500.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $14,500.00

#[test]
declaration scope Test_SUC3_Window3Year2:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Window3Year2:
  definition result.taxable_base equals $1,100,000.17
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50,001.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,100,000.17
  assertion result.theoretical_taxable_base = $1,150,001.17
  assertion result.gross_tax = $131,000.18
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $125,304.41
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $125,304.41

#[test]
declaration scope Test_SUC3_Window3Year3:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Window3Year3:
  definition result.taxable_base equals $1,100,000.17
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50,001.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,100,000.17
  assertion result.theoretical_taxable_base = $1,150,001.17
  assertion result.gross_tax = $131,000.18
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $125,304.41
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $125,304.41

#[test]
declaration scope Test_SUC3_Window3Year4:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Window3Year4:
  definition result.taxable_base equals $1,100,000.17
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,100,000.17
  assertion result.theoretical_taxable_base = $1,100,000.17
  assertion result.gross_tax = $123,500.03
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $123,500.03
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $123,500.03

#[test]
declaration scope Test_SUC3_Window4Year3:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Window4Year3:
  definition result.taxable_base equals $1,100,000.17
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50,001.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,100,000.17
  assertion result.theoretical_taxable_base = $1,150,001.17
  assertion result.gross_tax = $131,000.18
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $125,304.41
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $125,304.41

#[test]
declaration scope Test_SUC3_Window4Year4:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Window4Year4:
  definition result.taxable_base equals $1,100,000.17
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $50,001.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,100,000.17
  assertion result.theoretical_taxable_base = $1,150,001.17
  assertion result.gross_tax = $131,000.18
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $125,304.41
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $125,304.41

#[test]
declaration scope Test_SUC3_Window4Year5:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_Window4Year5:
  definition result.taxable_base equals $1,100,000.17
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $1,000,000
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1,100,000.17
  assertion result.theoretical_taxable_base = $1,100,000.17
  assertion result.gross_tax = $123,500.03
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $123,500.03
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $123,500.03

#[test]
declaration scope Test_SUC3_AccumulatedGroupI:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_AccumulatedGroupI:
  definition result.taxable_base equals $1,100,000.17
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $375,000.13
  assertion result.relationship_reduction = $1,100,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.17
  assertion result.theoretical_taxable_base = $375,000.30
  assertion result.gross_tax = $31,750.03
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $0.01
  assertion result.group_i_deduction = $0.01
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_SUC3_AccumulatedGroupIII:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_AccumulatedGroupIII:
  definition result.taxable_base equals $25,001.13
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $5,000,000
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $15,465.93
  assertion result.relationship_reduction = $25,000.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $1.13
  assertion result.theoretical_taxable_base = $15,467.06
  assertion result.gross_tax = $1,246.76
  assertion result.multiplier_coefficient = 1.9059
  assertion result.tax_liability = $0.17
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.17

#[test]
declaration scope Test_SUC3_PriorOnly:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Test_SUC3_PriorOnly:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0.00
  definition result.other_compatible_reductions equals $0.00
  definition result.accumulated_previous_taxable_bases equals $350,000.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $350,000.00
  assertion result.gross_tax = $68,216.81
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.00
  assertion result.group_i_deduction = $0.00
  assertion result.net_tax = $0.00
```

## Precondiciones · ADR 079 §1

Cada caso de rechazo se ejecuta por separado con `clerk run -s Reject_…` y debe fallar por aserción.

```catala
declaration scope Reject_SUC3_MissingPresent:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Reject_SUC3_MissingPresent:
  definition result.succession_kind equals PresentImprovementAgreement
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Absent

declaration scope Reject_SUC3_MissingDeferred:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Reject_SUC3_MissingDeferred:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Absent

declaration scope Reject_SUC3_MissingApartacion:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Reject_SUC3_MissingApartacion:
  definition result.succession_kind equals ApartacionAgreement
  definition result.agreement_date equals Absent
  definition result.deceased_on equals Absent

declaration scope Reject_SUC3_LateAgreement:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Reject_SUC3_LateAgreement:
  definition result.succession_kind equals DeferredImprovementAgreement
  definition result.agreement_date equals Present content (|2026-01-02|)
  definition result.deceased_on equals Present content (|2026-01-01|)

declaration scope Reject_SUC3_OrdinaryAgreement:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaSuccessionTitle

scope Reject_SUC3_OrdinaryAgreement:
  definition result.succession_kind equals OrdinaryInheritance
  definition result.agreement_date equals Present content (|2026-01-01|)
  definition result.deceased_on equals Absent

declaration scope Reject_SUC3_NegativePrior:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Reject_SUC3_NegativePrior:
  definition result.taxable_base equals $0
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0
  definition result.other_compatible_reductions equals $0
  definition result.accumulated_previous_taxable_bases equals -$0.01

declaration scope Reject_SUC3_Age21GroupI:
  output result scope Galicia_isd_inheritance_liquidation.GaliciaIsdInheritanceLiquidation

scope Reject_SUC3_Age21GroupI:
  definition result.taxable_base equals $0
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.preexisting_wealth equals $0
  definition result.previous_relationship_reduction equals $0
  definition result.previous_disability_reduction equals $0
  definition result.life_insurance_reduction equals $0
  definition result.other_compatible_reductions equals $0
  definition result.accumulated_previous_taxable_bases equals $0
```
