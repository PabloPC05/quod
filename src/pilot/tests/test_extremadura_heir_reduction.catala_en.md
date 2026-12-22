> Using Extremadura_heir_reduction

# Pruebas de CCAA_EXTREMADURA:2026:art-17

```catala
#[test]
declaration scope Test_ExtremaduraHeirReduction_1:
  output result scope Extremadura_heir_reduction.ExtremaduraHeirReduction

scope Test_ExtremaduraHeirReduction_1:
  definition result.successor equals true
  definition result.kinship_group equals 1
  assertion result.applicable = true
  assertion result.reduction = $500,000.00

#[test]
declaration scope Test_ExtremaduraHeirReduction_2:
  output result scope Extremadura_heir_reduction.ExtremaduraHeirReduction

scope Test_ExtremaduraHeirReduction_2:
  definition result.successor equals true
  definition result.kinship_group equals 2
  assertion result.applicable = true
  assertion result.reduction = $500,000.00

#[test]
declaration scope Test_ExtremaduraHeirReduction_3:
  output result scope Extremadura_heir_reduction.ExtremaduraHeirReduction

scope Test_ExtremaduraHeirReduction_3:
  definition result.successor equals true
  definition result.kinship_group equals 3
  assertion result.applicable = false
  assertion result.reduction = $0.00

#[test]
declaration scope Test_ExtremaduraHeirReduction_4:
  output result scope Extremadura_heir_reduction.ExtremaduraHeirReduction

scope Test_ExtremaduraHeirReduction_4:
  definition result.successor equals true
  definition result.kinship_group equals 4
  assertion result.applicable = false
  assertion result.reduction = $0.00

#[test]
declaration scope Test_ExtremaduraHeirReduction_5:
  output result scope Extremadura_heir_reduction.ExtremaduraHeirReduction

scope Test_ExtremaduraHeirReduction_5:
  definition result.successor equals false
  definition result.kinship_group equals 1
  assertion result.applicable = false
  assertion result.reduction = $0.00

#[test]
declaration scope Test_ExtremaduraHeirReduction_6:
  output result scope Extremadura_heir_reduction.ExtremaduraHeirReduction

scope Test_ExtremaduraHeirReduction_6:
  definition result.successor equals false
  definition result.kinship_group equals 2
  assertion result.applicable = false
  assertion result.reduction = $0.00
```
