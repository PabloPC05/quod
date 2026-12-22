> Using Aplusbalearsdeductions

# Pruebas públicas AplusBalearsDeductions

```catala
#[test]
declaration scope Check_AplusBalearsDeductions_0:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Check_AplusBalearsDeductions_0:
  definition result.rebated_charge equals $1,000.00
  definition result.state_amount equals $30.00
  definition result.regional_amount equals $70.00
  assertion result.after_state = $970.00
  assertion result.net_charge = $900.00

#[test]
declaration scope Check_AplusBalearsDeductions_1:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Check_AplusBalearsDeductions_1:
  definition result.rebated_charge equals $1,000.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $1,000.00
  assertion result.after_state = $1,000.00
  assertion result.net_charge = $0.00

#[test]
declaration scope Check_AplusBalearsDeductions_2:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Check_AplusBalearsDeductions_2:
  definition result.rebated_charge equals $100.00
  definition result.state_amount equals $100.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.net_charge = $0.00

#[test]
declaration scope Check_AplusBalearsDeductions_3:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Check_AplusBalearsDeductions_3:
  definition result.rebated_charge equals $0.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.net_charge = $0.00
```
