> Using Isd_cataluna_investment_company

# W8-CT-09 · Entidades patrimoniales

El art. 631-12 exige más de 90 días con más de la mitad del activo tras depuración. El llamador cuenta esos días y acota los beneficios al ejercicio y los diez anteriores. Se aísla el dividendo de una participación de dirección.

```catala
#[test]
declaration scope Test_W8CT09_Days0_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Days0_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.0
  definition result.management_resources equals false
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = false)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_Days89_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Days89_Oracle:
  definition result.days_over_half_after_exclusions equals 89
  definition result.voting_rights equals 0.0
  definition result.management_resources equals false
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = false)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_Days90_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Days90_Oracle:
  definition result.days_over_half_after_exclusions equals 90
  definition result.voting_rights equals 0.0
  definition result.management_resources equals false
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = false)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_Days91_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Days91_Oracle:
  definition result.days_over_half_after_exclusions equals 91
  definition result.voting_rights equals 0.0
  definition result.management_resources equals false
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = true)
  assertion (result.excluded_participation = false)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_NoVotes_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_NoVotes_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.0
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = false)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_BelowFive_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_BelowFive_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.0499
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = false)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_AtFive_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_AtFive_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_AboveFive_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_AboveFive_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.0501
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_OtherSecuritiesAlreadyExcluded_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_OtherSecuritiesAlreadyExcluded_Oracle:
  definition result.days_over_half_after_exclusions equals 90
  definition result.voting_rights equals 0.0
  definition result.management_resources equals false
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $500.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = false)
```

```catala
#[test]
declaration scope Test_W8CT09_NoResources_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_NoResources_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals false
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = false)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_NoActivity_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_NoActivity_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.0
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $100.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_BelowNinety_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_BelowNinety_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.8999
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $100.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT09_AtNinety_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_AtNinety_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $100.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $100.00)
```

```catala
#[test]
declaration scope Test_W8CT09_AboveNinety_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_AboveNinety_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9001
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $0.00
  definition result.dividends_received equals $100.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $100.00)
```

```catala
#[test]
declaration scope Test_W8CT09_RetainedProfits_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_RetainedProfits_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals $110.00
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $100.00)
```

```catala
#[test]
declaration scope Test_W8CT09_Cent_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_Cent_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $0.01
  definition result.undistributed_operating_profits equals $0.01
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $0.01)
```

```catala
#[test]
declaration scope Test_W8CT09_NoRetainedProfit_Oracle:
  result scope Isd_cataluna_investment_company.CataloniaIsdInvestmentCompany

scope Test_W8CT09_NoRetainedProfit_Oracle:
  definition result.days_over_half_after_exclusions equals 0
  definition result.voting_rights equals 0.05
  definition result.management_resources equals true
  definition result.dividend_activity_share equals 0.9
  definition result.acquisition_cost equals $100.00
  definition result.undistributed_operating_profits equals -$0.01
  definition result.dividends_received equals $0.00
  definition result.other_excluded_securities equals $0.00
  assertion (result.passive_company = false)
  assertion (result.excluded_participation = true)
  assertion (result.excluded_retained_assets = $0.00)
```
