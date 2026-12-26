> Using Navarre_employment_gross

# Tests (Coder) — W2-NA-06

Se prueba la frontera de cero ($0.00 y $0.01) y la clase negative_money con una suma que conserva el signo.

```catala
#[test]
declaration scope Test_W2NA06_All_Zero:
  output result scope Navarre_employment_gross.NavarreEmploymentGrossIncome
scope Test_W2NA06_All_Zero:
  definition result.salary_and_complements equals $0.00
  definition result.in_kind_income equals $0.00
  definition result.public_pension_received equals $0.00
  definition result.director_fees equals $0.00
  definition result.scholarship_under_labour_relation equals $0.00
  definition result.alimony_annuity_received equals $0.00
  assertion result.employment_income_gross = $0.00

#[test]
declaration scope Test_W2NA06_One_Cent:
  output result scope Navarre_employment_gross.NavarreEmploymentGrossIncome
scope Test_W2NA06_One_Cent:
  definition result.salary_and_complements equals $0.01
  definition result.in_kind_income equals $0.00
  definition result.public_pension_received equals $0.00
  definition result.director_fees equals $0.00
  definition result.scholarship_under_labour_relation equals $0.00
  definition result.alimony_annuity_received equals $0.00
  assertion result.employment_income_gross = $0.01

#[test]
declaration scope Test_W2NA06_Negative_Money:
  output result scope Navarre_employment_gross.NavarreEmploymentGrossIncome
scope Test_W2NA06_Negative_Money:
  definition result.salary_and_complements equals -$100.00
  definition result.in_kind_income equals $20.00
  definition result.public_pension_received equals $0.00
  definition result.director_fees equals $0.00
  definition result.scholarship_under_labour_relation equals $0.00
  definition result.alimony_annuity_received equals $0.00
  assertion result.employment_income_gross = -$80.00

```
