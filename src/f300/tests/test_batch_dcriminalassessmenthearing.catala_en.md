> Using Batch_dcriminalassessmenthearing

```catala
#[test]
declaration scope Test_BatchDCriminalAssessmentHearing_0:
  output result scope Batch_dcriminalassessmenthearing.BatchDCriminalAssessmentHearing
scope Test_BatchDCriminalAssessmentHearing_0:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDCriminalAssessmentHearing_1:
  output result scope Batch_dcriminalassessmenthearing.BatchDCriminalAssessmentHearing
scope Test_BatchDCriminalAssessmentHearing_1:
  definition result.measure equals 14
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDCriminalAssessmentHearing_2:
  output result scope Batch_dcriminalassessmenthearing.BatchDCriminalAssessmentHearing
scope Test_BatchDCriminalAssessmentHearing_2:
  definition result.measure equals 15
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchDCriminalAssessmentHearing_3:
  output result scope Batch_dcriminalassessmenthearing.BatchDCriminalAssessmentHearing
scope Test_BatchDCriminalAssessmentHearing_3:
  definition result.measure equals 16
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchDCriminalAssessmentHearing_4:
  output result scope Batch_dcriminalassessmenthearing.BatchDCriminalAssessmentHearing
scope Test_BatchDCriminalAssessmentHearing_4:
  definition result.measure equals 16
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
