> Using Andalucia_disability_minimum

# Pruebas de CCAA_ANDALUCIA:2026:art-24

```catala
#[test]
declaration scope Test_AndaluciaDisabilityMinimum_1:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_1:
  definition result.disability_status equals true
  definition result.disability_percent equals 0.0
  assertion result.applicable = false
  assertion result.minimum_amount = $0.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_2:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_2:
  definition result.disability_status equals true
  definition result.disability_percent equals 32.99
  assertion result.applicable = false
  assertion result.minimum_amount = $0.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_3:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_3:
  definition result.disability_status equals true
  definition result.disability_percent equals 33.0
  assertion result.applicable = true
  assertion result.minimum_amount = $1,250,000.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_4:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_4:
  definition result.disability_status equals true
  definition result.disability_percent equals 33.01
  assertion result.applicable = true
  assertion result.minimum_amount = $1,250,000.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_5:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_5:
  definition result.disability_status equals true
  definition result.disability_percent equals 64.99
  assertion result.applicable = true
  assertion result.minimum_amount = $1,250,000.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_6:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_6:
  definition result.disability_status equals true
  definition result.disability_percent equals 65.0
  assertion result.applicable = true
  assertion result.minimum_amount = $1,500,000.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_7:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_7:
  definition result.disability_status equals true
  definition result.disability_percent equals 65.01
  assertion result.applicable = true
  assertion result.minimum_amount = $1,500,000.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_8:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_8:
  definition result.disability_status equals true
  definition result.disability_percent equals 100.0
  assertion result.applicable = true
  assertion result.minimum_amount = $1,500,000.00

#[test]
declaration scope Test_AndaluciaDisabilityMinimum_9:
  output result scope Andalucia_disability_minimum.AndaluciaDisabilityMinimum

scope Test_AndaluciaDisabilityMinimum_9:
  definition result.disability_status equals false
  definition result.disability_percent equals 70.0
  assertion result.applicable = false
  assertion result.minimum_amount = $0.00
```
