> Using Fifty_mortgagenovation

```catala
#[test]
declaration scope Test_FiftyMortgageNovation_0:
  output result scope Fifty_mortgagenovation.FiftyMortgageNovation
scope Test_FiftyMortgageNovation_0:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyMortgageNovation_1:
  output result scope Fifty_mortgagenovation.FiftyMortgageNovation
scope Test_FiftyMortgageNovation_1:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyMortgageNovation_2:
  output result scope Fifty_mortgagenovation.FiftyMortgageNovation
scope Test_FiftyMortgageNovation_2:
  definition result.gross_tax equals $100.50
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyMortgageNovation_3:
  output result scope Fifty_mortgagenovation.FiftyMortgageNovation
scope Test_FiftyMortgageNovation_3:
  definition result.gross_tax equals $1,234.56
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyMortgageNovation_4:
  output result scope Fifty_mortgagenovation.FiftyMortgageNovation
scope Test_FiftyMortgageNovation_4:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals false
  definition result.qualifying_nonexempt_novation equals false
  assertion result.relief_amount = $0.00
```
