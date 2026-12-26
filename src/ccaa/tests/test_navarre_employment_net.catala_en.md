> Using Navarre_employment_net

# Tests Coder — W2-NA-08

```catala
#[test]
declaration scope Test_W2NA08_Irregular_29999999:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Irregular_29999999:
  # Art. 17.2.a), reducción del 30 por 100 limitada a 300.000 euros.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $299,999.99
  definition result.generation_period_years equals 3.0
  assertion result.employment_income_reduction = $90,000.00
```

```catala
#[test]
declaration scope Test_W2NA08_Irregular_30000000:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Irregular_30000000:
  # Art. 17.2.a), reducción del 30 por 100 limitada a 300.000 euros.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $300,000.00
  definition result.generation_period_years equals 3.0
  assertion result.employment_income_reduction = $90,000.00
```

```catala
#[test]
declaration scope Test_W2NA08_Irregular_30000001:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Irregular_30000001:
  # Art. 17.2.a), reducción del 30 por 100 limitada a 300.000 euros.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $300,000.01
  definition result.generation_period_years equals 3.0
  assertion result.employment_income_reduction = $90,000.00
```

```catala
#[test]
declaration scope Test_W2NA08_Legal_Defence_29999:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Legal_Defence_29999:
  # Art. 18.1.c), límite anual de 300 euros.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $299.99
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $299.99
```

```catala
#[test]
declaration scope Test_W2NA08_Legal_Defence_30000:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Legal_Defence_30000:
  # Art. 18.1.c), límite anual de 300 euros.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $300.00
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $300.00
```

```catala
#[test]
declaration scope Test_W2NA08_Legal_Defence_30001:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Legal_Defence_30001:
  # Art. 18.1.c), límite anual de 300 euros.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $300.01
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $300.00
```

```catala
#[test]
declaration scope Test_W2NA08_Generation_Period_At_Two_Years:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Generation_Period_At_Two_Years:
  # Art. 17.2.a), el período debe ser superior a dos años.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $10,000.00
  definition result.generation_period_years equals 2.0
  assertion result.employment_income_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA08_Generation_Period_Over_Two_Years:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Generation_Period_Over_Two_Years:
  # Art. 17.2.a), período de generación superior a dos años.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $10,000.00
  definition result.generation_period_years equals 2.01
  assertion result.employment_income_reduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2NA08_Zero_Amounts:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Zero_Amounts:
  # Clases negative_money y zero_divisor: las entradas nulas no generan reducción ni gastos.
  definition result.employment_income_gross equals $100,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.net_employment_income = $100,000.00
```

```catala
#[test]
declaration scope Test_W2NA08_Negative_Money:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Negative_Money:
  # Clase negative_money: el signo de las magnitudes de renta y gasto se conserva.
  definition result.employment_income_gross equals -$1.00
  definition result.social_security_contributions equals -$2.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.net_employment_income = $1.00
```

```catala
#[test]
declaration scope Test_W2NA08_Zero_And_One_Cent:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_W2NA08_Zero_And_One_Cent:
  # Frontera inferior monetaria: cero y el primer céntimo de gasto deducible.
  definition result.employment_income_gross equals $1.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.01
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $0.01
```
