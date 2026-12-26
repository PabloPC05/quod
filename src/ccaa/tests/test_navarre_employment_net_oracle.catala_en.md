> Using Navarre_employment_net
> Using Fiscal_types

# Tests Oracle ciegos — W2-NA-08 Navarra: rendimiento neto del trabajo

Resultados calculados desde los arts. 17 y 18 del texto oficial fijado en `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_Irregular300000_Zero:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_Irregular300000_Zero:
  # Art. 17.2.a: solo min($0.00, 300.000,00) se reduce al 30 %; reducción $0.00.
  definition result.employment_income_gross equals $0.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 3.0
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_income_reduction = $0.00
  assertion result.net_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_Irregular300000_Below:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_Irregular300000_Below:
  # Art. 17.2.a: solo min($299,999.99, 300.000,00) se reduce al 30 %; reducción $90,000.00.
  definition result.employment_income_gross equals $299,999.99
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $299,999.99
  definition result.generation_period_years equals 3.0
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_income_reduction = $90,000.00
  assertion result.net_employment_income = $209,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_Irregular300000_Exact:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_Irregular300000_Exact:
  # Art. 17.2.a: solo min($300,000.00, 300.000,00) se reduce al 30 %; reducción $90,000.00.
  definition result.employment_income_gross equals $300,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $300,000.00
  definition result.generation_period_years equals 3.0
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_income_reduction = $90,000.00
  assertion result.net_employment_income = $210,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_Irregular300000_Above:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_Irregular300000_Above:
  # Art. 17.2.a: solo min($300,000.01, 300.000,00) se reduce al 30 %; reducción $90,000.00.
  definition result.employment_income_gross equals $300,000.01
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $300,000.01
  definition result.generation_period_years equals 3.0
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_income_reduction = $90,000.00
  assertion result.net_employment_income = $210,000.01
```

## Artículo 18.1.c — gastos de defensa jurídica, límite anual de 300 €

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Zero:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Zero:
  # Art. 18.1.c: min($0.00, 300,00) = $0.00; rendimiento neto 1.000,00 − gastos deducibles.
  definition result.employment_income_gross equals $1,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_income_reduction = $0.00
  assertion result.net_employment_income = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Below:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Below:
  # Art. 18.1.c: min($299.99, 300,00) = $299.99; rendimiento neto 1.000,00 − gastos deducibles.
  definition result.employment_income_gross equals $1,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $299.99
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $299.99
  assertion result.employment_income_reduction = $0.00
  assertion result.net_employment_income = $700.01
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Exact:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Exact:
  # Art. 18.1.c: min($300.00, 300,00) = $300.00; rendimiento neto 1.000,00 − gastos deducibles.
  definition result.employment_income_gross equals $1,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $300.00
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $300.00
  assertion result.employment_income_reduction = $0.00
  assertion result.net_employment_income = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Above:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_LegalExpense300_Above:
  # Art. 18.1.c: min($300.01, 300,00) = $300.00; rendimiento neto 1.000,00 − gastos deducibles.
  definition result.employment_income_gross equals $1,000.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $300.01
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $300.00
  assertion result.employment_income_reduction = $0.00
  assertion result.net_employment_income = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA08_NegativeGross:
  output result scope Navarre_employment_net.NavarreEmploymentNet
scope Test_Oracle_Navarre_W2NA08_NegativeGross:
  # Art. 17.1: el neto es el íntegro menos gastos; el saldo negativo se conserva.
  definition result.employment_income_gross equals -$100.00
  definition result.social_security_contributions equals $0.00
  definition result.professional_body_fees equals $0.00
  definition result.legal_defence_expenses equals $0.00
  definition result.irregular_employment_income equals $0.00
  definition result.generation_period_years equals 0.0
  assertion result.deductible_employment_expenses = $0.00
  assertion result.employment_income_reduction = $0.00
  assertion result.net_employment_income = -$100.00
```
