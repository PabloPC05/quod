> Using Isd_murcia_inheritance_bonus
> Using Isd_state_tariff_and_tax

# W8-MU-06 · Oracle ciego · ISD 2026 · Región de Murcia · sucesiones · beneficio en cuota

Fuentes fijadas en `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:815-817`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

La deducción del 99 % se aplica a I y II sobre la parte de cuota actual disponible tras las deducciones anteriores.

En el caso ordinario, 1.200 × 2.000 / 6.000 = 400. Tras deducir 100 quedan 300, de los que 297 corresponden a la bonificación y 3 al saldo.

```catala
#[test]
declaration scope Test_W8MU06_GroupI_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_GroupI_Oracle:
  definition result.relationship_group equals GroupI
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $297.00
  assertion result.net_tax = $3.00
```

```catala
#[test]
declaration scope Test_W8MU06_GroupII_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_GroupII_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $297.00
  assertion result.net_tax = $3.00
```

```catala
#[test]
declaration scope Test_W8MU06_GroupIII_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_GroupIII_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $300.00
```

```catala
#[test]
declaration scope Test_W8MU06_GroupIV_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_GroupIV_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $100.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 0.0
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $300.00
```

```catala
#[test]
declaration scope Test_W8MU06_ZeroDivisor_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_ZeroDivisor_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.theoretical_tax_liability equals $0.00
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU06_NoCurrentBase_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_NoCurrentBase_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU06_Exhausted_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_Exhausted_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $400.00
  assertion result.tax_liability = $400.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU06_Excess_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_Excess_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $400.01
  assertion result.tax_liability = $400.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8MU06_PriorNegative_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_PriorNegative_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals -$0.01
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $396.00
  assertion result.net_tax = $4.00
```

```catala
#[test]
declaration scope Test_W8MU06_PriorZero_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_PriorZero_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $396.00
  assertion result.net_tax = $4.00
```

```catala
#[test]
declaration scope Test_W8MU06_PriorCent_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_PriorCent_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $6,000.00
  definition result.theoretical_tax_liability equals $1,200.00
  definition result.prior_deductions equals $0.01
  assertion result.tax_liability = $400.00
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $395.99
  assertion result.net_tax = $4.00
```

La cuota sin redondear es 1,49 / 3. El 99 % son 0,4917 y el saldo es inferior a medio céntimo.

```catala
#[test]
declaration scope Test_W8MU06_FractionalCent_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_FractionalCent_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $5.00
  definition result.theoretical_taxable_base equals $15.00
  definition result.theoretical_tax_liability equals $1.49
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $0.50
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $0.49
  assertion result.net_tax = $0.00
```

101 / 3 × 0,99 = 33,33. El saldo exacto es 101 / 300.

```catala
#[test]
declaration scope Test_W8MU06_SingleRounding_Oracle:
  output result scope Isd_murcia_inheritance_bonus.IsdMurciaInheritanceBonus

scope Test_W8MU06_SingleRounding_Oracle:
  definition result.relationship_group equals GroupII
  definition result.reduced_taxable_base equals $100.00
  definition result.theoretical_taxable_base equals $300.00
  definition result.theoretical_tax_liability equals $101.00
  definition result.prior_deductions equals $0.00
  assertion result.tax_liability = $33.67
  assertion result.bonus_rate = 99%
  assertion result.regional_bonus_amount = $33.33
  assertion result.net_tax = $0.34
```
