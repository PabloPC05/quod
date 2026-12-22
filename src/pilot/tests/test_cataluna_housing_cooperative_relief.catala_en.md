> Using Cataluna_housing_cooperative_relief

# Pruebas de CCAA_CATALUNA:2026:art-641-12

```catala
#[test]
declaration scope Test_CatalunaHousingCooperativeRelief_1:
  output result scope Cataluna_housing_cooperative_relief.CatalunaHousingCooperativeRelief

scope Test_CatalunaHousingCooperativeRelief_1:
  definition result.onerous_transfer equals true
  definition result.housing_cooperative equals true
  definition result.nonprofit_under_144 equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $1,000.00

#[test]
declaration scope Test_CatalunaHousingCooperativeRelief_2:
  output result scope Cataluna_housing_cooperative_relief.CatalunaHousingCooperativeRelief

scope Test_CatalunaHousingCooperativeRelief_2:
  definition result.onerous_transfer equals false
  definition result.housing_cooperative equals true
  definition result.nonprofit_under_144 equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_CatalunaHousingCooperativeRelief_3:
  output result scope Cataluna_housing_cooperative_relief.CatalunaHousingCooperativeRelief

scope Test_CatalunaHousingCooperativeRelief_3:
  definition result.onerous_transfer equals true
  definition result.housing_cooperative equals false
  definition result.nonprofit_under_144 equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_CatalunaHousingCooperativeRelief_4:
  output result scope Cataluna_housing_cooperative_relief.CatalunaHousingCooperativeRelief

scope Test_CatalunaHousingCooperativeRelief_4:
  definition result.onerous_transfer equals true
  definition result.housing_cooperative equals true
  definition result.nonprofit_under_144 equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_CatalunaHousingCooperativeRelief_5:
  output result scope Cataluna_housing_cooperative_relief.CatalunaHousingCooperativeRelief

scope Test_CatalunaHousingCooperativeRelief_5:
  definition result.onerous_transfer equals false
  definition result.housing_cooperative equals false
  definition result.nonprofit_under_144 equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_CatalunaHousingCooperativeRelief_6:
  output result scope Cataluna_housing_cooperative_relief.CatalunaHousingCooperativeRelief

scope Test_CatalunaHousingCooperativeRelief_6:
  definition result.onerous_transfer equals true
  definition result.housing_cooperative equals true
  definition result.nonprofit_under_144 equals true
  definition result.tax_charge equals $0.00
  assertion result.applicable = true
  assertion result.relief = $0.00

#[test]
declaration scope Test_CatalunaHousingCooperativeRelief_7:
  output result scope Cataluna_housing_cooperative_relief.CatalunaHousingCooperativeRelief

scope Test_CatalunaHousingCooperativeRelief_7:
  definition result.onerous_transfer equals true
  definition result.housing_cooperative equals true
  definition result.nonprofit_under_144 equals true
  definition result.tax_charge equals $2,000.00
  assertion result.applicable = true
  assertion result.relief = $2,000.00
```
