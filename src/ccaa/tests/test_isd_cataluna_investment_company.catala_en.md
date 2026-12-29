> Using Isd_cataluna_investment_company

# W8-CT-09 · Pruebas de CataloniaIsdInvestmentCompany

```catala
#[test]
declaration scope Test_W8CT09_Coder_DaysZero:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_DaysZero:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_DaysBelow:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_DaysBelow:
  definition result.days_over_half_after_exclusions equals 89
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_DaysAt:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_DaysAt:
  definition result.days_over_half_after_exclusions equals 90
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_DaysAbove:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_DaysAbove:
  definition result.days_over_half_after_exclusions equals 91
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = true
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_VotesZero:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_VotesZero:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.0
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = false
  assertion result.excluded_retained_assets = $40.00

#[test]
declaration scope Test_W8CT09_Coder_VotesBelow:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_VotesBelow:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.0499
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = false
  assertion result.excluded_retained_assets = $40.00

#[test]
declaration scope Test_W8CT09_Coder_VotesAt:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_VotesAt:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_VotesAbove:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_VotesAbove:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.0501
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_IncomeZero:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_IncomeZero:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.0
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $40.00

#[test]
declaration scope Test_W8CT09_Coder_IncomeBelow:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_IncomeBelow:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.8999
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $40.00

#[test]
declaration scope Test_W8CT09_Coder_IncomeAt:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_IncomeAt:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_IncomeAbove:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_IncomeAbove:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9001
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $90.00

#[test]
declaration scope Test_W8CT09_Coder_AmountZero:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_AmountZero:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $0.00

#[test]
declaration scope Test_W8CT09_Coder_AmountBelow:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_AmountBelow:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals -$0.01
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $0.00

#[test]
declaration scope Test_W8CT09_Coder_AmountAt:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_AmountAt:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $0.00

#[test]
declaration scope Test_W8CT09_Coder_AmountAbove:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_AmountAbove:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.01
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $0.01

#[test]
declaration scope Test_W8CT09_Coder_NoResources:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_NoResources:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals false
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $0.00
  assertion result.passive_company = false
  assertion result.excluded_participation = false
  assertion result.excluded_retained_assets = $40.00

#[test]
declaration scope Test_W8CT09_Coder_OtherSecurities:
  output result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Coder_OtherSecurities:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $80.00
  definition result.undistributed_operating_profits equals $40.00
  definition result.dividends_received equals $50.00
  definition result.other_excluded_securities equals $25.00
  assertion result.passive_company = false
  assertion result.excluded_participation = true
  assertion result.excluded_retained_assets = $105.00
```
