> Using Navarre_capital_gains

# Tests (Oracle) — W2-NA-17 · arts. 39 y 40

Los resultados se deducen de los arts. 39 y 40 fijados en
`sources/ccaa/2026/navarra/BON-n-2008-90013.md`. La exención por primera transmisión de vivienda
habitual aplica hasta 300.000 euros de incremento; el exceso tributa. Para transmisiones onerosas
de escasa cuantía deben cumplirse simultáneamente el límite anual de 3.000 euros y que la ganancia
grave no supere el 50 % del importe transmitido. El balance conserva el signo de la ganancia o
pérdida.

```catala
#[test]
declaration scope Test_W2NA17_Navarre_Primary_Residence_Gain_Zero:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Primary_Residence_Gain_Zero:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 71
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $0.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $0.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $0.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $0.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.capital_gain_or_loss_balance = $0.00

#[test]
declaration scope Test_W2NA17_Navarre_Primary_Residence_Gain_Just_Below_300000:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Primary_Residence_Gain_Just_Below_300000:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 71
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $300,000.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $299,999.99
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $299,999.99
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $299,999.99
  assertion result.exempt_capital_gain = $299,999.99
  assertion result.capital_gain_or_loss_balance = $0.00

#[test]
declaration scope Test_W2NA17_Navarre_Primary_Residence_Gain_At_300000:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Primary_Residence_Gain_At_300000:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 71
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $300,000.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $300,000.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $300,000.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $300,000.00
  assertion result.exempt_capital_gain = $300,000.00
  assertion result.capital_gain_or_loss_balance = $0.00

#[test]
declaration scope Test_W2NA17_Navarre_Primary_Residence_Gain_Above_300000:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Primary_Residence_Gain_Above_300000:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 71
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $300,000.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $300,000.01
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $300,000.01
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $300,000.01
  assertion result.exempt_capital_gain = $300,000.00
  assertion result.capital_gain_or_loss_balance = $0.01

#[test]
declaration scope Test_W2NA17_Navarre_Small_Transfer_Zero:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Small_Transfer_Zero:
  definition result.alteration_arises_from_transmission equals true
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
  definition result.capital_gain_amount equals $0.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $0.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $0.00
  definition result.acquisition_value equals $0.00
  assertion result.capital_gain_or_loss_amount = $0.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.capital_gain_or_loss_balance = $0.00

#[test]
declaration scope Test_W2NA17_Navarre_Small_Transfer_299999:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Small_Transfer_299999:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 0
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $4,000.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $300.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $2,999.99
  definition result.taxable_gain_amount equals $300.00
  definition result.transmission_value equals $2,999.99
  definition result.acquisition_value equals $2,699.99
  assertion result.capital_gain_or_loss_amount = $300.00
  assertion result.exempt_capital_gain = $300.00
  assertion result.capital_gain_or_loss_balance = $0.00

#[test]
declaration scope Test_W2NA17_Navarre_Small_Transfer_3000:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Small_Transfer_3000:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 0
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $4,000.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $300.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $3,000.00
  definition result.taxable_gain_amount equals $300.00
  definition result.transmission_value equals $3,000.00
  definition result.acquisition_value equals $2,700.00
  assertion result.capital_gain_or_loss_amount = $300.00
  assertion result.exempt_capital_gain = $300.00
  assertion result.capital_gain_or_loss_balance = $0.00

#[test]
declaration scope Test_W2NA17_Navarre_Small_Transfer_Above_3000:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Small_Transfer_Above_3000:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 0
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $4,000.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals $300.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $3,000.01
  definition result.taxable_gain_amount equals $300.00
  definition result.transmission_value equals $3,000.01
  definition result.acquisition_value equals $2,700.01
  assertion result.capital_gain_or_loss_amount = $300.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.capital_gain_or_loss_balance = $300.00

#[test]
declaration scope Test_W2NA17_Navarre_Negative_Capital_Loss:
  output result scope Navarre_capital_gains.NavarreCapitalGains

scope Test_W2NA17_Navarre_Negative_Capital_Loss:
  definition result.alteration_arises_from_transmission equals true
  definition result.exceeds_award_in_community_dissolution equals false
  definition result.transmission_is_lucrative_inter_vivos_of_business equals false
  definition result.transferor_exercised_activity_years equals 0
  definition result.participations_acquired_years_ago equals 0
  definition result.acquirer_maintenance_years equals 0
  definition result.acquirer_worked_in_company_years equals 0
  definition result.transferor_completed_age equals 0
  definition result.acquirer_family_participation_percentage equals 0%
  definition result.property_is_primary_residence equals $4,000.00
  definition result.transferor_severely_or_greatly_dependent equals false
  definition result.capital_gain_amount equals -$1,000.00
  definition result.prior_years_primary_residence_exemption_applied equals false
  definition result.aggregate_annual_onerous_transmissions equals $4,000.00
  definition result.taxable_gain_amount equals $0.00
  definition result.transmission_value equals $4,000.00
  definition result.acquisition_value equals $5,000.00
  assertion result.capital_gain_or_loss_amount = -$1,000.00
  assertion result.exempt_capital_gain = $0.00
  assertion result.capital_gain_or_loss_balance = -$1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA17_OneFinalRounding:
  output result scope Navarre_capital_gains.NavarreCapitalGains
scope Test_Oracle_Navarre_W2NA17_OneFinalRounding:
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
  # El balance es 0,01 - 0,005 = 0,005; redondeado una sola vez queda en 0,01.
  assertion result.capital_gain_or_loss_balance = $0.01
```
