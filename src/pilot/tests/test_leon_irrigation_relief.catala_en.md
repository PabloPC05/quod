> Using Leon_irrigation_relief

# Pruebas de CCAA_CASTILLA_Y_LEON:2026:art-27

```catala
#[test]
declaration scope Test_LeonIrrigationRelief_1:
  output result scope Leon_irrigation_relief.LeonIrrigationRelief

scope Test_LeonIrrigationRelief_1:
  definition result.regional_irrigators equals true
  definition result.related_to_works equals true
  definition result.general_interest_declared equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $1,000.00

#[test]
declaration scope Test_LeonIrrigationRelief_2:
  output result scope Leon_irrigation_relief.LeonIrrigationRelief

scope Test_LeonIrrigationRelief_2:
  definition result.regional_irrigators equals false
  definition result.related_to_works equals true
  definition result.general_interest_declared equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonIrrigationRelief_3:
  output result scope Leon_irrigation_relief.LeonIrrigationRelief

scope Test_LeonIrrigationRelief_3:
  definition result.regional_irrigators equals true
  definition result.related_to_works equals false
  definition result.general_interest_declared equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonIrrigationRelief_4:
  output result scope Leon_irrigation_relief.LeonIrrigationRelief

scope Test_LeonIrrigationRelief_4:
  definition result.regional_irrigators equals true
  definition result.related_to_works equals true
  definition result.general_interest_declared equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonIrrigationRelief_5:
  output result scope Leon_irrigation_relief.LeonIrrigationRelief

scope Test_LeonIrrigationRelief_5:
  definition result.regional_irrigators equals false
  definition result.related_to_works equals false
  definition result.general_interest_declared equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonIrrigationRelief_6:
  output result scope Leon_irrigation_relief.LeonIrrigationRelief

scope Test_LeonIrrigationRelief_6:
  definition result.regional_irrigators equals true
  definition result.related_to_works equals true
  definition result.general_interest_declared equals true
  definition result.tax_charge equals $0.00
  assertion result.applicable = true
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonIrrigationRelief_7:
  output result scope Leon_irrigation_relief.LeonIrrigationRelief

scope Test_LeonIrrigationRelief_7:
  definition result.regional_irrigators equals true
  definition result.related_to_works equals true
  definition result.general_interest_declared equals true
  definition result.tax_charge equals $2,000.00
  assertion result.applicable = true
  assertion result.relief = $2,000.00
```
