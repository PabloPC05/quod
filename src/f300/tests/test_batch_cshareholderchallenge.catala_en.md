> Using Batch_cshareholderchallenge

```catala
#[test]
declaration scope Test_BatchCShareholderChallenge_0:
  output result scope Batch_cshareholderchallenge.BatchCShareholderChallenge
scope Test_BatchCShareholderChallenge_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCShareholderChallenge_1:
  output result scope Batch_cshareholderchallenge.BatchCShareholderChallenge
scope Test_BatchCShareholderChallenge_1:
  definition result.measure equals 0.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCShareholderChallenge_2:
  output result scope Batch_cshareholderchallenge.BatchCShareholderChallenge
scope Test_BatchCShareholderChallenge_2:
  definition result.measure equals 1.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCShareholderChallenge_3:
  output result scope Batch_cshareholderchallenge.BatchCShareholderChallenge
scope Test_BatchCShareholderChallenge_3:
  definition result.measure equals 1.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCShareholderChallenge_4:
  output result scope Batch_cshareholderchallenge.BatchCShareholderChallenge
scope Test_BatchCShareholderChallenge_4:
  definition result.measure equals 1.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
