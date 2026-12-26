> Using Bizkaia_business_investment_deductions
> Using Fiscal_types

# Tests de frontera — W2-BI-24

- 10 %
- 15 %
- 25 %
- 30 %
- 35 %
- 40 %
- 20 %
- $1,200.00
- $1,800.00
- $6,000.00
- $9,000.00
- $750.00

```catala
#[test]
declaration scope Test_BI24_cash_0_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_cash_0_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI24_cash_1199_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_cash_1199_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $1,199.99
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $120.00
```

```catala
#[test]
declaration scope Test_BI24_cash_1200_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_cash_1200_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $1,200.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $120.00
```

```catala
#[test]
declaration scope Test_BI24_cash_1200_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_cash_1200_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $1,200.01
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $120.00
```

```catala
#[test]
declaration scope Test_BI24_cash_11999_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_cash_11999_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $11,999.90
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_BI24_cash_12000_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_cash_12000_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_BI24_cash_12000_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_cash_12000_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $12,000.01
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_BI24_woman_cash_0_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_cash_0_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI24_woman_cash_1799_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_cash_1799_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $1,799.99
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $270.00
```

```catala
#[test]
declaration scope Test_BI24_woman_cash_1800_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_cash_1800_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $1,800.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $270.00
```

```catala
#[test]
declaration scope Test_BI24_woman_cash_1800_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_cash_1800_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $1,800.01
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $270.00
```

```catala
#[test]
declaration scope Test_BI24_woman_cash_11999_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_cash_11999_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $11,999.90
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,799.99
```

```catala
#[test]
declaration scope Test_BI24_woman_cash_12000_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_cash_12000_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $12,000.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_BI24_woman_cash_12000_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_cash_12000_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $12,000.01
  definition result.amounts_financed_by_basque_public_funds_loans equals $0.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_BI24_loan_5999_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_loan_5999_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $5,999.99
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_BI24_loan_6000_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_loan_6000_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $6,000.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_BI24_loan_6000_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_loan_6000_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $6,000.01
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $600.00
```

```catala
#[test]
declaration scope Test_BI24_loan_59999_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_loan_59999_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $59,999.90
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $5,999.99
```

```catala
#[test]
declaration scope Test_BI24_loan_60000_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_loan_60000_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_BI24_loan_60000_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_loan_60000_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.01
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $6,000.00
```

```catala
#[test]
declaration scope Test_BI24_woman_loan_8999_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_loan_8999_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $8,999.99
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_BI24_woman_loan_9000_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_loan_9000_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $9,000.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_BI24_woman_loan_9000_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_loan_9000_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $9,000.01
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $1,350.00
```

```catala
#[test]
declaration scope Test_BI24_woman_loan_59999_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_loan_59999_99:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $59,999.93
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $8,999.99
```

```catala
#[test]
declaration scope Test_BI24_woman_loan_60000_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_loan_60000_00:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_BI24_woman_loan_60000_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_woman_loan_60000_01:
  # Artículo 89: suma independiente de ambas modalidades con el porcentaje y límites propios.
  definition result.cash_paid_for_shares equals $0.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $60,000.01
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $9,000.00
```

```catala
#[test]
declaration scope Test_BI24_both_capped:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_both_capped:
  # El apartado 3 «además de lo anterior» acumula la deducción por préstamo a la deducción por acciones; cada tope se aplica por separado.
  definition result.cash_paid_for_shares equals $20,000.00
  definition result.amounts_financed_by_basque_public_funds_loans equals $100,000.00
  definition result.taxpayer_is_woman equals false
  assertion result.worker_participation_deduction = $7,200.00
```

