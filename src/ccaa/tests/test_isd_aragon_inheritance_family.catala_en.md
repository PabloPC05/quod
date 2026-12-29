> Using Isd_aragon_inheritance_family
> Using Fiscal_types

# W8-AR-11 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap0Zero:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap0Zero:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap0Below:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap0Below:
  definition result.taxable_base equals -$0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap0At:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap0At:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap0Above:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap0Above:
  definition result.taxable_base equals $0.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.01
  assertion result.family_reduction_exact = 0.01

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap500000Zero:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap500000Zero:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap500000Below:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap500000Below:
  definition result.taxable_base equals $499,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $499,999.99
  assertion result.family_reduction_exact = 499999.99

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap500000At:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap500000At:
  definition result.taxable_base equals $500,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap500000Above:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap500000Above:
  definition result.taxable_base equals $500,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap575000Zero:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap575000Zero:
  definition result.taxable_base equals $0.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap575000Below:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap575000Below:
  definition result.taxable_base equals $574,999.99
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $574,999.99
  assertion result.family_reduction_exact = 574999.99

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap575000At:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap575000At:
  definition result.taxable_base equals $575,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Cap575000Above:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Cap575000Above:
  definition result.taxable_base equals $575,000.01
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_ChildIncrementZero:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_ChildIncrementZero:
  definition result.taxable_base equals $500,000.00
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_ChildIncrementBelow:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_ChildIncrementBelow:
  definition result.taxable_base equals $649,999.99
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $149,999.99
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $149,999.99
  assertion result.family_reduction_exact = 149999.99

#[test]
declaration scope Test_AragonIsdInheritanceFamily_ChildIncrementAt:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_ChildIncrementAt:
  definition result.taxable_base equals $650,000.00
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $150,000.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $150,000.00
  assertion result.family_reduction_exact = 150000.0

# Art. 131-5.2. Para una misma base pendiente, el segundo hijo permite el céntimo adicional.
#[test]
declaration scope Test_AragonIsdInheritanceFamily_ChildIncrementAbove:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_ChildIncrementAbove:
  definition result.taxable_base equals $650,000.01
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 2
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $150,000.01
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $150,000.01
  assertion result.family_reduction_exact = 150000.01

#[test]
declaration scope Test_AragonIsdInheritanceFamily_OneChildCapped:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_OneChildCapped:
  definition result.taxable_base equals $650,000.01
  definition result.spouse equals true
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 1
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $150,000.01
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $150,000.00
  assertion result.family_reduction_exact = 150000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_AccessZero:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_AccessZero:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_AccessBelow:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_AccessBelow:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 499999.99
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.01
  assertion result.family_reduction_exact = 0.01

#[test]
declaration scope Test_AragonIsdInheritanceFamily_AccessAt:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_AccessAt:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 500000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_AccessAbove:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_AccessAbove:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 500000.01
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Disability0:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Disability0:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Disability32:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Disability32:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Disability33:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Disability33:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Disability34:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Disability34:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Disability64:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Disability64:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $575,000.00
  assertion result.family_reduction_exact = 575000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Disability65:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Disability65:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Disability66:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Disability66:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_GiftYears0:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_GiftYears0:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $100.00
  definition result.prior_bonus_bases equals $100.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $499,835.00
  assertion result.family_reduction_exact = 499835.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_GiftYears4:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_GiftYears4:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $100.00
  definition result.prior_bonus_bases equals $100.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $499,835.00
  assertion result.family_reduction_exact = 499835.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_GiftYears5:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_GiftYears5:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $100.00
  definition result.prior_bonus_bases equals $100.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $499,835.00
  assertion result.family_reduction_exact = 499835.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_GiftYears6:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_GiftYears6:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Equivalent:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Equivalent:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals true
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 2
  definition result.taxpayer_disability_level equals Between33And65
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $875,000.00
  assertion result.family_reduction_exact = 875000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Stepchild:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Stepchild:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals true
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Ineligible:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Ineligible:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals false
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Startup:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Startup:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals true
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_ZeroLine:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_ZeroLine:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $100.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Line:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Line:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $100.00
  definition result.line_base equals $400.00
  definition result.mixed_generations equals true
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $125,000.00
  assertion result.family_reduction_exact = 125000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_InsuranceExcluded:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_InsuranceExcluded:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $200,000.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $500,000.00
  assertion result.family_reduction_exact = 500000.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_InsuranceBalance:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_InsuranceBalance:
  definition result.taxable_base equals $310.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 10.0
  definition result.life_insurance_reduction equals $100.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $10.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $193.50
  assertion result.family_reduction_exact = 193.5

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Consumed:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Consumed:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $100,000.00
  definition result.prior_bonus_bases equals $0.00
  definition result.family_limit_used equals $400,000.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Partial:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Partial:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 100000.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $50,000.00
  definition result.prior_bonus_bases equals $100.00
  definition result.family_limit_used equals $100,000.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $249,935.00
  assertion result.family_reduction_exact = 249935.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Floor:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Floor:
  definition result.taxable_base equals $100.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $200.00
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $0.00
  assertion result.family_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceFamily_Exact:
  output result scope Isd_aragon_inheritance_family.AragonIsdInheritanceFamily

scope Test_AragonIsdInheritanceFamily_Exact:
  definition result.taxable_base equals $900,000.00
  definition result.spouse equals false
  definition result.equivalent_spouse equals false
  definition result.direct_relative equals true
  definition result.spouse_child equals false
  definition result.cohabiting_minor_children equals 0
  definition result.taxpayer_disability_level equals None
  definition result.prior_reductions_excluding_insurance equals 0.0
  definition result.life_insurance_reduction equals $0.00
  definition result.previous_individual_base equals $0.00
  definition result.line_base equals $0.00
  definition result.mixed_generations equals false
  definition result.prior_gift_reductions equals $0.00
  definition result.prior_bonus_bases equals $0.01
  definition result.family_limit_used equals $0.00
  definition result.startup_elected equals false
  definition result.family_option equals true
  assertion result.family_reduction = $499,999.99
  assertion result.family_reduction_exact = 499999.9935
```
