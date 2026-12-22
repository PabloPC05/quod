> Using Fifty_farmequipment

```catala
#[test]
declaration scope OracleFiftyFarmEquipmentCase1:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase1:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyFarmEquipmentCase2:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase2:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase3:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase3:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase4:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase4:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase5:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase5:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase6:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase6:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase7:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase7:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase8:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase8:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase9:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase9:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase10:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase10:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase11:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase11:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase12:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase12:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase13:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase13:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase14:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase14:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase15:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase15:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase16:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase16:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase17:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase17:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase18:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase18:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase19:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase19:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase20:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase20:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase21:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase21:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase22:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase22:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase23:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase23:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase24:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase24:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals true
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase25:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase25:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase26:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase26:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase27:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase27:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase28:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase28:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals true
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase29:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase29:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase30:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase30:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals true
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase31:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase31:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase32:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase32:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_equipment equals false
  definition result.operating_farm equals false
  definition result.farm_use equals false
  definition result.census_registration equals false
  definition result.main_income_source equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase33:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase33:
  definition result.gross_tax equals $0.00
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyFarmEquipmentCase34:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase34:
  definition result.gross_tax equals $0.01
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyFarmEquipmentCase35:
  result scope Fifty_farmequipment.FiftyFarmEquipment

scope OracleFiftyFarmEquipmentCase35:
  definition result.gross_tax equals $100.00
  definition result.qualifying_equipment equals true
  definition result.operating_farm equals true
  definition result.farm_use equals true
  definition result.census_registration equals true
  definition result.main_income_source equals true
  assertion result.relief_amount = $100.00

```
