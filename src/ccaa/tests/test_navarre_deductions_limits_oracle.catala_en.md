> Using Navarre_deductions_limits
> Using Fiscal_types

# Tests (Oracle) — W2-NA-37 límites comunes de deducciones

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA37_Bases_Below:
  output result scope Navarre_deductions_limits.NavarreDeductionBasesCap
scope Test_Oracle_Navarre_W2NA37_Bases_Below:
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.donation_basis equals $2,000.00
  definition result.union_dues_basis equals $0.00
  definition result.political_party_basis equals $0.00
  definition result.renewable_energy_basis equals $0.00
  definition result.electric_vehicle_basis equals $0.00
  definition result.charging_point_basis equals $0.00
  assertion result.deduction_bases_cap = $2,000.00
  assertion result.applied_share_of_deduction_bases = 1.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA37_Bases_At:
  output result scope Navarre_deductions_limits.NavarreDeductionBasesCap
scope Test_Oracle_Navarre_W2NA37_Bases_At:
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.donation_basis equals $2,500.00
  definition result.union_dues_basis equals $0.00
  definition result.political_party_basis equals $0.00
  definition result.renewable_energy_basis equals $0.00
  definition result.electric_vehicle_basis equals $0.00
  definition result.charging_point_basis equals $0.00
  assertion result.deduction_bases_cap = $2,500.00
  assertion result.applied_share_of_deduction_bases = 1.0
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA37_Bases_Above:
  output result scope Navarre_deductions_limits.NavarreDeductionBasesCap
scope Test_Oracle_Navarre_W2NA37_Bases_Above:
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.donation_basis equals $5,000.00
  definition result.union_dues_basis equals $0.00
  definition result.political_party_basis equals $0.00
  definition result.renewable_energy_basis equals $0.00
  definition result.electric_vehicle_basis equals $0.00
  definition result.charging_point_basis equals $0.00
  assertion result.deduction_bases_cap = $2,500.00
  assertion result.applied_share_of_deduction_bases = 0.5
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA37_Negative_Money_Total:
  output result scope Navarre_deductions_limits.NavarreDeductionsAgainstGrossTax
scope Test_Oracle_Navarre_W2NA37_Negative_Money_Total:
  definition result.housing_lease_deduction equals -$1.00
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
