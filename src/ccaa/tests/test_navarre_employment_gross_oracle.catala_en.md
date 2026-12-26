> Using Navarre_employment_gross

# Tests (Oracle) — W2-NA-06 Rendimientos íntegros del trabajo

Casos calculados desde los arts. 13 y 14 de la fuente oficial fijada. Se integran las contraprestaciones dinerarias y en especie, las prestaciones públicas y los demás conceptos enumerados en el art. 14; la suma se realiza antes de convertir el resultado a `money`.

```catala
#[test]
declaration scope Test_Navarre_W2NA06_All_Employment_Components:
  output result scope Navarre_employment_gross.NavarreEmploymentGrossIncome

scope Test_Navarre_W2NA06_All_Employment_Components:
  definition result.salary_and_complements equals $1,000.00
  definition result.in_kind_income equals $200.00
  definition result.public_pension_received equals $300.00
  definition result.director_fees equals $100.00
  definition result.scholarship_under_labour_relation equals $50.00
  definition result.alimony_annuity_received equals $25.00
  assertion result.employment_income_gross = $1,675.00

#[test]
declaration scope Test_Navarre_W2NA06_Negative_Money:
  output result scope Navarre_employment_gross.NavarreEmploymentGrossIncome

scope Test_Navarre_W2NA06_Negative_Money:
  definition result.salary_and_complements equals $1,000.00
  definition result.in_kind_income equals $0.00
  definition result.public_pension_received equals -$200.00
  definition result.director_fees equals $0.00
  definition result.scholarship_under_labour_relation equals $0.00
  definition result.alimony_annuity_received equals $0.00
  assertion result.employment_income_gross = $800.00

#[test]
declaration scope Test_Navarre_W2NA06_Zero_Components:
  output result scope Navarre_employment_gross.NavarreEmploymentGrossIncome

scope Test_Navarre_W2NA06_Zero_Components:
  definition result.salary_and_complements equals $0.00
  definition result.in_kind_income equals $0.00
  definition result.public_pension_received equals $0.00
  definition result.director_fees equals $0.00
  definition result.scholarship_under_labour_relation equals $0.00
  definition result.alimony_annuity_received equals $0.00
  assertion result.employment_income_gross = $0.00
```
