> Using Isd_illes_balears_inheritance_base

# W8-IB-12 · Pruebas del Coder · base liquidable y acumulación

```catala
#[test]
declaration scope Test_W8IB12_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_ZeroBelow:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_ZeroAt:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_ZeroAbove:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = $0.01
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_NoHistory:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_NoHistory:
  definition result.taxable_base equals $10,000.00
  definition result.state_comparator equals $8,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $10,000.00
  assertion result.state_difference = $2,000.00
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_SingleTitle:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_SingleTitle:
  definition result.taxable_base equals $10,000.00
  definition result.state_comparator equals $8,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$2,500.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $12,500.00
  assertion result.state_difference = $2,000.00
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_HistoryAndSplit:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_HistoryAndSplit:
  definition result.taxable_base equals $10,000.00
  definition result.state_comparator equals $8,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$2,500.00; $3,000.00]
  definition result.split_ownership_increment equals $500.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $10,000.00
  assertion result.theoretical_taxable_base = $16,000.00
  assertion result.state_difference = $2,000.00
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_Exhausted:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_Exhausted:
  definition result.taxable_base equals $10,000.00
  definition result.state_comparator equals $8,000.00
  definition result.retained_state_reductions equals 11000.0
  definition result.prior_reduced_bases equals [$2,000.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $2,000.00
  assertion result.state_difference = -$8,000.00
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_ExactSum:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_ExactSum:
  definition result.taxable_base equals $10,000.00
  definition result.state_comparator equals $8,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.004
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.004
  assertion result.reduced_taxable_base = $9,999.99
  assertion result.theoretical_taxable_base = $9,999.99
  assertion result.state_difference = $1,999.99
```

```catala
#[test]
declaration scope Test_W8IB12_Coder_AllConcepts:
  output result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Coder_AllConcepts:
  definition result.taxable_base equals $10,000.00
  definition result.state_comparator equals $8,000.00
  definition result.retained_state_reductions equals 1.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 2.0
  definition result.disability_reduction_exact equals 4.0
  definition result.habitual_home_reduction_exact equals 8.0
  definition result.life_insurance_reduction_exact equals 16.0
  definition result.family_business_reduction_exact equals 32.0
  definition result.startup_reduction_exact equals 64.0
  definition result.historical_heritage_reduction_exact equals 128.0
  definition result.repeat_reduction_exact equals 256.0
  definition result.farm_reduction_exact equals 512.0
  definition result.vehicle_reduction_exact equals 1024.0
  assertion result.reduced_taxable_base = $7,953.00
  assertion result.theoretical_taxable_base = $7,953.00
  assertion result.state_difference = -$47.00
```
