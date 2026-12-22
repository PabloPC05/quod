> Using Fifty_mortgagenovation

```catala
#[test]
declaration scope OracleFiftyMortgageNovationCase1:
  result scope Fifty_mortgagenovation.FiftyMortgageNovation

scope OracleFiftyMortgageNovationCase1:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyMortgageNovationCase2:
  result scope Fifty_mortgagenovation.FiftyMortgageNovation

scope OracleFiftyMortgageNovationCase2:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyMortgageNovationCase3:
  result scope Fifty_mortgagenovation.FiftyMortgageNovation

scope OracleFiftyMortgageNovationCase3:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyMortgageNovationCase4:
  result scope Fifty_mortgagenovation.FiftyMortgageNovation

scope OracleFiftyMortgageNovationCase4:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.qualifying_nonexempt_novation equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyMortgageNovationCase5:
  result scope Fifty_mortgagenovation.FiftyMortgageNovation

scope OracleFiftyMortgageNovationCase5:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyMortgageNovationCase6:
  result scope Fifty_mortgagenovation.FiftyMortgageNovation

scope OracleFiftyMortgageNovationCase6:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyMortgageNovationCase7:
  result scope Fifty_mortgagenovation.FiftyMortgageNovation

scope OracleFiftyMortgageNovationCase7:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals true
  definition result.qualifying_nonexempt_novation equals true
  assertion result.relief_amount = $100.00

```
