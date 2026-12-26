> Using Navarre_assisted_relative_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-NA-36 deducción por familiar asistido

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Over_IPREM:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Over_IPREM:
  definition result.relative_income equals $10,000.01
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $550.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_At_IPREM:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_At_IPREM:
  definition result.relative_income equals $10,000.00
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Below_IPREM:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Below_IPREM:
  definition result.relative_income equals $9,999.99
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Negative_Income:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Negative_Income:
  definition result.relative_income equals -$1.00
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Not_Assisted:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Not_Assisted:
  definition result.relative_considered_assisted equals false
  definition result.relative_income equals $12,000.00
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Not_Entitled_Degree:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Not_Entitled_Degree:
  definition result.relative_income equals $12,000.00
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_closest_degree_holder equals false
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Incompatible_Minimum:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Incompatible_Minimum:
  definition result.relative_income equals $12,000.00
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals true
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Half_Year:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Half_Year:
  definition result.relative_income equals $12,000.00
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_closest_degree_holder equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 0.5
  assertion result.assisted_relative_deduction = $275.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA36_Spouse_Below_IPREM:
  output result scope Navarre_assisted_relative_deduction.NavarreAssistedRelativeDeduction
scope Test_Oracle_Navarre_W2NA36_Spouse_Below_IPREM:
  definition result.relative_income equals $0.00
  definition result.relative_considered_assisted equals true
  definition result.taxpayer_is_spouse_or_stable_partner equals true
  definition result.taxpayer_is_closest_degree_holder equals false
  definition result.iprem equals $10,000.00
  definition result.other_relative_applies_disability_minimum equals false
  definition result.prorating_share equals 1.0
  assertion result.assisted_relative_deduction = $550.00
```
