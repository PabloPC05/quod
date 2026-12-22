> Using Batch_cloyaltyvotingmajority

```catala
#[test]
declaration scope Test_BatchCLoyaltyVotingMajority_0:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority
scope Test_BatchCLoyaltyVotingMajority_0:
  definition result.measure equals 0.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLoyaltyVotingMajority_1:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority
scope Test_BatchCLoyaltyVotingMajority_1:
  definition result.measure equals 59.9900
  definition result.conditions_met equals true
  assertion result.meets_threshold = false
```

```catala
#[test]
declaration scope Test_BatchCLoyaltyVotingMajority_2:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority
scope Test_BatchCLoyaltyVotingMajority_2:
  definition result.measure equals 60.0000
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCLoyaltyVotingMajority_3:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority
scope Test_BatchCLoyaltyVotingMajority_3:
  definition result.measure equals 60.0100
  definition result.conditions_met equals true
  assertion result.meets_threshold = true
```

```catala
#[test]
declaration scope Test_BatchCLoyaltyVotingMajority_4:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority
scope Test_BatchCLoyaltyVotingMajority_4:
  definition result.measure equals 60.0100
  definition result.conditions_met equals false
  assertion result.meets_threshold = false
```
