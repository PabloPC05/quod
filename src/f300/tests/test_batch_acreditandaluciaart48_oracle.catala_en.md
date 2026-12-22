> Using Batch_acreditandaluciaart48

```catala
#[test]
declaration scope Oracle_BatchACreditAndaluciaArt48_1:
  output result scope Batch_acreditandaluciaart48.BatchACreditAndaluciaArt48

scope Oracle_BatchACreditAndaluciaArt48_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchACreditAndaluciaArt48_2:
  output result scope Batch_acreditandaluciaart48.BatchACreditAndaluciaArt48

scope Oracle_BatchACreditAndaluciaArt48_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchACreditAndaluciaArt48_3:
  output result scope Batch_acreditandaluciaart48.BatchACreditAndaluciaArt48

scope Oracle_BatchACreditAndaluciaArt48_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $123.47

#[test]
declaration scope Oracle_BatchACreditAndaluciaArt48_4:
  output result scope Batch_acreditandaluciaart48.BatchACreditAndaluciaArt48

scope Oracle_BatchACreditAndaluciaArt48_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $100.00

#[test]
declaration scope Oracle_BatchACreditAndaluciaArt48_5:
  output result scope Batch_acreditandaluciaart48.BatchACreditAndaluciaArt48

scope Oracle_BatchACreditAndaluciaArt48_5:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
