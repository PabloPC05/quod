> Using Batch_eprivateshipment

```catala
#[test]
declaration scope Test_BatchEPrivateShipment_0:
  output result scope Batch_eprivateshipment.BatchEPrivateShipment
scope Test_BatchEPrivateShipment_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEPrivateShipment_1:
  output result scope Batch_eprivateshipment.BatchEPrivateShipment
scope Test_BatchEPrivateShipment_1:
  definition result.measure equals $44.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEPrivateShipment_2:
  output result scope Batch_eprivateshipment.BatchEPrivateShipment
scope Test_BatchEPrivateShipment_2:
  definition result.measure equals $45.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEPrivateShipment_3:
  output result scope Batch_eprivateshipment.BatchEPrivateShipment
scope Test_BatchEPrivateShipment_3:
  definition result.measure equals $45.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEPrivateShipment_4:
  output result scope Batch_eprivateshipment.BatchEPrivateShipment
scope Test_BatchEPrivateShipment_4:
  definition result.measure equals $45.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
