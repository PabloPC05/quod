> Using Isd_aragon_inheritance_base

# W8-AR-12 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBase_BaseZero:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_BaseZero:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_BaseBelow:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_BaseBelow:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_BaseAt:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_BaseAt:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_BaseAbove:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_BaseAbove:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = -$79.99

#[test]
declaration scope Test_AragonIsdInheritanceBase_Empty:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Empty:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Singleton:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Singleton:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$75.00]
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $175.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Split:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Split:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 20.0
  definition result.prior_reduced_bases equals [$50.00; $150.00]
  definition result.split_ownership_increment equals $40.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $80.00
  assertion result.theoretical_taxable_base = $320.00
  assertion result.state_difference = $0.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_SingleRounding:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_SingleRounding:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.004
  definition result.startup_reduction_exact equals 0.004
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $99.99
  assertion result.theoretical_taxable_base = $99.99
  assertion result.state_difference = $19.99

#[test]
declaration scope Test_AragonIsdInheritanceBase_Lookback0:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Lookback0:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$60.00]
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $160.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Lookback3:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Lookback3:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$60.00]
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $160.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Lookback4:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Lookback4:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$60.00]
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $160.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Lookback5:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Lookback5:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Fiduciary:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Fiduciary:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$40.00]
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $100.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 10.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 20.0
  assertion result.reduced_taxable_base = $70.00
  assertion result.theoretical_taxable_base = $210.00
  assertion result.state_difference = -$10.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Concurrent:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Concurrent:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 100.0
  definition result.disability_reduction_exact equals 100.0
  definition result.victim_reduction_exact equals 100.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$80.00

#[test]
declaration scope Test_AragonIsdInheritanceBase_Home:
  output result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBase_Home:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 10.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 50.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $40.00
  assertion result.theoretical_taxable_base = $40.00
  assertion result.state_difference = -$40.00
```
