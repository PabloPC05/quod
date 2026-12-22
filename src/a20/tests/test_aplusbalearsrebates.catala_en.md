> Using Aplusbalearsrebates

# Pruebas públicas AplusBalearsRebates

```catala
#[test]
declaration scope Check_AplusBalearsRebates_0:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Check_AplusBalearsRebates_0:
  definition result.corrected_charge equals $1,000.00
  definition result.state_amount equals $30.00
  definition result.regional_amount equals $70.00
  assertion result.after_state = $970.00
  assertion result.rebated_charge = $900.00

#[test]
declaration scope Check_AplusBalearsRebates_1:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Check_AplusBalearsRebates_1:
  definition result.corrected_charge equals $1,000.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $1,000.00
  assertion result.after_state = $1,000.00
  assertion result.rebated_charge = $0.00

#[test]
declaration scope Check_AplusBalearsRebates_2:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Check_AplusBalearsRebates_2:
  definition result.corrected_charge equals $100.00
  definition result.state_amount equals $100.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.rebated_charge = $0.00

#[test]
declaration scope Check_AplusBalearsRebates_3:
  output result scope Aplusbalearsrebates.AplusBalearsRebates

scope Check_AplusBalearsRebates_3:
  definition result.corrected_charge equals $0.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.rebated_charge = $0.00
```
