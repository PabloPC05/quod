> Using Batch_boccupationalreserveshortfall

```catala
#[test]
declaration scope Test_BatchBOccupationalReserveShortfall_0:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall
scope Test_BatchBOccupationalReserveShortfall_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBOccupationalReserveShortfall_1:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall
scope Test_BatchBOccupationalReserveShortfall_1:
  definition result.measure equals 79.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchBOccupationalReserveShortfall_2:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall
scope Test_BatchBOccupationalReserveShortfall_2:
  definition result.measure equals 80.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBOccupationalReserveShortfall_3:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall
scope Test_BatchBOccupationalReserveShortfall_3:
  definition result.measure equals 80.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchBOccupationalReserveShortfall_4:
  output result scope Batch_boccupationalreserveshortfall.BatchBOccupationalReserveShortfall
scope Test_BatchBOccupationalReserveShortfall_4:
  definition result.measure equals 80.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
