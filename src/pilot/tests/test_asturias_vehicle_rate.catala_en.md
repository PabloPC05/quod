> Using Asturias_vehicle_rate

# Pruebas de CCAA_ASTURIAS:2026:art-50

```catala
#[test]
declaration scope Test_AsturiasVehicleRate_1:
  output result scope Asturias_vehicle_rate.AsturiasVehicleRate

scope Test_AsturiasVehicleRate_1:
  definition result.heading equals 1
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasVehicleRate_2:
  output result scope Asturias_vehicle_rate.AsturiasVehicleRate

scope Test_AsturiasVehicleRate_2:
  definition result.heading equals 3
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasVehicleRate_3:
  output result scope Asturias_vehicle_rate.AsturiasVehicleRate

scope Test_AsturiasVehicleRate_3:
  definition result.heading equals 4
  assertion result.applicable = true
  assertion result.applicable_rate = 0.16

#[test]
declaration scope Test_AsturiasVehicleRate_4:
  output result scope Asturias_vehicle_rate.AsturiasVehicleRate

scope Test_AsturiasVehicleRate_4:
  definition result.heading equals 5
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasVehicleRate_5:
  output result scope Asturias_vehicle_rate.AsturiasVehicleRate

scope Test_AsturiasVehicleRate_5:
  definition result.heading equals 8
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_AsturiasVehicleRate_6:
  output result scope Asturias_vehicle_rate.AsturiasVehicleRate

scope Test_AsturiasVehicleRate_6:
  definition result.heading equals 9
  assertion result.applicable = true
  assertion result.applicable_rate = 0.16
```
