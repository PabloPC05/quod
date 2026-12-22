> Using Raw_mileage

```catala
#[test]
declaration scope Check_RawMileage_0:
  output result scope Raw_mileage.RawMileage
scope Check_RawMileage_0:
  definition result.service_assignment equals true
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 0
  definition result.distance equals 11.00000000
  assertion result.covered = false
  assertion result.kilometre_rate = 0.00000000
  assertion result.allowance = $0.00

#[test]
declaration scope Check_RawMileage_1:
  output result scope Raw_mileage.RawMileage
scope Check_RawMileage_1:
  definition result.service_assignment equals true
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 1
  definition result.distance equals 11.00000000
  assertion result.covered = true
  assertion result.kilometre_rate = 0.26000000
  assertion result.allowance = $2.86

#[test]
declaration scope Check_RawMileage_2:
  output result scope Raw_mileage.RawMileage
scope Check_RawMileage_2:
  definition result.service_assignment equals true
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 2
  definition result.distance equals 11.00000000
  assertion result.covered = true
  assertion result.kilometre_rate = 0.10600000
  assertion result.allowance = $1.17

```
