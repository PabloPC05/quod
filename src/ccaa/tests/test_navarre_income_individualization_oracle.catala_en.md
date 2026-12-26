> Using Navarre_income_individualization

# Tests (Oracle) — W2-NA-13 Navarra

Oráculo ciego calculado desde el texto fijado y la spec congelada.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Capital_Half:
  output result scope Navarre_income_individualization.NavarreCapitalIndividualization
scope Test_Oracle_Navarre_W2NA13_Capital_Half:
  definition result.capital_income_amount equals $100.00
  definition result.ownership_share equals 0.50
  # Art. 23: atribución por titularidad; la cuota cero no divide.
  assertion result.individual_capital_income = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Patrimonial_Half:
  output result scope Navarre_income_individualization.NavarrePatrimonialIndividualization
scope Test_Oracle_Navarre_W2NA13_Patrimonial_Half:
  definition result.capital_variation_amount equals $100.00
  definition result.taxpayer_ownership_share equals 0.50
  definition result.unjustified_increase_amount equals $0.00
  # Art. 46: atribución patrimonial por titularidad.
  assertion result.individual_capital_variation = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Capital_Negative:
  output result scope Navarre_income_individualization.NavarreCapitalIndividualization
scope Test_Oracle_Navarre_W2NA13_Capital_Negative:
  definition result.capital_income_amount equals -$100.01
  definition result.ownership_share equals 0.50
  # Art. 23: atribución por titularidad; la cuota cero no divide.
  assertion result.individual_capital_income = -$50.01
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Patrimonial_Negative:
  output result scope Navarre_income_individualization.NavarrePatrimonialIndividualization
scope Test_Oracle_Navarre_W2NA13_Patrimonial_Negative:
  definition result.capital_variation_amount equals -$100.01
  definition result.taxpayer_ownership_share equals 0.50
  definition result.unjustified_increase_amount equals $0.00
  # Art. 46: atribución patrimonial por titularidad.
  assertion result.individual_capital_variation = -$50.01
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Capital_ZeroShare:
  output result scope Navarre_income_individualization.NavarreCapitalIndividualization
scope Test_Oracle_Navarre_W2NA13_Capital_ZeroShare:
  definition result.capital_income_amount equals $100.00
  definition result.ownership_share equals 0.00
  # Art. 23: atribución por titularidad; la cuota cero no divide.
  assertion result.individual_capital_income = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Patrimonial_ZeroShare:
  output result scope Navarre_income_individualization.NavarrePatrimonialIndividualization
scope Test_Oracle_Navarre_W2NA13_Patrimonial_ZeroShare:
  definition result.capital_variation_amount equals $100.00
  definition result.taxpayer_ownership_share equals 0.00
  definition result.unjustified_increase_amount equals $0.00
  # Art. 46: atribución patrimonial por titularidad.
  assertion result.individual_capital_variation = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Employment_Holder:
  output result scope Navarre_income_individualization.NavarreEmploymentIndividualization
scope Test_Oracle_Navarre_W2NA13_Employment_Holder:
  definition result.employment_income_amount equals $123.45
  definition result.benefit_holder_is_taxpayer equals true
  # Art. 19 y 14.2.a): derecho propio o prestación reconocida.
  assertion result.individual_employment_income = $123.45
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA13_Employment_NonHolder:
  output result scope Navarre_income_individualization.NavarreEmploymentIndividualization
scope Test_Oracle_Navarre_W2NA13_Employment_NonHolder:
  definition result.employment_income_amount equals -$12.34
  definition result.benefit_holder_is_taxpayer equals false
  # Art. 19 y 14.2.a): derecho propio o prestación reconocida.
  assertion result.individual_employment_income = $0.00
```
