> Using Batch_eadvertisinggoods

```catala
#[test]
declaration scope Test_BatchEAdvertisingGoods_0:
  output result scope Batch_eadvertisinggoods.BatchEAdvertisingGoods
scope Test_BatchEAdvertisingGoods_0:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEAdvertisingGoods_1:
  output result scope Batch_eadvertisinggoods.BatchEAdvertisingGoods
scope Test_BatchEAdvertisingGoods_1:
  definition result.measure equals $199.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEAdvertisingGoods_2:
  output result scope Batch_eadvertisinggoods.BatchEAdvertisingGoods
scope Test_BatchEAdvertisingGoods_2:
  definition result.measure equals $200.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEAdvertisingGoods_3:
  output result scope Batch_eadvertisinggoods.BatchEAdvertisingGoods
scope Test_BatchEAdvertisingGoods_3:
  definition result.measure equals $200.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEAdvertisingGoods_4:
  output result scope Batch_eadvertisinggoods.BatchEAdvertisingGoods
scope Test_BatchEAdvertisingGoods_4:
  definition result.measure equals $200.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
