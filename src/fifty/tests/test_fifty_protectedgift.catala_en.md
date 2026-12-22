> Using Fifty_protectedgift

```catala
#[test]
declaration scope Test_FiftyProtectedGift_0:
  output result scope Fifty_protectedgift.FiftyProtectedGift
scope Test_FiftyProtectedGift_0:
  definition result.qualifying_value equals $0.00
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyProtectedGift_1:
  output result scope Fifty_protectedgift.FiftyProtectedGift
scope Test_FiftyProtectedGift_1:
  definition result.qualifying_value equals $0.01
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyProtectedGift_2:
  output result scope Fifty_protectedgift.FiftyProtectedGift
scope Test_FiftyProtectedGift_2:
  definition result.qualifying_value equals $100.50
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyProtectedGift_3:
  output result scope Fifty_protectedgift.FiftyProtectedGift
scope Test_FiftyProtectedGift_3:
  definition result.qualifying_value equals $1,234.56
  definition result.protected_estate equals true
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyProtectedGift_4:
  output result scope Fifty_protectedgift.FiftyProtectedGift
scope Test_FiftyProtectedGift_4:
  definition result.qualifying_value equals $100.00
  definition result.protected_estate equals false
  definition result.article_48_applied equals false
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyProtectedGift_5:
  output result scope Fifty_protectedgift.FiftyProtectedGift
scope Test_FiftyProtectedGift_5:
  definition result.qualifying_value equals $100.00
  definition result.protected_estate equals true
  definition result.article_48_applied equals true
  assertion result.reduction_amount = $0.00
```
