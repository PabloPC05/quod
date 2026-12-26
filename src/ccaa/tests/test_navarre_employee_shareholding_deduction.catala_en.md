> Using Navarre_employee_shareholding_deduction

# Tests de frontera — W2-NA-32

```catala
#[test]
declaration scope Test_W2NA32_Coder_Male_Annual_And_Accumulated_Caps:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_Male_Annual_And_Accumulated_Caps:
  definition result.acquisition_amount equals $30,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 20%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $1,500.00
  assertion result.employee_shareholding_carryforward = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_Woman_Rate_Replaces_Male_Rate_And_Caps:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_Woman_Rate_Replaces_Male_Rate_And_Caps:
  definition result.acquisition_amount equals $50,000.00
  definition result.is_woman equals true
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 20%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $2,000.00
  assertion result.employee_shareholding_carryforward = $6,000.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_Previous_Transfer_Uses_Only_Increase:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_Previous_Transfer_Uses_Only_Increase:
  definition result.acquisition_amount equals $20,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals true
  definition result.participation_increase_amount equals $4,000.00
  definition result.previously_applied_deduction equals $1,000.00
  definition result.worked_in_company_years equals 4
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 10%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $600.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_Requirements_Fail:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_Requirements_Fail:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 2
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 20.01%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $0.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_Negative_Money_Edge:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_Negative_Money_Edge:
  definition result.acquisition_amount equals -$1.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals -$1.00
  definition result.previously_applied_deduction equals -$1.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction > -$0.01
  assertion result.employee_shareholding_carryforward > -$0.01
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_07_Accumulated_Cap_6000_0:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_07_Accumulated_Cap_6000_0:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals false
  definition result.previously_applied_deduction equals $0.00
  assertion result.employee_shareholding_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_08_Accumulated_Cap_6000_1:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_08_Accumulated_Cap_6000_1:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals false
  definition result.previously_applied_deduction equals $5,999.99
  assertion result.employee_shareholding_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_09_Accumulated_Cap_6000_2:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_09_Accumulated_Cap_6000_2:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals false
  definition result.previously_applied_deduction equals $6,000.00
  assertion result.employee_shareholding_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_10_Accumulated_Cap_6000_3:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_10_Accumulated_Cap_6000_3:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals false
  definition result.previously_applied_deduction equals $6,000.01
  assertion result.employee_shareholding_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_11_Accumulated_Cap_8000_0:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_11_Accumulated_Cap_8000_0:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals true
  definition result.previously_applied_deduction equals $0.00
  assertion result.employee_shareholding_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_12_Accumulated_Cap_8000_1:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_12_Accumulated_Cap_8000_1:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals true
  definition result.previously_applied_deduction equals $7,999.99
  assertion result.employee_shareholding_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_13_Accumulated_Cap_8000_2:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_13_Accumulated_Cap_8000_2:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals true
  definition result.previously_applied_deduction equals $8,000.00
  assertion result.employee_shareholding_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA32_Coder_14_Accumulated_Cap_8000_3:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_W2NA32_Coder_14_Accumulated_Cap_8000_3:
  definition result.acquisition_amount equals $50,000.00
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $0.00
  definition result.worked_in_company_years equals 5
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0%
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  definition result.is_woman equals true
  definition result.previously_applied_deduction equals $8,000.01
  assertion result.employee_shareholding_deduction = $0.00
```
