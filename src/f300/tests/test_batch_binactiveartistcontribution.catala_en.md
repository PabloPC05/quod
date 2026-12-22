> Using Batch_binactiveartistcontribution

```catala
#[test]
declaration scope Test_BatchBInactiveArtistContribution_0:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution
scope Test_BatchBInactiveArtistContribution_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBInactiveArtistContribution_1:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution
scope Test_BatchBInactiveArtistContribution_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBInactiveArtistContribution_2:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution
scope Test_BatchBInactiveArtistContribution_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.14
```

```catala
#[test]
declaration scope Test_BatchBInactiveArtistContribution_3:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution
scope Test_BatchBInactiveArtistContribution_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $12.78
```

```catala
#[test]
declaration scope Test_BatchBInactiveArtistContribution_4:
  output result scope Batch_binactiveartistcontribution.BatchBInactiveArtistContribution
scope Test_BatchBInactiveArtistContribution_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
