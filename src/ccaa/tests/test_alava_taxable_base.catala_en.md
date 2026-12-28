> Using Alava_taxable_base

# W2-VI-07 · Reducciones y compensación de bases liquidables · Coder

```catala
#[test]
declaration scope Test_VI07_signed__0_01:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_signed__0_01:
  definition result.general_tax_base equals (-$0.01)
  definition result.savings_tax_base equals (-$0.01)
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_pension_reduction = $0.00
  assertion result.savings_pension_reduction = $0.00
  assertion result.compensatory_pension_and_alimony_reduction = $0.00
  assertion result.applied_social_security_reduction = $0.00
  assertion result.general_taxable_base_before_offset = (-$0.01)
  assertion result.general_taxable_base = (-$0.01)
  assertion result.savings_taxable_base = $0.00
  assertion result.unused_negative_general_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_VI07_signed_0:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_signed_0:
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_pension_reduction = $0.00
  assertion result.savings_pension_reduction = $0.00
  assertion result.compensatory_pension_and_alimony_reduction = $0.00
  assertion result.applied_social_security_reduction = $0.00
  assertion result.general_taxable_base_before_offset = $0.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $0.00
  assertion result.unused_negative_general_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_VI07_signed_0_01:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_signed_0_01:
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.01
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_pension_reduction = $0.00
  assertion result.savings_pension_reduction = $0.00
  assertion result.compensatory_pension_and_alimony_reduction = $0.00
  assertion result.applied_social_security_reduction = $0.00
  assertion result.general_taxable_base_before_offset = $0.01
  assertion result.general_taxable_base = $0.01
  assertion result.savings_taxable_base = $0.01
  assertion result.unused_negative_general_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_VI07_spillover:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_spillover:
  definition result.general_tax_base equals $500.00
  definition result.savings_tax_base equals $400.00
  definition result.judicial_spousal_pension_paid equals $600.00
  definition result.judicial_non_child_alimony_paid equals $100.00
  definition result.social_security_reduction equals $500.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $150.00
  assertion result.general_pension_reduction = $500.00
  assertion result.savings_pension_reduction = $200.00
  assertion result.compensatory_pension_and_alimony_reduction = $700.00
  assertion result.applied_social_security_reduction = $0.00
  assertion result.general_taxable_base_before_offset = $0.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $200.00
  assertion result.unused_negative_general_taxable_base = $150.00
```

```catala
#[test]
declaration scope Test_VI07_negative:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_negative:
  definition result.general_tax_base equals (-$500.00)
  definition result.savings_tax_base equals $100.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $400.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $150.00
  assertion result.general_pension_reduction = $0.00
  assertion result.savings_pension_reduction = $100.00
  assertion result.compensatory_pension_and_alimony_reduction = $100.00
  assertion result.applied_social_security_reduction = $0.00
  assertion result.general_taxable_base_before_offset = (-$500.00)
  assertion result.general_taxable_base = (-$500.00)
  assertion result.savings_taxable_base = $0.00
  assertion result.unused_negative_general_taxable_base = $650.00
```

```catala
#[test]
declaration scope Test_VI07_order:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_order:
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $125.00
  definition result.judicial_spousal_pension_paid equals $200.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $300.00
  definition result.disabled_person_reduction equals $200.00
  definition result.prior_years_negative_general_taxable_base equals $500.00
  assertion result.general_pension_reduction = $200.00
  assertion result.savings_pension_reduction = $0.00
  assertion result.compensatory_pension_and_alimony_reduction = $200.00
  assertion result.applied_social_security_reduction = $500.00
  assertion result.general_taxable_base_before_offset = $300.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $125.00
  assertion result.unused_negative_general_taxable_base = $200.00
```

```catala
#[test]
declaration scope Test_VI07_no_spillover:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_no_spillover:
  definition result.general_tax_base equals $500.00
  definition result.savings_tax_base equals $200.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals (-$200.00)
  definition result.social_security_reduction equals $800.00
  definition result.disabled_person_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_pension_reduction = $0.00
  assertion result.savings_pension_reduction = $0.00
  assertion result.compensatory_pension_and_alimony_reduction = $0.00
  assertion result.applied_social_security_reduction = $500.00
  assertion result.general_taxable_base_before_offset = $0.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $200.00
  assertion result.unused_negative_general_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_VI07_remaining:
  output result scope Alava_taxable_base.AlavaTaxableBase

scope Test_VI07_remaining:
  definition result.general_tax_base equals $800.00
  definition result.savings_tax_base equals $100.00
  definition result.judicial_spousal_pension_paid equals $0.00
  definition result.judicial_non_child_alimony_paid equals $0.00
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals (-$50.00)
  definition result.prior_years_negative_general_taxable_base equals $250.00
  assertion result.general_pension_reduction = $0.00
  assertion result.savings_pension_reduction = $0.00
  assertion result.compensatory_pension_and_alimony_reduction = $0.00
  assertion result.applied_social_security_reduction = $0.00
  assertion result.general_taxable_base_before_offset = $800.00
  assertion result.general_taxable_base = $550.00
  assertion result.savings_taxable_base = $100.00
  assertion result.unused_negative_general_taxable_base = $0.00
```
