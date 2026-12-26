> Using Navarre_income_individualization

# Tests de frontera — W2-NA-13. Individualización de rendimientos y variaciones patrimoniales (arts. 19, 23 y 46)

Las participaciones cero cubren `zero_divisor`; los importes negativos cubren `negative_money`. Los valores prorrateados conservan `decimal` hasta el único redondeo a `money`.

```catala
#[test]
declaration scope Test_W2NA13_Trabajo_Titular:
  output result scope Navarre_income_individualization.NavarreEmploymentIndividualization

scope Test_W2NA13_Trabajo_Titular:
  definition result.employment_income_amount equals $1,200.00
  definition result.benefit_holder_is_taxpayer equals true
  assertion result.individual_employment_income = $1,200.00
```

```catala
#[test]
declaration scope Test_W2NA13_Trabajo_No_Titular:
  output result scope Navarre_income_individualization.NavarreEmploymentIndividualization

scope Test_W2NA13_Trabajo_No_Titular:
  definition result.employment_income_amount equals $1,200.00
  definition result.benefit_holder_is_taxpayer equals false
  assertion result.individual_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_W2NA13_Capital_Mitad:
  output result scope Navarre_income_individualization.NavarreCapitalIndividualization

scope Test_W2NA13_Capital_Mitad:
  definition result.capital_income_amount equals $100.01
  definition result.ownership_share equals 0.5
  assertion result.individual_capital_income = $50.01
```

```catala
#[test]
declaration scope Test_W2NA13_Capital_Cero:
  output result scope Navarre_income_individualization.NavarreCapitalIndividualization

scope Test_W2NA13_Capital_Cero:
  definition result.capital_income_amount equals $100.00
  definition result.ownership_share equals 0.0
  assertion result.individual_capital_income = $0.00
```

```catala
#[test]
declaration scope Test_W2NA13_Capital_Negativo:
  output result scope Navarre_income_individualization.NavarreCapitalIndividualization

scope Test_W2NA13_Capital_Negativo:
  definition result.capital_income_amount equals -$100.00
  definition result.ownership_share equals 1.0
  assertion result.individual_capital_income = -$100.00
```

```catala
#[test]
declaration scope Test_W2NA13_Patrimonio_Mitad:
  output result scope Navarre_income_individualization.NavarrePatrimonialIndividualization

scope Test_W2NA13_Patrimonio_Mitad:
  definition result.capital_variation_amount equals $100.01
  definition result.taxpayer_ownership_share equals 0.5
  definition result.unjustified_increase_amount equals $20.00
  assertion result.individual_capital_variation = $70.01
```

```catala
#[test]
declaration scope Test_W2NA13_Patrimonio_Cero:
  output result scope Navarre_income_individualization.NavarrePatrimonialIndividualization

scope Test_W2NA13_Patrimonio_Cero:
  definition result.capital_variation_amount equals $100.00
  definition result.taxpayer_ownership_share equals 0.0
  definition result.unjustified_increase_amount equals $20.00
  assertion result.individual_capital_variation = $20.00
```

```catala
#[test]
declaration scope Test_W2NA13_Patrimonio_Negativo:
  output result scope Navarre_income_individualization.NavarrePatrimonialIndividualization

scope Test_W2NA13_Patrimonio_Negativo:
  definition result.capital_variation_amount equals -$100.00
  definition result.taxpayer_ownership_share equals 1.0
  definition result.unjustified_increase_amount equals $0.00
  assertion result.individual_capital_variation = -$100.00
```
