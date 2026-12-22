> Using Batch_acreditaragonart1214

```catala
#[test]
declaration scope Oracle_BatchACreditAragonArt1214_1:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt1214_2:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt1214_3:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $15.43

#[test]
declaration scope Oracle_BatchACreditAragonArt1214_4:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $12.50

#[test]
declaration scope Oracle_BatchACreditAragonArt1214_5:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_5:
  definition result.eligible_amount equals $0.03
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt1214_6:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_6:
  definition result.eligible_amount equals $0.04
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAragonArt1214_7:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_7:
  definition result.eligible_amount equals $0.05
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAragonArt1214_8:
  output result scope Batch_acreditaragonart1214.BatchACreditAragonArt1214

scope Oracle_BatchACreditAragonArt1214_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
