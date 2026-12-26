> Using Bizkaia_business_investment_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-BI-24 Participación de trabajadores, inversión en empresas y Fondos Europeos

Valores esperados calculados a mano desde `sources/ccaa/2026/bizkaia/NF-13-2013.md`; no se han obtenido ejecutando la implementación. Los límites de importes se prueban en 0, u−$0.01, u y u+$0.01.

```catala
#[test]
declaration scope Test_W2BI24_Worker10:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Worker10:
  definition result.cash_paid_for_shares equals $100.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2BI24_Worker15:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Worker15:
  definition result.cash_paid_for_shares equals $100.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2BI24_WorkerPublic10:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_WorkerPublic10:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $100.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $10.00
```

```catala
#[test]
declaration scope Test_W2BI24_WorkerPublic15:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_WorkerPublic15:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $100.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $15.00
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_General_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_General_Zero:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_General_Below:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_General_Below:
  definition result.cash_paid_for_shares equals $11,999.94
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_General_At:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_General_At:
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_General_Above:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_General_Above:
  definition result.cash_paid_for_shares equals $12,000.01
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_Woman_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_Woman_Zero:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_Woman_Below:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_Woman_Below:
  definition result.cash_paid_for_shares equals $11,999.95
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,799.99
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_Woman_At:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_Woman_At:
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2BI24_Shares_Woman_Above:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Shares_Woman_Above:
  definition result.cash_paid_for_shares equals $12,000.01
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_General_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_General_Zero:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_General_Below:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_General_Below:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $59,999.94
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_General_At:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_General_At:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_General_Above:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_General_Above:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.01
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_Woman_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_Woman_Zero:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_Woman_Below:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_Woman_Below:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $59,999.95
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_Woman_At:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_Woman_At:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_PublicFunds_Woman_Above:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_PublicFunds_Woman_Above:
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.01
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_W2BI24_General25:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_General25:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  assertion result.new_company_investment_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2BI24_Woman30:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_Woman30:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals true
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  assertion result.new_company_investment_deduction = $30.00
```

```catala
#[test]
declaration scope Test_W2BI24_Innovative35:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_Innovative35:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: true }]
  assertion result.new_company_investment_deduction = $35.00
```

```catala
#[test]
declaration scope Test_W2BI24_WomanInnovative40:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_WomanInnovative40:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals true
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: true }]
  assertion result.new_company_investment_deduction = $40.00
```

```catala
#[test]
declaration scope Test_W2BI24_At25Percent:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_At25Percent:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  assertion result.new_company_investment_deduction = $25.00
```

```catala
#[test]
declaration scope Test_W2BI24_Excluded25PercentPlus:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_Excluded25PercentPlus:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100.00 -- shares_over_25_percent_of_capital: $100.00 -- innovative_or_silver_economy_company: false }]
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_EuropeanFunds_Zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_W2BI24_EuropeanFunds_Zero:
  definition result.amounts_paid_for_fund_units equals $0.00
  assertion result.european_funds_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_EuropeanFunds_Below:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_W2BI24_EuropeanFunds_Below:
  definition result.amounts_paid_for_fund_units equals $4,999.93
  assertion result.european_funds_deduction = $749.99
```

```catala
#[test]
declaration scope Test_W2BI24_EuropeanFunds_At:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_W2BI24_EuropeanFunds_At:
  definition result.amounts_paid_for_fund_units equals $5,000.00
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI24_EuropeanFunds_Above:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_W2BI24_EuropeanFunds_Above:
  definition result.amounts_paid_for_fund_units equals $5,000.01
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI24_Negative_Money:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_W2BI24_Negative_Money:
  definition result.cash_paid_for_shares equals -$100.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_Negative_Company_Investment:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_Negative_Company_Investment:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: -$100.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  assertion result.new_company_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI24_Negative_European_Funds:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_W2BI24_Negative_European_Funds:
  definition result.amounts_paid_for_fund_units equals -$100.00
  assertion result.european_funds_deduction = $0.00
```

```catala

#[test]
declaration scope Test_BI24_New_Company_20pct_Taxable_Base_Limit_Oracle:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_BI24_New_Company_20pct_Taxable_Base_Limit_Oracle:
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  definition result.taxpayer_is_woman equals false
  definition result.contributor_taxable_base equals $500.00
  assertion result.new_company_investment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2BI24_Aggregated_Annual_Cap_Oracle:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_W2BI24_Aggregated_Annual_Cap_Oracle:
  definition result.investments equals [
    Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false };
    Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: true }]
  definition result.taxpayer_is_woman equals false
  definition result.contributor_taxable_base equals $1,000.00
  assertion result.new_company_investment_deduction = $200.00
```
