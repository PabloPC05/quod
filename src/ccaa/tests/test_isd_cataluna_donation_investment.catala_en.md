> Using Isd_cataluna_donation_investment
> Using Fiscal_types

# W8-CT-25 — Pruebas del Coder

```catala
#[test]
declaration scope Ct25Value0Below:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Value0Below:
  definition result.gift_amount equals -$0.01
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.00

#[test]
declaration scope Ct25Value0At:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Value0At:
  definition result.gift_amount equals $0.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.00

#[test]
declaration scope Ct25Value0Above:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Value0Above:
  definition result.gift_amount equals $0.01
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.01
  assertion result.investment_reduction_exact = 0.0095

#[test]
declaration scope Ct25Prior200000Below:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Prior200000Below:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $199,999.99
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.01
  assertion result.investment_reduction_exact = 0.01

#[test]
declaration scope Ct25Prior200000At:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Prior200000At:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $200,000.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Prior200000Above:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Prior200000Above:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $200,000.01
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Cap200000:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Cap200000:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $200,000.00
  assertion result.investment_reduction_exact = 200000.0

#[test]
declaration scope Ct25Prior400000Below:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Prior400000Below:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $399,999.99
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.01
  assertion result.investment_reduction_exact = 0.01

#[test]
declaration scope Ct25Prior400000At:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Prior400000At:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $400,000.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Prior400000Above:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Prior400000Above:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $400,000.01
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Cap400000:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Cap400000:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $400,000.00
  assertion result.investment_reduction_exact = 400000.0

#[test]
declaration scope Ct25Limit500000Below:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit500000Below:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $499,999.99
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Limit500000At:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit500000At:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Limit500000Above:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit500000Above:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $500,000.01
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Limit3000000Below:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit3000000Below:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $2,999,999.99
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Limit3000000At:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit3000000At:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Limit3000000Above:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit3000000Above:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.01
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Limit1000000Below:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit1000000Below:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals true
  definition result.turnover equals $999,999.99
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Limit1000000At:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit1000000At:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals true
  definition result.turnover equals $1,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Limit1000000Above:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Limit1000000Above:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals true
  definition result.turnover equals $1,000,000.01
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25PurposeDeedDateBefore:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25PurposeDeedDateBefore:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-27|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25PurposeDeedDateAt:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25PurposeDeedDateAt:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25PurposeDeedDateAfter:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25PurposeDeedDateAfter:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-03-01|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25InvestmentDateBefore:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25InvestmentDateBefore:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-30|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25InvestmentDateAt:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25InvestmentDateAt:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25InvestmentDateAfter:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25InvestmentDateAfter:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-08-01|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25AfterDeed:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25AfterDeed:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25BeforeDeed:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25BeforeDeed:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-01-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25AcquiredShare0_5Below:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25AcquiredShare0_5Below:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.4999
  definition result.director equals true
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25AcquiredShare0_5At:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25AcquiredShare0_5At:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5000
  definition result.director equals true
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25AcquiredShare0_5Above:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25AcquiredShare0_5Above:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5001
  definition result.director equals true
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Social:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Social:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals true
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $95.00
  assertion result.investment_reduction_exact = 95.0

#[test]
declaration scope Ct25Related:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Related:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals false
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals true
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25NoDirection:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25NoDirection:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.9
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25NoDomicile:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25NoDomicile:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals false
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Passive:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Passive:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals true
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25Retention:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25Retention:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals false
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0

#[test]
declaration scope Ct25NoDescendant:
  output result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Ct25NoDescendant:
  definition result.gift_amount equals $100.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals false
  definition result.taxpayer_disability_level equals None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-07-31|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals false
  definition result.retention_met equals true
  assertion result.investment_reduction = $0.00
  assertion result.investment_reduction_exact = 0.0
```
