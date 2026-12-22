> Using Batch_csubscriptionexperttrigger

```catala
#[test]
declaration scope Test_BatchCSubscriptionExpertTrigger_0:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger
scope Test_BatchCSubscriptionExpertTrigger_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSubscriptionExpertTrigger_1:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger
scope Test_BatchCSubscriptionExpertTrigger_1:
  definition result.measure equals 19.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSubscriptionExpertTrigger_2:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger
scope Test_BatchCSubscriptionExpertTrigger_2:
  definition result.measure equals 20.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCSubscriptionExpertTrigger_3:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger
scope Test_BatchCSubscriptionExpertTrigger_3:
  definition result.measure equals 20.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCSubscriptionExpertTrigger_4:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger
scope Test_BatchCSubscriptionExpertTrigger_4:
  definition result.measure equals 20.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
