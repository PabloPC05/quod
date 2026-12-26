> Using Navarre_housing_lease_deduction

# Tests (Oracle) — W2-NA-27 Deducción por alquiler de vivienda

Cálculos manuales del art. 62.2 del texto fijado de Navarra: rentas no superiores a 30.000 euros, alquiler estrictamente superior al 10% de las rentas, tipo ordinario del 15% con máximo anual de 1.500 euros y tipo del 20% con máximo de 1.600 euros para los supuestos reforzados. Fuente: `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.


```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Income_Zero:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Income_Zero:
  # Art. 62.2.a): rentas del período no superiores a 30.000 euros.
  definition result.rent_paid equals $0.00
  definition result.taxpayer_income equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
  assertion result.rent_over_income_requirement_met = false
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Income_Below30000:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Income_Below30000:
  # Art. 62.2.a): rentas del período no superiores a 30.000 euros.
  definition result.rent_paid equals $10,000.00
  definition result.taxpayer_income equals $29,999.99
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,500.00
  assertion result.rent_over_income_requirement_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Income_At30000:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Income_At30000:
  # Art. 62.2.a): rentas del período no superiores a 30.000 euros.
  definition result.rent_paid equals $10,000.00
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,500.00
  assertion result.rent_over_income_requirement_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Income_Above30000:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Income_Above30000:
  # Art. 62.2.a): rentas del período no superiores a 30.000 euros.
  definition result.rent_paid equals $10,000.00
  definition result.taxpayer_income equals $30,000.01
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
  assertion result.rent_over_income_requirement_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_RentRatio_Zero:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_RentRatio_Zero:
  # Art. 62.2.b): el alquiler debe exceder, no solo igualar, el 10% de las rentas.
  definition result.rent_paid equals $0.00
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
  assertion result.rent_over_income_requirement_met = false
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_RentRatio_Below10Percent:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_RentRatio_Below10Percent:
  # Art. 62.2.b): el alquiler debe exceder, no solo igualar, el 10% de las rentas.
  definition result.rent_paid equals $2,999.99
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
  assertion result.rent_over_income_requirement_met = false
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_RentRatio_At10Percent:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_RentRatio_At10Percent:
  # Art. 62.2.b): el alquiler debe exceder, no solo igualar, el 10% de las rentas.
  definition result.rent_paid equals $3,000.00
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
  assertion result.rent_over_income_requirement_met = false
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_RentRatio_Above10Percent:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_RentRatio_Above10Percent:
  # Art. 62.2.b): el alquiler debe exceder, no solo igualar, el 10% de las rentas.
  definition result.rent_paid equals $3,000.01
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $450.00
  assertion result.rent_over_income_requirement_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Under30_Zero:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Under30_Zero:
  # Art. 62.2: menor de 30 años, tipo 20% y máximo anual de 1.600 euros.
  definition result.rent_paid equals $0.00
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
  assertion result.rent_over_income_requirement_met = false
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Under30_BelowCap:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Under30_BelowCap:
  # Art. 62.2: menor de 30 años, tipo 20%; 7.999 × 20% = 1.599,80 euros, por debajo del máximo anual de 1.600 euros.
  definition result.rent_paid equals $7,999.00
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,599.80
  assertion result.rent_over_income_requirement_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Under30_AtCap:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Under30_AtCap:
  # Art. 62.2: menor de 30 años, tipo 20% y máximo anual de 1.600 euros.
  definition result.rent_paid equals $8,000.00
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,600.00
  assertion result.rent_over_income_requirement_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_Under30_AboveCap:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_Under30_AboveCap:
  # Art. 62.2: menor de 30 años, tipo 20% y máximo anual de 1.600 euros.
  definition result.rent_paid equals $8,000.01
  definition result.taxpayer_income equals $30,000.00
  definition result.taxpayer_completed_age equals 29
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $1,600.00
  assertion result.rent_over_income_requirement_met = true
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA27_NegativeRent:
  output result scope Navarre_housing_lease_deduction.NavarreHousingLeaseDeduction
scope Test_Oracle_Navarre_W2NA27_NegativeRent:
  # Edge class negative_money.
  definition result.rent_paid equals -$1.00
  definition result.taxpayer_income equals $10,000.00
  definition result.taxpayer_completed_age equals 35
  definition result.single_parent_family_unit equals false
  definition result.both_parents_cohabit_or_shared_custody equals false
  assertion result.housing_lease_deduction = $0.00
  assertion result.rent_over_income_requirement_met = false
```
