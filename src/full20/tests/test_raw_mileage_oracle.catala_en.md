> Using Raw_mileage

```catala

#[test]
declaration scope Oracle_RawMileage_1:
  output result scope Raw_mileage.RawMileage

scope Oracle_RawMileage_1:
  definition result.service_assignment equals true
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 1
  definition result.distance equals 0.0
  assertion result.covered = true
  assertion result.kilometre_rate = 0.26
  assertion result.allowance = $0.00

#[test]
declaration scope Oracle_RawMileage_2:
  output result scope Raw_mileage.RawMileage

scope Oracle_RawMileage_2:
  definition result.service_assignment equals true
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 1
  definition result.distance equals 3.25
  assertion result.covered = true
  assertion result.kilometre_rate = 0.26
  assertion result.allowance = $0.85

#[test]
declaration scope Oracle_RawMileage_3:
  output result scope Raw_mileage.RawMileage

scope Oracle_RawMileage_3:
  definition result.service_assignment equals true
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 2
  definition result.distance equals 2.5
  assertion result.covered = true
  assertion result.kilometre_rate = 0.106
  assertion result.allowance = $0.27

#[test]
declaration scope Oracle_RawMileage_4:
  output result scope Raw_mileage.RawMileage

scope Oracle_RawMileage_4:
  definition result.service_assignment equals true
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 0
  definition result.distance equals 8.0
  assertion result.covered = false
  assertion result.kilometre_rate = 0.0
  assertion result.allowance = $0.00

#[test]
declaration scope Oracle_RawMileage_5:
  output result scope Raw_mileage.RawMileage

scope Oracle_RawMileage_5:
  definition result.service_assignment equals false
  definition result.private_vehicle equals true
  definition result.vehicle_kind equals 1
  definition result.distance equals 8.0
  assertion result.covered = false
  assertion result.kilometre_rate = 0.0
  assertion result.allowance = $0.00

#[test]
declaration scope Oracle_RawMileage_6:
  output result scope Raw_mileage.RawMileage

scope Oracle_RawMileage_6:
  definition result.service_assignment equals true
  definition result.private_vehicle equals false
  definition result.vehicle_kind equals 2
  definition result.distance equals 9.0
  assertion result.covered = false
  assertion result.kilometre_rate = 0.0
  assertion result.allowance = $0.00
```
