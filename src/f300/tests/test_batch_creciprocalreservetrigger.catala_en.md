> Using Batch_creciprocalreservetrigger

```catala
#[test]
declaration scope Test_BatchCReciprocalReserveTrigger_0:
  output result scope Batch_creciprocalreservetrigger.BatchCReciprocalReserveTrigger
scope Test_BatchCReciprocalReserveTrigger_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCReciprocalReserveTrigger_1:
  output result scope Batch_creciprocalreservetrigger.BatchCReciprocalReserveTrigger
scope Test_BatchCReciprocalReserveTrigger_1:
  definition result.measure equals 9.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCReciprocalReserveTrigger_2:
  output result scope Batch_creciprocalreservetrigger.BatchCReciprocalReserveTrigger
scope Test_BatchCReciprocalReserveTrigger_2:
  definition result.measure equals 10.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCReciprocalReserveTrigger_3:
  output result scope Batch_creciprocalreservetrigger.BatchCReciprocalReserveTrigger
scope Test_BatchCReciprocalReserveTrigger_3:
  definition result.measure equals 10.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCReciprocalReserveTrigger_4:
  output result scope Batch_creciprocalreservetrigger.BatchCReciprocalReserveTrigger
scope Test_BatchCReciprocalReserveTrigger_4:
  definition result.measure equals 10.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
