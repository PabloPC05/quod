> Using Fifty_lightvehicle

```catala
#[test]
declaration scope OracleFiftyLightVehicleCase1:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase1:
  definition result.taxable_base equals $12,345.67
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $493.83

#[test]
declaration scope OracleFiftyLightVehicleCase2:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase2:
  definition result.taxable_base equals $12,345.67
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3499
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $493.83

#[test]
declaration scope OracleFiftyLightVehicleCase3:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase3:
  definition result.taxable_base equals $12,345.67
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3500
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $493.83

#[test]
declaration scope OracleFiftyLightVehicleCase4:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase4:
  definition result.taxable_base equals $12,345.67
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3501
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase5:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase5:
  definition result.taxable_base equals $12,345.67
  definition result.used_commercial_vehicle equals false
  definition result.maximum_mass_kg equals 3500
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase6:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase6:
  definition result.taxable_base equals $12,345.67
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3500
  definition result.qualifying_business equals false
  definition result.business_use equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase7:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase7:
  definition result.taxable_base equals $12,345.67
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3500
  definition result.qualifying_business equals true
  definition result.business_use equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase8:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase8:
  definition result.taxable_base equals $0.00
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase9:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase9:
  definition result.taxable_base equals $0.01
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase10:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase10:
  definition result.taxable_base equals $0.11
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase11:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase11:
  definition result.taxable_base equals $0.12
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyLightVehicleCase12:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase12:
  definition result.taxable_base equals $0.13
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyLightVehicleCase13:
  result scope Fifty_lightvehicle.FiftyLightVehicle

scope OracleFiftyLightVehicleCase13:
  definition result.taxable_base equals $100.00
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $4.00

```
