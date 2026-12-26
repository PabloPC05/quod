> Using Bizkaia_energy_and_vehicle_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-BI-26 Eficiencia energética, vehículos y puntos de recarga

Valores esperados calculados a mano desde `sources/ccaa/2026/bizkaia/NF-13-2013.md`; no se han obtenido ejecutando la implementación. Los límites de importes se prueban en 0, u−$0.01, u y u+$0.01.

```catala
#[test]
declaration scope Test_W2BI26_Energy_Zero:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_W2BI26_Energy_Zero:
  definition result.amounts_paid_for_works equals $0.00
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_Energy_Below:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_W2BI26_Energy_Below:
  definition result.amounts_paid_for_works equals $19,999.99
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_Energy_At:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_W2BI26_Energy_At:
  definition result.amounts_paid_for_works equals $20,000.00
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_Energy_Above:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_W2BI26_Energy_Above:
  definition result.amounts_paid_for_works equals $20,000.01
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Standard_Zero:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Standard_Zero:
  definition result.acquisition_value equals $0.00
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Standard_Below:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Standard_Below:
  definition result.acquisition_value equals $9,999.99
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Standard_At:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Standard_At:
  definition result.acquisition_value equals $10,000.00
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Standard_Above:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Standard_Above:
  definition result.acquisition_value equals $10,000.01
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Scrapped_Zero:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Scrapped_Zero:
  definition result.acquisition_value equals $0.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Scrapped_Below:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Scrapped_Below:
  definition result.acquisition_value equals $9,999.99
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Scrapped_At:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Scrapped_At:
  definition result.acquisition_value equals $10,000.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_Motorcycle_Scrapped_Above:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Motorcycle_Scrapped_Above:
  definition result.acquisition_value equals $10,000.01
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Standard_Zero:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Standard_Zero:
  definition result.acquisition_value equals $0.00
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Standard_Below:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Standard_Below:
  definition result.acquisition_value equals $39,999.99
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Standard_At:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Standard_At:
  definition result.acquisition_value equals $40,000.00
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Standard_Above:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Standard_Above:
  definition result.acquisition_value equals $40,000.01
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Scrapped_Zero:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Scrapped_Zero:
  definition result.acquisition_value equals $0.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Scrapped_Below:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Scrapped_Below:
  definition result.acquisition_value equals $39,999.99
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Scrapped_At:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Scrapped_At:
  definition result.acquisition_value equals $40,000.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_OtherVehicle_Scrapped_Above:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_OtherVehicle_Scrapped_Above:
  definition result.acquisition_value equals $40,000.01
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_W2BI26_ChargingPoint_Zero:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_W2BI26_ChargingPoint_Zero:
  definition result.amounts_paid_per_installation equals [$0.00]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_ChargingPoint_Below:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_W2BI26_ChargingPoint_Below:
  definition result.amounts_paid_per_installation equals [$4,999.93]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $749.99
```

```catala
#[test]
declaration scope Test_W2BI26_ChargingPoint_At:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_W2BI26_ChargingPoint_At:
  definition result.amounts_paid_per_installation equals [$5,000.00]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI26_ChargingPoint_Above:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_W2BI26_ChargingPoint_Above:
  definition result.amounts_paid_per_installation equals [$5,000.01]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2BI26_Negative_Money:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_W2BI26_Negative_Money:
  definition result.amounts_paid_for_works equals -$100.00
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_Negative_Electric_Vehicle:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_W2BI26_Negative_Electric_Vehicle:
  definition result.acquisition_value equals -$100.00
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI26_Negative_Charging_Point:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_W2BI26_Negative_Charging_Point:
  definition result.amounts_paid_per_installation equals [-$100.00]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $0.00
```

```catala

#[test]
declaration scope Test_BI26_Ineligible_Energy_Project_Oracle:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction
scope Test_BI26_Ineligible_Energy_Project_Oracle:
  definition result.amounts_paid_for_works equals $20,000.00
  definition result.exempt_subsidies equals $0.00
  definition result.community_participation_coefficient equals 1.0
  definition result.energy_project_eligible equals false
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI26_energy_subsidy_after_annual_cap_Oracle:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction
scope Test_BI26_energy_subsidy_after_annual_cap_Oracle:
  # Art. 91 quater.3: primero se limita a 20.000 y después se restan 10.000 de subvención.
  definition result.amounts_paid_for_works equals $25,000.00
  definition result.exempt_subsidies equals $10,000.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $1,500.00
```
