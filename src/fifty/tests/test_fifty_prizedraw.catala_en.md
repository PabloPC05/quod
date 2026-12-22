> Using Fifty_prizedraw

```catala
#[test]
declaration scope Test_FiftyPrizeDraw_0:
  output result scope Fifty_prizedraw.FiftyPrizeDraw
scope Test_FiftyPrizeDraw_0:
  definition result.prize_value equals $0.00
  definition result.promotional_draw equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyPrizeDraw_1:
  output result scope Fifty_prizedraw.FiftyPrizeDraw
scope Test_FiftyPrizeDraw_1:
  definition result.prize_value equals $0.01
  definition result.promotional_draw equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyPrizeDraw_2:
  output result scope Fifty_prizedraw.FiftyPrizeDraw
scope Test_FiftyPrizeDraw_2:
  definition result.prize_value equals $100.50
  definition result.promotional_draw equals true
  assertion result.tax_amount = $10.05
```

```catala
#[test]
declaration scope Test_FiftyPrizeDraw_3:
  output result scope Fifty_prizedraw.FiftyPrizeDraw
scope Test_FiftyPrizeDraw_3:
  definition result.prize_value equals $1,234.56
  definition result.promotional_draw equals true
  assertion result.tax_amount = $123.46
```

```catala
#[test]
declaration scope Test_FiftyPrizeDraw_4:
  output result scope Fifty_prizedraw.FiftyPrizeDraw
scope Test_FiftyPrizeDraw_4:
  definition result.prize_value equals $100.00
  definition result.promotional_draw equals false
  assertion result.tax_amount = $0.00
```
