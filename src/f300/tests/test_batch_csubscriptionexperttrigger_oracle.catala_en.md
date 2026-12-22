> Using Batch_csubscriptionexperttrigger

```catala
#[test]
declaration scope Oracle_BatchCSubscriptionExpertTrigger_1:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger

scope Oracle_BatchCSubscriptionExpertTrigger_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSubscriptionExpertTrigger_2:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger

scope Oracle_BatchCSubscriptionExpertTrigger_2:
  definition result.measure equals 19.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSubscriptionExpertTrigger_3:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger

scope Oracle_BatchCSubscriptionExpertTrigger_3:
  definition result.measure equals 20.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCSubscriptionExpertTrigger_4:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger

scope Oracle_BatchCSubscriptionExpertTrigger_4:
  definition result.measure equals 20.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCSubscriptionExpertTrigger_5:
  output result scope Batch_csubscriptionexperttrigger.BatchCSubscriptionExpertTrigger

scope Oracle_BatchCSubscriptionExpertTrigger_5:
  definition result.measure equals 20.01
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
