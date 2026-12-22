> Using Aplusbalearsdeductions

```catala
#[test]
declaration scope Oracle_AplusBalearsDeductions_1:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Oracle_AplusBalearsDeductions_1:
  definition result.rebated_charge equals $0.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.net_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsDeductions_2:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Oracle_AplusBalearsDeductions_2:
  definition result.rebated_charge equals $100.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $100.00
  assertion result.net_charge = $100.00

#[test]
declaration scope Oracle_AplusBalearsDeductions_3:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Oracle_AplusBalearsDeductions_3:
  definition result.rebated_charge equals $100.00
  definition result.state_amount equals $100.00
  definition result.regional_amount equals $0.00
  assertion result.after_state = $0.00
  assertion result.net_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsDeductions_4:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Oracle_AplusBalearsDeductions_4:
  definition result.rebated_charge equals $100.00
  definition result.state_amount equals $0.00
  definition result.regional_amount equals $100.00
  assertion result.after_state = $100.00
  assertion result.net_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsDeductions_5:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Oracle_AplusBalearsDeductions_5:
  definition result.rebated_charge equals $100.00
  definition result.state_amount equals $19.99
  definition result.regional_amount equals $80.01
  assertion result.after_state = $80.01
  assertion result.net_charge = $0.00

#[test]
declaration scope Oracle_AplusBalearsDeductions_6:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Oracle_AplusBalearsDeductions_6:
  definition result.rebated_charge equals $100.00
  definition result.state_amount equals $19.99
  definition result.regional_amount equals $80.00
  assertion result.after_state = $80.01
  assertion result.net_charge = $0.01

#[test]
declaration scope Oracle_AplusBalearsDeductions_7:
  output result scope Aplusbalearsdeductions.AplusBalearsDeductions

scope Oracle_AplusBalearsDeductions_7:
  definition result.rebated_charge equals $100.00
  definition result.state_amount equals $19.99
  definition result.regional_amount equals $15.00
  assertion result.after_state = $80.01
  assertion result.net_charge = $65.01
```
