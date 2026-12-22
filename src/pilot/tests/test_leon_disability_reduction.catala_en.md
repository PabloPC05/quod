> Using Leon_disability_reduction

# Pruebas de CCAA_CASTILLA_Y_LEON:2026:art-12

```catala
#[test]
declaration scope Test_LeonDisabilityReduction_1:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_1:
  definition result.disability_percent equals 0.0
  definition result.kinship_reduction equals $1,000.00
  assertion result.disability_reduction = $0.00
  assertion result.total_reduction = $1,000.00

#[test]
declaration scope Test_LeonDisabilityReduction_2:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_2:
  definition result.disability_percent equals 32.99
  definition result.kinship_reduction equals $3,000.00
  assertion result.disability_reduction = $0.00
  assertion result.total_reduction = $3,000.00

#[test]
declaration scope Test_LeonDisabilityReduction_3:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_3:
  definition result.disability_percent equals 33.0
  definition result.kinship_reduction equals $0.00
  assertion result.disability_reduction = $125,000.00
  assertion result.total_reduction = $125,000.00

#[test]
declaration scope Test_LeonDisabilityReduction_4:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_4:
  definition result.disability_percent equals 33.01
  definition result.kinship_reduction equals $1,000.00
  assertion result.disability_reduction = $125,000.00
  assertion result.total_reduction = $126,000.00

#[test]
declaration scope Test_LeonDisabilityReduction_5:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_5:
  definition result.disability_percent equals 64.99
  definition result.kinship_reduction equals $200.00
  assertion result.disability_reduction = $125,000.00
  assertion result.total_reduction = $125,200.00

#[test]
declaration scope Test_LeonDisabilityReduction_6:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_6:
  definition result.disability_percent equals 65.0
  definition result.kinship_reduction equals $250.00
  assertion result.disability_reduction = $225,000.00
  assertion result.total_reduction = $225,250.00

#[test]
declaration scope Test_LeonDisabilityReduction_7:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_7:
  definition result.disability_percent equals 65.01
  definition result.kinship_reduction equals $30.00
  assertion result.disability_reduction = $225,000.00
  assertion result.total_reduction = $225,030.00

#[test]
declaration scope Test_LeonDisabilityReduction_8:
  output result scope Leon_disability_reduction.LeonDisabilityReduction

scope Test_LeonDisabilityReduction_8:
  definition result.disability_percent equals 100.0
  definition result.kinship_reduction equals $0.00
  assertion result.disability_reduction = $225,000.00
  assertion result.total_reduction = $225,000.00
```
