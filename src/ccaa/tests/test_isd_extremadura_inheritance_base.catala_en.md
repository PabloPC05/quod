> Using Isd_extremadura_inheritance_base

# W8-EX-06 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBaseBelow:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope TestExtremaduraIsdInheritanceBaseBelow:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBaseAt:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope TestExtremaduraIsdInheritanceBaseAt:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBaseAbove:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope TestExtremaduraIsdInheritanceBaseAbove:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBaseSingle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope TestExtremaduraIsdInheritanceBaseSingle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $120.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$25.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $125.00
  assertion result.state_difference = -$20.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBaseMultiple:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope TestExtremaduraIsdInheritanceBaseMultiple:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $65.00
  definition result.retained_state_reductions equals 10.0
  definition result.prior_reduced_bases equals [$10.00; $20.00]
  definition result.split_ownership_increment equals $15.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 20.0
  assertion result.reduced_taxable_base = $70.00
  assertion result.theoretical_taxable_base = $115.00
  assertion result.state_difference = $5.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBaseFloor:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope TestExtremaduraIsdInheritanceBaseFloor:
  definition result.taxable_base equals $10.00
  definition result.state_comparator equals $10.00
  definition result.retained_state_reductions equals 15.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $5.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $5.00
  assertion result.state_difference = -$10.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBaseCombine:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope TestExtremaduraIsdInheritanceBaseCombine:
  definition result.taxable_base equals $10.00
  definition result.state_comparator equals $10.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 1.0
  definition result.disability_reduction_exact equals 0.004
  definition result.family_business_reduction_exact equals 0.004
  assertion result.reduced_taxable_base = $8.99
  assertion result.theoretical_taxable_base = $8.99
  assertion result.state_difference = -$1.01
```
