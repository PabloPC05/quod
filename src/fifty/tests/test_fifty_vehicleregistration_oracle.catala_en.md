> Using Fifty_vehicleregistration

```catala
#[test]
declaration scope OracleFiftyVehicleRegistrationCase1:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase1:
  definition result.taxable_base equals $12,345.67
  definition result.epigraph equals 0
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase2:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase2:
  definition result.taxable_base equals $12,345.67
  definition result.epigraph equals 3
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase3:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase3:
  definition result.taxable_base equals $12,345.67
  definition result.epigraph equals 4
  assertion result.tax_amount = $1,975.31

#[test]
declaration scope OracleFiftyVehicleRegistrationCase4:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase4:
  definition result.taxable_base equals $12,345.67
  definition result.epigraph equals 5
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase5:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase5:
  definition result.taxable_base equals $12,345.67
  definition result.epigraph equals 8
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase6:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase6:
  definition result.taxable_base equals $12,345.67
  definition result.epigraph equals 9
  assertion result.tax_amount = $1,975.31

#[test]
declaration scope OracleFiftyVehicleRegistrationCase7:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase7:
  definition result.taxable_base equals $12,345.67
  definition result.epigraph equals 10
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase8:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase8:
  definition result.taxable_base equals $0.00
  definition result.epigraph equals 4
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase9:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase9:
  definition result.taxable_base equals $0.01
  definition result.epigraph equals 4
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase10:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase10:
  definition result.taxable_base equals $0.02
  definition result.epigraph equals 4
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase11:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase11:
  definition result.taxable_base equals $0.03
  definition result.epigraph equals 4
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleRegistrationCase12:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase12:
  definition result.taxable_base equals $0.04
  definition result.epigraph equals 4
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyVehicleRegistrationCase13:
  result scope Fifty_vehicleregistration.FiftyVehicleRegistration

scope OracleFiftyVehicleRegistrationCase13:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 4
  assertion result.tax_amount = $16.00

```
