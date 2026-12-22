> Using Batch_bselfemployedartistsolidarity

```catala
#[test]
declaration scope Test_BatchBSelfEmployedArtistSolidarity_0:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity
scope Test_BatchBSelfEmployedArtistSolidarity_0:
  definition result.eligible_amount equals $0.00
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBSelfEmployedArtistSolidarity_1:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity
scope Test_BatchBSelfEmployedArtistSolidarity_1:
  definition result.eligible_amount equals $0.01
  definition result.conditions_met equals true
  assertion result.amount = $0.00
```

```catala
#[test]
declaration scope Test_BatchBSelfEmployedArtistSolidarity_2:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity
scope Test_BatchBSelfEmployedArtistSolidarity_2:
  definition result.eligible_amount equals $1.25
  definition result.conditions_met equals true
  assertion result.amount = $0.11
```

```catala
#[test]
declaration scope Test_BatchBSelfEmployedArtistSolidarity_3:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity
scope Test_BatchBSelfEmployedArtistSolidarity_3:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals true
  assertion result.amount = $10.00
```

```catala
#[test]
declaration scope Test_BatchBSelfEmployedArtistSolidarity_4:
  output result scope Batch_bselfemployedartistsolidarity.BatchBSelfEmployedArtistSolidarity
scope Test_BatchBSelfEmployedArtistSolidarity_4:
  definition result.eligible_amount equals $111.11
  definition result.conditions_met equals false
  assertion result.amount = $0.00
```
