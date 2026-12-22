> Using Fifty_vehicletransfer

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_0:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_0:
  definition result.taxable_base equals $0.00
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_1:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_1:
  definition result.taxable_base equals $0.01
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_2:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_2:
  definition result.taxable_base equals $100.50
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals true
  assertion result.tax_amount = $8.04
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_3:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_3:
  definition result.taxable_base equals $1,234.56
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals true
  assertion result.tax_amount = $98.76
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_4:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_4:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals false
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_5:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_5:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 0.00
  definition result.recreational_boat equals false
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_6:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_6:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 14.99
  definition result.recreational_boat equals false
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_7:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_7:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.00
  definition result.recreational_boat equals false
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_8:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_8:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 9.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $8.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_9:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_9:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 0.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_10:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_10:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 7.99
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_11:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_11:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 8.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyVehicleTransfer_12:
  output result scope Fifty_vehicletransfer.FiftyVehicleTransfer
scope Test_FiftyVehicleTransfer_12:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 16.00
  definition result.recreational_boat equals true
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $8.00
```
