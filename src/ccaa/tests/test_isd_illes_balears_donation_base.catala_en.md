> Using Isd_illes_balears_donation_base

# W8-IB-24 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB24_BaseZero:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_BaseZero:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8IB24_BaseBelow:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_BaseBelow:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8IB24_BaseAt:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_BaseAt:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8IB24_BaseAbove:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_BaseAbove:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = -$79.99

#[test]
declaration scope Test_W8IB24_Empty:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_Empty:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_W8IB24_Singleton:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_Singleton:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$10.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $110.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_W8IB24_FullOwnership:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_FullOwnership:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$10.00; $20.00]
  definition result.split_ownership_increment equals $35.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $165.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_W8IB24_AllConcepts:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_AllConcepts:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 1.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 2.0
  definition result.startup_reduction_exact equals 3.0
  definition result.partition_reduction_exact equals 4.0
  definition result.historical_heritage_reduction_exact equals 5.0
  definition result.farm_reduction_exact equals 6.0
  definition result.home_reduction_exact equals 7.0
  definition result.protected_assets_reduction_exact equals 8.0
  assertion result.reduced_taxable_base = $64.00
  assertion result.theoretical_taxable_base = $64.00
  assertion result.state_difference = -$16.00

#[test]
declaration scope Test_W8IB24_Exhausted:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_Exhausted:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 120.0
  definition result.prior_reduced_bases equals [$50.00]
  definition result.split_ownership_increment equals $5.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $55.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8IB24_AggregateBeforeRounding:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_AggregateBeforeRounding:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.004
  definition result.startup_reduction_exact equals 0.004
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $99.99
  assertion result.theoretical_taxable_base = $99.99
  assertion result.state_difference = $19.99

#[test]
declaration scope Test_W8IB24_SignedHalfCent:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_W8IB24_SignedHalfCent:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 20.005
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $80.00
  assertion result.theoretical_taxable_base = $80.00
  assertion result.state_difference = -$0.01
```
