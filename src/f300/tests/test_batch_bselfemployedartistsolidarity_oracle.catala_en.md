> Using Batch_bselfemployedartistsolidarity

```catala
#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_1:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_2:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_3:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $11.11

#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_4:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $9.00

#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_5:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_5:
  definition result.eligible_amount equals $0.49
  definition result.conditions_met equals true
  assertion result.amount = $0.04

#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_6:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_6:
  definition result.eligible_amount equals $0.50
  definition result.conditions_met equals true
  assertion result.amount = $0.05

#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_7:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_7:
  definition result.eligible_amount equals $0.51
  definition result.conditions_met equals true
  assertion result.amount = $0.05

#[test]
declaration scope Oracle_BatchBSelfEmployedArtistSolidarity_8:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity

scope Oracle_BatchBSelfEmployedArtistSolidarity_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
