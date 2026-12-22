> Using Aragon_minor_child_reduction

# Pruebas de CCAA_ARAGON:2026:art-131-1

```catala
#[test]
declaration scope Test_AragonMinorChildReduction_1:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_1:
  definition result.inheritance equals true
  definition result.child_of_deceased equals true
  definition result.minor equals true
  definition result.taxable_base equals $0.00
  assertion result.applicable = true
  assertion result.reduction = $0.00

#[test]
declaration scope Test_AragonMinorChildReduction_2:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_2:
  definition result.inheritance equals true
  definition result.child_of_deceased equals true
  definition result.minor equals true
  definition result.taxable_base equals $2,999,999.99
  assertion result.applicable = true
  assertion result.reduction = $2,999,999.99

#[test]
declaration scope Test_AragonMinorChildReduction_3:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_3:
  definition result.inheritance equals true
  definition result.child_of_deceased equals true
  definition result.minor equals true
  definition result.taxable_base equals $3,000,000.00
  assertion result.applicable = true
  assertion result.reduction = $3,000,000.00

#[test]
declaration scope Test_AragonMinorChildReduction_4:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_4:
  definition result.inheritance equals true
  definition result.child_of_deceased equals true
  definition result.minor equals true
  definition result.taxable_base equals $3,000,000.01
  assertion result.applicable = true
  assertion result.reduction = $3,000,000.00

#[test]
declaration scope Test_AragonMinorChildReduction_5:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_5:
  definition result.inheritance equals true
  definition result.child_of_deceased equals true
  definition result.minor equals true
  definition result.taxable_base equals $4,000,000.00
  assertion result.applicable = true
  assertion result.reduction = $3,000,000.00

#[test]
declaration scope Test_AragonMinorChildReduction_6:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_6:
  definition result.inheritance equals false
  definition result.child_of_deceased equals true
  definition result.minor equals true
  definition result.taxable_base equals $100.00
  assertion result.applicable = false
  assertion result.reduction = $0.00

#[test]
declaration scope Test_AragonMinorChildReduction_7:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_7:
  definition result.inheritance equals true
  definition result.child_of_deceased equals false
  definition result.minor equals true
  definition result.taxable_base equals $100.00
  assertion result.applicable = false
  assertion result.reduction = $0.00

#[test]
declaration scope Test_AragonMinorChildReduction_8:
  output result scope Aragon_minor_child_reduction.AragonMinorChildReduction

scope Test_AragonMinorChildReduction_8:
  definition result.inheritance equals true
  definition result.child_of_deceased equals true
  definition result.minor equals false
  definition result.taxable_base equals $100.00
  assertion result.applicable = false
  assertion result.reduction = $0.00
```
