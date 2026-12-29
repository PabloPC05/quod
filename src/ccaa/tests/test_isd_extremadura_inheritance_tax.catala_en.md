> Using Isd_extremadura_inheritance_tax
> Using Isd_state_tariff_and_tax

# W8-EX-07 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxOrdinary:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxOrdinary:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.allocated_tax = $1.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxCurrentBelow:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxCurrentBelow:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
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
declaration scope TestExtremaduraIsdInheritanceTaxCurrentAt:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxCurrentAt:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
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
declaration scope TestExtremaduraIsdInheritanceTaxCurrentAbove:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxCurrentAbove:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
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
declaration scope TestExtremaduraIsdInheritanceTaxZeroDivisor:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxZeroDivisor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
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
declaration scope TestExtremaduraIsdInheritanceTaxNetFloor:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxNetFloor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $101.00
  definition result.state_deductions equals $20.00
  definition result.payments_on_account equals $10.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$10.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxAvailable:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxAvailable:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $5.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $95.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxDeductions:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxDeductions:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.25
  definition result.payments_on_account equals $1.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $0.75
  assertion result.tax_payable = -$0.25
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxProrated:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxProrated:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $33.33
  assertion result.regional_bonus_amount = $33.00
  assertion result.net_tax = $0.33
  assertion result.tax_payable = $0.33
  assertion result.allocated_tax = $0.33
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxNoIntermediateRounding:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxNoIntermediateRounding:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $2,000.00
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxLate:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxLate:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals false
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxThirdGroup:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxThirdGroup:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxPartner:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxPartner:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals true
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.allocated_tax = $1.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxExtension:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxExtension:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals true
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.allocated_tax = $1.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxPartialInventory:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxPartialInventory:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxNoAllocation:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxNoAllocation:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals false
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
  assertion result.allocated_tax = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceTaxBalanceDue:
  output result scope Isd_extremadura_inheritance_tax.ExtremaduraIsdInheritanceTax

scope TestExtremaduraIsdInheritanceTaxBalanceDue:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.40
  definition result.relationship_group equals GroupII
  definition result.equivalent_spouse equals false
  definition result.special_relationship equals false
  definition result.timely_filing equals true
  definition result.allocation_chosen equals true
  definition result.complete_inventory equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $0.60
  assertion result.allocated_tax = $0.60
```
