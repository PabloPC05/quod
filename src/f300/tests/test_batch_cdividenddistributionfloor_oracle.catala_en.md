> Using Batch_cdividenddistributionfloor

```catala
#[test]
declaration scope Oracle_BatchCDividendDistributionFloor_1:
  output result scope Batch_cdividenddistributionfloor.BatchCDividendDistributionFloor

scope Oracle_BatchCDividendDistributionFloor_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchCDividendDistributionFloor_2:
  output result scope Batch_cdividenddistributionfloor.BatchCDividendDistributionFloor

scope Oracle_BatchCDividendDistributionFloor_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchCDividendDistributionFloor_3:
  output result scope Batch_cdividenddistributionfloor.BatchCDividendDistributionFloor

scope Oracle_BatchCDividendDistributionFloor_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $30.87

#[test]
declaration scope Oracle_BatchCDividendDistributionFloor_4:
  output result scope Batch_cdividenddistributionfloor.BatchCDividendDistributionFloor

scope Oracle_BatchCDividendDistributionFloor_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $25.00

#[test]
declaration scope Oracle_BatchCDividendDistributionFloor_5:
  output result scope Batch_cdividenddistributionfloor.BatchCDividendDistributionFloor

scope Oracle_BatchCDividendDistributionFloor_5:
  definition result.eligible_amount equals $0.02
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchCDividendDistributionFloor_6:
  output result scope Batch_cdividenddistributionfloor.BatchCDividendDistributionFloor

scope Oracle_BatchCDividendDistributionFloor_6:
  definition result.eligible_amount equals $0.03
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchCDividendDistributionFloor_7:
  output result scope Batch_cdividenddistributionfloor.BatchCDividendDistributionFloor

scope Oracle_BatchCDividendDistributionFloor_7:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
