> Using Navarre_capital_income

# Tests Coder — W2-NA-09

```catala
#[test]
declaration scope Test_W2NA09_Gross_Ordinary_And_In_Kind:
  output result scope Navarre_capital_income.NavarreCapitalIncomeGross
scope Test_W2NA09_Gross_Ordinary_And_In_Kind:
  # Arts. 20 y 21: contraprestación de un elemento no afecto y valoración de una retribución en especie.
  definition result.patrimonial_consideration equals $1,000.00
  definition result.assets_affected_to_business_activity equals false
  definition result.income_comes_from_transmission equals false
  definition result.market_price_of_goods_or_services equals $250.00
  assertion result.capital_income_gross = $1,250.00
```

```catala
#[test]
declaration scope Test_W2NA09_Gross_Affected_Asset:
  output result scope Navarre_capital_income.NavarreCapitalIncomeGross
scope Test_W2NA09_Gross_Affected_Asset:
  # Art. 20.1: el elemento afecto a una actividad empresarial o profesional queda fuera.
  definition result.patrimonial_consideration equals $1,000.00
  definition result.assets_affected_to_business_activity equals true
  definition result.income_comes_from_transmission equals false
  definition result.market_price_of_goods_or_services equals $250.00
  assertion result.capital_income_gross = $0.00
```

```catala
#[test]
declaration scope Test_W2NA09_Gross_Transmission:
  output result scope Navarre_capital_income.NavarreCapitalIncomeGross
scope Test_W2NA09_Gross_Transmission:
  # Art. 20.2: la renta derivada de una transmisión no es rendimiento de capital salvo calificación legal especial.
  definition result.patrimonial_consideration equals $1,000.00
  definition result.assets_affected_to_business_activity equals false
  definition result.income_comes_from_transmission equals true
  definition result.market_price_of_goods_or_services equals $250.00
  assertion result.capital_income_gross = $0.00
```

```catala
#[test]
declaration scope Test_W2NA09_Negative_Money:
  output result scope Navarre_capital_income.NavarreCapitalIncomeGross
scope Test_W2NA09_Negative_Money:
  # Clase negative_money: la magnitud de renta conserva su signo.
  definition result.patrimonial_consideration equals -$5.00
  definition result.assets_affected_to_business_activity equals false
  definition result.income_comes_from_transmission equals false
  definition result.market_price_of_goods_or_services equals $0.00
  assertion result.capital_income_gross = -$5.00
```

```catala
#[test]
declaration scope Test_W2NA09_Net_Income:
  output result scope Navarre_capital_income.NavarreCapitalIncomeNet
scope Test_W2NA09_Net_Income:
  # Art. 22: rendimiento neto igual a rendimientos íntegros menos gastos deducibles.
  definition result.capital_income_gross equals $1,000.00
  definition result.deductible_expenses equals $250.00
  assertion result.net_capital_income = $750.00
```

```catala
#[test]
declaration scope Test_W2NA09_Negative_Net_Income:
  output result scope Navarre_capital_income.NavarreCapitalIncomeNet
scope Test_W2NA09_Negative_Net_Income:
  # Art. 22: la diferencia conserva signo negativo y no se eleva a cero.
  definition result.capital_income_gross equals $100.00
  definition result.deductible_expenses equals $250.00
  assertion result.net_capital_income = -$150.00
```
