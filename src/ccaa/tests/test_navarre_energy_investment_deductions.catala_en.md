> Using Navarre_energy_investment_deductions

# Tests de frontera — W2-NA-33

Los casos de umbral prueban `$0.00`, `u-0.01`, `u` y `u+0.01` para cada magnitud congelada.

```catala
#[test]
declaration scope Test_W2NA33_Coder_01_Renewable_Ordinary_Rate:
  output result scope Navarre_energy_investment_deductions.NavarreRenewableEnergyDeduction
scope Test_W2NA33_Coder_01_Renewable_Ordinary_Rate:
  definition result.investment_amount equals $1,000.00
  definition result.installation_for_self_consumption equals true
  definition result.grid_isolated_installation equals false
  definition result.mandatory_by_building_code equals false
  definition result.investment_above_mandatory_minimum equals $0.00
  definition result.renewable_share_of_heat_pump equals 1.00
  definition result.no_greenhouse_gas_emissions equals false
  definition result.storage_capacity_kwh equals 0.00
  definition result.microgrid_with_two_renewable_sources equals false
  definition result.shared_self_consumption_or_energy_community equals false
  definition result.owners_community_investment equals false
  definition result.connected_to_hydraulic_heating_system equals false
  definition result.renewable_hydrogen_use_percentage equals 0%
  assertion result.renewable_energy_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_02_Renewable_Capped_At_Thirty_Percent:
  output result scope Navarre_energy_investment_deductions.NavarreRenewableEnergyDeduction
scope Test_W2NA33_Coder_02_Renewable_Capped_At_Thirty_Percent:
  definition result.investment_amount equals $1,234.57
  definition result.installation_for_self_consumption equals true
  definition result.grid_isolated_installation equals false
  definition result.mandatory_by_building_code equals false
  definition result.investment_above_mandatory_minimum equals $0.00
  definition result.renewable_share_of_heat_pump equals 1.00
  definition result.no_greenhouse_gas_emissions equals true
  definition result.storage_capacity_kwh equals 2.01
  definition result.microgrid_with_two_renewable_sources equals false
  definition result.shared_self_consumption_or_energy_community equals false
  definition result.owners_community_investment equals false
  definition result.connected_to_hydraulic_heating_system equals false
  definition result.renewable_hydrogen_use_percentage equals 0%
  assertion result.renewable_energy_deduction = $370.37
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_03_Renewable_Mandatory_Installation_Only_Excess:
  output result scope Navarre_energy_investment_deductions.NavarreRenewableEnergyDeduction
scope Test_W2NA33_Coder_03_Renewable_Mandatory_Installation_Only_Excess:
  definition result.investment_amount equals $10,000.00
  definition result.installation_for_self_consumption equals true
  definition result.grid_isolated_installation equals false
  definition result.mandatory_by_building_code equals true
  definition result.investment_above_mandatory_minimum equals $2,000.00
  definition result.renewable_share_of_heat_pump equals 1.00
  definition result.no_greenhouse_gas_emissions equals false
  definition result.storage_capacity_kwh equals 0.00
  definition result.microgrid_with_two_renewable_sources equals false
  definition result.shared_self_consumption_or_energy_community equals false
  definition result.owners_community_investment equals false
  definition result.connected_to_hydraulic_heating_system equals false
  definition result.renewable_hydrogen_use_percentage equals 0%
  assertion result.renewable_energy_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_04_Income_30000_Boundary_0:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_04_Income_30000_Boundary_0:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_05_Income_30000_Boundary_1:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_05_Income_30000_Boundary_1:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $29,999.99
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_06_Income_30000_Boundary_2:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_06_Income_30000_Boundary_2:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $30,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_07_Income_30000_Boundary_3:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_07_Income_30000_Boundary_3:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $30,000.01
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_08_Income_60000_Boundary_0:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_08_Income_60000_Boundary_0:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $0.00
  definition result.family_unit equals true
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_09_Income_60000_Boundary_1:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_09_Income_60000_Boundary_1:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $59,999.99
  definition result.family_unit equals true
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_10_Income_60000_Boundary_2:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_10_Income_60000_Boundary_2:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $60,000.00
  definition result.family_unit equals true
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $350.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_11_Income_60000_Boundary_3:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_11_Income_60000_Boundary_3:
  definition result.vehicle_price equals $1,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $60,000.01
  definition result.family_unit equals true
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_12_VehicleCap_PassengerCarM1_0:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_12_VehicleCap_PassengerCarM1_0:
  definition result.vehicle_price equals $0.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_13_VehicleCap_PassengerCarM1_1:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_13_VehicleCap_PassengerCarM1_1:
  definition result.vehicle_price equals $34,999.99
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $10,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_14_VehicleCap_PassengerCarM1_2:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_14_VehicleCap_PassengerCarM1_2:
  definition result.vehicle_price equals $35,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $10,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_15_VehicleCap_PassengerCarM1_3:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_15_VehicleCap_PassengerCarM1_3:
  definition result.vehicle_price equals $35,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $10,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_16_VehicleCap_MopedL1e_0:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_16_VehicleCap_MopedL1e_0:
  definition result.vehicle_price equals $0.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MopedL1e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_17_VehicleCap_MopedL1e_1:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_17_VehicleCap_MopedL1e_1:
  definition result.vehicle_price equals $4,999.99
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MopedL1e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_18_VehicleCap_MopedL1e_2:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_18_VehicleCap_MopedL1e_2:
  definition result.vehicle_price equals $5,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MopedL1e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_19_VehicleCap_MopedL1e_3:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_19_VehicleCap_MopedL1e_3:
  definition result.vehicle_price equals $5,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MopedL1e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_20_VehicleCap_MotorcycleL3eL4eL5e_0:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_20_VehicleCap_MotorcycleL3eL4eL5e_0:
  definition result.vehicle_price equals $0.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MotorcycleL3eL4eL5e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_21_VehicleCap_MotorcycleL3eL4eL5e_1:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_21_VehicleCap_MotorcycleL3eL4eL5e_1:
  definition result.vehicle_price equals $9,999.99
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MotorcycleL3eL4eL5e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_22_VehicleCap_MotorcycleL3eL4eL5e_2:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_22_VehicleCap_MotorcycleL3eL4eL5e_2:
  definition result.vehicle_price equals $10,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MotorcycleL3eL4eL5e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_23_VehicleCap_MotorcycleL3eL4eL5e_3:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_23_VehicleCap_MotorcycleL3eL4eL5e_3:
  definition result.vehicle_price equals $10,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals MotorcycleL3eL4eL5e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_24_VehicleCap_LightQuadricycleL6e_0:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_24_VehicleCap_LightQuadricycleL6e_0:
  definition result.vehicle_price equals $0.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals LightQuadricycleL6e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_25_VehicleCap_LightQuadricycleL6e_1:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_25_VehicleCap_LightQuadricycleL6e_1:
  definition result.vehicle_price equals $14,999.99
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals LightQuadricycleL6e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_26_VehicleCap_LightQuadricycleL6e_2:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_26_VehicleCap_LightQuadricycleL6e_2:
  definition result.vehicle_price equals $15,000.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals LightQuadricycleL6e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_27_VehicleCap_LightQuadricycleL6e_3:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_27_VehicleCap_LightQuadricycleL6e_3:
  definition result.vehicle_price equals $15,000.01
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals LightQuadricycleL6e
  definition result.taxpayer_income_including_exempt equals $100,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals $0.00
  assertion result.electric_vehicle_deduction = $4,500.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_28_ChargingCap_5000_0:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_28_ChargingCap_5000_0:
  definition result.charging_investment_amount equals $0.00
  definition result.charging_power_kw equals 5.00
  assertion result.charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_29_ChargingCap_5000_1:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_29_ChargingCap_5000_1:
  definition result.charging_investment_amount equals $4,999.99
  definition result.charging_power_kw equals 5.00
  assertion result.charging_point_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_30_ChargingCap_5000_2:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_30_ChargingCap_5000_2:
  definition result.charging_investment_amount equals $5,000.00
  definition result.charging_power_kw equals 5.00
  assertion result.charging_point_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_31_ChargingCap_5000_3:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_31_ChargingCap_5000_3:
  definition result.charging_investment_amount equals $5,000.01
  definition result.charging_power_kw equals 5.00
  assertion result.charging_point_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_32_ChargingCap_25000_0:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_32_ChargingCap_25000_0:
  definition result.charging_investment_amount equals $0.00
  definition result.charging_power_kw equals 30.00
  assertion result.charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_33_ChargingCap_25000_1:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_33_ChargingCap_25000_1:
  definition result.charging_investment_amount equals $24,999.99
  definition result.charging_power_kw equals 30.00
  assertion result.charging_point_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_34_ChargingCap_25000_2:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_34_ChargingCap_25000_2:
  definition result.charging_investment_amount equals $25,000.00
  definition result.charging_power_kw equals 30.00
  assertion result.charging_point_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_35_ChargingCap_25000_3:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_35_ChargingCap_25000_3:
  definition result.charging_investment_amount equals $25,000.01
  definition result.charging_power_kw equals 30.00
  assertion result.charging_point_deduction = $5,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_36_ChargingCap_200000_0:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_36_ChargingCap_200000_0:
  definition result.charging_investment_amount equals $0.00
  definition result.charging_power_kw equals 60.00
  assertion result.charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_37_ChargingCap_200000_1:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_37_ChargingCap_200000_1:
  definition result.charging_investment_amount equals $199,999.99
  definition result.charging_power_kw equals 60.00
  assertion result.charging_point_deduction = $40,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_38_ChargingCap_200000_2:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_38_ChargingCap_200000_2:
  definition result.charging_investment_amount equals $200,000.00
  definition result.charging_power_kw equals 60.00
  assertion result.charging_point_deduction = $40,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_39_ChargingCap_200000_3:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_39_ChargingCap_200000_3:
  definition result.charging_investment_amount equals $200,000.01
  definition result.charging_power_kw equals 60.00
  assertion result.charging_point_deduction = $40,000.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_40_ChargingRate_7_40_kW:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_40_ChargingRate_7_40_kW:
  definition result.charging_investment_amount equals $1,000.00
  definition result.charging_power_kw equals 7.40
  assertion result.charging_point_deduction = $170.00
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_41_Negative_Money_Edge_Vehicle:
  output result scope Navarre_energy_investment_deductions.NavarreElectricVehicleDeduction
scope Test_W2NA33_Coder_41_Negative_Money_Edge_Vehicle:
  definition result.vehicle_price equals -$1.00
  definition result.electric_vehicle equals true
  definition result.plug_in_hybrid_vehicle equals false
  definition result.vehicle_category equals PassengerCarM1
  definition result.taxpayer_income_including_exempt equals $30,000.00
  definition result.family_unit equals false
  definition result.insurance_indemnity_received equals -$1.00
  assertion result.electric_vehicle_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2NA33_Coder_42_Negative_Money_Edge_Charging:
  output result scope Navarre_energy_investment_deductions.NavarreChargingPointDeduction
scope Test_W2NA33_Coder_42_Negative_Money_Edge_Charging:
  definition result.charging_investment_amount equals -$1.00
  definition result.charging_power_kw equals 5.00
  assertion result.charging_point_deduction > -$0.01
```
