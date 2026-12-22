> Using Batch_delectronicauctionminimum

```catala
#[test]
declaration scope Oracle_BatchDElectronicAuctionMinimum_1:
  output result scope Batch_delectronicauctionminimum.BatchDElectronicAuctionMinimum

scope Oracle_BatchDElectronicAuctionMinimum_1:
  definition result.measure equals 0
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDElectronicAuctionMinimum_2:
  output result scope Batch_delectronicauctionminimum.BatchDElectronicAuctionMinimum

scope Oracle_BatchDElectronicAuctionMinimum_2:
  definition result.measure equals 14
  definition result.conditions_met equals true
  assertion result.meets_threshold = false

#[test]
declaration scope Oracle_BatchDElectronicAuctionMinimum_3:
  output result scope Batch_delectronicauctionminimum.BatchDElectronicAuctionMinimum

scope Oracle_BatchDElectronicAuctionMinimum_3:
  definition result.measure equals 15
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDElectronicAuctionMinimum_4:
  output result scope Batch_delectronicauctionminimum.BatchDElectronicAuctionMinimum

scope Oracle_BatchDElectronicAuctionMinimum_4:
  definition result.measure equals 16
  definition result.conditions_met equals true
  assertion result.meets_threshold = true

#[test]
declaration scope Oracle_BatchDElectronicAuctionMinimum_5:
  output result scope Batch_delectronicauctionminimum.BatchDElectronicAuctionMinimum

scope Oracle_BatchDElectronicAuctionMinimum_5:
  definition result.measure equals 15
  definition result.conditions_met equals false
  assertion result.meets_threshold = false

```
