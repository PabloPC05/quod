> Using Fifty_separation

```catala
#[test]
declaration scope OracleFiftySeparationCase1:
  result scope Fifty_separation.FiftySeparation

scope OracleFiftySeparationCase1:
  definition result.gross_tax equals $12,345.67
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftySeparationCase2:
  result scope Fifty_separation.FiftySeparation

scope OracleFiftySeparationCase2:
  definition result.gross_tax equals $12,345.67
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals false
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftySeparationCase3:
  result scope Fifty_separation.FiftySeparation

scope OracleFiftySeparationCase3:
  definition result.gross_tax equals $12,345.67
  definition result.mutual_separation_or_divorce equals false
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftySeparationCase4:
  result scope Fifty_separation.FiftySeparation

scope OracleFiftySeparationCase4:
  definition result.gross_tax equals $12,345.67
  definition result.mutual_separation_or_divorce equals false
  definition result.mutual_partnership_termination equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySeparationCase5:
  result scope Fifty_separation.FiftySeparation

scope OracleFiftySeparationCase5:
  definition result.gross_tax equals $0.00
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySeparationCase6:
  result scope Fifty_separation.FiftySeparation

scope OracleFiftySeparationCase6:
  definition result.gross_tax equals $0.01
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftySeparationCase7:
  result scope Fifty_separation.FiftySeparation

scope OracleFiftySeparationCase7:
  definition result.gross_tax equals $100.00
  definition result.mutual_separation_or_divorce equals true
  definition result.mutual_partnership_termination equals true
  assertion result.relief_amount = $100.00

```
