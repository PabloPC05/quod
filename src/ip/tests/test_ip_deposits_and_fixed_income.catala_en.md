> Using Ip_deposits_and_fixed_income

# Tests (Coder) — W5-IP-09 — Depósitos en cuenta corriente o de ahorro y valores representativos de la cesión a terceros de capitales propios

```catala
#[test]
declaration scope Test_Deposit_Boundary_Below:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_Deposit_Boundary_Below:
  definition result.accrual_balance equals -$0.01
  definition result.last_quarter_average_balance equals $0.00
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0.00
  definition result.loan_proceeds_deposited_in_last_quarter equals $0.00
  assertion result.deposits_value = $0.00

#[test]
declaration scope Test_Deposit_Boundary_At:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_Deposit_Boundary_At:
  definition result.accrual_balance equals $0.00
  definition result.last_quarter_average_balance equals $0.00
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0.00
  definition result.loan_proceeds_deposited_in_last_quarter equals $0.00
  assertion result.deposits_value = $0.00

#[test]
declaration scope Test_Deposit_Boundary_Above:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_Deposit_Boundary_Above:
  definition result.accrual_balance equals $0.01
  definition result.last_quarter_average_balance equals $0.00
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0.00
  definition result.loan_proceeds_deposited_in_last_quarter equals $0.00
  assertion result.deposits_value = $0.01

#[test]
declaration scope Test_Deposit_Boundary_Zero:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_Deposit_Boundary_Zero:
  definition result.accrual_balance equals $0.00
  definition result.last_quarter_average_balance equals $0.00
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $0.00
  definition result.loan_proceeds_deposited_in_last_quarter equals $0.00
  assertion result.deposits_value = $0.00

#[test]
declaration scope Test_Loan_Adjusted_Average:
  output result scope Ip_deposits_and_fixed_income.IpDepositsValue

scope Test_Loan_Adjusted_Average:
  definition result.accrual_balance equals $80.00
  definition result.last_quarter_average_balance equals $100.00
  definition result.funds_withdrawn_for_assets_or_debt_repayment equals $20.00
  definition result.loan_proceeds_deposited_in_last_quarter equals $10.00
  assertion result.deposits_value = $110.00
  assertion result.average_balance_applied = true

#[test]
declaration scope Test_Fixed_Income_Negative_Empty:
  output result scope Ip_deposits_and_fixed_income.IpFixedIncomeSecuritiesValue

scope Test_Fixed_Income_Negative_Empty:
  definition result.traded_in_organised_market equals false
  definition result.fourth_quarter_average_market_price equals $0.00
  definition result.nominal_value equals $0.00
  definition result.redemption_premium_value equals $0.00
  assertion result.fixed_income_value = $0.00

```
