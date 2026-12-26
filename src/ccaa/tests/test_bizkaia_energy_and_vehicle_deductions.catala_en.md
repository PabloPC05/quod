> Using Bizkaia_energy_and_vehicle_deductions
> Using Fiscal_types

# Tests de frontera — W2-BI-26

```catala
#[test]
declaration scope Test_BI26_energy_subsidy_after_annual_cap:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction
scope Test_BI26_energy_subsidy_after_annual_cap:
  # Art. 91 quater.3: primero se limita a 20.000 y después se restan 10.000 de subvención.
  definition result.amounts_paid_for_works equals $25,000.00
  definition result.exempt_subsidies equals $10,000.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $1,500.00
```

- 15 %
- 5 %
- 10 %
- 30 %
- $20,000.00
- $10,000.00
- $40,000.00
- $5,000.00

```catala
#[test]
declaration scope Test_BI26_energy_base_133333_26:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_BI26_energy_base_133333_26:
  # Art. 91 quater.3: base máxima anual de 20.000 euros; el porcentaje es 15 %.
  definition result.amounts_paid_for_works equals $19,999.99
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_BI26_energy_base_133333_33:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_BI26_energy_base_133333_33:
  # Art. 91 quater.3: base máxima anual de 20.000 euros; el porcentaje es 15 %.
  definition result.amounts_paid_for_works equals $20,000.00
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_BI26_energy_base_133333_40:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_BI26_energy_base_133333_40:
  # Art. 91 quater.3: base máxima anual de 20.000 euros; el porcentaje es 15 %.
  definition result.amounts_paid_for_works equals $20,000.01
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_BI26_energy_coefficient:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_BI26_energy_coefficient:
  # Art. 91 quater.3: coeficiente de participación aplicado a la cantidad de la comunidad; la subvención resta base.
  definition result.amounts_paid_for_works equals $10,000.00
  definition result.exempt_subsidies equals $1,000.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 0.5
  assertion result.energy_efficiency_deduction = $600.00
```

```catala
#[test]
declaration scope Test_BI26_energy_negative:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction

scope Test_BI26_energy_negative:
  # Clase negative_money: no puede surgir deducción negativa (ADR 003 §4.1).
  definition result.amounts_paid_for_works equals -$1.00
  definition result.exempt_subsidies equals $0.00
  definition result.energy_project_eligible equals true
  definition result.community_participation_coefficient equals 1.0
  assertion result.energy_efficiency_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_true_false:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_true_false:
  # Art. 91 quinquies: 5 % sobre el límite de base de la categoría, con o sin achatarramiento.
  definition result.acquisition_value equals $10,000.00
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $500.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_true_true:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_true_true:
  # Art. 91 quinquies: 10 % sobre el límite de base de la categoría, con o sin achatarramiento.
  definition result.acquisition_value equals $10,000.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_false_false:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_false_false:
  # Art. 91 quinquies: 5 % sobre el límite de base de la categoría, con o sin achatarramiento.
  definition result.acquisition_value equals $40,000.00
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_false_true:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_false_true:
  # Art. 91 quinquies: 10 % sobre el límite de base de la categoría, con o sin achatarramiento.
  definition result.acquisition_value equals $40,000.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $4,000.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_cap:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_cap:
  # Art. 91 quinquies.3: base máxima de 40.000 euros para categorías no motocicleta.
  definition result.acquisition_value equals $40,000.01
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_subsidy:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_subsidy:
  # Las ayudas exentas reducen la base antes de aplicar el 10 %.
  definition result.acquisition_value equals $10,000.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $2,000.00
  assertion result.electric_vehicle_deduction = $800.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_negative:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_negative:
  # Clase negative_money: base y deducción con suelo cero.
  definition result.acquisition_value equals -$1.00
  definition result.vehicle_scrapped equals true
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI26_charge_12:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_BI26_charge_12:
  # Art. 91 sexies: 15 % de la base, tope de 5.000 euros por instalación y resta de ayudas exentas.
  definition result.amounts_paid_per_installation equals []
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI26_charge_13:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_BI26_charge_13:
  # Art. 91 sexies: 15 % de la base, tope de 5.000 euros por instalación y resta de ayudas exentas.
  definition result.amounts_paid_per_installation equals [$1,000.00]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $150.00
```

```catala
#[test]
declaration scope Test_BI26_charge_14:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_BI26_charge_14:
  # Art. 91 sexies: 15 % de la base, tope de 5.000 euros por instalación y resta de ayudas exentas.
  definition result.amounts_paid_per_installation equals [$5,000.01]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $750.00
```

```catala
#[test]
declaration scope Test_BI26_charge_15:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_BI26_charge_15:
  # Art. 91 sexies: 15 % de la base, tope de 5.000 euros por instalación y resta de ayudas exentas.
  definition result.amounts_paid_per_installation equals [$5,000.00; $5,000.00]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_BI26_charge_16:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_BI26_charge_16:
  # Art. 91 sexies: 15 % de la base, tope de 5.000 euros por instalación y resta de ayudas exentas.
  definition result.amounts_paid_per_installation equals [$5,000.00]
  definition result.exempt_subsidies equals $5,000.00
  assertion result.charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI26_charge_negative:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_BI26_charge_negative:
  # Clase negative_money: cantidad fuera de dominio acotada a cero.
  definition result.amounts_paid_per_installation equals [-$1.00]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $0.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_true_9999_99:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_true_9999_99:
  # Art. 91 quinquies: límite de base de motocicleta, u-0,01.
  definition result.acquisition_value equals $9,999.99
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $500.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_true_10000_01:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_true_10000_01:
  # Art. 91 quinquies: límite de base de motocicleta, u+0,01.
  definition result.acquisition_value equals $10,000.01
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals true
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $500.00
```

```catala
#[test]
declaration scope Test_BI26_vehicle_false_39999_99:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaElectricVehicleDeduction

scope Test_BI26_vehicle_false_39999_99:
  # Art. 91 quinquies: límite de base de resto, u-0,01.
  definition result.acquisition_value equals $39,999.99
  definition result.vehicle_scrapped equals false
  definition result.motorcycle_category equals false
  definition result.exempt_subsidies equals $0.00
  assertion result.electric_vehicle_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_BI26_charge_below:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaChargingPointDeduction

scope Test_BI26_charge_below:
  # Art. 91 sexies: u-0,01 euros respecto del límite de 5.000 euros por instalación.
  definition result.amounts_paid_per_installation equals [$4,999.99]
  definition result.exempt_subsidies equals $0.00
  assertion result.charging_point_deduction = $750.00
```

```catala

#[test]
declaration scope Test_BI26_Ineligible_Energy_Project:
  output result scope Bizkaia_energy_and_vehicle_deductions.BizkaiaEnergyEfficiencyDeduction
scope Test_BI26_Ineligible_Energy_Project:
  definition result.amounts_paid_for_works equals $20,000.00
  definition result.exempt_subsidies equals $0.00
  definition result.community_participation_coefficient equals 1.0
  definition result.energy_project_eligible equals false
  assertion result.energy_efficiency_deduction = $0.00
```
