> Using Navarre_capital_gains
> Using Fiscal_types

# Tests — W2-NA-17. Umbrales de 300.000 y 3.000 euros (u-0,01, u, u+0,01).

```catala
#[test]
declaration scope Test_Navarre_Home_Below_300000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Home_Below_300000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 70
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $1.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $299,999.99
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $299,999.99
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $299,999.99
  assertion result.exempt_capital_gain = $299,999.99

#[test]
declaration scope Test_Navarre_Home_At_300000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Home_At_300000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 70
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $1.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $300,000.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $300,000.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $300,000.00
  assertion result.exempt_capital_gain = $300,000.00

#[test]
declaration scope Test_Navarre_Home_Above_300000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Home_Above_300000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 70
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $1.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $300,000.01
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $300,000.01
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $300,000.01
  assertion result.exempt_capital_gain = $300,000.00

#[test]
declaration scope Test_Navarre_Onerous_Below_3000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Onerous_Below_3000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 50
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $1,000.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $2,999.99
  definition result.taxable_gain_amount equals $1,000.00
  definition result.transmission_value equals $1,000.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $1,000.00
  assertion result.exempt_capital_gain = $1,000.00

#[test]
declaration scope Test_Navarre_Onerous_At_3000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Onerous_At_3000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 50
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $1,000.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $3,000.00
  definition result.taxable_gain_amount equals $1,000.00
  definition result.transmission_value equals $1,000.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $1,000.00
  assertion result.exempt_capital_gain = $1,000.00

#[test]
declaration scope Test_Navarre_Onerous_Above_3000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Onerous_Above_3000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 50
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $1,000.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $3,000.01
  definition result.taxable_gain_amount equals $1,000.00
  definition result.transmission_value equals $1,000.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $1,000.00
  assertion result.exempt_capital_gain = $0

#[test]
declaration scope Test_Navarre_Negative_Loss_Preserved:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Negative_Loss_Preserved:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 50
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals -$100.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $0
  definition result.acquisition_value equals $100.00
  assertion result.capital_gain_or_loss_amount = -$100.00
  assertion result.capital_gain_or_loss_balance = -$100.00

#[test]
declaration scope Test_Navarre_Excess_Over_Fifty_Percent:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Excess_Over_Fifty_Percent:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 50
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $1,500.01
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $3,000.00
  definition result.taxable_gain_amount equals $1,500.01
  definition result.transmission_value equals $1,500.01
  definition result.acquisition_value equals $0.00
  assertion result.exempt_capital_gain = $1,500.00


#[test]
declaration scope Test_Navarre_Home_Zero_300000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Home_Zero_300000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 70
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $1.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $0.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $0.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $0.00
  assertion result.exempt_capital_gain = $0.00


#[test]
declaration scope Test_Navarre_Onerous_Zero_3000_00:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_Navarre_Onerous_Zero_3000_00:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 50
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $100.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $0.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $100.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $100.00
  assertion result.exempt_capital_gain = $0.00
```

```catala
#[test]
declaration scope Test_W2NA17_Balance_Redondeo_Unico:
  output result scope Navarre_capital_gains.NavarreCapitalGains
scope Test_W2NA17_Balance_Redondeo_Unico:
  definition result.alteration_arises_from_transmission equals false
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 0
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $0.01
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $0.01
  definition result.taxable_gain_amount equals $0.01
  definition result.transmission_value equals $0.00
  definition result.acquisition_value equals $0.00
  # El saldo decimal 0,005 se redondea una vez a 0,01; las salidas intermedias redondeadas son ambas 0,01.
  assertion result.capital_gain_or_loss_amount = $0.01
  assertion result.exempt_capital_gain = $0.01
  assertion result.capital_gain_or_loss_balance = $0.01
```
