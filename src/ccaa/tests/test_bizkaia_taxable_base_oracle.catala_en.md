> Using Bizkaia_taxable_base

# Blind Oracle — W2-BI-15 (arts. 67, 68 y 69 NF 13/2013)

Cálculos manuales desde el texto fijado. El art. 67 impone el orden de reducciones y prohíbe una base liquidable general negativa; el art. 69 permite reducir también la base del ahorro con el remanente, salvo convivencia.

```catala
#[test]
declaration scope Test_Bizkaia_W2BI15_Zero_Bases:
  output result scope Bizkaia_taxable_base.BizkaiaTaxableBase
scope Test_Bizkaia_W2BI15_Zero_Bases:
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.compensatory_pension_and_alimony_payments equals $0.00
  definition result.payer_and_recipient_live_together equals false
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.joint_filing_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $0.00

#[test]
declaration scope Test_Bizkaia_W2BI15_Alimony_And_Order:
  output result scope Bizkaia_taxable_base.BizkaiaTaxableBase
scope Test_Bizkaia_W2BI15_Alimony_And_Order:
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.compensatory_pension_and_alimony_payments equals $4,000.00
  definition result.payer_and_recipient_live_together equals false
  definition result.social_security_reduction equals $3,000.00
  definition result.disabled_person_reduction equals $0.00
  definition result.joint_filing_reduction equals $4,896.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI15_Alimony_Remnant_To_Savings:
  output result scope Bizkaia_taxable_base.BizkaiaTaxableBase
scope Test_Bizkaia_W2BI15_Alimony_Remnant_To_Savings:
  definition result.general_tax_base equals $2,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.compensatory_pension_and_alimony_payments equals $4,000.00
  definition result.payer_and_recipient_live_together equals false
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.joint_filing_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_taxable_base = $0.00
  assertion result.savings_taxable_base = $1,000.00

#[test]
declaration scope Test_Bizkaia_W2BI15_Alimony_With_Cohabitation:
  output result scope Bizkaia_taxable_base.BizkaiaTaxableBase
scope Test_Bizkaia_W2BI15_Alimony_With_Cohabitation:
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.compensatory_pension_and_alimony_payments equals $4,000.00
  definition result.payer_and_recipient_live_together equals true
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.joint_filing_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_taxable_base = $10,000.00
  assertion result.savings_taxable_base = $3,000.00

#[test]
declaration scope Test_Bizkaia_W2BI15_Negative_General_Base:
  output result scope Bizkaia_taxable_base.BizkaiaTaxableBase
scope Test_Bizkaia_W2BI15_Negative_General_Base:
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.compensatory_pension_and_alimony_payments equals $0.00
  definition result.payer_and_recipient_live_together equals false
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.joint_filing_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $0.00
  assertion result.general_taxable_base = -$5,000.00
  assertion result.savings_taxable_base = $2,000.00

#[test]
declaration scope Test_Bizkaia_W2BI15_Prior_Year_Compensation:
  output result scope Bizkaia_taxable_base.BizkaiaTaxableBase
scope Test_Bizkaia_W2BI15_Prior_Year_Compensation:
  definition result.general_tax_base equals $8,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.compensatory_pension_and_alimony_payments equals $0.00
  definition result.payer_and_recipient_live_together equals false
  definition result.social_security_reduction equals $0.00
  definition result.disabled_person_reduction equals $0.00
  definition result.joint_filing_reduction equals $0.00
  definition result.prior_years_negative_general_taxable_base equals $5,000.00
  assertion result.general_taxable_base = $3,000.00
  assertion result.savings_taxable_base = $1,000.00
```
