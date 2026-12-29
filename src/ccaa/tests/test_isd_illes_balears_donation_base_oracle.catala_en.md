> Using Isd_illes_balears_donation_base

# W8-IB-24 · ISD 2026 · Illes Balears · Donaciones · base liquidable y acumulación

Art. 40 y art. 30 LISD. La base actual conserva solo el remanente tras las reducciones compatibles. La teórica añade acumulaciones y desmembración. La diferencia se firma frente a la base estatal.

La lista contiene las adquisiciones computables en tres años. La selección temporal corresponde al llamador. Dos importes exactos de 0,004 € reducen la base en un céntimo al agregarse.

```catala
#[test]
declaration scope Test_IB24_Negative_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_Negative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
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
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_IB24_Zero_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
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
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_IB24_Cent_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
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
  assertion result.state_difference = $0.01
```

```catala
#[test]
declaration scope Test_IB24_NoHistory_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_NoHistory_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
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
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.state_difference = $100.00
```

```catala
#[test]
declaration scope Test_IB24_SinglePrior_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_SinglePrior_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$300.00]
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,300.00
  assertion result.state_difference = $100.00
```

```catala
#[test]
declaration scope Test_IB24_TwoPriorsAndSplit_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_TwoPriorsAndSplit_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$300.00; $250.00]
  definition result.split_ownership_increment equals $25.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,575.00
  assertion result.state_difference = $100.00
```

```catala
#[test]
declaration scope Test_IB24_RemainingState_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_RemainingState_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
  definition result.retained_state_reductions equals 150.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $850.00
  assertion result.theoretical_taxable_base = $850.00
  assertion result.state_difference = -$50.00
```

```catala
#[test]
declaration scope Test_IB24_ExactAggregation_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_ExactAggregation_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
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
  assertion result.reduced_taxable_base = $999.99
  assertion result.theoretical_taxable_base = $999.99
  assertion result.state_difference = $99.99
```

```catala
#[test]
declaration scope Test_IB24_TwoCentPortions_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_TwoCentPortions_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0095
  definition result.startup_reduction_exact equals 0.005
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $999.99
  assertion result.theoretical_taxable_base = $999.99
  assertion result.state_difference = $99.99
```

```catala
#[test]
declaration scope Test_IB24_Exhausted_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_Exhausted_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$300.00]
  definition result.split_ownership_increment equals $25.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 1100.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $325.00
  assertion result.state_difference = -$900.00
```

```catala
#[test]
declaration scope Test_IB24_CompatiblePortions_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_CompatiblePortions_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
  definition result.retained_state_reductions equals 10.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $25.00
  definition result.family_business_reduction_exact equals 20.0
  definition result.startup_reduction_exact equals 30.0
  definition result.partition_reduction_exact equals 40.0
  definition result.historical_heritage_reduction_exact equals 50.0
  definition result.farm_reduction_exact equals 60.0
  definition result.home_reduction_exact equals 70.0
  definition result.protected_assets_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $720.00
  assertion result.theoretical_taxable_base = $745.00
  assertion result.state_difference = -$180.00
```

```catala
#[test]
declaration scope Test_IB24_Protected_Oracle:
  output result scope Isd_illes_balears_donation_base.BalearicIslandsIsdDonationBase

scope Test_IB24_Protected_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $900.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.partition_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.home_reduction_exact equals 0.0
  definition result.protected_assets_reduction_exact equals 99.0
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $901.00
  assertion result.state_difference = $1.00
```
