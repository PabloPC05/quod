> Using Isd_illes_balears_inheritance_vehicle

# W8-IB-11 · Pruebas del Coder · vehículo

```catala
#[test]
declaration scope Test_W8IB11_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Coder_ZeroBelow:
  definition result.vehicle_value equals -$0.01
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion result.vehicle_reduction = $0.00
  assertion result.vehicle_reduction_exact = 0.00
```

```catala
#[test]
declaration scope Test_W8IB11_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Coder_ZeroAt:
  definition result.vehicle_value equals $0.00
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion result.vehicle_reduction = $0.00
  assertion result.vehicle_reduction_exact = 0.00
```

```catala
#[test]
declaration scope Test_W8IB11_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Coder_ZeroAbove:
  definition result.vehicle_value equals $0.01
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion result.vehicle_reduction = $0.00
  assertion result.vehicle_reduction_exact = 0.0025
```

```catala
#[test]
declaration scope Test_W8IB11_Coder_Eco:
  output result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Coder_Eco:
  definition result.vehicle_value equals $11,000.02
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion result.vehicle_reduction = $2,750.01
  assertion result.vehicle_reduction_exact = 2750.005
```

```catala
#[test]
declaration scope Test_W8IB11_Coder_ZeroEmissions:
  output result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Coder_ZeroEmissions:
  definition result.vehicle_value equals $11,000.02
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals true
  definition result.eco equals false
  assertion result.vehicle_reduction = $5,500.01
  assertion result.vehicle_reduction_exact = 5500.01
```

```catala
#[test]
declaration scope Test_W8IB11_Coder_Unclassified:
  output result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Coder_Unclassified:
  definition result.vehicle_value equals $11,000.02
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals false
  assertion result.vehicle_reduction = $0.00
  assertion result.vehicle_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB11_Coder_OtherRelative:
  output result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Coder_OtherRelative:
  definition result.vehicle_value equals $11,000.02
  definition result.spouse_or_direct_relative equals false
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion result.vehicle_reduction = $0.00
  assertion result.vehicle_reduction_exact = 0.0
```
