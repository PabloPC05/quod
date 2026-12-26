> Using Navarre_capital_income
> Using Fiscal_types

# Tests Oracle ciegos — W2-NA-09 Navarra: rendimientos del capital

Resultados calculados desde los arts. 20, 21 y 22 del texto oficial fijado en `sources/ccaa/2026/navarra/BON-n-2008-90013.md`.

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA09_Gross_UnrelatedPropertyIncluded:
  output result scope Navarre_capital_income.NavarreCapitalIncomeGross
scope Test_Oracle_Navarre_W2NA09_Gross_UnrelatedPropertyIncluded:
  # Art. 20 incluye la contraprestación de 1.000,00 €; art. 21 valora la renta en especie por 600,00 € de mercado.
  definition result.patrimonial_consideration equals $1,000.00
  definition result.assets_affected_to_business_activity equals false
  definition result.income_comes_from_transmission equals false
  definition result.market_price_of_goods_or_services equals $600.00
  assertion result.capital_income_gross = $1,600.00
  assertion result.in_kind_capital_income = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA09_Gross_BusinessAffectedExcluded:
  output result scope Navarre_capital_income.NavarreCapitalIncomeGross
scope Test_Oracle_Navarre_W2NA09_Gross_BusinessAffectedExcluded:
  # Art. 20 excluye la contraprestación de 1.000,00 €; art. 21 valora la renta en especie por 600,00 € de mercado.
  definition result.patrimonial_consideration equals $1,000.00
  definition result.assets_affected_to_business_activity equals true
  definition result.income_comes_from_transmission equals false
  definition result.market_price_of_goods_or_services equals $600.00
  assertion result.capital_income_gross = $0.00
  assertion result.in_kind_capital_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA09_Gross_TransmissionExcluded:
  output result scope Navarre_capital_income.NavarreCapitalIncomeGross
scope Test_Oracle_Navarre_W2NA09_Gross_TransmissionExcluded:
  # Art. 20 excluye la contraprestación de 1.000,00 €; art. 21 valora la renta en especie por 600,00 € de mercado.
  definition result.patrimonial_consideration equals $1,000.00
  definition result.assets_affected_to_business_activity equals false
  definition result.income_comes_from_transmission equals true
  definition result.market_price_of_goods_or_services equals $600.00
  assertion result.capital_income_gross = $0.00
  assertion result.in_kind_capital_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA09_Net_NetPositive:
  output result scope Navarre_capital_income.NavarreCapitalIncomeNet
scope Test_Oracle_Navarre_W2NA09_Net_NetPositive:
  # Art. 22: rendimiento íntegro $1,000.00 menos gastos deducibles $300.00 = $700.00; el saldo conserva signo.
  definition result.capital_income_gross equals $1,000.00
  definition result.deductible_expenses equals $300.00
  assertion result.net_capital_income = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA09_Net_NetNegative:
  output result scope Navarre_capital_income.NavarreCapitalIncomeNet
scope Test_Oracle_Navarre_W2NA09_Net_NetNegative:
  # Art. 22: rendimiento íntegro $100.00 menos gastos deducibles $300.00 = -$200.00; el saldo conserva signo.
  definition result.capital_income_gross equals $100.00
  definition result.deductible_expenses equals $300.00
  assertion result.net_capital_income = -$200.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA09_Net_NetZero:
  output result scope Navarre_capital_income.NavarreCapitalIncomeNet
scope Test_Oracle_Navarre_W2NA09_Net_NetZero:
  # Art. 22: rendimiento íntegro $0.00 menos gastos deducibles $0.00 = $0.00; el saldo conserva signo.
  definition result.capital_income_gross equals $0.00
  definition result.deductible_expenses equals $0.00
  assertion result.net_capital_income = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA09_NegativeGross:
  output result scope Navarre_capital_income.NavarreCapitalIncomeNet
scope Test_Oracle_Navarre_W2NA09_NegativeGross:
  # Art. 22: el resultado es íntegro menos gastos; no fija suelo y conserva el saldo negativo.
  definition result.capital_income_gross equals -$100.00
  definition result.deductible_expenses equals $0.00
  assertion result.net_capital_income = -$100.00
```
