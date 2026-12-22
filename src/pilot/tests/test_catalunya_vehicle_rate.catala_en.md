> Using Catalunya_vehicle_rate

# Pruebas de CCAA_CATALUNA:2026:art-661-1

```catala
#[test]
declaration scope Test_CatalunyaVehicleRate_1:
  output result scope Catalunya_vehicle_rate.CatalunyaVehicleRate

scope Test_CatalunyaVehicleRate_1:
  definition result.heading equals 1
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CatalunyaVehicleRate_2:
  output result scope Catalunya_vehicle_rate.CatalunyaVehicleRate

scope Test_CatalunyaVehicleRate_2:
  definition result.heading equals 3
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CatalunyaVehicleRate_3:
  output result scope Catalunya_vehicle_rate.CatalunyaVehicleRate

scope Test_CatalunyaVehicleRate_3:
  definition result.heading equals 4
  assertion result.applicable = true
  assertion result.applicable_rate = 0.16

#[test]
declaration scope Test_CatalunyaVehicleRate_4:
  output result scope Catalunya_vehicle_rate.CatalunyaVehicleRate

scope Test_CatalunyaVehicleRate_4:
  definition result.heading equals 5
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CatalunyaVehicleRate_5:
  output result scope Catalunya_vehicle_rate.CatalunyaVehicleRate

scope Test_CatalunyaVehicleRate_5:
  definition result.heading equals 8
  assertion result.applicable = false
  assertion result.applicable_rate = 0.0

#[test]
declaration scope Test_CatalunyaVehicleRate_6:
  output result scope Catalunya_vehicle_rate.CatalunyaVehicleRate

scope Test_CatalunyaVehicleRate_6:
  definition result.heading equals 9
  assertion result.applicable = true
  assertion result.applicable_rate = 0.16
```
