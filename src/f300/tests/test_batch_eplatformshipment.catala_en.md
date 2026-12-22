> Using Batch_eplatformshipment

```catala
#[test]
declaration scope Test_BatchEPlatformShipment_0:
  output result scope Batch_eplatformshipment.BatchEPlatformShipment
scope Test_BatchEPlatformShipment_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEPlatformShipment_1:
  output result scope Batch_eplatformshipment.BatchEPlatformShipment
scope Test_BatchEPlatformShipment_1:
  definition result.measure equals $149.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEPlatformShipment_2:
  output result scope Batch_eplatformshipment.BatchEPlatformShipment
scope Test_BatchEPlatformShipment_2:
  definition result.measure equals $150.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEPlatformShipment_3:
  output result scope Batch_eplatformshipment.BatchEPlatformShipment
scope Test_BatchEPlatformShipment_3:
  definition result.measure equals $150.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEPlatformShipment_4:
  output result scope Batch_eplatformshipment.BatchEPlatformShipment
scope Test_BatchEPlatformShipment_4:
  definition result.measure equals $150.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
