> Using Fifty_farmequipment

```catala
#[test]
declaration scope Test_FiftyFarmEquipment_0:
  output result scope Fifty_farmequipment.FiftyFarmEquipment
scope Test_FiftyFarmEquipment_0:
  definition result.gross_tax equals $0.00
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyFarmEquipment_1:
  output result scope Fifty_farmequipment.FiftyFarmEquipment
scope Test_FiftyFarmEquipment_1:
  definition result.gross_tax equals $0.01
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyFarmEquipment_2:
  output result scope Fifty_farmequipment.FiftyFarmEquipment
scope Test_FiftyFarmEquipment_2:
  definition result.gross_tax equals $100.50
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyFarmEquipment_3:
  output result scope Fifty_farmequipment.FiftyFarmEquipment
scope Test_FiftyFarmEquipment_3:
  definition result.gross_tax equals $1,234.56
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyFarmEquipment_4:
  output result scope Fifty_farmequipment.FiftyFarmEquipment
scope Test_FiftyFarmEquipment_4:
  definition result.gross_tax equals $100.00
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00
```
