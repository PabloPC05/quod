> Using Fifty_localheritagegift

```catala
#[test]
declaration scope Test_FiftyLocalHeritageGift_0:
  output result scope Fifty_localheritagegift.FiftyLocalHeritageGift
scope Test_FiftyLocalHeritageGift_0:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageGift_1:
  output result scope Fifty_localheritagegift.FiftyLocalHeritageGift
scope Test_FiftyLocalHeritageGift_1:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageGift_2:
  output result scope Fifty_localheritagegift.FiftyLocalHeritageGift
scope Test_FiftyLocalHeritageGift_2:
  definition result.qualifying_value equals $100.50
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageGift_3:
  output result scope Fifty_localheritagegift.FiftyLocalHeritageGift
scope Test_FiftyLocalHeritageGift_3:
  definition result.qualifying_value equals $1,234.56
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals true
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageGift_4:
  output result scope Fifty_localheritagegift.FiftyLocalHeritageGift
scope Test_FiftyLocalHeritageGift_4:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.local_heritage equals false
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals false
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLocalHeritageGift_5:
  output result scope Fifty_localheritagegift.FiftyLocalHeritageGift
scope Test_FiftyLocalHeritageGift_5:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.local_heritage equals true
  definition result.retention_met equals false
  definition result.qualifying_public_donation equals true
  assertion result.reduction_amount = $99.00
```
