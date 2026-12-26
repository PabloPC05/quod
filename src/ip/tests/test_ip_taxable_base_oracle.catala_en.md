> Module Test_ip_taxable_base_oracle
> Using Ip_taxable_base

```catala
#[test]
declaration scope Test_JustifiedDebt_Oracle:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_JustifiedDebt_Oracle:
  definition result.debt_nominal_value equals $100
  definition result.debt_duly_justified equals true
  definition result.guaranteed_amount_value equals $40
  definition result.guarantor_obliged_to_pay equals true
  definition result.mortgage_secures_deferred_price equals false
  definition result.debt_funds_exempt_assets equals false
  definition result.exempt_asset_value equals $0
  definition result.total_asset_value equals $1000
  assertion result.deductible_debts_value = $140
  assertion result.exempt_asset_debt_proportion = 0.0

#[test]
declaration scope Test_UnjustifiedDebt_Oracle:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_UnjustifiedDebt_Oracle:
  definition result.debt_nominal_value equals $100
  definition result.debt_duly_justified equals false
  definition result.guaranteed_amount_value equals $0
  definition result.guarantor_obliged_to_pay equals false
  definition result.mortgage_secures_deferred_price equals false
  definition result.debt_funds_exempt_assets equals false
  definition result.exempt_asset_value equals $0
  definition result.total_asset_value equals $1000
  assertion result.deductible_debts_value = $0

#[test]
declaration scope Test_ExemptDebt_Oracle:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_ExemptDebt_Oracle:
  definition result.debt_nominal_value equals $100
  definition result.debt_duly_justified equals true
  definition result.guaranteed_amount_value equals $0
  definition result.guarantor_obliged_to_pay equals false
  definition result.mortgage_secures_deferred_price equals false
  definition result.debt_funds_exempt_assets equals true
  definition result.exempt_asset_value equals $100
  definition result.total_asset_value equals $1000
  assertion result.deductible_debts_value = $90
  assertion result.exempt_asset_debt_proportion = 0.1

#[test]
declaration scope Test_PartialExemption_Oracle:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_PartialExemption_Oracle:
  definition result.debt_nominal_value equals $100
  definition result.debt_duly_justified equals true
  definition result.guaranteed_amount_value equals $0
  definition result.guarantor_obliged_to_pay equals false
  definition result.mortgage_secures_deferred_price equals false
  definition result.debt_funds_exempt_assets equals true
  definition result.exempt_asset_value equals $400
  definition result.total_asset_value equals $1000
  assertion result.deductible_debts_value = $60
  assertion result.exempt_asset_debt_proportion = 0.4

#[test]
declaration scope Test_ZeroTotal_Oracle:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_ZeroTotal_Oracle:
  definition result.debt_nominal_value equals $100
  definition result.debt_duly_justified equals true
  definition result.guaranteed_amount_value equals $0
  definition result.guarantor_obliged_to_pay equals false
  definition result.mortgage_secures_deferred_price equals false
  definition result.debt_funds_exempt_assets equals true
  definition result.exempt_asset_value equals $100
  definition result.total_asset_value equals $0
  assertion result.deductible_debts_value = $0
  assertion result.exempt_asset_debt_proportion = 0.0

#[test]
declaration scope Test_NegativeNet_Oracle:
  output result scope Ip_taxable_base.IpNetTaxableBase

scope Test_NegativeNet_Oracle:
  definition result.assets_and_rights_value equals $10
  definition result.real_charges_value equals $15
  definition result.taxes_under_real_obligation equals false
  assertion result.net_wealth = -$5
  assertion result.charges_and_debts_value = $15

#[test]
declaration scope Test_RealObligation_Oracle:
  output result scope Ip_taxable_base.IpNetTaxableBase

scope Test_RealObligation_Oracle:
  definition result.assets_and_rights_value equals $1000
  definition result.real_charges_value equals $100
  definition result.taxes_under_real_obligation equals true
  assertion result.net_wealth = $900
  assertion result.charges_and_debts_value = $100
```
