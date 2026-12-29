> Using Isd_cataluna_donation_shares

# W8-CT-23 — Pruebas del Coder

```catala
#[test]
declaration scope Ct23Value0Below:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Value0Below:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.00

#[test]
declaration scope Ct23Value0At:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Value0At:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.00

#[test]
declaration scope Ct23Value0Above:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Value0Above:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.01
  assertion result.shares_reduction_exact = 0.0095

#[test]
declaration scope Ct23DonorAge65Below:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23DonorAge65Below:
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
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23DonorAge65At:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23DonorAge65At:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23DonorAge65Above:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23DonorAge65Above:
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
  definition result.donor_age equals 66
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23IndividualShare0_05Below:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23IndividualShare0_05Below:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23IndividualShare0_05At:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23IndividualShare0_05At:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23IndividualShare0_05Above:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23IndividualShare0_05Above:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23FamilyShare0_2Below:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23FamilyShare0_2Below:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23FamilyShare0_2At:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23FamilyShare0_2At:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23FamilyShare0_2Above:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23FamilyShare0_2Above:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23DirectionIncomeShare0_5Below:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23DirectionIncomeShare0_5Below:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23DirectionIncomeShare0_5At:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23DirectionIncomeShare0_5At:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23DirectionIncomeShare0_5Above:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23DirectionIncomeShare0_5Above:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23NoEquity:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23NoEquity:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23Deficit:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Deficit:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23AssetCap:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23AssetCap:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23DebtExcess:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23DebtExcess:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23Fraction:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Fraction:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $31.67
  assertion result.shares_reduction_exact = (95.0 / 3.0)

#[test]
declaration scope Ct23InvestmentFund:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23InvestmentFund:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23Passive:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Passive:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23NoDirection:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23NoDirection:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23NoCessation:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23NoCessation:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals false
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23WrongRelationship:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23WrongRelationship:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals false
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23Incapacity:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Incapacity:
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
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals true
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Ct23Retention:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23Retention:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Ct23WorkerOwned:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23WorkerOwned:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals true
  definition result.company_and_donor_conditions_retained equals true
  assertion result.shares_reduction = $97.00
  assertion result.shares_reduction_exact = 97.0

#[test]
declaration scope Ct23OngoingConditions:
  output result scope Isd_cataluna_donation_shares.CataloniaIsdDonationShares

scope Ct23OngoingConditions:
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
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.management_and_pay_ceased equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  definition result.company_and_donor_conditions_retained equals false
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0
```
