> Using Batch_acreditaragonart1223

```catala
#[test]
declaration scope Oracle_BatchACreditAragonArt1223_1:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223

scope Oracle_BatchACreditAragonArt1223_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt1223_2:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223

scope Oracle_BatchACreditAragonArt1223_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAragonArt1223_3:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223

scope Oracle_BatchACreditAragonArt1223_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $74.08

#[test]
declaration scope Oracle_BatchACreditAragonArt1223_4:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223

scope Oracle_BatchACreditAragonArt1223_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $60.00

#[test]
declaration scope Oracle_BatchACreditAragonArt1223_5:
  output result scope Batch_acreditaragonart1223.BatchACreditAragonArt1223

scope Oracle_BatchACreditAragonArt1223_5:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
