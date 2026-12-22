> Using Leon_inheritance_relief

# Pruebas de CCAA_CASTILLA_Y_LEON:2026:art-17-bis

```catala
#[test]
declaration scope Test_LeonInheritanceRelief_1:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_1:
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals true
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_LeonInheritanceRelief_2:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_2:
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals true
  definition result.spouse equals false
  definition result.descendant equals true
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_LeonInheritanceRelief_3:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_3:
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals false
  definition result.descendant equals false
  definition result.adopted equals true
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_LeonInheritanceRelief_4:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_4:
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals true
  definition result.spouse equals false
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals true
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_LeonInheritanceRelief_5:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_5:
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals false
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_LeonInheritanceRelief_6:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_6:
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals true
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonInheritanceRelief_7:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_7:
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals false
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonInheritanceRelief_8:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_8:
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals true
  definition result.spouse equals false
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonInheritanceRelief_9:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_9:
  definition result.inheritance equals false
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals false
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonInheritanceRelief_10:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_10:
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals true
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $0.00
  assertion result.applicable = true
  assertion result.relief = $0.00

#[test]
declaration scope Test_LeonInheritanceRelief_11:
  output result scope Leon_inheritance_relief.LeonInheritanceRelief

scope Test_LeonInheritanceRelief_11:
  definition result.inheritance equals true
  definition result.accumulated_life_insurance equals false
  definition result.spouse equals true
  definition result.descendant equals false
  definition result.adopted equals false
  definition result.ascendant equals false
  definition result.adopter equals false
  definition result.tax_charge equals $2,000.00
  assertion result.applicable = true
  assertion result.relief = $1,980.00
```
