> Using Raw_fine

```catala
#[test]
declaration scope Check_RawFine_0:
  output result scope Raw_fine.RawFine
scope Check_RawFine_0:
  definition result.fine_amount equals $0.00
  assertion result.council = false

#[test]
declaration scope Check_RawFine_1:
  output result scope Raw_fine.RawFine
scope Check_RawFine_1:
  definition result.fine_amount equals $150,253.02
  assertion result.council = false

#[test]
declaration scope Check_RawFine_2:
  output result scope Raw_fine.RawFine
scope Check_RawFine_2:
  definition result.fine_amount equals $150,253.03
  assertion result.council = false

#[test]
declaration scope Check_RawFine_3:
  output result scope Raw_fine.RawFine
scope Check_RawFine_3:
  definition result.fine_amount equals $150,253.04
  assertion result.council = true

```
