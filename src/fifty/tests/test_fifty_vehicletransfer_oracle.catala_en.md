> Using Fifty_vehicletransfer

```catala
#[test]
declaration scope OracleFiftyVehicleTransferCase1:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase1:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 0.00
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase2:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase2:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 14.99
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase3:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase3:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.00
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase4:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase4:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $987.65

#[test]
declaration scope OracleFiftyVehicleTransferCase5:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase5:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals true
  definition result.length_metres equals 0.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase6:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase6:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals true
  definition result.length_metres equals 7.99
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase7:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase7:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals true
  definition result.length_metres equals 8.00
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase8:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase8:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals true
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $987.65

#[test]
declaration scope OracleFiftyVehicleTransferCase9:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase9:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase10:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase10:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals false
  definition result.fiscal_horsepower equals 0.00
  definition result.recreational_boat equals false
  definition result.length_metres equals 0.00
  definition result.art_or_antique equals true
  assertion result.tax_amount = $987.65

#[test]
declaration scope OracleFiftyVehicleTransferCase11:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase11:
  definition result.taxable_base equals $12,345.67
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.00
  definition result.recreational_boat equals false
  definition result.length_metres equals 0.00
  definition result.art_or_antique equals true
  assertion result.tax_amount = $987.65

#[test]
declaration scope OracleFiftyVehicleTransferCase12:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase12:
  definition result.taxable_base equals $0.00
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase13:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase13:
  definition result.taxable_base equals $0.01
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase14:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase14:
  definition result.taxable_base equals $0.05
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase15:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase15:
  definition result.taxable_base equals $0.06
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyVehicleTransferCase16:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase16:
  definition result.taxable_base equals $0.07
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyVehicleTransferCase17:
  result scope Fifty_vehicletransfer.FiftyVehicleTransfer

scope OracleFiftyVehicleTransferCase17:
  definition result.taxable_base equals $100.00
  definition result.passenger_vehicle equals true
  definition result.fiscal_horsepower equals 15.01
  definition result.recreational_boat equals false
  definition result.length_metres equals 8.01
  definition result.art_or_antique equals false
  assertion result.tax_amount = $8.00

```
