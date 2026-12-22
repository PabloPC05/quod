> Using Fifty_depositdeed

```catala
#[test]
declaration scope Test_FiftyDepositDeed_0:
  output result scope Fifty_depositdeed.FiftyDepositDeed
scope Test_FiftyDepositDeed_0:
  definition result.gross_tax equals $0.00
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyDepositDeed_1:
  output result scope Fifty_depositdeed.FiftyDepositDeed
scope Test_FiftyDepositDeed_1:
  definition result.gross_tax equals $0.01
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyDepositDeed_2:
  output result scope Fifty_depositdeed.FiftyDepositDeed
scope Test_FiftyDepositDeed_2:
  definition result.gross_tax equals $100.50
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyDepositDeed_3:
  output result scope Fifty_depositdeed.FiftyDepositDeed
scope Test_FiftyDepositDeed_3:
  definition result.gross_tax equals $1,234.56
  definition result.qualifying_deposit equals true
  definition result.registry_cancellation equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyDepositDeed_4:
  output result scope Fifty_depositdeed.FiftyDepositDeed
scope Test_FiftyDepositDeed_4:
  definition result.gross_tax equals $100.00
  definition result.qualifying_deposit equals false
  definition result.registry_cancellation equals false
  assertion result.relief_amount = $0.00
```
