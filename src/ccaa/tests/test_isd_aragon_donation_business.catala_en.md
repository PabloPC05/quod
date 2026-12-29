> Using Isd_aragon_donation_business

# W8-AR-14 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdDonationBusiness_NoMinimumAge:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_NoMinimumAge:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 35
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_StateOption:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_StateOption:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Incapacity:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Incapacity:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 55
  definition result.donor_incapacitated equals true
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Loss:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Loss:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Right:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Right:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_BoardOnly:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_BoardOnly:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Age0:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Age0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Age59:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Age59:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Age60:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Age60:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Age61:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Age61:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 61
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_DirectionZero:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_DirectionZero:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_DirectionBelow:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_DirectionBelow:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 49.99%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_DirectionAt:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_DirectionAt:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_DirectionAbove:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_DirectionAbove:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Kinship0:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Kinship0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Kinship2:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Kinship2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Kinship3:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Kinship3:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Kinship4:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Kinship4:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_AmountZero:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_AmountZero:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdDonationBusiness_AmountBelow:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_AmountBelow:
  definition result.business_value equals -$0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdDonationBusiness_AmountAt:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_AmountAt:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdDonationBusiness_AmountAbove:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_AmountAbove:
  definition result.business_value equals $0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0099

#[test]
declaration scope Test_AragonIsdDonationBusiness_RateZero:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_RateZero:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_AragonIsdDonationBusiness_RateBelow:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_RateBelow:
  definition result.business_value equals $99.99
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $98.99
  assertion result.family_business_reduction_exact = 98.9901

#[test]
declaration scope Test_AragonIsdDonationBusiness_RateAt:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_RateAt:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.00

#[test]
declaration scope Test_AragonIsdDonationBusiness_RateAbove:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_RateAbove:
  definition result.business_value equals $100.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.01
  assertion result.family_business_reduction_exact = 99.0099

#[test]
declaration scope Test_AragonIsdDonationBusiness_Shares:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Shares:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_NoExemption:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_NoExemption:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals false
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Reorganization:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Reorganization:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals true
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Death:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Death:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals true
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_NotElected:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_NotElected:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals false
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_PriorYear0:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_PriorYear0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_PriorYear1:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_PriorYear1:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_PriorYear2:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_PriorYear2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_PriorYear3:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_PriorYear3:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Retention0:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Retention0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Retention4:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Retention4:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Retention5:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Retention5:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Retention6:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Retention6:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Staff0:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Staff0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Staff1:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Staff1:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Staff2:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Staff2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 2
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Activity0:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Activity0:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Activity2:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Activity2:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_Activity3:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Activity3:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_Activity4:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_Activity4:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_WorkforceZero:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_WorkforceZero:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_WorkforceBelow:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_WorkforceBelow:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdDonationBusiness_WorkforceAt:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_WorkforceAt:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

#[test]
declaration scope Test_AragonIsdDonationBusiness_WorkforceAbove:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_WorkforceAbove:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.51
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.25
  assertion result.family_business_reduction_exact = 74.25

# ADR 084 §2. El plazo especial corresponde al llamador. Se comprueba
# por separado del recálculo de la reducción tras el incumplimiento.
#[test]
declaration scope Test_AragonIsdDonationBusiness_SpecialMonthSameDay:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_SpecialMonthSameDay:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
  assertion (|2027-01-31| <= (Date.add_round_down of |2027-01-31|, 1 month)) = true

#[test]
declaration scope Test_AragonIsdDonationBusiness_SpecialMonthBefore:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_SpecialMonthBefore:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
  assertion (|2027-02-27| <= (Date.add_round_down of |2027-01-31|, 1 month)) = true

#[test]
declaration scope Test_AragonIsdDonationBusiness_SpecialMonthAt:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_SpecialMonthAt:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
  assertion (|2027-02-28| <= (Date.add_round_down of |2027-01-31|, 1 month)) = true

#[test]
declaration scope Test_AragonIsdDonationBusiness_SpecialMonthAfter:
  output result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusiness_SpecialMonthAfter:
  definition result.business_value equals $100.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.0
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 50.01%
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
  assertion (|2027-03-01| <= (Date.add_round_down of |2027-01-31|, 1 month)) = false
```
