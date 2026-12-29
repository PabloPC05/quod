> Using Isd_aragon_donation_base

# W8-AR-17 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdDonationBase_BaseZero:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_BaseZero:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_AragonIsdDonationBase_BaseBelow:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_BaseBelow:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_AragonIsdDonationBase_BaseAt:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_BaseAt:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_AragonIsdDonationBase_BaseAbove:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_BaseAbove:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = -$79.99

#[test]
declaration scope Test_AragonIsdDonationBase_Empty:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Empty:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdDonationBase_Singleton:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Singleton:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$75.00]
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $175.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdDonationBase_Split:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Split:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 20.0
  definition result.prior_reduced_bases equals [$50.00; $150.00]
  definition result.split_ownership_increment equals $40.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $80.00
  assertion result.theoretical_taxable_base = $320.00
  assertion result.state_difference = $0.00

#[test]
declaration scope Test_AragonIsdDonationBase_SingleRounding:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_SingleRounding:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.004
  definition result.startup_reduction_exact equals 0.004
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $99.99
  assertion result.theoretical_taxable_base = $99.99
  assertion result.state_difference = $19.99

#[test]
declaration scope Test_AragonIsdDonationBase_Lookback0:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Lookback0:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$60.00]
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $160.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdDonationBase_Lookback2:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Lookback2:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$60.00]
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $160.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdDonationBase_Lookback3:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Lookback3:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$60.00]
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $160.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdDonationBase_Lookback4:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Lookback4:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdDonationBase_Agreement:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Agreement:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals true
  definition result.succession_agreement_base equals $250.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 30.0
  definition result.first_home_reduction_exact equals 50.0
  definition result.succession_state_comparator equals $200.00
  assertion result.reduced_taxable_base = $170.00
  assertion result.theoretical_taxable_base = $170.00
  assertion result.state_difference = -$30.00

#[test]
declaration scope Test_AragonIsdDonationBase_Floor:
  output result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBase_Floor:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 110.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00
```
