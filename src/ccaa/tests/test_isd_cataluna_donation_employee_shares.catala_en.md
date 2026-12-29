> Using Isd_cataluna_donation_employee_shares

# W8-CT-24 — Pruebas del Coder

```catala
#[test]
declaration scope Ct24Value0Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Value0Below:
  definition result.share_value equals -$0.01
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.00

#[test]
declaration scope Ct24Value0At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Value0At:
  definition result.share_value equals $0.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.00

#[test]
declaration scope Ct24Value0Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Value0Above:
  definition result.share_value equals $0.01
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.01
  assertion result.employee_shares_reduction_exact = 0.0095

#[test]
declaration scope Ct24DonorAge65Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24DonorAge65Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24DonorAge65At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24DonorAge65At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24DonorAge65Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24DonorAge65Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24IndividualShare0_05Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24IndividualShare0_05Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24IndividualShare0_05At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24IndividualShare0_05At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0500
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24IndividualShare0_05Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24IndividualShare0_05Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24FamilyShare0_2Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24FamilyShare0_2Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24FamilyShare0_2At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24FamilyShare0_2At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2000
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24FamilyShare0_2Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24FamilyShare0_2Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24DirectionIncomeShare0_5Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24DirectionIncomeShare0_5Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24DirectionIncomeShare0_5At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24DirectionIncomeShare0_5At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5000
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.resulting_share equals 0.5001
  definition result.active_throughout equals true
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24DirectionIncomeShare0_5Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24DirectionIncomeShare0_5Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24NoEquity:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24NoEquity:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24Deficit:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Deficit:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals -$10.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24AssetCap:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24AssetCap:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $190.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24DebtExcess:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24DebtExcess:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $130.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24Fraction:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Fraction:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $300.00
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
  assertion result.employee_shares_reduction = $31.67
  assertion result.employee_shares_reduction_exact = (95.0 / 3.0)

#[test]
declaration scope Ct24InvestmentFund:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24InvestmentFund:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24Passive:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Passive:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24NoDirection:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24NoDirection:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24NoCessation:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24NoCessation:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24WrongRelationship:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24WrongRelationship:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24Incapacity:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Incapacity:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24Retention:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Retention:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24ServiceYears10Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ServiceYears10Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24ServiceYears10At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ServiceYears10At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24ServiceYears10Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ServiceYears10Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24ManagementYears5Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ManagementYears5Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24ManagementYears5At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ManagementYears5At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24ManagementYears5Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ManagementYears5Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24ResultingShare0_5Below:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ResultingShare0_5Below:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24ResultingShare0_5At:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ResultingShare0_5At:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  definition result.resulting_share equals 0.5000
  definition result.active_throughout equals true
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0

#[test]
declaration scope Ct24ResultingShare0_5Above:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24ResultingShare0_5Above:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $95.00
  assertion result.employee_shares_reduction_exact = 95.0

#[test]
declaration scope Ct24Inactive:
  output result scope Isd_cataluna_donation_employee_shares.CataloniaIsdDonationEmployeeShares

scope Ct24Inactive:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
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
  assertion result.employee_shares_reduction = $0.00
  assertion result.employee_shares_reduction_exact = 0.0
```
