> Using Batch_areductionaragonart1321

```catala
#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_1:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_2:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_3:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $122.24

#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_4:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $99.00

#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_5:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.49

#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_6:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.50

#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_7:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.50

#[test]
declaration scope Oracle_BatchAReductionAragonArt1321_8:
  output result scope Batch_areductionaragonart1321.BatchAReductionAragonArt1321

scope Oracle_BatchAReductionAragonArt1321_8:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
