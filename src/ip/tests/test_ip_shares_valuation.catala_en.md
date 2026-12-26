> Using Ip_shares_valuation

# Tests (Coder) — W5-IP-10 — Valores representativos de la participación en fondos propios: cotizados y no cotizados, IIC y cooperativas

```catala
#[test]
declaration scope Test_Capitalization_Below:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_Capitalization_Below:
  definition result.theoretical_value_last_balance equals $1.00
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $2.00
  definition result.three_year_average_profit equals $19.99
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0.00
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0.00
  definition result.unpaid_losses_value equals $0.00
  assertion result.capitalized_value = $99.95
  assertion result.unlisted_shares_value = $99.95

#[test]
declaration scope Test_Capitalization_At:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_Capitalization_At:
  definition result.theoretical_value_last_balance equals $1.00
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $2.00
  definition result.three_year_average_profit equals $20.00
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0.00
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0.00
  definition result.unpaid_losses_value equals $0.00
  assertion result.capitalized_value = $100.00
  assertion result.unlisted_shares_value = $100.00

#[test]
declaration scope Test_Capitalization_Above:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_Capitalization_Above:
  definition result.theoretical_value_last_balance equals $1.00
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $2.00
  definition result.three_year_average_profit equals $20.01
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0.00
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0.00
  definition result.unpaid_losses_value equals $0.00
  assertion result.capitalized_value = $100.05
  assertion result.unlisted_shares_value = $100.05

#[test]
declaration scope Test_Capitalization_Zero:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_Capitalization_Zero:
  definition result.theoretical_value_last_balance equals $1.00
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $2.00
  definition result.three_year_average_profit equals $0.00
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0.00
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0.00
  definition result.unpaid_losses_value equals $0.00
  assertion result.capitalized_value = $0.00
  assertion result.unlisted_shares_value = $2.00

#[test]
declaration scope Test_Listed_New_Shares:
  output result scope Ip_shares_valuation.IpListedSharesValue

scope Test_Listed_New_Shares:
  definition result.fourth_quarter_average_market_price equals $10.00
  definition result.new_shares_not_yet_listed equals true
  definition result.old_shares_last_trade_price equals $12.00
  definition result.part_pending_payment_value equals $3.00
  assertion result.listed_shares_value = $12.00
  assertion result.pending_payment_debt_value = $3.00

#[test]
declaration scope Test_Collective_Investment_Value:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_Collective_Investment_Value:
  definition result.theoretical_value_last_balance equals $10.00
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $12.00
  definition result.three_year_average_profit equals $2.00
  definition result.entity_is_collective_investment_institution equals true
  definition result.liquidation_value_at_accrual equals $15.00
  definition result.entity_is_cooperative equals false
  definition result.paid_in_cooperative_contributions_value equals $0.00
  definition result.unpaid_losses_value equals $0.00
  assertion result.unlisted_shares_value = $15.00

#[test]
declaration scope Test_Cooperative_Empty:
  output result scope Ip_shares_valuation.IpUnlistedSharesValue

scope Test_Cooperative_Empty:
  definition result.theoretical_value_last_balance equals $0.00
  definition result.balance_audited_with_favourable_report equals false
  definition result.nominal_value equals $0.00
  definition result.three_year_average_profit equals $0.00
  definition result.entity_is_collective_investment_institution equals false
  definition result.liquidation_value_at_accrual equals $0.00
  definition result.entity_is_cooperative equals true
  definition result.paid_in_cooperative_contributions_value equals $0.00
  definition result.unpaid_losses_value equals $0.00
  assertion result.unlisted_shares_value = $0.00

```
