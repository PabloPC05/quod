> Using Balears_vehicle_rate

# Pruebas de CCAA_ILLES_BALEARS:2026:art-74

```catala
#[test]
declaration scope Test_BalearsVehicleRate_1:
  output result scope Balears_vehicle_rate.BalearsVehicleRate

scope Test_BalearsVehicleRate_1:
  definition result.heading equals 1
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsVehicleRate_2:
  output result scope Balears_vehicle_rate.BalearsVehicleRate

scope Test_BalearsVehicleRate_2:
  definition result.heading equals 3
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsVehicleRate_3:
  output result scope Balears_vehicle_rate.BalearsVehicleRate

scope Test_BalearsVehicleRate_3:
  definition result.heading equals 4
  assertion result.applicable = true
  assertion result.applicable_rate = 0.16

#[test]
declaration scope Test_BalearsVehicleRate_4:
  output result scope Balears_vehicle_rate.BalearsVehicleRate

scope Test_BalearsVehicleRate_4:
  definition result.heading equals 5
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsVehicleRate_5:
  output result scope Balears_vehicle_rate.BalearsVehicleRate

scope Test_BalearsVehicleRate_5:
  definition result.heading equals 8
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_BalearsVehicleRate_6:
  output result scope Balears_vehicle_rate.BalearsVehicleRate

scope Test_BalearsVehicleRate_6:
  definition result.heading equals 9
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0
```
