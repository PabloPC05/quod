> Using Fifty_guaranteedeed

```catala
#[test]
declaration scope OracleFiftyGuaranteeDeedCase1:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase1:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $12.35

#[test]
declaration scope OracleFiftyGuaranteeDeedCase2:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase2:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals false
  assertion result.tax_amount = $12.35

#[test]
declaration scope OracleFiftyGuaranteeDeedCase3:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase3:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_guarantee equals false
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $12.35

#[test]
declaration scope OracleFiftyGuaranteeDeedCase4:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase4:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_guarantee equals false
  definition result.qualifying_priority_change equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyGuaranteeDeedCase5:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase5:
  definition result.taxable_base equals $0.00
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyGuaranteeDeedCase6:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase6:
  definition result.taxable_base equals $0.01
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyGuaranteeDeedCase7:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase7:
  definition result.taxable_base equals $4.99
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyGuaranteeDeedCase8:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase8:
  definition result.taxable_base equals $5.00
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyGuaranteeDeedCase9:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase9:
  definition result.taxable_base equals $5.01
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyGuaranteeDeedCase10:
  result scope Fifty_guaranteedeed.FiftyGuaranteeDeed

scope OracleFiftyGuaranteeDeedCase10:
  definition result.taxable_base equals $100.00
  definition result.qualifying_guarantee equals true
  definition result.qualifying_priority_change equals true
  assertion result.tax_amount = $0.10

```
