> Using Aplusgroupincome

```catala
#[test]
declaration scope Oracle_AplusGroupIncome_1:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Oracle_AplusGroupIncome_1:
  definition result.group_base equals $0.00
  definition result.tax_rate equals 0.2500
  definition result.increase equals $0.00
  definition result.decrease equals $0.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusGroupIncome_2:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Oracle_AplusGroupIncome_2:
  definition result.group_base equals $100.00
  definition result.tax_rate equals 0.2500
  definition result.increase equals $0.00
  definition result.decrease equals $0.00
  assertion result.gross_charge = $25.00

#[test]
declaration scope Oracle_AplusGroupIncome_3:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Oracle_AplusGroupIncome_3:
  definition result.group_base equals $100.00
  definition result.tax_rate equals 0.2500
  definition result.increase equals $0.02
  definition result.decrease equals $0.00
  assertion result.gross_charge = $25.01

#[test]
declaration scope Oracle_AplusGroupIncome_4:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Oracle_AplusGroupIncome_4:
  definition result.group_base equals $100.03
  definition result.tax_rate equals 0.2500
  definition result.increase equals $0.00
  definition result.decrease equals $0.01
  assertion result.gross_charge = $25.01

#[test]
declaration scope Oracle_AplusGroupIncome_5:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Oracle_AplusGroupIncome_5:
  definition result.group_base equals $100.00
  definition result.tax_rate equals 0.2500
  definition result.increase equals $0.00
  definition result.decrease equals $100.00
  assertion result.gross_charge = $0.00

#[test]
declaration scope Oracle_AplusGroupIncome_6:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Oracle_AplusGroupIncome_6:
  definition result.group_base equals $200.00
  definition result.tax_rate equals 0.2000
  definition result.increase equals $0.00
  definition result.decrease equals $0.00
  assertion result.gross_charge = $40.00
```
