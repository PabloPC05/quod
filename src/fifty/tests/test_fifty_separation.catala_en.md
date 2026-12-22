> Using Fifty_separation

```catala
#[test]
declaration scope Test_FiftySeparation_0:
  output result scope Fifty_separation.FiftySeparation
scope Test_FiftySeparation_0:
  definition result.gross_tax equals $0.00
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftySeparation_1:
  output result scope Fifty_separation.FiftySeparation
scope Test_FiftySeparation_1:
  definition result.gross_tax equals $0.01
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftySeparation_2:
  output result scope Fifty_separation.FiftySeparation
scope Test_FiftySeparation_2:
  definition result.gross_tax equals $100.50
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftySeparation_3:
  output result scope Fifty_separation.FiftySeparation
scope Test_FiftySeparation_3:
  definition result.gross_tax equals $1,234.56
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftySeparation_4:
  output result scope Fifty_separation.FiftySeparation
scope Test_FiftySeparation_4:
  definition result.gross_tax equals $100.00
  definition result.mutual_separation_or_divorce equals false
  definition result.mutual_partnership_termination equals false
  assertion result.relief_amount = $0.00
```
