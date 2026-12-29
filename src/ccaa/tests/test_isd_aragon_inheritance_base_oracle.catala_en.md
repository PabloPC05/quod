> Using Isd_aragon_inheritance_base

# W8-AR-12 · ISD 2026 · Aragón · Sucesiones · base liquidable y acumulación · Oracle

El cierre resta importes exactos, limita la liquidable a cero y conserva el signo de la diferencia autonómica. La lista ya contiene las bases acumulables en cuatro años. La fiducia se añade una sola vez.

## Signo de la base y del contraste estatal

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseNegative_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseNegative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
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
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseZero_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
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
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseCent_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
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
  assertion result.state_difference = $0.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseNoReduction_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseNoReduction_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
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
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseSameAsState_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseSameAsState_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 200.0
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
  assertion result.reduced_taxable_base = $800.00
  assertion result.theoretical_taxable_base = $800.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseBelowState_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseBelowState_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 400.0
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
  assertion result.reduced_taxable_base = $600.00
  assertion result.theoretical_taxable_base = $600.00
  assertion result.state_difference = -$200.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseFloor_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseFloor_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 1100.0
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
  assertion result.state_difference = -$800.00
```

## Acumulación, pleno dominio y redondeo final

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseOnePrior_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseOnePrior_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$50.00]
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
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseSeveralPrior_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseSeveralPrior_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$50.00; $100.01]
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
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,150.01
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseFullOwnership_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseFullOwnership_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $200.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,200.00
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseCombined_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseCombined_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$50.00; $100.01]
  definition result.split_ownership_increment equals $200.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,350.01
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseSingleRounding_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseSingleRounding_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.004
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.004
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $999.99
  assertion result.theoretical_taxable_base = $999.99
  assertion result.state_difference = $199.99
```

## Aislamiento de cada concepto

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseBusiness_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseBusiness_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 99.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $901.00
  assertion result.state_difference = $101.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseStartup_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseStartup_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 198.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $802.00
  assertion result.theoretical_taxable_base = $802.00
  assertion result.state_difference = $2.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseFamily_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseFamily_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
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
  definition result.family_reduction_exact equals 300.0
  assertion result.reduced_taxable_base = $700.00
  assertion result.theoretical_taxable_base = $700.00
  assertion result.state_difference = -$100.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseMinor_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseMinor_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 1000.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$800.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseDisability_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseDisability_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 1000.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$800.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseVictim_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseVictim_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 1000.0
  definition result.relationship_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$800.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseRelationship_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseRelationship_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 100.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $900.00
  assertion result.theoretical_taxable_base = $900.00
  assertion result.state_difference = $100.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseHome_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseHome_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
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
  definition result.habitual_home_reduction_exact equals 50.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $950.00
  assertion result.theoretical_taxable_base = $950.00
  assertion result.state_difference = $150.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseFiduciary_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseFiduciary_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$75.00]
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $250.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 100.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $900.00
  assertion result.theoretical_taxable_base = $1,225.00
  assertion result.state_difference = $100.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBaseCompatible_Oracle:
  result scope Isd_aragon_inheritance_base.AragonIsdInheritanceBase

scope Test_AragonIsdInheritanceBaseCompatible_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 20.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.prior_fiduciary_base equals $0.00
  definition result.minor_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.victim_reduction_exact equals 0.0
  definition result.relationship_reduction_exact equals 100.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 80.0
  definition result.family_reduction_exact equals 300.0
  assertion result.reduced_taxable_base = $500.00
  assertion result.theoretical_taxable_base = $500.00
  assertion result.state_difference = -$300.00
```
