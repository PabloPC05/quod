> Using Isd_extremadura_inheritance_base

# W8-EX-06 · ISD 2026 · Extremadura · Sucesiones · base liquidable y acumulación · Oracle

Arts. 16 y 32. Los cuatro años del art. 30 LISD se filtran antes de formar la lista. Se contrasta el saldo individual con signo frente al estatal y se suman los antecedentes admisibles y el incremento por desmembración solo a la base teórica.

```catala
#[test]
declaration scope Test_W8EX06_Negative_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_Negative_Oracle:
  definition result.taxable_base equals (-$0.01)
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
declaration scope Test_W8EX06_Zero_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_Zero_Oracle:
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
declaration scope Test_W8EX06_Cent_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_Cent_Oracle:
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
declaration scope Test_W8EX06_NoHistory_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_NoHistory_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX06_Outside_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_Outside_Oracle:
  # Devengo el 31-08-2026. El llamador filtra la adquisición del 2022-08-30 por la ventana de 4 años.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX06_WindowEnd_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_WindowEnd_Oracle:
  # Devengo el 31-08-2026. El llamador filtra la adquisición del 2022-08-31 por la ventana de 4 años.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$25.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $125.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX06_Inside_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_Inside_Oracle:
  # Devengo el 31-08-2026. El llamador filtra la adquisición del 2022-09-01 por la ventana de 4 años.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$25.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $125.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX06_EarlierTransfers_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_EarlierTransfers_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$20.00; $30.00]
  definition result.split_ownership_increment equals $15.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $165.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX06_HigherThanState_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_HigherThanState_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $80.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $100.00
  assertion result.theoretical_taxable_base = $100.00
  assertion result.state_difference = $20.00
```

```catala
#[test]
declaration scope Test_W8EX06_Exhausted_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_Exhausted_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$30.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 101.0
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $30.00
  assertion result.state_difference = (-$100.00)
```

```catala
#[test]
declaration scope Test_W8EX06_OnlyState_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_OnlyState_Oracle:
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $75.00
  definition result.retained_state_reductions equals 25.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  assertion result.reduced_taxable_base = $75.00
  assertion result.theoretical_taxable_base = $75.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_W8EX06_FractionalBalance_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_FractionalBalance_Oracle:
  # 100 − 0,004 − 0,014 = 99,982. Las dos reducciones no se redondean por separado.
  definition result.taxable_base equals $100.00
  definition result.state_comparator equals $100.00
  definition result.retained_state_reductions equals 0.004
  definition result.prior_reduced_bases equals [$20.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.014
  assertion result.reduced_taxable_base = $99.98
  assertion result.theoretical_taxable_base = $119.98
  assertion result.state_difference = (-$0.02)
```

```catala
#[test]
declaration scope Test_W8EX06_PersonalAndBusiness_Oracle:
  output result scope Isd_extremadura_inheritance_base.ExtremaduraIsdInheritanceBase

scope Test_W8EX06_PersonalAndBusiness_Oracle:
  # 600 000 − 500 000 − 60 000 − 30 000 − 8 000 = 2 000.
  definition result.taxable_base equals $600,000.00
  definition result.state_comparator equals $520,000.00
  definition result.retained_state_reductions equals 8000.0
  definition result.prior_reduced_bases equals [$300.00]
  definition result.split_ownership_increment equals $50.00
  definition result.relationship_reduction_exact equals 500000.0
  definition result.disability_reduction_exact equals 60000.0
  definition result.family_business_reduction_exact equals 30000.0
  assertion result.reduced_taxable_base = $2,000.00
  assertion result.theoretical_taxable_base = $2,350.00
  assertion result.state_difference = (-$518,000.00)
```
