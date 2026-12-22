> Using Batch_eeventadvertising

```catala
#[test]
declaration scope Oracle_BatchEEventAdvertising_1:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEEventAdvertising_2:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchEEventAdvertising_3:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $18.52

#[test]
declaration scope Oracle_BatchEEventAdvertising_4:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $15.00

#[test]
declaration scope Oracle_BatchEEventAdvertising_5:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchEEventAdvertising_6:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchEEventAdvertising_7:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchEEventAdvertising_8:
  output result scope Batch_eeventadvertising.BatchEEventAdvertising

scope Oracle_BatchEEventAdvertising_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
