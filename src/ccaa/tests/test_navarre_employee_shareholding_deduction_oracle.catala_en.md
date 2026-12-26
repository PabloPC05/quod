> Using Navarre_employee_shareholding_deduction

# Oracle ciego — W2-NA-32

Valores calculados desde el art. 62.11 del texto fijado. El tipo es 15 % (20 % para mujer); topes anuales 1.500/2.000 euros y acumulados 6.000/8.000 euros. Requisitos: tres de los cinco años, mantenimiento cinco años, participación familiar no superior al 20 %, entidad no patrimonial y acciones no cotizadas.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Eligible_Man_15_Percent:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Eligible_Man_15_Percent:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $1,500.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Eligible_Woman_20_Percent_Annual_Cap:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Eligible_Woman_20_Percent_Annual_Cap:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals true
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $2,000.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Negative_Acquisition:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Negative_Acquisition:
  definition result.acquisition_amount equals -$100.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $0.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Negative_Prior_Deduction:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Negative_Prior_Deduction:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals -$1.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $1,500.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Accumulated_Cap_6000:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Accumulated_Cap_6000:
  definition result.acquisition_amount equals $20,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $5,000.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $1,000.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Prior_Transmission_Increase_Only:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Prior_Transmission_Increase_Only:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals true
  definition result.participation_increase_amount equals $4,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $600.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Insufficient_Work_History:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Insufficient_Work_History:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 2
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $0.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Participation_Over_20:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Participation_Over_20:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.2001
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $0.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Listed_Shares:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Listed_Shares:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals true
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $0.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Patrimonial_Entity:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Patrimonial_Entity:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 5
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals true
  assertion result.employee_shareholding_deduction = $0.00
  assertion result.employee_shareholding_carryforward = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA32_Maintenance_Too_Short:
  output result scope Navarre_employee_shareholding_deduction.NavarreEmployeeShareholdingDeduction
scope Test_Oracle_Navarre_W2NA32_Maintenance_Too_Short:
  definition result.acquisition_amount equals $10,000.00
  definition result.is_woman equals false
  definition result.prior_transmission_within_five_years equals false
  definition result.participation_increase_amount equals $10,000.00
  definition result.previously_applied_deduction equals $0.00
  definition result.worked_in_company_years equals 3
  definition result.maintenance_years equals 4
  definition result.family_participation_percentage equals 0.20
  definition result.shares_are_listed equals false
  definition result.entity_is_patrimonial equals false
  assertion result.employee_shareholding_deduction = $0.00
  assertion result.employee_shareholding_carryforward = $0.00
```
