> Using Aplusgroupincome

# Pruebas públicas AplusGroupIncome

```catala
#[test]
declaration scope Check_AplusGroupIncome_0:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Check_AplusGroupIncome_0:
  definition result.group_base equals $1,000.00
  definition result.tax_rate equals 0.25
  definition result.increase equals $0.00
  definition result.decrease equals $0.00
  assertion result.gross_charge = $250.00

#[test]
declaration scope Check_AplusGroupIncome_1:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Check_AplusGroupIncome_1:
  definition result.group_base equals $1,000.00
  definition result.tax_rate equals 0.25
  definition result.increase equals $100.00
  definition result.decrease equals $0.00
  assertion result.gross_charge = $275.00

#[test]
declaration scope Check_AplusGroupIncome_2:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Check_AplusGroupIncome_2:
  definition result.group_base equals $1,000.00
  definition result.tax_rate equals 0.25
  definition result.increase equals $0.00
  definition result.decrease equals $100.00
  assertion result.gross_charge = $225.00

#[test]
declaration scope Check_AplusGroupIncome_3:
  output result scope Aplusgroupincome.AplusGroupIncome

scope Check_AplusGroupIncome_3:
  definition result.group_base equals $1,000.00
  definition result.tax_rate equals 0.25
  definition result.increase equals $0.00
  definition result.decrease equals $1,000.00
  assertion result.gross_charge = $0.00
```
