> Using Navarre_capital_gains_exemptions

# Tests (Coder) — W2-NA-20 arts. 44 y 45

```catala
#[test]
declaration scope Test_Zero:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Zero:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $500,000
  definition result.reinvestment_amount equals $500,000
  definition result.taxpayer_completed_age equals 70
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.prior_lifetime_annuity_reinvestments equals $0
  definition result.capital_gain_amount equals $500,000
  assertion result.exempt_capital_gain = $240,000
  assertion result.taxable_capital_gain = $260,000

#[test]
declaration scope Test_BelowCap:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_BelowCap:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $500,000
  definition result.reinvestment_amount equals $500,000
  definition result.taxpayer_completed_age equals 70
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.prior_lifetime_annuity_reinvestments equals $239,999.99
  definition result.capital_gain_amount equals $500,000
  assertion result.exempt_capital_gain = $0.01
  assertion result.taxable_capital_gain = $499,999.99

#[test]
declaration scope Test_AtCap:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_AtCap:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $500,000
  definition result.reinvestment_amount equals $500,000
  definition result.taxpayer_completed_age equals 70
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.prior_lifetime_annuity_reinvestments equals $240,000
  definition result.capital_gain_amount equals $500,000
  assertion result.exempt_capital_gain = $0
  assertion result.taxable_capital_gain = $500,000

#[test]
declaration scope Test_AboveCap:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_AboveCap:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $500,000
  definition result.reinvestment_amount equals $500,000
  definition result.taxpayer_completed_age equals 70
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.prior_lifetime_annuity_reinvestments equals $240,000.01
  definition result.capital_gain_amount equals $500,000
  assertion result.exempt_capital_gain = $0
  assertion result.taxable_capital_gain = $500,000

#[test]
declaration scope Test_W2NA20_NegativeMoneyEdge_Unjustified:
  output result scope Navarre_capital_gains_exemptions.NavarreUnjustifiedIncreases

scope Test_W2NA20_NegativeMoneyEdge_Unjustified:
  definition result.unjustified_asset_market_value equals -$10
  definition result.nonexistent_liability_amount equals -$5
  definition result.ownership_predates_prescription_period equals false
  assertion result.unjustified_increase_in_general_base = $0


#[test]
declaration scope Test_W2NA20_NegativeMoneyEdge:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_W2NA20_NegativeMoneyEdge:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $500,000
  definition result.reinvestment_amount equals $200,000
  definition result.taxpayer_completed_age equals 70
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.prior_lifetime_annuity_reinvestments equals $0
  definition result.capital_gain_amount equals -$100
  assertion result.exempt_capital_gain = $0
  assertion result.taxable_capital_gain = -$100
```

```catala
#[test]
declaration scope Test_W2NA20_Annuity_Missing_Insurer_Notification:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption
scope Test_W2NA20_Annuity_Missing_Insurer_Notification:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.capital_gain_amount equals $100.00
  definition result.transmission_proceeds equals $100.00
  definition result.reinvestment_amount equals $100.00
  definition result.taxpayer_completed_age equals 66
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals false
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = $100.00
```
