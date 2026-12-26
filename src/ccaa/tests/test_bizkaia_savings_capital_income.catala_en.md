> Using Bizkaia_savings_capital_income

# Tests Coder W2-BI-08. Valores calculados a mano desde los arts. 38 y 39 de NF 13/2013.

```catala
#[test]
declaration scope Test_BI08_Subarrendamiento_30:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome
scope Test_BI08_Subarrendamiento_30:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem {
    -- kind: SubleaseIncome -- gross_amount: $1,000.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- head_lease_expense: $400.00 -- generation_period_years: 0
    -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.movable_capital_bonification = $180.00
  assertion result.net_movable_capital_income = $420.00

#[test]
declaration scope Test_BI08_Umbral_Integracion:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome
scope Test_BI08_Umbral_Integracion:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem {
    -- kind: IrregularMovableCapitalIncome -- gross_amount: $300,000.01 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6
    -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.net_movable_capital_income = $150,000.01

#[test]
declaration scope Test_BI08_Lista_Vacia:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome
scope Test_BI08_Lista_Vacia:
  definition result.movable_capital_items equals []
  assertion result.net_movable_capital_income = $0.00

#[test]
declaration scope Test_BI08_Integracion_60_Por_Ciento:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome
scope Test_BI08_Integracion_60_Por_Ciento:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem {
    -- kind: IrregularMovableCapitalIncome -- gross_amount: $100.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 3
    -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.net_movable_capital_income = $60.00

#[test]
declaration scope Test_BI08_Umbral_Integracion_299999_99:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome
scope Test_BI08_Umbral_Integracion_299999_99:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem {
    -- kind: IrregularMovableCapitalIncome -- gross_amount: $299,999.99 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6
    -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.net_movable_capital_income = $150,000.00

#[test]
declaration scope Test_BI08_Umbral_Integracion_300000_00:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome
scope Test_BI08_Umbral_Integracion_300000_00:
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem {
    -- kind: IrregularMovableCapitalIncome -- gross_amount: $300,000.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 6
    -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.net_movable_capital_income = $150,000.00

#[test]
declaration scope Test_BI08_Importe_Negativo_Fuera_Dominio:
  output result scope Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncome
scope Test_BI08_Importe_Negativo_Fuera_Dominio:
  # Clase negative_money: el rendimiento negativo no se corrige; se conserva el suelo legal por rendimiento.
  definition result.movable_capital_items equals [Bizkaia_savings_capital_income.BizkaiaMovableCapitalIncomeItem {
    -- kind: SubleaseIncome -- gross_amount: -$10.00 -- necessary_expenses: $0.00
    -- deterioration: $0.00 -- head_lease_expense: $0.00 -- generation_period_years: 0
    -- notoriously_irregular: false -- periodic_or_recurring: false }]
  assertion result.net_movable_capital_income = $0.00

```
