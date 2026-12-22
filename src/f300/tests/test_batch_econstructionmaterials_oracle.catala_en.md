> Using Batch_econstructionmaterials

```catala
#[test]
declaration scope Oracle_BatchEConstructionMaterials_1:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials

scope Oracle_BatchEConstructionMaterials_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEConstructionMaterials_2:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials

scope Oracle_BatchEConstructionMaterials_2:
  definition result.measure equals 39.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEConstructionMaterials_3:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials

scope Oracle_BatchEConstructionMaterials_3:
  definition result.measure equals 40.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchEConstructionMaterials_4:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials

scope Oracle_BatchEConstructionMaterials_4:
  definition result.measure equals 40.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchEConstructionMaterials_5:
  output result scope Batch_econstructionmaterials.BatchEConstructionMaterials

scope Oracle_BatchEConstructionMaterials_5:
  definition result.measure equals 40.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
