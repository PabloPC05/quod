> Using Batch_dminoridentificationage

```catala
#[test]
declaration scope Oracle_BatchDMinorIdentificationAge_1:
  output result scope Batch_dminoridentificationage.BatchDMinorIdentificationAge

scope Oracle_BatchDMinorIdentificationAge_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDMinorIdentificationAge_2:
  output result scope Batch_dminoridentificationage.BatchDMinorIdentificationAge

scope Oracle_BatchDMinorIdentificationAge_2:
  definition result.measure equals 13
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDMinorIdentificationAge_3:
  output result scope Batch_dminoridentificationage.BatchDMinorIdentificationAge

scope Oracle_BatchDMinorIdentificationAge_3:
  definition result.measure equals 14
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDMinorIdentificationAge_4:
  output result scope Batch_dminoridentificationage.BatchDMinorIdentificationAge

scope Oracle_BatchDMinorIdentificationAge_4:
  definition result.measure equals 15
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDMinorIdentificationAge_5:
  output result scope Batch_dminoridentificationage.BatchDMinorIdentificationAge

scope Oracle_BatchDMinorIdentificationAge_5:
  definition result.measure equals 0
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
