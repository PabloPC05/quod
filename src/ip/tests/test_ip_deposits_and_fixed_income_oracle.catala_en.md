> Module Test_ip_deposits_and_fixed_income_oracle
> Using Ip_deposits_and_fixed_income

```catala
#[test]
declaration scope Test_DepositZero_Oracle:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_DepositZero_Oracle:
  definition result.accrual_balance equals $0
  definition result.last_quarter_average_balance equals $0
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0
  definition result.loan_proceeds_deposited_in_last_quarter equals $0
  assertion result.deposits_value = $0

#[test]
declaration scope Test_DepositBelow_Oracle:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_DepositBelow_Oracle:
  definition result.accrual_balance equals $0
  definition result.last_quarter_average_balance equals -$0.01
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0
  definition result.loan_proceeds_deposited_in_last_quarter equals $0
  assertion result.deposits_value = $0

#[test]
declaration scope Test_DepositAt_Oracle:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_DepositAt_Oracle:
  definition result.accrual_balance equals $0
  definition result.last_quarter_average_balance equals $0
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0
  definition result.loan_proceeds_deposited_in_last_quarter equals $0
  assertion result.deposits_value = $0

#[test]
declaration scope Test_DepositAbove_Oracle:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_DepositAbove_Oracle:
  definition result.accrual_balance equals $0.01
  definition result.last_quarter_average_balance equals $0.01
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0
  definition result.loan_proceeds_deposited_in_last_quarter equals $0
  assertion result.deposits_value = $0.01

#[test]
declaration scope Test_DepositAverage_Oracle:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_DepositAverage_Oracle:
  definition result.accrual_balance equals $80
  definition result.last_quarter_average_balance equals $100
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $20
  definition result.loan_proceeds_deposited_in_last_quarter equals $0
  assertion result.deposits_value = $120

#[test]
declaration scope Test_TradedBond_Oracle:
  output result scope Ip_deposits_and_fixed_income.IpFixedIncomeSecuritiesValue

scope Test_TradedBond_Oracle:
  definition result.traded_in_organised_market equals true
  definition result.fourth_quarter_average_market_price equals $90
  definition result.nominal_value equals $100
  definition result.redemption_premium_value equals $10
  assertion result.fixed_income_value = $90

#[test]
declaration scope Test_UntradedBond_Oracle:
  output result scope Ip_deposits_and_fixed_income.IpFixedIncomeSecuritiesValue

scope Test_UntradedBond_Oracle:
  definition result.traded_in_organised_market equals false
  definition result.fourth_quarter_average_market_price equals $90
  definition result.nominal_value equals $100
  definition result.redemption_premium_value equals $10
  assertion result.fixed_income_value = $110
```
