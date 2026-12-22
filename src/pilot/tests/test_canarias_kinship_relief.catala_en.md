> Using Canarias_kinship_relief

# Pruebas de CCAA_CANARIAS:2026:art-24-ter

```catala
#[test]
declaration scope Test_CanariasKinshipRelief_1:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_1:
  definition result.kinship_group equals 1
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $999.00

#[test]
declaration scope Test_CanariasKinshipRelief_2:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_2:
  definition result.kinship_group equals 2
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals true
  definition result.tax_charge equals $2,000.00
  assertion result.applicable = true
  assertion result.relief = $1,998.00

#[test]
declaration scope Test_CanariasKinshipRelief_3:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_3:
  definition result.kinship_group equals 3
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.tax_charge equals $100.00
  assertion result.applicable = true
  assertion result.relief = $99.90

#[test]
declaration scope Test_CanariasKinshipRelief_4:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_4:
  definition result.kinship_group equals 4
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_CanariasKinshipRelief_5:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_5:
  definition result.kinship_group equals 4
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_CanariasKinshipRelief_6:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_6:
  definition result.kinship_group equals 2
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_CanariasKinshipRelief_7:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_7:
  definition result.kinship_group equals 1
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $999.00

#[test]
declaration scope Test_CanariasKinshipRelief_8:
  output result scope Canarias_kinship_relief.CanariasKinshipRelief

scope Test_CanariasKinshipRelief_8:
  definition result.kinship_group equals 3
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals true
  definition result.tax_charge equals $0.00
  assertion result.applicable = true
  assertion result.relief = $0.00
```
