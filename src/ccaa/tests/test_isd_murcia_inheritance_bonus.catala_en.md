> Using Isd_murcia_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-MU-06 · Pruebas del Coder

```catala
#[test]
declaration scope MU6_BaseNegative0_01:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_BaseNegative0_01:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.theoretical_tax_liability equals -$0.01
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU6_Base0:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_Base0:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $0.00
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU6_Base0_01:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_Base0_01:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.theoretical_tax_liability equals $0.01
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU6_GroupI:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_GroupI:
  definition result.relationship_group equals GroupI
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $23.10
  assertion result.net_tax = $0.23
```

```catala
#[test]
declaration scope MU6_GroupII:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_GroupII:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $23.10
  assertion result.net_tax = $0.23
```

```catala
#[test]
declaration scope MU6_GroupIII:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_GroupIII:
  definition result.relationship_group equals GroupIII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $23.33
```

```catala
#[test]
declaration scope MU6_GroupIV:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_GroupIV:
  definition result.relationship_group equals GroupIV
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.prior_deductions equals $10.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 0%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $23.33
```

```catala
#[test]
declaration scope MU6_Exhausted:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_Exhausted:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.prior_deductions equals $34.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU6_NegativeDeduction:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_NegativeDeduction:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.prior_deductions equals -$1.00
  assertion result.tax_liability = $33.33
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $33.00
  assertion result.net_tax = $0.33
```

```catala
#[test]
declaration scope MU6_ZeroDivisor:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_ZeroDivisor:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $100.00
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope MU6_FractionalCent:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope MU6_FractionalCent:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $1.00
  definition result.theoretical_taxable_base equals $2.00
  definition result.theoretical_tax_liability equals $0.01
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```
