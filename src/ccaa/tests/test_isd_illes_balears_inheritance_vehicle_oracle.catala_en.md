> Using Isd_illes_balears_inheritance_vehicle

# W8-IB-11 · ISD 2026 · Illes Balears · Sucesiones · vehículo

ADR 084 · CCAA_ILLES_BALEARS 32 bis

Para cada vehículo se contrasta el 50 % por cero emisiones o el 25 % por ECO. Se comprueban
por separado los decimales exactos y el redondeo de medio céntimo.

```catala
#[test]
declaration scope Test_W8IB11_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Negative_Oracle:
  definition result.vehicle_value equals -$0.01
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals true
  definition result.eco equals false
  assertion (result.vehicle_reduction = $0.00)
  assertion (result.vehicle_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB11_Zero_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Zero_Oracle:
  definition result.vehicle_value equals $0.00
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals true
  definition result.eco equals false
  assertion (result.vehicle_reduction = $0.00)
  assertion (result.vehicle_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB11_CentZeroEmissions_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_CentZeroEmissions_Oracle:
  definition result.vehicle_value equals $0.01
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals true
  definition result.eco equals false
  assertion (result.vehicle_reduction = $0.01)
  assertion (result.vehicle_reduction_exact = 0.005)

#[test]
declaration scope Test_W8IB11_CentEco_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_CentEco_Oracle:
  definition result.vehicle_value equals $0.01
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion (result.vehicle_reduction = $0.00)
  assertion (result.vehicle_reduction_exact = 0.0025)

#[test]
declaration scope Test_W8IB11_ZeroEmissions_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_ZeroEmissions_Oracle:
  definition result.vehicle_value equals $20,000.03
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals true
  definition result.eco equals false
  assertion (result.vehicle_reduction = $10,000.02)
  assertion (result.vehicle_reduction_exact = 10000.015)

#[test]
declaration scope Test_W8IB11_Eco_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Eco_Oracle:
  definition result.vehicle_value equals $20,000.02
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion (result.vehicle_reduction = $5,000.01)
  assertion (result.vehicle_reduction_exact = 5000.005)

#[test]
declaration scope Test_W8IB11_Unclassified_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_Unclassified_Oracle:
  definition result.vehicle_value equals $20,000.00
  definition result.spouse_or_direct_relative equals true
  definition result.zero_emissions equals false
  definition result.eco equals false
  assertion (result.vehicle_reduction = $0.00)
  assertion (result.vehicle_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB11_OtherRelative_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_OtherRelative_Oracle:
  definition result.vehicle_value equals $20,000.00
  definition result.spouse_or_direct_relative equals false
  definition result.zero_emissions equals true
  definition result.eco equals false
  assertion (result.vehicle_reduction = $0.00)
  assertion (result.vehicle_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB11_OtherRelativeEco_Oracle:
  result scope Isd_illes_balears_inheritance_vehicle.BalearicIslandsIsdInheritanceVehicle

scope Test_W8IB11_OtherRelativeEco_Oracle:
  definition result.vehicle_value equals $20,000.00
  definition result.spouse_or_direct_relative equals false
  definition result.zero_emissions equals false
  definition result.eco equals true
  assertion (result.vehicle_reduction = $0.00)
  assertion (result.vehicle_reduction_exact = 0.0)
```
