> Using Batch_dordinaryinspectionterm

```catala
#[test]
declaration scope Test_BatchDOrdinaryInspectionTerm_0:
  output result scope Batch_dordinaryinspectionterm.BatchDOrdinaryInspectionTerm
scope Test_BatchDOrdinaryInspectionTerm_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDOrdinaryInspectionTerm_1:
  output result scope Batch_dordinaryinspectionterm.BatchDOrdinaryInspectionTerm
scope Test_BatchDOrdinaryInspectionTerm_1:
  definition result.measure equals 17
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDOrdinaryInspectionTerm_2:
  output result scope Batch_dordinaryinspectionterm.BatchDOrdinaryInspectionTerm
scope Test_BatchDOrdinaryInspectionTerm_2:
  definition result.measure equals 18
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDOrdinaryInspectionTerm_3:
  output result scope Batch_dordinaryinspectionterm.BatchDOrdinaryInspectionTerm
scope Test_BatchDOrdinaryInspectionTerm_3:
  definition result.measure equals 19
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDOrdinaryInspectionTerm_4:
  output result scope Batch_dordinaryinspectionterm.BatchDOrdinaryInspectionTerm
scope Test_BatchDOrdinaryInspectionTerm_4:
  definition result.measure equals 19
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
