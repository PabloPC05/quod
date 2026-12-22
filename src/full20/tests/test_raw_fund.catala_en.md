> Using Raw_fund

```catala
#[test]
declaration scope Check_RawFund_0:
  output result scope Raw_fund.RawFund
scope Check_RawFund_0:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $0.00
  definition result.purchase_debt equals $20.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $40.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $60.00
  assertion result.counted_debt = $0.00
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Check_RawFund_1:
  output result scope Raw_fund.RawFund
scope Check_RawFund_1:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $4.99
  definition result.purchase_debt equals $20.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $40.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $60.00
  assertion result.counted_debt = $4.99
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Check_RawFund_2:
  output result scope Raw_fund.RawFund
scope Check_RawFund_2:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $5.00
  definition result.purchase_debt equals $20.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $40.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $60.00
  assertion result.counted_debt = $5.00
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Check_RawFund_3:
  output result scope Raw_fund.RawFund
scope Check_RawFund_3:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $5.01
  definition result.purchase_debt equals $20.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $40.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $60.00
  assertion result.counted_debt = $5.01
  assertion result.debt_limit = $5.00
  assertion result.exceeded = true

```
