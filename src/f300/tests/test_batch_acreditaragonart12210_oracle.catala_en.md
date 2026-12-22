> Using Batch_acreditaragonart12210

```catala
#[test]
declaration scope Oracle_BatchACreditAragonArt12210_1:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt12210_2:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt12210_3:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $37.04

#[test]
declaration scope Oracle_BatchACreditAragonArt12210_4:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $30.00

#[test]
declaration scope Oracle_BatchACreditAragonArt12210_5:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_5:
  definition result.eligible_amount equals $0.04
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAragonArt12210_6:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_6:
  definition result.eligible_amount equals $0.05
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchACreditAragonArt12210_7:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_7:
  definition result.eligible_amount equals $0.06
  definition result.conditions_met equals true
  assertion result.amount = $0.02

#[test]
declaration scope Oracle_BatchACreditAragonArt12210_8:
  output result scope Batch_acreditaragonart12210.BatchACreditAragonArt12210

scope Oracle_BatchACreditAragonArt12210_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
