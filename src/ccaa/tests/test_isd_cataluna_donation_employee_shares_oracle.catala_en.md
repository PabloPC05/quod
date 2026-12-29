> Using Isd_cataluna_donation_employee_shares

# W8-CT-24 · ISD 2026 · Cataluña · Donaciones · participaciones de trabajadores · Oracle

El adquirente sin parentesco debe superar el 50 % después de la donación. Los mínimos de servicio, dirección y remuneración admiten igualdad. Sobre 1.000, la proporción de 600 / 1.000 al 95 % da 570.

```catala

#[test]
declaration scope Test_W8CT24_individual_share_zero_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_individual_share_zero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_individual_share_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_individual_share_below_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_individual_share_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_individual_share_at_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_individual_share_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_individual_share_above_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_family_share_zero_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_family_share_zero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_family_share_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_family_share_below_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.1999
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_family_share_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_family_share_at_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.20
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_family_share_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_family_share_above_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2001
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_direction_income_share_zero_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_direction_income_share_zero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.0
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_direction_income_share_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_direction_income_share_below_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.4999
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_direction_income_share_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_direction_income_share_at_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.50
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_direction_income_share_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_direction_income_share_above_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5001
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_donor_age_zero_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_donor_age_zero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_donor_age_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_donor_age_below_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_donor_age_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_donor_age_at_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_donor_age_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_donor_age_above_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 66
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_incapacity_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_incapacity_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals true
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_share_value_0_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_share_value_0_below_Oracle:
  definition result.share_value equals -$0.01
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_share_value_0_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_share_value_0_at_Oracle:
  definition result.share_value equals $0.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_share_value_0_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_share_value_0_above_Oracle:
  definition result.share_value equals $0.01
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.01)
  assertion (result.employee_shares_reduction_exact = 0.0057)

#[test]
declaration scope Test_W8CT24_no_equity_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_no_equity_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $0.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_negative_equity_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_negative_equity_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals -$100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_no_net_assets_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_no_net_assets_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $800.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_debt_over_assets_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_debt_over_assets_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $900.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_limited_ratio_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_limited_ratio_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $500.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $950.00)
  assertion (result.employee_shares_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT24_fractional_cent_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_fractional_cent_Oracle:
  definition result.share_value equals $0.08
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.05)
  assertion (result.employee_shares_reduction_exact = 0.0456)

#[test]
declaration scope Test_W8CT24_single_rounding_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_single_rounding_Oracle:
  definition result.share_value equals $0.06
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.03)
  assertion (result.employee_shares_reduction_exact = 0.0342)

#[test]
declaration scope Test_W8CT24_passive_company_fails_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_passive_company_fails_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals true
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_collective_investment_fails_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_collective_investment_fails_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_director_fails_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_director_fails_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals false
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_retention_met_fails_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_retention_met_fails_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals false
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_management_and_pay_ceased_fails_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_management_and_pay_ceased_fails_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals false
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_eligible_relative_fails_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_eligible_relative_fails_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_service_years_zero_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_service_years_zero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_service_years_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_service_years_below_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 9
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_service_years_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_service_years_at_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_service_years_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_service_years_above_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 11
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_management_years_zero_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_management_years_zero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_management_years_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_management_years_below_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 4
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_management_years_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_management_years_at_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_management_years_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_management_years_above_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 6
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_resulting_share_zero_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_resulting_share_zero_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.0
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_resulting_share_below_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_resulting_share_below_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.4999
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_resulting_share_at_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_resulting_share_at_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.50
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT24_resulting_share_above_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_resulting_share_above_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion (result.employee_shares_reduction = $570.00)
  assertion (result.employee_shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT24_active_throughout_fails_Oracle:
  result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Test_W8CT24_active_throughout_fails_Oracle:
  definition result.share_value equals $1,000.00
  definition result.operating_assets equals $800.00
  definition result.activity_debts equals $200.00
  definition result.net_equity equals $1,000.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```
