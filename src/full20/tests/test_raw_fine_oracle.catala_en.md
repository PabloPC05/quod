> Using Raw_fine

```catala

#[test]
declaration scope Oracle_RawFine_1:
  output result scope Raw_fine.RawFine

scope Oracle_RawFine_1:
  definition result.fine_amount equals $0.00
  assertion result.executive_body = true
  assertion result.council = false

#[test]
declaration scope Oracle_RawFine_2:
  output result scope Raw_fine.RawFine

scope Oracle_RawFine_2:
  definition result.fine_amount equals $150,253.02
  assertion result.executive_body = true
  assertion result.council = false

#[test]
declaration scope Oracle_RawFine_3:
  output result scope Raw_fine.RawFine

scope Oracle_RawFine_3:
  definition result.fine_amount equals $150,253.03
  assertion result.executive_body = true
  assertion result.council = false

#[test]
declaration scope Oracle_RawFine_4:
  output result scope Raw_fine.RawFine

scope Oracle_RawFine_4:
  definition result.fine_amount equals $150,253.04
  assertion result.executive_body = false
  assertion result.council = true
```
