> Using Fifty_grouponegift

```catala
#[test]
declaration scope Test_FiftyGroupOneGift_0:
  output result scope Fifty_grouponegift.FiftyGroupOneGift
scope Test_FiftyGroupOneGift_0:
  definition result.gross_tax equals $0.00
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyGroupOneGift_1:
  output result scope Fifty_grouponegift.FiftyGroupOneGift
scope Test_FiftyGroupOneGift_1:
  definition result.gross_tax equals $0.01
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyGroupOneGift_2:
  output result scope Fifty_grouponegift.FiftyGroupOneGift
scope Test_FiftyGroupOneGift_2:
  definition result.gross_tax equals $100.50
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyGroupOneGift_3:
  output result scope Fifty_grouponegift.FiftyGroupOneGift
scope Test_FiftyGroupOneGift_3:
  definition result.gross_tax equals $1,234.56
  definition result.gift equals true
  definition result.group_one equals true
  definition result.timely_filing equals true
  assertion result.relief_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyGroupOneGift_4:
  output result scope Fifty_grouponegift.FiftyGroupOneGift
scope Test_FiftyGroupOneGift_4:
  definition result.gross_tax equals $100.00
  definition result.gift equals false
  definition result.group_one equals false
  definition result.timely_filing equals false
  assertion result.relief_amount = $0.00
```
