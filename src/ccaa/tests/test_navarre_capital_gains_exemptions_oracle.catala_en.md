> Using Navarre_capital_gains_exemptions

# Tests (Oracle) — W2-NA-20

Casos calculados manualmente desde `sources/ccaa/2026/navarra/BON-n-2008-90013.md`, arts. 44 y 45,
con la interfaz congelada en `docs/wave2_backlog/navarra.json`. En el art. 45.3 la exención se limita
al importe acumulado reinvertido hasta $240,000.00 y se prorratea por el cociente entre reinversión
admisible y producto de transmisión. En los casos de frontera, el importe del incremento es igual al
producto de transmisión, por lo que la exención es igual al importe admisible reinvertido.

```catala
#[test]
declaration scope Test_Navarre_W2NA20_Lifetime_Annuity_Zero_Reinvestment:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Lifetime_Annuity_Zero_Reinvestment:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $300,000.00
  definition result.reinvestment_amount equals $0.00
  definition result.taxpayer_completed_age equals 66
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.capital_gain_amount equals $300,000.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = $300,000.00

#[test]
declaration scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_Zero_Point_One_Cent:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_Zero_Point_One_Cent:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $300,000.00
  definition result.reinvestment_amount equals $0.01
  definition result.taxpayer_completed_age equals 66
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.capital_gain_amount equals $300,000.00
  assertion result.exempt_capital_gain = $0.01
  assertion result.taxable_capital_gain = $299,999.99

#[test]
declaration scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_U_Minus_One_Cent:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_U_Minus_One_Cent:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $300,000.00
  definition result.reinvestment_amount equals $239,999.99
  definition result.taxpayer_completed_age equals 66
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.capital_gain_amount equals $300,000.00
  assertion result.exempt_capital_gain = $239,999.99
  assertion result.taxable_capital_gain = $60,000.01

#[test]
declaration scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_At_U:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_At_U:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $300,000.00
  definition result.reinvestment_amount equals $240,000.00
  definition result.taxpayer_completed_age equals 66
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.capital_gain_amount equals $300,000.00
  assertion result.exempt_capital_gain = $240,000.00
  assertion result.taxable_capital_gain = $60,000.00

#[test]
declaration scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_U_Plus_One_Cent:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Lifetime_Annuity_Cap_U_Plus_One_Cent:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $300,000.00
  definition result.reinvestment_amount equals $240,000.01
  definition result.taxpayer_completed_age equals 66
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.capital_gain_amount equals $300,000.00
  assertion result.exempt_capital_gain = $240,000.00
  assertion result.taxable_capital_gain = $60,000.00

#[test]
declaration scope Test_Navarre_W2NA20_Prior_Annuity_Reinvestment_Uses_Remaining_Cap:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Prior_Annuity_Reinvestment_Uses_Remaining_Cap:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $50,000.00
  definition result.reinvestment_amount equals $50,000.00
  definition result.taxpayer_completed_age equals 66
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.prior_lifetime_annuity_reinvestments equals $239,000.00
  definition result.capital_gain_amount equals $50,000.00
  assertion result.exempt_capital_gain = $1,000.00
  assertion result.taxable_capital_gain = $49,000.00

#[test]
declaration scope Test_Navarre_W2NA20_Under_Age_Threshold_Not_Exempt:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Under_Age_Threshold_Not_Exempt:
  definition result.home_reinvestment_amount equals $0.00
  definition result.home_reinvestment_qualifies equals false
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.transmission_proceeds equals $100,000.00
  definition result.reinvestment_amount equals $100,000.00
  definition result.taxpayer_completed_age equals 65
  definition result.annuity_contract_within_six_months equals true
  definition result.annuity_starts_within_one_year equals true
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.capital_gain_amount equals $40,000.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.taxable_capital_gain = $40,000.00

#[test]
declaration scope Test_Navarre_W2NA20_Home_Reinvestment_Proportional_Exemption:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption

scope Test_Navarre_W2NA20_Home_Reinvestment_Proportional_Exemption:
  definition result.prior_lifetime_annuity_reinvestments equals $0.00
  definition result.reinvestment_in_affected_assets equals false
  definition result.reinvestment_in_entrepreneurial_entity_within_one_year equals false
  definition result.taxpayer_is_annuity_beneficiary equals true
  definition result.annuity_is_insured equals true
  definition result.annuity_payment_is_annual equals true
  definition result.annuity_decrease_rate equals 5%
  definition result.annuity_reinvestment_notified_to_insurer equals true
  definition result.transmission_proceeds equals $200,000.00
  definition result.reinvestment_amount equals $100,000.00
  definition result.home_reinvestment_amount equals $100,000.00
  definition result.home_reinvestment_qualifies equals true
  definition result.taxpayer_completed_age equals 40
  definition result.annuity_contract_within_six_months equals false
  definition result.annuity_starts_within_one_year equals false
  definition result.capital_gain_amount equals $80,000.00
  assertion result.exempt_capital_gain = $40,000.00
  assertion result.taxable_capital_gain = $40,000.00

#[test]
declaration scope Test_Navarre_W2NA20_Unjustified_Increase_Negative_Money:
  output result scope Navarre_capital_gains_exemptions.NavarreUnjustifiedIncreases

scope Test_Navarre_W2NA20_Unjustified_Increase_Negative_Money:
  definition result.unjustified_asset_market_value equals -$1.00
  definition result.nonexistent_liability_amount equals $0.00
  definition result.ownership_predates_prescription_period equals false
  assertion result.unjustified_increase_in_general_base = $0.00
```

```catala
#[test]
declaration scope Test_W2NA20_Annuity_Missing_Insurer_Notification_Oracle:
  output result scope Navarre_capital_gains_exemptions.NavarreReinvestmentExemption
scope Test_W2NA20_Annuity_Missing_Insurer_Notification_Oracle:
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
