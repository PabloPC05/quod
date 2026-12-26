> Module Test_ip_shares_valuation_oracle
> Using Ip_shares_valuation

```catala
#[test]
declaration scope Test_ListedRegular_Oracle:
  output result scope Ip_shares_valuation.IpListedSharesValue

scope Test_ListedRegular_Oracle:
  definition result.fourth_quarter_average_market_price equals $100
  definition result.new_shares_not_yet_listed equals false
  definition result.old_shares_last_trade_price equals $120
  definition result.part_pending_payment_value equals $0
  assertion result.listed_shares_value = $100
  assertion result.pending_payment_debt_value = $0

#[test]
declaration scope Test_ListedNew_Oracle:
  output result scope Ip_shares_valuation.IpListedSharesValue

scope Test_ListedNew_Oracle:
  definition result.fourth_quarter_average_market_price equals $100
  definition result.new_shares_not_yet_listed equals true
  definition result.old_shares_last_trade_price equals $120
  definition result.part_pending_payment_value equals $0
  assertion result.listed_shares_value = $120

#[test]
declaration scope Test_ListedPending_Oracle:
  output result scope Ip_shares_valuation.IpListedSharesValue

scope Test_ListedPending_Oracle:
  definition result.fourth_quarter_average_market_price equals $100
  definition result.new_shares_not_yet_listed equals false
  definition result.old_shares_last_trade_price equals $120
  definition result.part_pending_payment_value equals $25
  assertion result.listed_shares_value = $100
  assertion result.pending_payment_debt_value = $25

#[test]
declaration scope Test_UnlistedZero_Oracle:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_UnlistedZero_Oracle:
  definition result.theoretical_value_last_balance equals $0
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $0
  definition result.three_year_average_profit equals $0
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0
  definition result.unpaid_losses_value equals $0
  assertion result.unlisted_shares_value = $0
  assertion result.capitalized_value = $0

#[test]
declaration scope Test_UnlistedBelow_Oracle:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_UnlistedBelow_Oracle:
  definition result.theoretical_value_last_balance equals $0
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $99.95
  definition result.three_year_average_profit equals $19.99
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0
  definition result.unpaid_losses_value equals $0
  assertion result.unlisted_shares_value = $99.95
  assertion result.capitalized_value = $99.95

#[test]
declaration scope Test_UnlistedAt_Oracle:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_UnlistedAt_Oracle:
  definition result.theoretical_value_last_balance equals $0
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $100
  definition result.three_year_average_profit equals $20
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0
  definition result.unpaid_losses_value equals $0
  assertion result.unlisted_shares_value = $100
  assertion result.capitalized_value = $100

#[test]
declaration scope Test_UnlistedAbove_Oracle:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_UnlistedAbove_Oracle:
  definition result.theoretical_value_last_balance equals $0
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $100.05
  definition result.three_year_average_profit equals $20.01
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0
  definition result.unpaid_losses_value equals $0
  assertion result.unlisted_shares_value = $100.05
  assertion result.capitalized_value = $100.05

#[test]
declaration scope Test_UnlistedAudited_Oracle:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_UnlistedAudited_Oracle:
  definition result.theoretical_value_last_balance equals $80
  definition result.balance_audited_with_favourable_report equals true
  definition result.nominal_value equals $100
  definition result.three_year_average_profit equals $20
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $500
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $700
  definition result.unpaid_losses_value equals $100
  assertion result.unlisted_shares_value = $80
  assertion result.capitalized_value = $100
```