```catala
#[test]
declaration scope Test_BI24_negative:
  output result scope Bizkaia_business_investment_deductions.BizkaiaWorkerParticipationDeduction

scope Test_BI24_negative:
  # Clase negative_money: el suelo cero impide que una entrada negativa genere deducción (ADR 003 §4.1).
  definition result.cash_paid_for_shares equals -$1.00
  definition result.amounts_financed_by_basque_public_funds_loans equals -$1.00
  definition result.taxpayer_is_woman equals true
  assertion result.worker_participation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI24_company_False_False:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_BI24_company_False_False:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  # Art. 90.1 y 2: porcentaje general o innovadora y aumento para mujeres.
  assertion result.new_company_investment_deduction = $2,500.00
```

```catala
#[test]
declaration scope Test_BI24_company_False_True:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_BI24_company_False_True:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals true
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  # Art. 90.1 y 2: porcentaje general o innovadora y aumento para mujeres.
  assertion result.new_company_investment_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_BI24_company_True_False:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_BI24_company_True_False:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: true }]
  # Art. 90.1 y 2: porcentaje general o innovadora y aumento para mujeres.
  assertion result.new_company_investment_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_BI24_company_True_True:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_BI24_company_True_True:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals true
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: true }]
  # Art. 90.1 y 2: porcentaje general o innovadora y aumento para mujeres.
  assertion result.new_company_investment_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_BI24_company_over25:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_BI24_company_over25:
  definition result.contributor_taxable_base equals $1,000,000.00
  definition result.taxpayer_is_woman equals false
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $4,000.00 -- innovative_or_silver_economy_company: false }]
  # La metadata declara aparte el valor de participaciones excluido por exceder el 25 %; quedan 6.000 euros de base.
  assertion result.new_company_investment_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_BI24_fund_4999_99:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_BI24_fund_4999_99:
  # Art. 90 bis: 15 % y tope anual de 750 euros.
  definition result.amounts_paid_for_fund_units equals $4,999.93
  assertion result.european_funds_deduction = $749.99
```

```catala
#[test]
declaration scope Test_BI24_fund_5000_00:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_BI24_fund_5000_00:
  # Art. 90 bis: 15 % y tope anual de 750 euros.
  definition result.amounts_paid_for_fund_units equals $5,000.00
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_BI24_fund_5000_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_BI24_fund_5000_01:
  # Art. 90 bis: 15 % y tope anual de 750 euros.
  definition result.amounts_paid_for_fund_units equals $5,000.01
  assertion result.european_funds_deduction = $750.00
```

```catala
#[test]
declaration scope Test_BI24_fund_zero:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_BI24_fund_zero:
  # Clase negative_money; base cero por ADR 003 §4.1.
  definition result.amounts_paid_for_fund_units equals -$1.00
  assertion result.european_funds_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI24_fund_750_01:
  output result scope Bizkaia_business_investment_deductions.BizkaiaEuropeanFundsDeduction

scope Test_BI24_fund_750_01:
  # Frontera explícita del importe fijo declarado para el artículo 90 bis.
  definition result.amounts_paid_for_fund_units equals $750.01
  assertion result.european_funds_deduction = $112.50
```

```catala

#[test]
declaration scope Test_BI24_New_Company_20pct_Taxable_Base_Limit:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction
scope Test_BI24_New_Company_20pct_Taxable_Base_Limit:
  definition result.investments equals [Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $100,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false }]
  definition result.taxpayer_is_woman equals false
  definition result.contributor_taxable_base equals $500.00
  assertion result.new_company_investment_deduction = $100.00
```

```catala
#[test]
declaration scope Test_BI24_Aggregated_Annual_Cap:
  output result scope Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestmentDeduction

scope Test_BI24_Aggregated_Annual_Cap:
  definition result.investments equals [
    Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: false };
    Bizkaia_business_investment_deductions.BizkaiaNewCompanyInvestment { -- acquisition_value_of_shares: $10,000.00 -- shares_over_25_percent_of_capital: $0.00 -- innovative_or_silver_economy_company: true }]
  definition result.taxpayer_is_woman equals false
  definition result.contributor_taxable_base equals $1,000.00
  assertion result.new_company_investment_deduction = $200.00
```
