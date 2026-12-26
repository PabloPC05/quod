> Using Navarre_energy_investment_deductions

# Oracle ciego — W2-NA-33

Casos calculados desde los arts. 62.12, 62.13 y 62.14 del texto oficial fijado. En vehículos se usa eléctrico nuevo y se resta indemnización; las bases máximas y límites de renta se aplican según categoría y unidad familiar. En recarga: base 5.000/25.000/200.000 y tipo 15 %, con incremento de 2 puntos entre 7,4 y 22 kW, y 5 puntos por encima de 22 kW.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Renewable_Base_15:
  output result scope Navarre_energy_investment_deductions.NavarreRenewableEnergyDeduction
scope Test_Oracle_Navarre_W2NA33_Renewable_Base_15:
  definition result.investment_amount equals $1,000.00
  definition result.installation_for_self_consumption equals true
  definition result.grid_isolated_installation equals false
  definition result.mandatory_by_building_code equals false
  definition result.investment_above_mandatory_minimum equals $0.00
  definition result.renewable_share_of_heat_pump equals 1.0
  definition result.no_greenhouse_gas_emissions equals false
  definition result.storage_capacity_kwh equals 0.0
  definition result.microgrid_with_two_renewable_sources equals false
  definition result.shared_self_consumption_or_energy_community equals false
  definition result.owners_community_investment equals false
  definition result.connected_to_hydraulic_heating_system equals false
  definition result.renewable_hydrogen_use_percentage equals 0.0
  assertion result.renewable_energy_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Renewable_Negative_Zero_Floor:
  output result scope Navarre_energy_investment_deductions.NavarreRenewableEnergyDeduction
scope Test_Oracle_Navarre_W2NA33_Renewable_Negative_Zero_Floor:
  definition result.investment_amount equals -$1.00
  definition result.installation_for_self_consumption equals true
  definition result.grid_isolated_installation equals false
  definition result.mandatory_by_building_code equals false
  definition result.investment_above_mandatory_minimum equals $0.00
  definition result.renewable_share_of_heat_pump equals 1.0
  definition result.no_greenhouse_gas_emissions equals false
  definition result.storage_capacity_kwh equals 0.0
  definition result.microgrid_with_two_renewable_sources equals false
  definition result.shared_self_consumption_or_energy_community equals false
  definition result.owners_community_investment equals false
  definition result.connected_to_hydraulic_heating_system equals false
  definition result.renewable_hydrogen_use_percentage equals 0.0
  assertion result.renewable_energy_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Income_29999_99:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Income_29999_99:
  definition result.vehicle_price equals $35,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $29,999.99
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $12,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Income_30000:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Income_30000:
  definition result.vehicle_price equals $35,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $30,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $12,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Income_30000_01:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Income_30000_01:
  definition result.vehicle_price equals $35,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $30,000.01
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $10,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Income_59999_99_Family:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Income_59999_99_Family:
  definition result.vehicle_price equals $35,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $59,999.99
  definition result.family_unit equals true
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $12,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Income_60000_Family:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Income_60000_Family:
  definition result.vehicle_price equals $35,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $60,000.00
  definition result.family_unit equals true
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $12,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Income_60000_01_Family:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Income_60000_01_Family:
  definition result.vehicle_price equals $35,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $60,000.01
  definition result.family_unit equals true
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $10,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Cap_M1_35000:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Cap_M1_35000:
  definition result.vehicle_price equals $35,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $10,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $12,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Cap_L1_5000:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Cap_L1_5000:
  definition result.vehicle_price equals $5,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.MopedL1e
  definition result.taxpayer_income_including_exempt equals $10,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $1,750.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Cap_L3_10000:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Cap_L3_10000:
  definition result.vehicle_price equals $10,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.MotorcycleL3eL4eL5e
  definition result.taxpayer_income_including_exempt equals $10,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $3,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Cap_L6_15000:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_Oracle_Navarre_W2NA33_Cap_L6_15000:
  definition result.vehicle_price equals $15,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals Navarre_energy_investment_deductions.NavarreVehicleCategory.LightQuadricycleL6e
  definition result.taxpayer_income_including_exempt equals $10,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $5,250.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Normal_5000:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_Oracle_Navarre_W2NA33_Normal_5000:
  definition result.charging_investment_amount equals $5,000.01
  definition result.charging_power_kw equals 5.0
  assertion result.charging_point_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_High_25000:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_Oracle_Navarre_W2NA33_High_25000:
  definition result.charging_investment_amount equals $25,000.01
  definition result.charging_power_kw equals 30.0
  assertion result.charging_point_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_High_200000:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_Oracle_Navarre_W2NA33_High_200000:
  definition result.charging_investment_amount equals $200,000.01
  definition result.charging_power_kw equals 60.0
  assertion result.charging_point_deduction = $40,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA33_Negative_Charging:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_Oracle_Navarre_W2NA33_Negative_Charging:
  definition result.charging_investment_amount equals -$1.00
  definition result.charging_power_kw equals 10.0
  assertion result.charging_point_deduction = $0.00
```
