> Using Isd_cataluna_donation_investment
> Using Fiscal_types

# W8-CT-25 · ISD 2026 · Cataluña · Donaciones · dinero para emprender · Oracle

El límite compartido de 200.000 o 400.000 se aplica al resultado del 95 %. La escritura se cuenta desde la entrega y los seis meses para invertir desde la formalización. La discapacidad se prueba por las bandas de Fiscal_types.

```catala

#[test]
declaration scope Test_W8CT25_gift_amount_0_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_0_below_Oracle:
  definition result.gift_amount equals -$0.01
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_gift_amount_0_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_0_at_Oracle:
  definition result.gift_amount equals $0.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_gift_amount_0_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_0_above_Oracle:
  definition result.gift_amount equals $0.01
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.01)
  assertion (result.investment_reduction_exact = 0.0095)

#[test]
declaration scope Test_W8CT25_gift_amount_200000_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_200000_below_Oracle:
  definition result.gift_amount equals $199,999.99
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $189,999.99)
  assertion (result.investment_reduction_exact = 189999.9905)

#[test]
declaration scope Test_W8CT25_gift_amount_200000_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_200000_at_Oracle:
  definition result.gift_amount equals $200,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $190,000.00)
  assertion (result.investment_reduction_exact = 190000.0)

#[test]
declaration scope Test_W8CT25_gift_amount_200000_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_200000_above_Oracle:
  definition result.gift_amount equals $200,000.01
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $190,000.01)
  assertion (result.investment_reduction_exact = 190000.0095)

#[test]
declaration scope Test_W8CT25_prior_relief_200000_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_prior_relief_200000_below_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $199,999.99
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.01)
  assertion (result.investment_reduction_exact = 0.01)

#[test]
declaration scope Test_W8CT25_prior_relief_200000_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_prior_relief_200000_at_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $200,000.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_prior_relief_200000_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_prior_relief_200000_above_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $200,000.01
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_cap_200000_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_cap_200000_Oracle:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $200,000.00)
  assertion (result.investment_reduction_exact = 200000.0)

#[test]
declaration scope Test_W8CT25_gift_amount_400000_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_400000_below_Oracle:
  definition result.gift_amount equals $399,999.99
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $379,999.99)
  assertion (result.investment_reduction_exact = 379999.9905)

#[test]
declaration scope Test_W8CT25_gift_amount_400000_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_400000_at_Oracle:
  definition result.gift_amount equals $400,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $380,000.00)
  assertion (result.investment_reduction_exact = 380000.0)

#[test]
declaration scope Test_W8CT25_gift_amount_400000_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_gift_amount_400000_above_Oracle:
  definition result.gift_amount equals $400,000.01
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $380,000.01)
  assertion (result.investment_reduction_exact = 380000.0095)

#[test]
declaration scope Test_W8CT25_prior_relief_400000_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_prior_relief_400000_below_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $399,999.99
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.01)
  assertion (result.investment_reduction_exact = 0.01)

#[test]
declaration scope Test_W8CT25_prior_relief_400000_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_prior_relief_400000_at_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $400,000.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_prior_relief_400000_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_prior_relief_400000_above_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $400,000.01
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_cap_400000_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_cap_400000_Oracle:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $400,000.00)
  assertion (result.investment_reduction_exact = 400000.0)

#[test]
declaration scope Test_W8CT25_higher_disability_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_higher_disability_Oracle:
  definition result.gift_amount equals $500,000.00
  definition result.prior_relief equals $1,000.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $399,000.00)
  assertion (result.investment_reduction_exact = 399000.0)

#[test]
declaration scope Test_W8CT25_preexisting_wealth_500000_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_preexisting_wealth_500000_below_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $499,999.99
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_preexisting_wealth_500000_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_preexisting_wealth_500000_at_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_preexisting_wealth_500000_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_preexisting_wealth_500000_above_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.01
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_zero_preexisting_wealth_500000_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_zero_preexisting_wealth_500000_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $0.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_turnover_3000000_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_turnover_3000000_below_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $2,999,999.99
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_turnover_3000000_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_turnover_3000000_at_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_turnover_3000000_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_turnover_3000000_above_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.01
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_zero_turnover_3000000_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_zero_turnover_3000000_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_turnover_1000000_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_turnover_1000000_below_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals true
  definition result.turnover equals $999,999.99
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_turnover_1000000_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_turnover_1000000_at_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals true
  definition result.turnover equals $1,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_turnover_1000000_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_turnover_1000000_above_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals true
  definition result.turnover equals $1,000,000.01
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_zero_turnover_1000000_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_zero_turnover_1000000_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals true
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_acquired_share_zero_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_acquired_share_zero_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.0
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_acquired_share_below_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_acquired_share_below_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.4999
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_acquired_share_at_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_acquired_share_at_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.50
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_acquired_share_above_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_acquired_share_above_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5001
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_social_exception_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_social_exception_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals true
  definition result.acquired_share equals 0.1
  definition result.director equals false
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_no_management_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_no_management_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals false
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_share_turnover_exceeded_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_share_turnover_exceeded_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.01
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_share_linked_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_share_linked_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals false
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals true
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_formation_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_formation_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals false
  definition result.unrelated equals false
  definition result.professional_practice equals false
  definition result.turnover equals $0.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_same_day_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_same_day_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-01-31|
  definition result.investment_date equals |2026-01-31|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_deed_at_deadline_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_deed_at_deadline_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-07-01|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_deed_day_before_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_deed_day_before_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-27|
  definition result.investment_date equals |2026-07-01|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_deed_day_after_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_deed_day_after_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-03-01|
  definition result.investment_date equals |2026-07-01|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_invest_day_before_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_invest_day_before_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-27|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $950.00)
  assertion (result.investment_reduction_exact = 950.0)

#[test]
declaration scope Test_W8CT25_invest_day_after_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_invest_day_after_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-29|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_descendant_fails_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_descendant_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_both_domiciles_in_region_fails_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_both_domiciles_in_region_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals false
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_passive_company_fails_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_passive_company_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals true
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_unrelated_fails_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_unrelated_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals false
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals true
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT25_retention_met_fails_Oracle:
  result scope Isd_cataluna_donation_investment.CataloniaIsdDonationInvestment

scope Test_W8CT25_retention_met_fails_Oracle:
  definition result.gift_amount equals $1,000.00
  definition result.prior_relief equals $0.00
  definition result.descendant equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.both_domiciles_in_region equals true
  definition result.delivery_date equals |2026-01-31|
  definition result.purpose_deed_date equals |2026-02-28|
  definition result.investment_date equals |2026-08-28|
  definition result.preexisting_wealth equals $500,000.00
  definition result.passive_company equals false
  definition result.acquisition equals true
  definition result.unrelated equals true
  definition result.professional_practice equals false
  definition result.turnover equals $3,000,000.00
  definition result.shares_acquired equals false
  definition result.social_economy_exception equals false
  definition result.acquired_share equals 0.5
  definition result.director equals true
  definition result.retention_met equals false
  assertion (result.investment_reduction = $0.00)
  assertion (result.investment_reduction_exact = 0.0)
```
