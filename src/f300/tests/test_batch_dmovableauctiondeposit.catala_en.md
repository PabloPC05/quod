> Using Batch_dmovableauctiondeposit

```catala
#[test]
declaration scope Test_BatchDMovableAuctionDeposit_0:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit
scope Test_BatchDMovableAuctionDeposit_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDMovableAuctionDeposit_1:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit
scope Test_BatchDMovableAuctionDeposit_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchDMovableAuctionDeposit_2:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit
scope Test_BatchDMovableAuctionDeposit_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.13
```

```catala
#[test]
declaration scope Test_BatchDMovableAuctionDeposit_3:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit
scope Test_BatchDMovableAuctionDeposit_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $11.11
```

```catala
#[test]
declaration scope Test_BatchDMovableAuctionDeposit_4:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit
scope Test_BatchDMovableAuctionDeposit_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
