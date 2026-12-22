> Using Batch_acreditaragonart13110

```catala
#[test]
declaration scope Oracle_BatchACreditAragonArt13110_1:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAragonArt13110_2:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAragonArt13110_3:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $80.26

#[test]
declaration scope Oracle_BatchACreditAragonArt13110_4:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $65.00

#[test]
declaration scope Oracle_BatchACreditAragonArt13110_5:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_5:
  definition result.eligible_amount equals $0.09
  definition result.conditions_met equals true
  assertion result.amount = $0.06

#[test]
declaration scope Oracle_BatchACreditAragonArt13110_6:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_6:
  definition result.eligible_amount equals $0.10
  definition result.conditions_met equals true
  assertion result.amount = $0.07

#[test]
declaration scope Oracle_BatchACreditAragonArt13110_7:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_7:
  definition result.eligible_amount equals $0.11
  definition result.conditions_met equals true
  assertion result.amount = $0.07

#[test]
declaration scope Oracle_BatchACreditAragonArt13110_8:
  output result scope Batch_acreditaragonart13110.BatchACreditAragonArt13110

scope Oracle_BatchACreditAragonArt13110_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
