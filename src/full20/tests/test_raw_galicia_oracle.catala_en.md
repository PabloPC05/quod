> Using Raw_galicia

```catala

#[test]
declaration scope Oracle_RawGalicia_1:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_1:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $0.00
  definition result.other_deductions equals $15.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $50.00
  assertion result.rebate = $50.00
  assertion result.remaining_deductions = $15.00

#[test]
declaration scope Oracle_RawGalicia_2:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_2:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $49.99
  definition result.other_deductions equals $15.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $50.00
  assertion result.rebate = $0.01
  assertion result.remaining_deductions = $15.00

#[test]
declaration scope Oracle_RawGalicia_3:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_3:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $50.00
  definition result.other_deductions equals $15.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $50.00
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $15.00

#[test]
declaration scope Oracle_RawGalicia_4:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_4:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $50.01
  definition result.other_deductions equals $15.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $50.00
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $14.99

#[test]
declaration scope Oracle_RawGalicia_5:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_5:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $64.99
  definition result.other_deductions equals $15.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $50.00
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $0.01

#[test]
declaration scope Oracle_RawGalicia_6:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_6:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $65.00
  definition result.other_deductions equals $15.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $50.00
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $0.00

#[test]
declaration scope Oracle_RawGalicia_7:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_7:
  definition result.gross_tax equals $100.00
  definition result.solidarity_tax equals $65.01
  definition result.other_deductions equals $15.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $50.00
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $0.00

#[test]
declaration scope Oracle_RawGalicia_8:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_8:
  definition result.gross_tax equals $0.01
  definition result.solidarity_tax equals $0.00
  definition result.other_deductions equals $0.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $0.01
  assertion result.rebate = $0.01
  assertion result.remaining_deductions = $0.00

#[test]
declaration scope Oracle_RawGalicia_9:
  output result scope Raw_galicia.RawGalicia

scope Oracle_RawGalicia_9:
  definition result.gross_tax equals $0.00
  definition result.solidarity_tax equals $0.00
  definition result.other_deductions equals $0.00
  assertion result.suspended = true
  assertion result.ordinary_rebate = $0.00
  assertion result.rebate = $0.00
  assertion result.remaining_deductions = $0.00
```
