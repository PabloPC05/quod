> Using Batch_acreditaragonart1227

```catala
#[test]
declaration scope Oracle_BatchACreditAragonArt1227_1:
  output result scope Batch_acreditaragonart1227.BatchACreditAragonArt1227

scope Oracle_BatchACreditAragonArt1227_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt1227_2:
  output result scope Batch_acreditaragonart1227.BatchACreditAragonArt1227

scope Oracle_BatchACreditAragonArt1227_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAragonArt1227_3:
  output result scope Batch_acreditaragonart1227.BatchACreditAragonArt1227

scope Oracle_BatchACreditAragonArt1227_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $61.74

#[test]
declaration scope Oracle_BatchACreditAragonArt1227_4:
  output result scope Batch_acreditaragonart1227.BatchACreditAragonArt1227

scope Oracle_BatchACreditAragonArt1227_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $50.00

#[test]
declaration scope Oracle_BatchACreditAragonArt1227_5:
  output result scope Batch_acreditaragonart1227.BatchACreditAragonArt1227

scope Oracle_BatchACreditAragonArt1227_5:
  definition result.eligible_amount equals $0.02
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAragonArt1227_6:
  output result scope Batch_acreditaragonart1227.BatchACreditAragonArt1227

scope Oracle_BatchACreditAragonArt1227_6:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
