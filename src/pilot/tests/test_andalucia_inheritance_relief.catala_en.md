> Using Andalucia_inheritance_relief

# Pruebas de CCAA_ANDALUCIA:2026:art-39

```catala
#[test]
declaration scope Test_AndaluciaInheritanceRelief_1:
  output result scope Andalucia_inheritance_relief.AndaluciaInheritanceRelief

scope Test_AndaluciaInheritanceRelief_1:
  definition result.group_one equals true
  definition result.group_two equals false
  definition result.equivalent_under_26 equals false
  definition result.inheritance equals true
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $990.00

#[test]
declaration scope Test_AndaluciaInheritanceRelief_2:
  output result scope Andalucia_inheritance_relief.AndaluciaInheritanceRelief

scope Test_AndaluciaInheritanceRelief_2:
  definition result.group_one equals false
  definition result.group_two equals true
  definition result.equivalent_under_26 equals false
  definition result.inheritance equals false
  definition result.life_insurance_death equals true
  definition result.tax_charge equals $200.00
  assertion result.applicable = true
  assertion result.relief = $198.00

#[test]
declaration scope Test_AndaluciaInheritanceRelief_3:
  output result scope Andalucia_inheritance_relief.AndaluciaInheritanceRelief

scope Test_AndaluciaInheritanceRelief_3:
  definition result.group_one equals false
  definition result.group_two equals false
  definition result.equivalent_under_26 equals true
  definition result.inheritance equals true
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $100.00
  assertion result.applicable = true
  assertion result.relief = $99.00

#[test]
declaration scope Test_AndaluciaInheritanceRelief_4:
  output result scope Andalucia_inheritance_relief.AndaluciaInheritanceRelief

scope Test_AndaluciaInheritanceRelief_4:
  definition result.group_one equals false
  definition result.group_two equals false
  definition result.equivalent_under_26 equals true
  definition result.inheritance equals false
  definition result.life_insurance_death equals true
  definition result.tax_charge equals $0.00
  assertion result.applicable = true
  assertion result.relief = $0.00

#[test]
declaration scope Test_AndaluciaInheritanceRelief_5:
  output result scope Andalucia_inheritance_relief.AndaluciaInheritanceRelief

scope Test_AndaluciaInheritanceRelief_5:
  definition result.group_one equals false
  definition result.group_two equals false
  definition result.equivalent_under_26 equals false
  definition result.inheritance equals true
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $100.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_AndaluciaInheritanceRelief_6:
  output result scope Andalucia_inheritance_relief.AndaluciaInheritanceRelief

scope Test_AndaluciaInheritanceRelief_6:
  definition result.group_one equals true
  definition result.group_two equals false
  definition result.equivalent_under_26 equals false
  definition result.inheritance equals false
  definition result.life_insurance_death equals false
  definition result.tax_charge equals $100.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_AndaluciaInheritanceRelief_7:
  output result scope Andalucia_inheritance_relief.AndaluciaInheritanceRelief

scope Test_AndaluciaInheritanceRelief_7:
  definition result.group_one equals false
  definition result.group_two equals false
  definition result.equivalent_under_26 equals false
  definition result.inheritance equals false
  definition result.life_insurance_death equals true
  definition result.tax_charge equals $100.00
  assertion result.applicable = false
  assertion result.relief = $0.00
```
