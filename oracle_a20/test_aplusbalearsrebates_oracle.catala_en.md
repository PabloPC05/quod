> Using Aplusbalearsrebates

```catala
#[test]
declaration scope Oracle_AplusBalearsRebates_1:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Oracle_AplusBalearsRebates_1:
  definition result.corrected_charge equals $0.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.rebated_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsRebates_2:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Oracle_AplusBalearsRebates_2:
  definition result.corrected_charge equals $100.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $100.00
  assertion result.rebated_charge = $100.00

#[test]
declaration scope Oracle_AplusBalearsRebates_3:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Oracle_AplusBalearsRebates_3:
  definition result.corrected_charge equals $100.00
  definition result.state_amount equals $100.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.rebated_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsRebates_4:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Oracle_AplusBalearsRebates_4:
  definition result.corrected_charge equals $100.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $100.00
  assertion result.after_state = $100.00
  assertion result.rebated_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsRebates_5:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Oracle_AplusBalearsRebates_5:
  definition result.corrected_charge equals $100.00
  definition result.state_amount equals $19.99
  definition result.regional_amount equals $80.01
  assertion result.after_state = $80.01
  assertion result.rebated_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsRebates_6:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Oracle_AplusBalearsRebates_6:
  definition result.corrected_charge equals $100.00
  definition result.state_amount equals $19.99
  definition result.regional_amount equals $80.00
  assertion result.after_state = $80.01
  assertion result.rebated_charge = $0.01

#[test]
declaration scope Oracle_AplusBalearsRebates_7:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Oracle_AplusBalearsRebates_7:
  definition result.corrected_charge equals $100.00
  definition result.state_amount equals $19.99
  definition result.regional_amount equals $15.00
  assertion result.after_state = $80.01
  assertion result.rebated_charge = $65.01
```
