> Using Navarre_scale
> Using Fiscal_math

# Tests de frontera de W2-NA-26

```catala
#[test]
declaration scope Test_W2NA26_Coder_Savings_6000_Under:
  output result scope Navarre_scale.NavarreSavingsScale

scope Test_W2NA26_Coder_Savings_6000_Under:
  definition result.savings_taxable_base equals $5,999.99
  assertion result.savings_gross_tax = $1,200.00
  assertion result.savings_gross_tax > $1,199.99
  assertion result.savings_gross_tax < $1,200.01
```

```catala
#[test]
declaration scope Test_W2NA26_Coder_Savings_6000_At:
  output result scope Navarre_scale.NavarreSavingsScale

scope Test_W2NA26_Coder_Savings_6000_At:
  definition result.savings_taxable_base equals $6,000.00
  assertion result.savings_gross_tax = $1,200.00
```

```catala
#[test]
declaration scope Test_W2NA26_Coder_Savings_6000_Over:
  output result scope Navarre_scale.NavarreSavingsScale

scope Test_W2NA26_Coder_Savings_6000_Over:
  definition result.savings_taxable_base equals $6,000.01
  assertion result.savings_gross_tax = $1,200.00
```

```catala
#[test]
declaration scope Test_W2NA26_Coder_Negative_Money:
  output result scope Navarre_scale.NavarreSavingsScale

scope Test_W2NA26_Coder_Negative_Money:
  definition result.savings_taxable_base equals -$1.00
  assertion result.savings_gross_tax > -$0.01
```

```catala
#[test]
declaration scope Test_W2NA26_Coder_Annuity_Cap_8000:
  output result scope Navarre_scale.NavarreGeneralScale

scope Test_W2NA26_Coder_Annuity_Cap_8000:
  definition result.general_taxable_base equals $10,000.00
  definition result.alimentary_annuities_to_children equals $8,000.01
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals true
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $1,618.78
```

```catala
#[test]
declaration scope Test_W2NA26_Coder_Annuity_Cap_8000_Under:
  output result scope Navarre_scale.NavarreGeneralScale

scope Test_W2NA26_Coder_Annuity_Cap_8000_Under:
  definition result.general_taxable_base equals $10,000.00
  definition result.alimentary_annuities_to_children equals $7,999.99
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals true
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $1,618.78
```

```catala
#[test]
declaration scope Test_W2NA26_Coder_Annuity_Cap_8000_At:
  output result scope Navarre_scale.NavarreGeneralScale

scope Test_W2NA26_Coder_Annuity_Cap_8000_At:
  definition result.general_taxable_base equals $10,000.00
  definition result.alimentary_annuities_to_children equals $8,000.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals true
  definition result.annuity_justified_by_bank_document equals true
  assertion result.general_gross_tax = $1,618.78
```

```catala
#[test]
declaration scope Test_W2NA26_Coder_General_66869:
  output result scope Navarre_scale.NavarreGeneralScale
scope Test_W2NA26_Coder_General_66869:
  definition result.general_taxable_base equals $66,869.00
  definition result.alimentary_annuities_to_children equals $0.00
  definition result.shared_custody equals false
  definition result.child_has_disability_at_least_33 equals false
  definition result.annuity_justified_by_bank_document equals false
  assertion result.general_gross_tax = $20,818.62
```
