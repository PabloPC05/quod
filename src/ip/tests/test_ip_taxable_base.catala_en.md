> Using Ip_taxable_base

# Tests (Coder) — W5-IP-07 — Base imponible: patrimonio neto, cargas y gravámenes y deudas deducibles

```catala
#[test]
declaration scope Test_Zero_Divisor:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_Zero_Divisor:
  definition result.debt_nominal_value equals $100.00
  definition result.debt_duly_justified equals true
  definition result.guaranteed_amount_value equals $0.00
  definition result.guarantor_obliged_to_pay equals false
  definition result.mortgage_secures_deferred_price equals false
  definition result.debt_funds_exempt_assets equals true
  definition result.exempt_asset_value equals $40.00
  definition result.total_asset_value equals $0.00
  assertion result.exempt_asset_debt_proportion = 0.0

#[test]
declaration scope Test_Negative_Money:
  output result scope Ip_taxable_base.IpNetTaxableBase

scope Test_Negative_Money:
  definition result.assets_and_rights_value equals $20.00
  definition result.real_charges_value equals $30.00
  definition result.charges_and_debts_excluded_under_real_obligation_value equals $0.00
  definition result.taxes_under_real_obligation equals false
  assertion result.net_wealth = -$10.00

#[test]
declaration scope Test_Guaranteed_Debt_Not_Due:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_Guaranteed_Debt_Not_Due:
  definition result.debt_nominal_value equals $0.00
  definition result.debt_duly_justified equals false
  definition result.guaranteed_amount_value equals $50.00
  definition result.guarantor_obliged_to_pay equals false
  definition result.mortgage_secures_deferred_price equals false
  definition result.debt_funds_exempt_assets equals false
  definition result.exempt_asset_value equals $0.00
  definition result.total_asset_value equals $100.00
  assertion result.deductible_debts_value = $0.00

#[test]
declaration scope Test_DeferredPriceDebt_Mortgage:
  output result scope Ip_taxable_base.IpDeductibleDebts

scope Test_DeferredPriceDebt_Mortgage:
  definition result.debt_nominal_value equals $125.00
  definition result.debt_duly_justified equals true
  definition result.guaranteed_amount_value equals $0.00
  definition result.guarantor_obliged_to_pay equals false
  definition result.mortgage_secures_deferred_price equals true
  definition result.debt_funds_exempt_assets equals false
  definition result.exempt_asset_value equals $0.00
  definition result.total_asset_value equals $500.00
  assertion result.deductible_debts_value = $125.00
  assertion result.deferred_price_or_secured_debt_is_justified = true

#[test]
declaration scope Test_RealObligation_ExcludesForeignCharges:
  output result scope Ip_taxable_base.IpNetTaxableBase

scope Test_RealObligation_ExcludesForeignCharges:
  definition result.assets_and_rights_value equals $1000.00
  definition result.real_charges_value equals $130.00
  definition result.charges_and_debts_excluded_under_real_obligation_value equals $30.00
  definition result.taxes_under_real_obligation equals true
  assertion result.charges_and_debts_value = $100.00
  assertion result.net_wealth = $900.00

```
