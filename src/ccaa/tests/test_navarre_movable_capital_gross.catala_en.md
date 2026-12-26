> Module Test_Navarre_movable_capital_gross
> Using Navarre_movable_capital_gross

# Tests de frontera — W2-NA-11

```catala
#[test]
declaration scope Test_NA11_Unlisted_Share_Premium_Cap:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross

scope Test_NA11_Unlisted_Share_Premium_Cap:
  definition result.dividends_received equals $100.00
  definition result.share_premium_distribution equals $5,000.00
  definition result.acquisition_value_of_shares equals $6,000.00
  definition result.equity_value_last_closed_year equals $10,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 1.0
  definition result.interest_income equals $25.00
  definition result.transfer_value_of_financial_assets equals $0
  definition result.acquisition_value_of_financial_assets equals $0
  definition result.accessory_expenses equals $0
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $4,125.00
  assertion result.adjusted_acquisition_value = $5,000.00
  assertion result.deferred_negative_income = $0.00

#[test]
declaration scope Test_NA11_Homogeneous_Asset_Loss_Deferred:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross

scope Test_NA11_Homogeneous_Asset_Loss_Deferred:
  definition result.dividends_received equals $0
  definition result.share_premium_distribution equals $0
  definition result.acquisition_value_of_shares equals $0
  definition result.equity_value_last_closed_year equals $0
  definition result.holding_years equals 0
  definition result.group_participation_percentage equals 0.0
  definition result.interest_income equals $0
  definition result.transfer_value_of_financial_assets equals $800.00
  definition result.acquisition_value_of_financial_assets equals $1,000.00
  definition result.accessory_expenses equals $0.00
  definition result.homogeneous_assets_acquired_within_two_months equals true
  assertion result.movable_capital_income_gross = $0.00
  assertion result.deferred_negative_income = -$200.00

#[test]
declaration scope Test_NA11_Negative_Movable_Income:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross

scope Test_NA11_Negative_Movable_Income:
  definition result.dividends_received equals -$100.00
  definition result.share_premium_distribution equals $0
  definition result.acquisition_value_of_shares equals $0
  definition result.equity_value_last_closed_year equals $0
  definition result.holding_years equals 0
  definition result.group_participation_percentage equals 0.0
  definition result.interest_income equals $0
  definition result.transfer_value_of_financial_assets equals $0
  definition result.acquisition_value_of_financial_assets equals $0
  definition result.accessory_expenses equals $0
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = -$100.00

#[test]
declaration scope Test_NA11_At_Five_Years_And_One_Percent:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross

scope Test_NA11_At_Five_Years_And_One_Percent:
  definition result.dividends_received equals $0
  definition result.share_premium_distribution equals $5,000.00
  definition result.acquisition_value_of_shares equals $6,000.00
  definition result.equity_value_last_closed_year equals $10,000.00
  definition result.holding_years equals 5
  definition result.group_participation_percentage equals 1.0
  definition result.interest_income equals $0
  definition result.transfer_value_of_financial_assets equals $0
  definition result.acquisition_value_of_financial_assets equals $0
  definition result.accessory_expenses equals $0
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $4,000.00
  assertion result.adjusted_acquisition_value = $5,000.00
#[test]
declaration scope Test_NA11_Below_Five_Years:
  output result scope Navarre_movable_capital_gross.NavarreMovableCapitalGross

scope Test_NA11_Below_Five_Years:
  definition result.dividends_received equals $0
  definition result.share_premium_distribution equals $5,000.00
  definition result.acquisition_value_of_shares equals $6,000.00
  definition result.equity_value_last_closed_year equals $10,000.00
  definition result.holding_years equals 4
  definition result.group_participation_percentage equals 0.99
  definition result.interest_income equals $0
  definition result.transfer_value_of_financial_assets equals $0
  definition result.acquisition_value_of_financial_assets equals $0
  definition result.accessory_expenses equals $0
  definition result.homogeneous_assets_acquired_within_two_months equals false
  assertion result.movable_capital_income_gross = $4,000.00
  assertion result.adjusted_acquisition_value = $5,000.00

```
