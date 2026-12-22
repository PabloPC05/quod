> Using Raw_fund

```catala

#[test]
declaration scope Oracle_RawFund_1:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_1:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $0.00
  definition result.purchase_debt equals $3.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $4.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $7.00
  assertion result.counted_debt = $0.00
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Oracle_RawFund_2:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_2:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $4.99
  definition result.purchase_debt equals $3.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $4.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $7.00
  assertion result.counted_debt = $4.99
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Oracle_RawFund_3:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_3:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $5.00
  definition result.purchase_debt equals $3.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $4.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $7.00
  assertion result.counted_debt = $5.00
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Oracle_RawFund_4:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_4:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $5.01
  definition result.purchase_debt equals $3.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $4.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $7.00
  assertion result.counted_debt = $5.01
  assertion result.debt_limit = $5.00
  assertion result.exceeded = true

#[test]
declaration scope Oracle_RawFund_5:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_5:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $1.00
  definition result.purchase_debt equals $3.00
  definition result.purchase_settled equals true
  definition result.benefit_debt equals $4.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $4.00
  assertion result.counted_debt = $4.00
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Oracle_RawFund_6:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_6:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $1.00
  definition result.purchase_debt equals $3.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $4.00
  definition result.benefit_paid equals true
  assertion result.excluded_debt = $3.00
  assertion result.counted_debt = $5.00
  assertion result.debt_limit = $5.00
  assertion result.exceeded = false

#[test]
declaration scope Oracle_RawFund_7:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_7:
  definition result.fund_assets equals $100.00
  definition result.other_debt equals $1.00
  definition result.purchase_debt equals $3.00
  definition result.purchase_settled equals true
  definition result.benefit_debt equals $4.00
  definition result.benefit_paid equals true
  assertion result.excluded_debt = $0.00
  assertion result.counted_debt = $8.00
  assertion result.debt_limit = $5.00
  assertion result.exceeded = true

#[test]
declaration scope Oracle_RawFund_8:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_8:
  definition result.fund_assets equals $0.10
  definition result.other_debt equals $0.01
  definition result.purchase_debt equals $0.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $0.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $0.00
  assertion result.counted_debt = $0.01
  assertion result.debt_limit = $0.01
  assertion result.exceeded = true

#[test]
declaration scope Oracle_RawFund_9:
  output result scope Raw_fund.RawFund

scope Oracle_RawFund_9:
  definition result.fund_assets equals $0.00
  definition result.other_debt equals $0.00
  definition result.purchase_debt equals $0.00
  definition result.purchase_settled equals false
  definition result.benefit_debt equals $0.00
  definition result.benefit_paid equals false
  assertion result.excluded_debt = $0.00
  assertion result.counted_debt = $0.00
  assertion result.debt_limit = $0.00
  assertion result.exceeded = false
```
