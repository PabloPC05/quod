> Using Navarre_deductions_limits

# Tests de frontera — W2-NA-37

El límite de bases aplica el 25 por ciento de la base liquidable y publica la participación común para que el llamador aplique ese coeficiente a cada base. La prueba negativa asegura que entradas monetarias negativas no aumentan el límite ni reducen deducciones positivas.

```catala
#[test]
declaration scope Test_W2NA37_Bases_Dentro_Limite:
  output result scope Navarre_deductions_limits.NavarreDeductionBasesCap
scope Test_W2NA37_Bases_Dentro_Limite:
  definition result.general_taxable_base equals $200,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.donation_basis equals $5,000.00
  definition result.union_dues_basis equals $5,000.00
  definition result.political_party_basis equals $5,000.00
  definition result.renewable_energy_basis equals $10,000.00
  definition result.electric_vehicle_basis equals $10,000.00
  definition result.charging_point_basis equals $5,000.00
  assertion result.deduction_bases_cap = $40,000.00
  assertion result.applied_share_of_deduction_bases = 1.0
```

```catala
#[test]
declaration scope Test_W2NA37_Bases_Superan_Limite:
  output result scope Navarre_deductions_limits.NavarreDeductionBasesCap
scope Test_W2NA37_Bases_Superan_Limite:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.donation_basis equals $5,000.00
  definition result.union_dues_basis equals $5,000.00
  definition result.political_party_basis equals $5,000.00
  definition result.renewable_energy_basis equals $10,000.00
  definition result.electric_vehicle_basis equals $10,000.00
  definition result.charging_point_basis equals $5,000.00
  assertion result.deduction_bases_cap = $10,000.00
  assertion result.applied_share_of_deduction_bases = 0.25
```

```catala
#[test]
declaration scope Test_W2NA37_Base_Cero:
  output result scope Navarre_deductions_limits.NavarreDeductionBasesCap
scope Test_W2NA37_Base_Cero:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.donation_basis equals $0.00
  definition result.union_dues_basis equals $0.00
  definition result.political_party_basis equals $0.00
  definition result.renewable_energy_basis equals $0.00
  definition result.electric_vehicle_basis equals $0.00
  definition result.charging_point_basis equals $0.00
  assertion result.deduction_bases_cap = $0.00
  assertion result.applied_share_of_deduction_bases = 0.0
```

```catala
#[test]
declaration scope Test_W2NA37_Bases_Negativas:
  output result scope Navarre_deductions_limits.NavarreDeductionBasesCap
scope Test_W2NA37_Bases_Negativas:
  definition result.general_taxable_base equals -$1.00
  definition result.savings_taxable_base equals $0.00
  definition result.donation_basis equals -$1.00
  definition result.union_dues_basis equals -$1.00
  definition result.political_party_basis equals -$1.00
  definition result.renewable_energy_basis equals -$1.00
  definition result.electric_vehicle_basis equals -$1.00
  definition result.charging_point_basis equals -$1.00
  assertion result.deduction_bases_cap = $0.00
  assertion result.applied_share_of_deduction_bases = 0.0
```

```catala
#[test]
declaration scope Test_W2NA37_Sin_Deducciones:
  output result scope Navarre_deductions_limits.NavarreDeductionsAgainstGrossTax
scope Test_W2NA37_Sin_Deducciones:
  definition result.housing_lease_deduction equals $0.00
  definition result.work_deduction equals $0.00
  definition result.business_activity_deduction equals $0.00
  definition result.union_dues_deduction equals $0.00
  definition result.political_party_deduction equals $0.00
  definition result.personal_minimum_deduction equals $0.00
  definition result.family_minimum_deduction equals $0.00
  definition result.care_deduction equals $0.00
  definition result.employee_shareholding_deduction equals $0.00
  definition result.renewable_energy_deduction equals $0.00
  definition result.electric_vehicle_deduction equals $0.00
  definition result.charging_point_deduction equals $0.00
  definition result.energy_efficiency_deduction equals $0.00
  definition result.primary_residence_investment_deduction equals $0.00
  definition result.assisted_relative_deduction equals $0.00
  assertion result.total_deductions = $0.00
```

```catala
#[test]
declaration scope Test_W2NA37_Suma_Deducciones:
  output result scope Navarre_deductions_limits.NavarreDeductionsAgainstGrossTax
scope Test_W2NA37_Suma_Deducciones:
  definition result.housing_lease_deduction equals $100.00
  definition result.work_deduction equals $200.00
  definition result.business_activity_deduction equals $0.00
  definition result.union_dues_deduction equals $0.00
  definition result.political_party_deduction equals $0.00
  definition result.personal_minimum_deduction equals $0.00
  definition result.family_minimum_deduction equals $0.00
  definition result.care_deduction equals $0.00
  definition result.employee_shareholding_deduction equals $0.00
  definition result.renewable_energy_deduction equals $0.00
  definition result.electric_vehicle_deduction equals $0.00
  definition result.charging_point_deduction equals $0.00
  definition result.energy_efficiency_deduction equals $0.00
  definition result.primary_residence_investment_deduction equals $0.00
  definition result.assisted_relative_deduction equals $550.00
  assertion result.total_deductions = $850.00
```

```catala
#[test]
declaration scope Test_W2NA37_Deducciones_Negativas:
  output result scope Navarre_deductions_limits.NavarreDeductionsAgainstGrossTax
scope Test_W2NA37_Deducciones_Negativas:
  definition result.housing_lease_deduction equals -$1.00
  definition result.work_deduction equals -$1.00
  definition result.business_activity_deduction equals -$1.00
  definition result.union_dues_deduction equals -$1.00
  definition result.political_party_deduction equals -$1.00
  definition result.personal_minimum_deduction equals -$1.00
  definition result.family_minimum_deduction equals -$1.00
  definition result.care_deduction equals -$1.00
  definition result.employee_shareholding_deduction equals -$1.00
  definition result.renewable_energy_deduction equals -$1.00
  definition result.electric_vehicle_deduction equals -$1.00
  definition result.charging_point_deduction equals -$1.00
  definition result.energy_efficiency_deduction equals -$1.00
  definition result.primary_residence_investment_deduction equals -$1.00
  definition result.assisted_relative_deduction equals -$1.00
  assertion result.total_deductions = $0.00
```
