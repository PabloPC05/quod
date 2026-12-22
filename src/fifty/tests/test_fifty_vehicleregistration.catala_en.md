> Using Fifty_vehicleregistration

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_0:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_0:
  definition result.taxable_base equals $0.00
  definition result.epigraph equals 4
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_1:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_1:
  definition result.taxable_base equals $0.01
  definition result.epigraph equals 4
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_2:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_2:
  definition result.taxable_base equals $100.50
  definition result.epigraph equals 4
  assertion result.tax_amount = $16.08
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_3:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_3:
  definition result.taxable_base equals $1,234.56
  definition result.epigraph equals 4
  assertion result.tax_amount = $197.53
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_4:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_4:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 1
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_5:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_5:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 0
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_6:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_6:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 3
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_7:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_7:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 4
  assertion result.tax_amount = $16.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_8:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_8:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 5
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_9:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_9:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 0
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_10:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_10:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 8
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_11:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_11:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 9
  assertion result.tax_amount = $16.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleRegistration_12:
  output result scope Fifty_vehicleregistration.FiftyVehicleRegistration
scope Test_FiftyVehicleRegistration_12:
  definition result.taxable_base equals $100.00
  definition result.epigraph equals 10
  assertion result.tax_amount = $0.00
```
