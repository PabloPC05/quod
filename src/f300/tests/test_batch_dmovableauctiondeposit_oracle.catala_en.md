> Using Batch_dmovableauctiondeposit

```catala
#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_1:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_2:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_3:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $12.35

#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_4:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $10.00

#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_5:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_5:
  definition result.eligible_amount equals $0.04
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_6:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_6:
  definition result.eligible_amount equals $0.05
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_7:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_7:
  definition result.eligible_amount equals $0.06
  definition result.conditions_met equals true
  assertion result.amount = $0.01

#[test]
declaration scope Oracle_BatchDMovableAuctionDeposit_8:
  output result scope Batch_dmovableauctiondeposit.BatchDMovableAuctionDeposit

scope Oracle_BatchDMovableAuctionDeposit_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
