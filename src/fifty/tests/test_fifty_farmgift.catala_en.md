> Using Fifty_farmgift

```catala
#[test]
declaration scope Test_FiftyFarmGift_0:
  output result scope Fifty_farmgift.FiftyFarmGift
scope Test_FiftyFarmGift_0:
  definition result.qualifying_value equals $0.00
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyFarmGift_1:
  output result scope Fifty_farmgift.FiftyFarmGift
scope Test_FiftyFarmGift_1:
  definition result.qualifying_value equals $0.01
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyFarmGift_2:
  output result scope Fifty_farmgift.FiftyFarmGift
scope Test_FiftyFarmGift_2:
  definition result.qualifying_value equals $100.50
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $99.50
```

```catala
#[test]
declaration scope Test_FiftyFarmGift_3:
  output result scope Fifty_farmgift.FiftyFarmGift
scope Test_FiftyFarmGift_3:
  definition result.qualifying_value equals $1,234.56
  definition result.qualifying_relative equals true
  definition result.local_farm_or_usufruct equals true
  definition result.national_requirements equals true
  assertion result.reduction_amount = $1,222.21
```

```catala
#[test]
declaration scope Test_FiftyFarmGift_4:
  output result scope Fifty_farmgift.FiftyFarmGift
scope Test_FiftyFarmGift_4:
  definition result.qualifying_value equals $100.00
  definition result.qualifying_relative equals false
  definition result.local_farm_or_usufruct equals false
  definition result.national_requirements equals false
  assertion result.reduction_amount = $0.00
```
