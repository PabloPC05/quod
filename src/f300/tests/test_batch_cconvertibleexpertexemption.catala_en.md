> Using Batch_cconvertibleexpertexemption

```catala
#[test]
declaration scope Test_BatchCConvertibleExpertExemption_0:
  output result scope Batch_cconvertibleexpertexemption.BatchCConvertibleExpertExemption
scope Test_BatchCConvertibleExpertExemption_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCConvertibleExpertExemption_1:
  output result scope Batch_cconvertibleexpertexemption.BatchCConvertibleExpertExemption
scope Test_BatchCConvertibleExpertExemption_1:
  definition result.measure equals 19.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCConvertibleExpertExemption_2:
  output result scope Batch_cconvertibleexpertexemption.BatchCConvertibleExpertExemption
scope Test_BatchCConvertibleExpertExemption_2:
  definition result.measure equals 20.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCConvertibleExpertExemption_3:
  output result scope Batch_cconvertibleexpertexemption.BatchCConvertibleExpertExemption
scope Test_BatchCConvertibleExpertExemption_3:
  definition result.measure equals 20.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCConvertibleExpertExemption_4:
  output result scope Batch_cconvertibleexpertexemption.BatchCConvertibleExpertExemption
scope Test_BatchCConvertibleExpertExemption_4:
  definition result.measure equals 20.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
