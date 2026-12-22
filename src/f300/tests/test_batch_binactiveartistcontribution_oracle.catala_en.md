> Using Batch_binactiveartistcontribution

```catala
#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_1:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_1:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_2:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_2:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00

#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_3:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_3:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals true
  assertion result.amount = $14.20

#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_4:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_4:
  definition result.eligible_amount equals $100.00
  definition result.conditions_met equals true
  assertion result.amount = $11.50

#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_5:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_5:
  definition result.eligible_amount equals $0.99
  definition result.conditions_met equals true
  assertion result.amount = $0.11

#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_6:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_6:
  definition result.eligible_amount equals $1.00
  definition result.conditions_met equals true
  assertion result.amount = $0.12

#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_7:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_7:
  definition result.eligible_amount equals $1.01
  definition result.conditions_met equals true
  assertion result.amount = $0.12

#[test]
declaration scope Oracle_BatchBInactiveArtistContribution_8:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution

scope Oracle_BatchBInactiveArtistContribution_8:
  definition result.eligible_amount equals $123.47
  definition result.conditions_met equals false
  assertion result.amount = $0.00

```
