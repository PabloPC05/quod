> Using Fifty_lightvehicle

```catala
#[test]
declaration scope Test_FiftyLightVehicle_0:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_0:
  definition result.taxable_base equals $0.00
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3000
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_1:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_1:
  definition result.taxable_base equals $0.01
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3000
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_2:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_2:
  definition result.taxable_base equals $100.50
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3000
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $4.02
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_3:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_3:
  definition result.taxable_base equals $1,234.56
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3000
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $49.38
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_4:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_4:
  definition result.taxable_base equals $100.00
  definition result.used_commercial_vehicle equals false
  definition result.maximum_mass_kg equals 3000
  definition result.qualifying_business equals false
  definition result.business_use equals false
  assertion result.tax_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_5:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_5:
  definition result.taxable_base equals $100.00
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 0
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $4.00
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_6:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_6:
  definition result.taxable_base equals $100.00
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3499
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $4.00
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_7:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_7:
  definition result.taxable_base equals $100.00
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3500
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $4.00
```

```catala
#[test]
declaration scope Test_FiftyLightVehicle_8:
  output result scope Fifty_lightvehicle.FiftyLightVehicle
scope Test_FiftyLightVehicle_8:
  definition result.taxable_base equals $100.00
  definition result.used_commercial_vehicle equals true
  definition result.maximum_mass_kg equals 3501
  definition result.qualifying_business equals true
  definition result.business_use equals true
  assertion result.tax_amount = $0.00
```
