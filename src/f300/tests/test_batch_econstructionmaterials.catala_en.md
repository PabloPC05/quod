> Using Batch_econstructionmaterials

```catala
#[test]
declaration scope Test_BatchEConstructionMaterials_0:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials
scope Test_BatchEConstructionMaterials_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEConstructionMaterials_1:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials
scope Test_BatchEConstructionMaterials_1:
  definition result.measure equals 39.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEConstructionMaterials_2:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials
scope Test_BatchEConstructionMaterials_2:
  definition result.measure equals 40.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchEConstructionMaterials_3:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials
scope Test_BatchEConstructionMaterials_3:
  definition result.measure equals 40.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchEConstructionMaterials_4:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials
scope Test_BatchEConstructionMaterials_4:
  definition result.measure equals 40.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
