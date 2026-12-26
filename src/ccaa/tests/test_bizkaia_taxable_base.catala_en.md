> Using Bizkaia_taxable_base
> Using Fiscal_types

# Tests de frontera — `Bizkaia_taxable_base` (W2-BI-15)

Sin umbrales monetarios declarados. edge_classes: negative_money.

```catala
#[test]
declaration scope Test_BI15_Negative_Reductions:
  output unit scope Bizkaia_taxable_base.BizkaiaTaxableBase

scope Test_BI15_Negative_Reductions:
  definition unit.general_tax_base equals $10,000.00
  definition unit.savings_tax_base equals $500.00
  definition unit.compensatory_pension_and_alimony_payments equals -$100.00
  definition unit.payer_and_recipient_live_together equals false
  definition unit.social_security_reduction equals -$20.00
  definition unit.disabled_person_reduction equals -$5.00
  definition unit.joint_filing_reduction equals -$10.00
  definition unit.prior_years_negative_general_taxable_base equals -$15.00
  assertion unit.general_taxable_base = $10,000.00
  assertion unit.savings_taxable_base = $500.00

```
```catala
#[test]
declaration scope Test_BI15_Alimony_General_Then_Savings:
  output unit scope Bizkaia_taxable_base.BizkaiaTaxableBase

scope Test_BI15_Alimony_General_Then_Savings:
  definition unit.general_tax_base equals $1,000.00
  definition unit.savings_tax_base equals $500.00
  definition unit.compensatory_pension_and_alimony_payments equals $1,200.00
  definition unit.payer_and_recipient_live_together equals false
  definition unit.social_security_reduction equals $0.00
  definition unit.disabled_person_reduction equals $0.00
  definition unit.joint_filing_reduction equals $0.00
  definition unit.prior_years_negative_general_taxable_base equals $0.00
  assertion unit.general_taxable_base = $0.00
  assertion unit.savings_taxable_base = $300.00

```
```catala
#[test]
declaration scope Test_BI15_Live_Together:
  output unit scope Bizkaia_taxable_base.BizkaiaTaxableBase

scope Test_BI15_Live_Together:
  definition unit.general_tax_base equals $1,000.00
  definition unit.savings_tax_base equals $500.00
  definition unit.compensatory_pension_and_alimony_payments equals $500.00
  definition unit.payer_and_recipient_live_together equals true
  definition unit.social_security_reduction equals $0.00
  definition unit.disabled_person_reduction equals $0.00
  definition unit.joint_filing_reduction equals $0.00
  definition unit.prior_years_negative_general_taxable_base equals $0.00
  assertion unit.general_taxable_base = $1,000.00
  assertion unit.savings_taxable_base = $500.00

```
