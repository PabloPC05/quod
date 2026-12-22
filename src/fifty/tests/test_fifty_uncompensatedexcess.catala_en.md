> Using Fifty_uncompensatedexcess

```catala
#[test]
declaration scope Test_FiftyUncompensatedExcess_0:
  output result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess
scope Test_FiftyUncompensatedExcess_0:
  definition result.qualifying_value equals $0.00
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyUncompensatedExcess_1:
  output result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess
scope Test_FiftyUncompensatedExcess_1:
  definition result.qualifying_value equals $0.01
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyUncompensatedExcess_2:
  output result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess
scope Test_FiftyUncompensatedExcess_2:
  definition result.qualifying_value equals $100.50
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyUncompensatedExcess_3:
  output result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess
scope Test_FiftyUncompensatedExcess_3:
  definition result.qualifying_value equals $1,234.56
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensation_impossible equals true
  assertion result.reduction_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyUncompensatedExcess_4:
  output result scope Fifty_uncompensatedexcess.FiftyUncompensatedExcess
scope Test_FiftyUncompensatedExcess_4:
  definition result.qualifying_value equals $100.00
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensation_impossible equals false
  assertion result.reduction_amount = $0.00
```
