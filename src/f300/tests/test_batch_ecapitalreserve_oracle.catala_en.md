> Using Batch_ecapitalreserve

```catala
#[test]
declaration scope Oracle_BatchECapitalReserve_1:
  output result scope Batch_ecapitalreserve.BatchECapitalReserve

scope Oracle_BatchECapitalReserve_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchECapitalReserve_2:
  output result scope Batch_ecapitalreserve.BatchECapitalReserve

scope Oracle_BatchECapitalReserve_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchECapitalReserve_3:
  output result scope Batch_ecapitalreserve.BatchECapitalReserve

scope Oracle_BatchECapitalReserve_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $24.69

#[test]
declaration scope Oracle_BatchECapitalReserve_4:
  output result scope Batch_ecapitalreserve.BatchECapitalReserve

scope Oracle_BatchECapitalReserve_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $20.00

#[test]
declaration scope Oracle_BatchECapitalReserve_5:
  output result scope Batch_ecapitalreserve.BatchECapitalReserve

scope Oracle_BatchECapitalReserve_5:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
