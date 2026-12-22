> Using Raw_galicia

```catala
#[test]
declaration scope Check_RawGalicia_0:
  output result scope Raw_galicia.RawGalicia
scope Check_RawGalicia_0:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $0.00
  definition result.other_deductions equals $10.00
  assertion result.suspended = true
  assertion result.rebate = $50.00
  assertion result.remaining_deductions = $10.00

#[test]
declaration scope Check_RawGalicia_1:
  output result scope Raw_galicia.RawGalicia
scope Check_RawGalicia_1:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $49.99
  definition result.other_deductions equals $10.00
  assertion result.suspended = true
  assertion result.rebate = $0.01
  assertion result.remaining_deductions = $10.00

#[test]
declaration scope Check_RawGalicia_2:
  output result scope Raw_galicia.RawGalicia
scope Check_RawGalicia_2:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $50.00
  definition result.other_deductions equals $10.00
  assertion result.suspended = true
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $10.00

#[test]
declaration scope Check_RawGalicia_3:
  output result scope Raw_galicia.RawGalicia
scope Check_RawGalicia_3:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $50.01
  definition result.other_deductions equals $10.00
  assertion result.suspended = true
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $9.99

#[test]
declaration scope Check_RawGalicia_4:
  output result scope Raw_galicia.RawGalicia
scope Check_RawGalicia_4:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $59.99
  definition result.other_deductions equals $10.00
  assertion result.suspended = true
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $0.01

#[test]
declaration scope Check_RawGalicia_5:
  output result scope Raw_galicia.RawGalicia
scope Check_RawGalicia_5:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $60.00
  definition result.other_deductions equals $10.00
  assertion result.suspended = true
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $0.00

#[test]
declaration scope Check_RawGalicia_6:
  output result scope Raw_galicia.RawGalicia
scope Check_RawGalicia_6:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $60.01
  definition result.other_deductions equals $10.00
  assertion result.suspended = true
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $0.00

```
