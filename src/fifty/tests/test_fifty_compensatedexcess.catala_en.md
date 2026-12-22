> Using Fifty_compensatedexcess

```catala
#[test]
declaration scope Test_FiftyCompensatedExcess_0:
  output result scope Fifty_compensatedexcess.FiftyCompensatedExcess
scope Test_FiftyCompensatedExcess_0:
  definition result.gross_tax equals $0.00
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyCompensatedExcess_1:
  output result scope Fifty_compensatedexcess.FiftyCompensatedExcess
scope Test_FiftyCompensatedExcess_1:
  definition result.gross_tax equals $0.01
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyCompensatedExcess_2:
  output result scope Fifty_compensatedexcess.FiftyCompensatedExcess
scope Test_FiftyCompensatedExcess_2:
  definition result.gross_tax equals $100.50
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyCompensatedExcess_3:
  output result scope Fifty_compensatedexcess.FiftyCompensatedExcess
scope Test_FiftyCompensatedExcess_3:
  definition result.gross_tax equals $1,234.56
  definition result.inheritance_partition equals true
  definition result.qualifying_group equals true
  definition result.indivisible_asset equals true
  definition result.partition_agreement equals true
  definition result.compensated_with_estate_assets equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyCompensatedExcess_4:
  output result scope Fifty_compensatedexcess.FiftyCompensatedExcess
scope Test_FiftyCompensatedExcess_4:
  definition result.gross_tax equals $100.00
  definition result.inheritance_partition equals false
  definition result.qualifying_group equals false
  definition result.indivisible_asset equals false
  definition result.partition_agreement equals false
  definition result.compensated_with_estate_assets equals false
  assertion result.relief_amount = $0.00
```
