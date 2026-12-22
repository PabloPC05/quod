> Using Batch_boccupationalreserveshortfall

```catala
#[test]
declaration scope Oracle_BatchBOccupationalReserveShortfall_1:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall

scope Oracle_BatchBOccupationalReserveShortfall_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBOccupationalReserveShortfall_2:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall

scope Oracle_BatchBOccupationalReserveShortfall_2:
  definition result.measure equals 79.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchBOccupationalReserveShortfall_3:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall

scope Oracle_BatchBOccupationalReserveShortfall_3:
  definition result.measure equals 80.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBOccupationalReserveShortfall_4:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall

scope Oracle_BatchBOccupationalReserveShortfall_4:
  definition result.measure equals 80.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchBOccupationalReserveShortfall_5:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall

scope Oracle_BatchBOccupationalReserveShortfall_5:
  definition result.measure equals 0.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
