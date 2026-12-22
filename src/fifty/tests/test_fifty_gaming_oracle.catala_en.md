> Using Fifty_gaming

```catala
#[test]
declaration scope OracleFiftyGamingCase1:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase1:
  definition result.taxable_base equals $12,345.67
  definition result.general_gaming equals true
  assertion result.tax_amount = $2,592.59

#[test]
declaration scope OracleFiftyGamingCase2:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase2:
  definition result.taxable_base equals $12,345.67
  definition result.general_gaming equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyGamingCase3:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase3:
  definition result.taxable_base equals $0.00
  definition result.general_gaming equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyGamingCase4:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase4:
  definition result.taxable_base equals $0.01
  definition result.general_gaming equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyGamingCase5:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase5:
  definition result.taxable_base equals $0.49
  definition result.general_gaming equals true
  assertion result.tax_amount = $0.10

#[test]
declaration scope OracleFiftyGamingCase6:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase6:
  definition result.taxable_base equals $0.50
  definition result.general_gaming equals true
  assertion result.tax_amount = $0.11

#[test]
declaration scope OracleFiftyGamingCase7:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase7:
  definition result.taxable_base equals $0.51
  definition result.general_gaming equals true
  assertion result.tax_amount = $0.11

#[test]
declaration scope OracleFiftyGamingCase8:
  result scope Fifty_gaming.FiftyGaming

scope OracleFiftyGamingCase8:
  definition result.taxable_base equals $100.00
  definition result.general_gaming equals true
  assertion result.tax_amount = $21.00

```
