> Using Isd_cataluna_donation_shares

# W8-CT-23 · ISD 2026 · Cataluña · Donaciones · participaciones familiares · Oracle

La fracción afecta es (800 − 200) / 1.000. Sobre 1.000 corresponden 570 al 95 % o 582 al 97 % en sociedad laboral. El vínculo hasta tercer grado y los cinco años de mantenimiento entran acreditados por separado.

```catala

#[test]
declaration scope Test_W8CT23_individual_share_zero_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_individual_share_zero_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_individual_share_below_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_individual_share_below_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_individual_share_at_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_individual_share_at_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_individual_share_above_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_individual_share_above_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_family_share_zero_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_family_share_zero_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_family_share_below_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_family_share_below_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_family_share_at_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_family_share_at_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_family_share_above_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_family_share_above_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_direction_income_share_zero_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_direction_income_share_zero_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_direction_income_share_below_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_direction_income_share_below_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_direction_income_share_at_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_direction_income_share_at_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_direction_income_share_above_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_direction_income_share_above_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_donor_age_zero_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_donor_age_zero_Oracle:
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
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_donor_age_below_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_donor_age_below_Oracle:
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
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_donor_age_at_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_donor_age_at_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_donor_age_above_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_donor_age_above_Oracle:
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
  definition result.donor_age equals 66
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_incapacity_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_incapacity_Oracle:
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
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals true
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $570.00)
  assertion (result.shares_reduction_exact = 570.0)

#[test]
declaration scope Test_W8CT23_share_value_0_below_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_share_value_0_below_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_share_value_0_at_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_share_value_0_at_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_share_value_0_above_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_share_value_0_above_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.01)
  assertion (result.shares_reduction_exact = 0.0057)

#[test]
declaration scope Test_W8CT23_no_equity_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_no_equity_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_negative_equity_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_negative_equity_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_no_net_assets_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_no_net_assets_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_debt_over_assets_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_debt_over_assets_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_limited_ratio_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_limited_ratio_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $950.00)
  assertion (result.shares_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT23_fractional_cent_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_fractional_cent_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.05)
  assertion (result.shares_reduction_exact = 0.0456)

#[test]
declaration scope Test_W8CT23_single_rounding_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_single_rounding_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.03)
  assertion (result.shares_reduction_exact = 0.0342)

#[test]
declaration scope Test_W8CT23_passive_company_fails_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_passive_company_fails_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_collective_investment_fails_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_collective_investment_fails_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_director_fails_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_director_fails_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_retention_met_fails_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_retention_met_fails_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_management_and_pay_ceased_fails_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_management_and_pay_ceased_fails_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals false
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_eligible_relative_fails_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_eligible_relative_fails_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals false
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT23_worker_owned_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_worker_owned_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals true
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $582.00)
  assertion (result.shares_reduction_exact = 582.0)

#[test]
declaration scope Test_W8CT23_worker_cent_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_worker_cent_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals true
  definition result.company_and_donor_conditions_retained equals true
  assertion (result.shares_reduction = $0.01)
  assertion (result.shares_reduction_exact = 0.00582)

#[test]
declaration scope Test_W8CT23_company_and_donor_conditions_retained_fails_Oracle:
  result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Test_W8CT23_company_and_donor_conditions_retained_fails_Oracle:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```
