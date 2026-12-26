> Using Bizkaia_savings_capital_income

# Oracle — W2-BI-08

Casos calculados desde los arts. 38 y 39 de la NF 13/2013 de Bizkaia.

```catala
#[test]
declaration scope Test_W2BI08_Bizkaia_Empty_List:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Empty_List:
  definition result.movable_capital_items equals []
  assertion result.net_movable_capital_income = $0.00
  assertion result.movable_capital_bonification = $0.00

#[test]
declaration scope Test_W2BI08_Bizkaia_Sublease_30_Percent:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Sublease_30_Percent:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: SubleaseIncome -- gross_amount: $1,000.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $200.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $240.00
  assertion result.net_movable_capital_income = $560.00

#[test]
declaration scope Test_W2BI08_Bizkaia_Irregular_Integration_50_Percent:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Irregular_Integration_50_Percent:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $1,000.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.net_movable_capital_income = $500.00
  assertion result.movable_capital_bonification = $0.00

#[test]
declaration scope Test_W2BI08_Bizkaia_Negative_Income:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Negative_Income:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: OrdinaryMovableCapitalIncome -- gross_amount: -$1.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.net_movable_capital_income = -$1.00
  assertion result.movable_capital_bonification = $0.00

#[test]
declaration scope Test_W2BI08_Bizkaia_30_Zero:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_30_Zero:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: SubleaseIncome -- gross_amount: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $0.00

#[test]
declaration scope Test_W2BI08_Bizkaia_30_Below:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_30_Below:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: SubleaseIncome -- gross_amount: $29.99 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $9.00
  assertion result.net_movable_capital_income = $20.99

#[test]
declaration scope Test_W2BI08_Bizkaia_30_At:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_30_At:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: SubleaseIncome -- gross_amount: $30.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $9.00
  assertion result.net_movable_capital_income = $21.00

#[test]
declaration scope Test_W2BI08_Bizkaia_30_Above:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_30_Above:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: SubleaseIncome -- gross_amount: $30.01 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 0 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $9.00
  assertion result.net_movable_capital_income = $21.01

#[test]
declaration scope Test_W2BI08_Bizkaia_60_Zero:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_60_Zero:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $0.00

#[test]
declaration scope Test_W2BI08_Bizkaia_60_Below:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_60_Below:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $59.99 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $35.99

#[test]
declaration scope Test_W2BI08_Bizkaia_60_At:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_60_At:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $60.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $36.00

#[test]
declaration scope Test_W2BI08_Bizkaia_60_Above:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_60_Above:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $60.01 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 3 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $36.01

#[test]
declaration scope Test_W2BI08_Bizkaia_50_Zero:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_50_Zero:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $0.00

#[test]
declaration scope Test_W2BI08_Bizkaia_50_Below:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_50_Below:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $49.99 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $25.00

#[test]
declaration scope Test_W2BI08_Bizkaia_50_At:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_50_At:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $50.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $25.00

#[test]
declaration scope Test_W2BI08_Bizkaia_50_Above:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_50_Above:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $50.01 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $25.01

#[test]
declaration scope Test_W2BI08_Bizkaia_Annual_Cap_Zero:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Annual_Cap_Zero:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $0.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $0.00

#[test]
declaration scope Test_W2BI08_Bizkaia_Annual_Cap_Below:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Annual_Cap_Below:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $299,999.99 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $150,000.00

#[test]
declaration scope Test_W2BI08_Bizkaia_Annual_Cap_At:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Annual_Cap_At:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $300,000.00 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $150,000.00

#[test]
declaration scope Test_W2BI08_Bizkaia_Annual_Cap_Above:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome

scope Test_W2BI08_Bizkaia_Annual_Cap_Above:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem { -- kind: IrregularMovableCapitalIncome -- gross_amount: $300,000.01 -- necessary_expenses: $0.00 -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6 -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $0.00
  assertion result.net_movable_capital_income = $150,000.01
```
