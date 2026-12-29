> Using Isd_extremadura_inheritance_tax
> Using Isd_state_tariff_and_tax

# W8-EX-07 · ISD 2026 · Extremadura · Sucesiones · cuota estatal y bonificaciones · Oracle

Arts. 20 y 33. Se toma la cuota teórica estatal y se imputa por la proporción de bases. Sobre 4.000 € al 7,65 % la cuota es 306 € y el 99 % son 302,94 €. Afectar el ingreso a pymes conserva la deuda.

```catala
#[test]
declaration scope Test_W8EX07_Allocated_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Allocated_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.allocated_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8EX07_NoElection_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_NoElection_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals false
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_Incomplete_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Incomplete_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals false
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_Late_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Late_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals false
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $306.00
  assertion result.tax_payable = $306.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_GroupI_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_GroupI_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = $3.06
  assertion result.allocated_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8EX07_GroupIV_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_GroupIV_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.theoretical_liability equals $612.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $612.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $612.00
  assertion result.tax_payable = $612.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_Extension_equivalent_spouse_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Extension_equivalent_spouse_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.theoretical_liability equals $612.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals true
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $612.00
  assertion result.regional_bonus_amount = $605.88
  assertion result.net_tax = $6.12
  assertion result.tax_payable = $6.12
  assertion result.allocated_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8EX07_Extension_special_relationship_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Extension_special_relationship_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.theoretical_liability equals $612.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $612.00
  assertion result.regional_bonus_amount = $605.88
  assertion result.net_tax = $6.12
  assertion result.tax_payable = $6.12
  assertion result.allocated_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8EX07_StateCoefficient_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_StateCoefficient_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.5882
  definition result.theoretical_liability equals $485.99
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $485.99
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $485.99
  assertion result.tax_payable = $485.99
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_HalfBase_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_HalfBase_Oracle:
  definition result.reduced_taxable_base equals $2,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $153.00
  assertion result.regional_bonus_amount = $151.47
  assertion result.net_tax = $1.53
  assertion result.tax_payable = $1.53
  assertion result.allocated_tax = $1.53
```

```catala
#[test]
declaration scope Test_W8EX07_DeductionAndAdvance_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_DeductionAndAdvance_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $1.00
  definition result.payments_on_account equals $1.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $2.06
  assertion result.tax_payable = $1.06
  assertion result.allocated_tax = $1.06
```

```catala
#[test]
declaration scope Test_W8EX07_Refund_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Refund_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $3.07
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $3.06
  assertion result.tax_payable = (-$0.01)
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_NoBalance_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_NoBalance_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $306.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_NetFloor_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_NetFloor_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $4.00
  definition result.payments_on_account equals $1.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $306.00
  assertion result.regional_bonus_amount = $302.94
  assertion result.net_tax = $0.00
  assertion result.tax_payable = (-$1.00)
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_Zero_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Zero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_Cent_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_Cent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_NegativeTheory_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_NegativeTheory_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals (-$0.01)
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8EX07_NoCurrentBase_Oracle:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope Test_W8EX07_NoCurrentBase_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $306.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.timely_filing equals true
  definition result.special_relationship equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.allocated_tax = $0.00
```
