> Using Asturias_kinship_reduction

# Pruebas de CCAA_ASTURIAS:2026:art-17

```catala
#[test]
declaration scope Test_AsturiasKinshipReduction_1:
  output result scope Asturias_kinship_reduction.AsturiasKinshipReduction

scope Test_AsturiasKinshipReduction_1:
  definition result.group_one equals true
  definition result.group_two equals false
  assertion result.applicable = true
  assertion result.reduction_amount = $300,000.00

#[test]
declaration scope Test_AsturiasKinshipReduction_2:
  output result scope Asturias_kinship_reduction.AsturiasKinshipReduction

scope Test_AsturiasKinshipReduction_2:
  definition result.group_one equals false
  definition result.group_two equals true
  assertion result.applicable = true
  assertion result.reduction_amount = $300,000.00

#[test]
declaration scope Test_AsturiasKinshipReduction_3:
  output result scope Asturias_kinship_reduction.AsturiasKinshipReduction

scope Test_AsturiasKinshipReduction_3:
  definition result.group_one equals false
  definition result.group_two equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00
```
