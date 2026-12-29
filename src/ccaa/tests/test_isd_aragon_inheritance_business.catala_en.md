> Using Isd_aragon_inheritance_business

# W8-AR-08 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Alternative:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Alternative:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_DescendantsExist:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_DescendantsExist:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals true
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Loss:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Loss:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Right:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Right:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Kinship0:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Kinship0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Kinship2:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Kinship2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Kinship3:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Kinship3:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Kinship4:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Kinship4:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_AmountZero:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_AmountZero:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_AmountBelow:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_AmountBelow:
  definition result.business_value equals -$0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_AmountAt:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_AmountAt:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_AmountAbove:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_AmountAbove:
  definition result.business_value equals $0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0099

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_RateZero:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_RateZero:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_RateBelow:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_RateBelow:
  definition result.business_value equals $99.99
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $98.99
  assertion result.family_business_reduction_exact = 98.9901

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_RateAt:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_RateAt:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.00

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_RateAbove:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_RateAbove:
  definition result.business_value equals $100.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.01
  assertion result.family_business_reduction_exact = 99.0099

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Shares:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Shares:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_NoExemption:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_NoExemption:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Reorganization:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Reorganization:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals true
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Death:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Death:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals true
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_NotElected:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_NotElected:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals false
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_PriorYear0:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_PriorYear0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_PriorYear1:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_PriorYear1:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_PriorYear2:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_PriorYear2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_PriorYear3:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_PriorYear3:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Retention0:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Retention0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Retention4:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Retention4:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Retention5:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Retention5:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Retention6:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Retention6:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Staff0:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Staff0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Staff1:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Staff1:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Staff2:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Staff2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 2
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Activity0:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Activity0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Activity2:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Activity2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Activity3:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Activity3:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_Activity4:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_Activity4:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_WorkforceZero:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_WorkforceZero:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_WorkforceBelow:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_WorkforceBelow:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_WorkforceAt:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_WorkforceAt:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdInheritanceBusiness_WorkforceAbove:
  output result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusiness_WorkforceAbove:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.51
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25
```
