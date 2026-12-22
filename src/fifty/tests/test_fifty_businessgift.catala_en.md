> Using Fifty_businessgift

```catala
#[test]
declaration scope Test_FiftyBusinessGift_0:
  output result scope Fifty_businessgift.FiftyBusinessGift
scope Test_FiftyBusinessGift_0:
  definition result.qualifying_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyBusinessGift_1:
  output result scope Fifty_businessgift.FiftyBusinessGift
scope Test_FiftyBusinessGift_1:
  definition result.qualifying_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyBusinessGift_2:
  output result scope Fifty_businessgift.FiftyBusinessGift
scope Test_FiftyBusinessGift_2:
  definition result.qualifying_value equals $100.50
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $95.48
```

```catala
#[test]
declaration scope Test_FiftyBusinessGift_3:
  output result scope Fifty_businessgift.FiftyBusinessGift
scope Test_FiftyBusinessGift_3:
  definition result.qualifying_value equals $1,234.56
  definition result.spouse_or_descendant equals true
  definition result.exempt_business equals true
  assertion result.reduction_amount = $1,172.83
```

```catala
#[test]
declaration scope Test_FiftyBusinessGift_4:
  output result scope Fifty_businessgift.FiftyBusinessGift
scope Test_FiftyBusinessGift_4:
  definition result.qualifying_value equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.exempt_business equals false
  assertion result.reduction_amount = $0.00
```
