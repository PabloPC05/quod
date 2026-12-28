> Using Ip_la_rioja
> Using Fiscal_math
> Using Ip_liquidable_base

# W7-IPC-13 · Coder · Ip_la_rioja

```catala

#[test]
declaration scope Test_IPC13_Parameters:
  parameters scope Ip_la_rioja.IpLaRiojaParameters

scope Test_IPC13_Parameters:
  assertion parameters.regional_minimum_approved = true
  assertion parameters.regional_minimum_amount = $700,000.00
  assertion parameters.regional_scale_approved = false
  assertion (List.nth_element of parameters.regional_scale_brackets, 1) = Absent

#[test]
declaration scope Test_IPC13_Minimum_0_Zero:
  parameters scope Ip_la_rioja.IpLaRiojaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC13_Minimum_0_Zero:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $0.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC13_Minimum_0_Below:
  parameters scope Ip_la_rioja.IpLaRiojaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC13_Minimum_0_Below:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $699,999.99
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC13_Minimum_0_At:
  parameters scope Ip_la_rioja.IpLaRiojaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC13_Minimum_0_At:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.00
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.00

#[test]
declaration scope Test_IPC13_Minimum_0_Above:
  parameters scope Ip_la_rioja.IpLaRiojaParameters
  exemption scope Ip_liquidable_base.IpExemptMinimum
  result scope Ip_liquidable_base.IpLiquidableBase

scope Test_IPC13_Minimum_0_Above:
  definition exemption.regional_minimum_approved equals parameters.regional_minimum_approved
  definition exemption.regional_minimum_amount equals parameters.regional_minimum_amount
  definition exemption.taxes_under_real_obligation equals false
  definition result.taxable_base equals $700,000.01
  definition result.exempt_minimum equals exemption.exempt_minimum
  assertion exemption.exempt_minimum = $700,000.00
  assertion exemption.statutory_minimum_applied = false
  assertion result.liquidable_base = $0.01

#[test]
declaration scope Test_IPC13_Quota_Below:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_Quota_Below:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC13_Quota_At:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_Quota_At:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC13_Quota_Above:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_Quota_Above:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.01

#[test]
declaration scope Test_IPC13_Optional:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_Optional:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $50.00

#[test]
declaration scope Test_IPC13_Waived:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_Waived:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC13_Exhausted:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_Exhausted:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $96.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC13_NegativeStateBenefits:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_NegativeStateBenefits:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals -$1.00
  definition result.ceuta_melilla_bonus equals -$2.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $30.00

#[test]
declaration scope Test_IPC13_NegativeSolidarity:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_NegativeSolidarity:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals -$1.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC13_EqualQuotas_Below:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_EqualQuotas_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $99.99
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.01
  assertion result.deductions_and_bonuses_amount = $20.01

#[test]
declaration scope Test_IPC13_EqualQuotas_At:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_EqualQuotas_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $100.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC13_EqualQuotas_Above:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_EqualQuotas_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $100.01
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC13_BalanceCap_Below:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_BalanceCap_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $19.99
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC13_BalanceCap_At:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_BalanceCap_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $20.00
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC13_BalanceCap_Above:
  result scope Ip_la_rioja.IpLaRiojaRelief

scope Test_IPC13_BalanceCap_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $20.01
  definition result.claims_difference_bonus equals true
  assertion result.regional_bonus_amount = $79.99
  assertion result.deductions_and_bonuses_amount = $99.99
```
