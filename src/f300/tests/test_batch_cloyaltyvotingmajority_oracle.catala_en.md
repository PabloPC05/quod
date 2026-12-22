> Using Batch_cloyaltyvotingmajority

```catala
#[test]
declaration scope Oracle_BatchCLoyaltyVotingMajority_1:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority

scope Oracle_BatchCLoyaltyVotingMajority_1:
  definition result.measure equals 0.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCLoyaltyVotingMajority_2:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority

scope Oracle_BatchCLoyaltyVotingMajority_2:
  definition result.measure equals 59.99
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchCLoyaltyVotingMajority_3:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority

scope Oracle_BatchCLoyaltyVotingMajority_3:
  definition result.measure equals 60.00
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCLoyaltyVotingMajority_4:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority

scope Oracle_BatchCLoyaltyVotingMajority_4:
  definition result.measure equals 60.01
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchCLoyaltyVotingMajority_5:
  output result scope Batch_cloyaltyvotingmajority.BatchCLoyaltyVotingMajority

scope Oracle_BatchCLoyaltyVotingMajority_5:
  definition result.measure equals 60.00
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
