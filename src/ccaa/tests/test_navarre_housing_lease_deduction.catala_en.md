> Using Navarre_housing_lease_deduction

# Tests de frontera de W2-NA-27

```catala
#[test]
declaration scope Test_W2NA27_Coder_Income_30000_Under:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Income_30000_Under:
  definition result.rent_paid equals $3,000.00
  definition result.taxpayer_income equals $29,999.99
  definition result.taxpayer_completed_age equals 30
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.rent_over_income_requirement_met = true
  assertion result.housing_lease_deduction = $450.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Income_30000_At:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Income_30000_At:
  definition result.rent_paid equals $3,000.01
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Income_30000_Over:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Income_30000_Over:
  definition result.rent_paid equals $3,000.01
  definition result.taxpayer_income equals $30,000.01
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Negative_Money:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Negative_Money:
  definition result.rent_paid equals -$1.00
  definition result.taxpayer_income equals -$1.00
  definition result.taxpayer_completed_age equals 30
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction > -$0.01
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Rent_Exactly_10_Percent:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Rent_Exactly_10_Percent:
  definition result.rent_paid equals $1,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.taxpayer_completed_age equals 30
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.rent_over_income_requirement_met = false
  assertion result.housing_lease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Rent_Over_10_Percent:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Rent_Over_10_Percent:
  definition result.rent_paid equals $1,000.01
  definition result.taxpayer_income equals $10,000.00
  definition result.taxpayer_completed_age equals 30
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.rent_over_income_requirement_met = true
  assertion result.housing_lease_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Cap_1500_Under:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Cap_1500_Under:
  definition result.rent_paid equals $9,999.99
  definition result.taxpayer_income equals $20,000.00
  definition result.taxpayer_completed_age equals 30
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Cap_1500_At:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Cap_1500_At:
  definition result.rent_paid equals $10,000.00
  definition result.taxpayer_income equals $20,000.00
  definition result.taxpayer_completed_age equals 30
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Cap_1500_Over:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Cap_1500_Over:
  definition result.rent_paid equals $10,000.01
  definition result.taxpayer_income equals $20,000.00
  definition result.taxpayer_completed_age equals 30
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Cap_1600_Under:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Cap_1600_Under:
  definition result.rent_paid equals $7,999.99
  definition result.taxpayer_income equals $20,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Cap_1600_At:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Cap_1600_At:
  definition result.rent_paid equals $8,000.00
  definition result.taxpayer_income equals $20,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2NA27_Coder_Cap_1600_Over:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction

scope Test_W2NA27_Coder_Cap_1600_Over:
  definition result.rent_paid equals $8,000.01
  definition result.taxpayer_income equals $20,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,600.00
```
