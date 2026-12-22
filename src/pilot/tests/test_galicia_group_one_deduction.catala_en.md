> Using Galicia_group_one_deduction

# Pruebas de CCAA_GALICIA:2026:art-11

```catala
#[test]
declaration scope Test_GaliciaGroupOneDeduction_1:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_1:
  definition result.group_one equals true
  definition result.inheritance equals true
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_GaliciaGroupOneDeduction_2:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_2:
  definition result.group_one equals true
  definition result.inheritance equals false
  definition result.life_insurance_death equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_GaliciaGroupOneDeduction_3:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_3:
  definition result.group_one equals true
  definition result.inheritance equals false
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_GaliciaGroupOneDeduction_4:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_4:
  definition result.group_one equals false
  definition result.inheritance equals true
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_GaliciaGroupOneDeduction_5:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_5:
  definition result.group_one equals false
  definition result.inheritance equals false
  definition result.life_insurance_death equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_GaliciaGroupOneDeduction_6:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_6:
  definition result.group_one equals false
  definition result.inheritance equals false
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_GaliciaGroupOneDeduction_7:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_7:
  definition result.group_one equals true
  definition result.inheritance equals true
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $0.00
  assertion result.applicable = true
  assertion result.relief = $0.00

#[test]
declaration scope Test_GaliciaGroupOneDeduction_8:
  output result scope Galicia_group_one_deduction.GaliciaGroupOneDeduction

scope Test_GaliciaGroupOneDeduction_8:
  definition result.group_one equals true
  definition result.inheritance equals true
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $2,000.00
  assertion result.applicable = true
  assertion result.relief = $1,980.00
```
