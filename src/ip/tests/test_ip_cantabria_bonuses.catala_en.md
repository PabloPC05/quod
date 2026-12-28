> Using Ip_cantabria_bonuses
> Using Ip_liquidable_base

# W7-IPC-16 · Coder · Ip_cantabria_bonuses

```catala

#[test]
declaration scope Test_IPC16_Quota_Below:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Quota_Below:
  definition result.net_gross_tax equals -$0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC16_Quota_At:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Quota_At:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00

#[test]
declaration scope Test_IPC16_Quota_Above:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Quota_Above:
  definition result.net_gross_tax equals $0.01
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.01

#[test]
declaration scope Test_IPC16_Optional:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Optional:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $50.00

#[test]
declaration scope Test_IPC16_Waived:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Waived:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC16_Exhausted:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Exhausted:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $96.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_NegativeStateBenefits:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_NegativeStateBenefits:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals -$1.00
  definition result.ceuta_melilla_bonus equals -$2.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $30.00

#[test]
declaration scope Test_IPC16_NegativeSolidarity:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_NegativeSolidarity:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals -$1.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_EqualQuotas_Below:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_EqualQuotas_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $99.99
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.01
  assertion result.deductions_and_bonuses_amount = $20.01

#[test]
declaration scope Test_IPC16_EqualQuotas_At:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_EqualQuotas_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $100.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC16_EqualQuotas_Above:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_EqualQuotas_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $100.01
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC16_BalanceCap_Below:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_BalanceCap_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $19.99
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_BalanceCap_At:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_BalanceCap_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $20.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_BalanceCap_Above:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_BalanceCap_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $20.01
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $79.99
  assertion result.deductions_and_bonuses_amount = $99.99

#[test]
declaration scope Test_IPC16_BaseZero:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_BaseZero:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  definition result.liquidable_base equals $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Base_Below:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Base_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $2,999,999.99
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_BaseWaived_Below:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_BaseWaived_Below:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  definition result.liquidable_base equals $2,999,999.99
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Base_At:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Base_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_BaseWaived_At:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_BaseWaived_At:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  definition result.liquidable_base equals $3,000,000.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Base_Above:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Base_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $50.00

#[test]
declaration scope Test_IPC16_BaseWaived_Above:
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_BaseWaived_Above:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals false
  definition result.liquidable_base equals $3,000,000.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $20.00

#[test]
declaration scope Test_IPC16_Wealth_700000_Zero:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_700000_Zero:
  definition base.taxable_base equals $0.00
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Wealth_700000_Below:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_700000_Below:
  definition base.taxable_base equals $699,999.99
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Wealth_700000_At:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_700000_At:
  definition base.taxable_base equals $700,000.00
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Wealth_700000_Above:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_700000_Above:
  definition base.taxable_base equals $700,000.01
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $0.01
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Wealth_3700000_Zero:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_3700000_Zero:
  definition base.taxable_base equals $0.00
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $0.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Wealth_3700000_Below:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_3700000_Below:
  definition base.taxable_base equals $3,699,999.99
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $2,999,999.99
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Wealth_3700000_At:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_3700000_At:
  definition base.taxable_base equals $3,700,000.00
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $3,000,000.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.deductions_and_bonuses_amount = $100.00

#[test]
declaration scope Test_IPC16_Wealth_3700000_Above:
  base scope Ip_liquidable_base.IpLiquidableBase
  result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_IPC16_Wealth_3700000_Above:
  definition base.taxable_base equals $3,700,000.01
  definition base.exempt_minimum equals $700,000.00
  definition result.liquidable_base equals base.liquidable_base
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $12.00
  definition result.ceuta_melilla_bonus equals $8.00
  definition result.itsgf_net_gross_tax equals $70.00
  definition result.claims_difference_bonus equals true
  assertion base.liquidable_base = $3,000,000.01
  assertion result.regional_bonus_amount = $30.00
  assertion result.deductions_and_bonuses_amount = $50.00
```
