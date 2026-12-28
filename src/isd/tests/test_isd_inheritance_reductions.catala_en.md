> Using Isd_inheritance_reductions
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W7-SUC-02 · Coder · ADR 079

```catala
#[test]
declaration scope Test_SUC2_ZeroBelow:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_ZeroBelow:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_ZeroAt:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_ZeroAt:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_ZeroAbove:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_ZeroAbove:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01

#[test]
declaration scope Test_SUC2_Age0:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Age0:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $152,141.41

#[test]
declaration scope Test_SUC2_Age12:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Age12:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 12
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $152,141.41

#[test]
declaration scope Test_SUC2_Age13:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Age13:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 13
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $152,141.41

#[test]
declaration scope Test_SUC2_Age14:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Age14:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 14
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $43,891.91
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $156,108.09

#[test]
declaration scope Test_SUC2_Age20:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Age20:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $180,052.41

#[test]
declaration scope Test_SUC2_Age21:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Age21:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $184,043.13

#[test]
declaration scope Test_SUC2_Age22:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Age22:
  definition result.taxable_base equals $200,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $184,043.13

#[test]
declaration scope Test_SUC2_OneYearSupplementBelow:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_OneYearSupplementBelow:
  definition result.taxable_base equals $19,947.58
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_InsuranceBelowCapBelow:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_InsuranceBelowCapBelow:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $3,990.71
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $3,990.71
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $96,009.29

#[test]
declaration scope Test_SUC2_OneYearSupplementAt:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_OneYearSupplementAt:
  definition result.taxable_base equals $19,947.59
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_InsuranceBelowCapAt:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_InsuranceBelowCapAt:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $3,990.72
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $3,990.72
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $96,009.28

#[test]
declaration scope Test_SUC2_OneYearSupplementAbove:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_OneYearSupplementAbove:
  definition result.taxable_base equals $19,947.60
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $19,947.59
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01

#[test]
declaration scope Test_SUC2_InsuranceBelowCapAbove:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_InsuranceBelowCapAbove:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $3,990.73
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $3,990.73
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $96,009.27

#[test]
declaration scope Test_SUC2_Relief1595687Below:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief1595687Below:
  definition result.taxable_base equals $15,956.86
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief1595687At:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief1595687At:
  definition result.taxable_base equals $15,956.87
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief1595687Above:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief1595687Above:
  definition result.taxable_base equals $15,956.88
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01

#[test]
declaration scope Test_SUC2_Relief799346Below:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief799346Below:
  definition result.taxable_base equals $7,993.45
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief799346At:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief799346At:
  definition result.taxable_base equals $7,993.46
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief799346Above:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief799346Above:
  definition result.taxable_base equals $7,993.47
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01

#[test]
declaration scope Test_SUC2_Relief4785859Below:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief4785859Below:
  definition result.taxable_base equals $47,858.58
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $47,858.59
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief4785859At:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief4785859At:
  definition result.taxable_base equals $47,858.59
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $47,858.59
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief4785859Above:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief4785859Above:
  definition result.taxable_base equals $47,858.60
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $47,858.59
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01

#[test]
declaration scope Test_SUC2_Relief15025303Below:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief15025303Below:
  definition result.taxable_base equals $150,253.02
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,253.03
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief15025303At:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief15025303At:
  definition result.taxable_base equals $150,253.03
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,253.03
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_Relief15025303Above:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Relief15025303Above:
  definition result.taxable_base equals $150,253.04
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $150,253.03
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.01

#[test]
declaration scope Test_SUC2_InsuranceBelow:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_InsuranceBelow:
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $9,195.48
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $9,195.48
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_InsuranceAt:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_InsuranceAt:
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $9,195.49
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $9,195.49
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_InsuranceAbove:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_InsuranceAbove:
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $9,195.50
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $9,195.49
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $0.00

#[test]
declaration scope Test_SUC2_TerrorismAndOrdinary:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_TerrorismAndOrdinary:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $15,000
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $50,000
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $59,195.49
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $24,847.64

#[test]
declaration scope Test_SUC2_Transitional:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Transitional:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $15,000
  definition result.transitional_insurance_relief_applies equals true
  definition result.exceptional_life_insurance equals $50,000
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $50,000.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $34,043.13

#[test]
declaration scope Test_SUC2_Home12260647Below:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Home12260647Below:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $122,606.46
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $116,476.14
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $167,566.99

#[test]
declaration scope Test_SUC2_Home12260647At:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Home12260647At:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $122,606.47
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $116,476.15
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $167,566.98

#[test]
declaration scope Test_SUC2_Home12260647Above:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Home12260647Above:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $122,606.48
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $116,476.16
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $167,566.97

#[test]
declaration scope Test_SUC2_Home12905944Below:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Home12905944Below:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $129,059.43
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.46
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $161,436.67

#[test]
declaration scope Test_SUC2_Home12905944At:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Home12905944At:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $129,059.44
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $161,436.66

#[test]
declaration scope Test_SUC2_Home12905944Above:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Home12905944Above:
  definition result.taxable_base equals $300,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $129,059.45
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $122,606.47
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $161,436.66

#[test]
declaration scope Test_SUC2_CollateralAge64Years1:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge64Years1:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $100,000.00

#[test]
declaration scope Test_SUC2_CollateralAge64Years2:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge64Years2:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $100,000.00

#[test]
declaration scope Test_SUC2_CollateralAge64Years3:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge64Years3:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $100,000.00

#[test]
declaration scope Test_SUC2_CollateralAge65Years1:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge65Years1:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $100,000.00

#[test]
declaration scope Test_SUC2_CollateralAge65Years2:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge65Years2:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $100,000.00

#[test]
declaration scope Test_SUC2_CollateralAge65Years3:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge65Years3:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $100,000.00

#[test]
declaration scope Test_SUC2_CollateralAge66Years1:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge66Years1:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 1
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $100,000.00

#[test]
declaration scope Test_SUC2_CollateralAge66Years2:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge66Years2:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 2
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $9,500.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $90,500.00

#[test]
declaration scope Test_SUC2_CollateralAge66Years3:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CollateralAge66Years3:
  definition result.taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $10,000
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 3
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $9,500.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $90,500.00

#[test]
declaration scope Test_SUC2_Year9Breach:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Year9Breach:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $100,000
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $300,000
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals false
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $484,043.13

#[test]
declaration scope Test_SUC2_Year10:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Year10:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $100,000
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $104,043.13

#[test]
declaration scope Test_SUC2_Year11:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_Year11:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $100,000
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $104,043.13

#[test]
declaration scope Test_SUC2_EarlyDeath:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_EarlyDeath:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $100,000
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $300,000
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $95,000.00
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $104,043.13

#[test]
declaration scope Test_SUC2_NoDescendantsDegree2:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_NoDescendantsDegree2:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $300,000
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $207,006.54

#[test]
declaration scope Test_SUC2_NoDescendantsDegree3:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_NoDescendantsDegree3:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $300,000
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $7,993.46
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $285,000.00
  assertion result.taxable_base_after_state_reductions = $207,006.54

#[test]
declaration scope Test_SUC2_NoDescendantsDegree4:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_NoDescendantsDegree4:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals true
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $300,000
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.00
  assertion result.family_business_reduction = $0.00
  assertion result.taxable_base_after_state_reductions = $500,000.00

#[test]
declaration scope Test_SUC2_CombinedFractions:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Test_SUC2_CombinedFractions:
  definition result.taxable_base equals $20,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0.10
  definition result.home_direct_relative_or_spouse equals true
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals true
  definition result.exempt_business_value equals $0.10
  definition result.business_relative_eligible equals true
  definition result.business_retention_met equals true
  assertion result.relationship_reduction = $15,956.87
  assertion result.disability_reduction = $0.00
  assertion result.life_insurance_reduction = $0.00
  assertion result.habitual_home_reduction = $0.10
  assertion result.family_business_reduction = $0.10
  assertion result.taxable_base_after_state_reductions = $4,042.94
```

## Precondiciones · ADR 079 §1

Cada caso de rechazo se ejecuta por separado con `clerk run -s Reject_…` y debe fallar por aserción.

```catala
declaration scope Reject_SUC2_Age21GroupI:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Reject_SUC2_Age21GroupI:
  definition result.taxable_base equals $0
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals $0
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false

declaration scope Reject_SUC2_NegativeInsurance:
  output result scope Isd_inheritance_reductions.IsdInheritanceReductions

scope Reject_SUC2_NegativeInsurance:
  definition result.taxable_base equals $0
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.eligible_life_insurance equals -$0.01
  definition result.transitional_insurance_relief_applies equals false
  definition result.exceptional_life_insurance equals $0
  definition result.habitual_home_value equals $0
  definition result.home_direct_relative_or_spouse equals false
  definition result.collateral_relative equals false
  definition result.cohabitation_years equals 0
  definition result.home_retention_met equals false
  definition result.exempt_business_value equals $0
  definition result.business_relative_eligible equals false
  definition result.business_retention_met equals false
```
