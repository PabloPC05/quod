> Using Isd_cataluna_inheritance_base

# W8-CT-18 · Pruebas de CataloniaIsdInheritanceBase

```catala
#[test]
declaration scope Test_W8CT18_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_AmountZero:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8CT18_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_AmountBelow:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8CT18_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_AmountAt:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8CT18_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_AmountAbove:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = -$79.99

#[test]
declaration scope Test_W8CT18_Coder_Empty:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_Empty:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_W8CT18_Coder_FourYearsIncluded:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_FourYearsIncluded:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$30.00]
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $130.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_W8CT18_Coder_Split:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_Split:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$15.00; $25.00]
  definition result.split_ownership_increment equals $10.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $150.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_W8CT18_Coder_Exhausted:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_Exhausted:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 20.0
  definition result.prior_reduced_bases equals [$30.00]
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 85.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $30.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_W8CT18_Coder_SingleRounding:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_SingleRounding:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.00475
  definition result.shares_reduction_exact equals 0.00475
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $99.99
  assertion result.theoretical_taxable_base = $99.99
  assertion result.state_difference = $19.99

#[test]
declaration scope Test_W8CT18_Coder_Improvements:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_Improvements:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 1.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 2.0
  definition result.disability_reduction_exact equals 3.0
  definition result.senior_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 4.0
  definition result.family_business_reduction_exact equals 5.0
  definition result.shares_reduction_exact equals 6.0
  definition result.employee_shares_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 7.0
  definition result.forest_reduction_exact equals 8.0
  definition result.farm_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 9.0
  definition result.nature_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 10.0
  assertion result.reduced_taxable_base = $45.00
  assertion result.theoretical_taxable_base = $45.00
  assertion result.state_difference = -$35.00

#[test]
declaration scope Test_W8CT18_Coder_Own:
  output result scope Isd_cataluna_inheritance_base.CataloniaIsdInheritanceBase

scope Test_W8CT18_Coder_Own:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.overlap_by_asset equals false
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.senior_reduction_exact equals 1.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.shares_reduction_exact equals 0.0
  definition result.employee_shares_reduction_exact equals 2.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.forest_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 3.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.nature_reduction_exact equals 4.0
  definition result.repeat_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $90.00
  assertion result.theoretical_taxable_base = $90.00
  assertion result.state_difference = $10.00
```
