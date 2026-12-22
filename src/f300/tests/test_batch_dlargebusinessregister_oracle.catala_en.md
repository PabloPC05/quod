> Using Batch_dlargebusinessregister

```catala
#[test]
declaration scope Oracle_BatchDLargeBusinessRegister_1:
  output result scope Batch_dlargebusinessregister.BatchDLargeBusinessRegister

scope Oracle_BatchDLargeBusinessRegister_1:
  definition result.measure equals $0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDLargeBusinessRegister_2:
  output result scope Batch_dlargebusinessregister.BatchDLargeBusinessRegister

scope Oracle_BatchDLargeBusinessRegister_2:
  definition result.measure equals $6010121.03
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDLargeBusinessRegister_3:
  output result scope Batch_dlargebusinessregister.BatchDLargeBusinessRegister

scope Oracle_BatchDLargeBusinessRegister_3:
  definition result.measure equals $6010121.04
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDLargeBusinessRegister_4:
  output result scope Batch_dlargebusinessregister.BatchDLargeBusinessRegister

scope Oracle_BatchDLargeBusinessRegister_4:
  definition result.measure equals $6010121.05
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDLargeBusinessRegister_5:
  output result scope Batch_dlargebusinessregister.BatchDLargeBusinessRegister

scope Oracle_BatchDLargeBusinessRegister_5:
  definition result.measure equals $6010121.05
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
