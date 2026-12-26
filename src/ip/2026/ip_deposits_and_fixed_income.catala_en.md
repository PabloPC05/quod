> Module Ip_deposits_and_fixed_income

# W5-IP-09 — Depósitos en cuenta corriente o de ahorro y valores representativos de la cesión a terceros de capitales propios

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md` (IP_19_1991, ejercicio 2026).

Los depósitos en cuenta corriente o de ahorro, a la vista o a plazo, que no sean por cuenta de terceros, así como las cuentas de gestión de tesorería y cuentas financieras o similares, se computarán por el saldo que arrojen en la fecha del devengo del Impuesto, salvo que aquél resultase inferior al saldo medio correspondiente al último trimestre del año, en cuyo caso se aplicará este último.

Para el cálculo de dicho saldo medio no se computarán los fondos retirados para la adquisición de bienes y derechos que figuren en el patrimonio o para la cancelación o reducción de deudas.

Cuando el importe de una deuda originada por un préstamo o crédito haya sido objeto de ingreso en el último trimestre del año en alguna de las cuentas a que se refiere el párrafo primero, no se computará para determinar el saldo medio y tampoco se deducirá como tal deuda.

Los valores representativos de la cesión a terceros de capitales propios, negociados en mercados organizados, se computarán según su valor de negociación media del cuarto trimestre de cada año, cualquiera que sea su denominación, representación y la naturaleza de los rendimientos obtenidos.

A estos efectos, por el Ministerio de Economía y Hacienda se publicará anualmente la relación de valores que se negocien en Bolsa, con su cotización media correspondiente al cuarto trimestre de cada año.

Los valores representativos de la cesión a terceros de capitales propios, distintos de aquellos a que se refiere el artículo anterior, se valorarán por su nominal, incluidas, en su caso, las primas de amortización o reembolso cualquiera, que sea su denominación, representación y la naturaleza de los rendimientos obtenidos.

```catala-metadata
# Arts. 12, 13 y 14 de la Ley 19/1991: depósitos en cuenta corriente o de ahorro (con el saldo medio
# del último trimestre) y valores representativos de la cesión a terceros de capitales propios,
# negociados (art. 13) o no (art. 14).
declaration scope IpDepositsValue:
  # Art. 12, párr. 1 LIP: «se computarán por el saldo que arrojen en la fecha del devengo del
  # Impuesto, salvo que aquél resultase inferior al saldo medio correspondiente al último trimestre
  # del año, en cuyo caso se aplicará este último».
  input accrual_balance content money
  input last_quarter_average_balance content money
  # Art. 12, párr. 2 LIP: «no se computarán los fondos retirados para la adquisición de bienes y
  # derechos que figuren en el patrimonio o para la cancelación o reducción de deudas».
  input funds_withdrawn_for_assets_or_debt_repayment content money
  # Art. 12, párr. 3 LIP: el importe de un préstamo ingresado en el último trimestre «no se
  # computará para determinar el saldo medio y tampoco se deducirá como tal deuda».
  input loan_proceeds_deposited_in_last_quarter content money
  output deposits_value content money
  output average_balance_applied content boolean

declaration scope IpFixedIncomeSecuritiesValue:
  # Art. 13 LIP: valores negociados en mercados organizados, «según su valor de negociación media
  # del cuarto trimestre de cada año». Art. 14 LIP: los demás, «por su nominal».
  input traded_in_organised_market content boolean
  input fourth_quarter_average_market_price content money
  input nominal_value content money
  # Art. 14 LIP: el nominal «incluidas, en su caso, las primas de amortización o reembolso».
  input redemption_premium_value content money
  output fixed_income_value content money
```

```catala
scope IpDepositsValue:
  definition average_balance_applied equals
    (last_quarter_average_balance + funds_withdrawn_for_assets_or_debt_repayment - loan_proceeds_deposited_in_last_quarter) > accrual_balance
  definition deposits_value equals
    Money.max of accrual_balance,
      (last_quarter_average_balance + funds_withdrawn_for_assets_or_debt_repayment - loan_proceeds_deposited_in_last_quarter)

scope IpFixedIncomeSecuritiesValue:
  label fixed_income_nominal_rule_art_14
  definition fixed_income_value equals nominal_value + redemption_premium_value
  exception fixed_income_nominal_rule_art_14
  definition fixed_income_value
  under condition traded_in_organised_market
  consequence equals fourth_quarter_average_market_price
```
