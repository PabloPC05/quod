> Module Bizkaia_income_integration
> Using Fiscal_types

# W2-BI-12 — Integración y compensación de rentas en las bases imponible general y del ahorro (arts. 64, 65 y 66)

Los saldos de cada clase se integran separadamente según los arts. 64 a 66. Los saldos de ahorro se limitan a cero antes de sumarse, y las pérdidas generales compensan los saldos positivos con el límite legal del 25 %.

Artículo 64. Integración y compensación de rentas.

1. Para el cálculo de la base imponible, las cuantías positivas o negativas de las rentas del contribuyente se integrarán y compensarán de acuerdo con lo previsto en esta Norma Foral.

2. Atendiendo a la clasificación de la renta, la base imponible se dividirá en dos partes:

a) La base imponible general.

b) La base imponible del ahorro.

Artículo 65. Integración y compensación de rentas en la base imponible general.

La base imponible general será el resultado de sumar los siguientes saldos:

a) El saldo resultante de integrar y compensar entre sí, sin limitación alguna, en cada período impositivo, los rendimientos, excepto los derivados de actividades económicas, y las imputaciones de renta a que se refiere el artículo 62 de esta Norma Foral.

b) El saldo resultante de integrar y compensar entre sí, sin limitación alguna, en cada período impositivo, los rendimientos derivados de actividades económicas. Si el resultado arrojase saldo negativo su importe se compensará con el saldo positivo de los rendimientos derivados de actividades económicas obtenidos en los treinta años siguientes, en los términos señalados en el artículo 55 de la Norma Foral del Impuesto sobre Sociedades.

A efectos de lo previsto en el apartado 3 del artículo 117 de la Norma Foral General Tributaria del Territorio Histórico de Bizkaia el contribuyente deberá manifestar la opción por la compensación de los saldos negativos a que se refiere el párrafo anterior al presentar la autoliquidación del ejercicio en que se desee aplicar dicha compensación. La opción ejercitada para un período impositivo podrá ser modificada con posterioridad una vez finalizado el plazo voluntario de autoliquidación del Impuesto y siempre que no se haya producido un requerimiento previo de la Administración tributaria.

c) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, las ganancias y pérdidas patrimoniales, excluidas las previstas en el artículo siguiente.

Si el resultado de la integración y compensación a que se refiere esta letra c) arrojase saldo negativo, su importe se compensará con el saldo positivo resultante de la suma de las rentas previstas en las letras a) y b) de este artículo, obtenido en el mismo período impositivo, con el límite del 25 por 100 de dicho saldo positivo. Si tras dicha compensación quedase saldo negativo, su importe se compensará, en los cuatro años siguientes, en el mismo orden establecido en las letras anteriores de este artículo. La compensación deberá efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que pueda practicarse fuera del plazo de cuatro años, mediante la acumulación a pérdidas patrimoniales de ejercicios posteriores.

Artículo 66. Integración y compensación de rentas en la base imponible del ahorro.

1. La base imponible del ahorro estará constituida por el saldo positivo de sumar los siguientes saldos:

a) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, los rendimientos a que se refieren las letras a) y b) del artículo 63 de esta Norma Foral.

Si el resultado de la integración y compensación a que se refiere esta letra a) arrojase saldo negativo, su importe sólo se podrá compensar con el saldo positivo de los rendimientos a que se refiere esta letra a) que se pongan de manifiesto durante los cuatro años siguientes.

b) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, las ganancias y pérdidas patrimoniales obtenidas en el mismo a que se refiere la letra c) del artículo 63 de esta Norma Foral.

Si el resultado de la integración y compensación a que se refiere esta letra b) arrojase saldo negativo, su importe sólo se podrá compensar con el saldo positivo de las ganancias y pérdidas a que se refiere esta letra b) que se pongan de manifiesto durante los cuatro años siguientes.

2. Las compensaciones previstas en el apartado anterior deberán efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que puedan practicarse fuera del plazo a que se refiere dicho apartado mediante la acumulación a rentas negativas de ejercicios posteriores.

El contribuyente deberá acreditar, en su caso, mediante la oportuna justificación documental, la procedencia y cuantía de los saldos negativos cuya compensación pretenda, cualquiera que sea el ejercicio en que se originaron.

TÍTULO V BASE LIQUIDABLE Artículo 67. Base liquidable general y del ahorro.

1. La base liquidable estará formada por la suma de la base liquidable general y la base liquidable del ahorro.

2. La base liquidable general será el resultado de practicar en la base imponible general, exclusivamente y por este orden, las siguientes reducciones:

- Primero: Por abono de pensiones compensatorias y anualidades por alimentos.

- Segundo: Por aportaciones y contribuciones a sistemas de previsión social.

- Tercero: Por tributación conjunta.

La aplicación de las reducciones a que se refiere este apartado, no podrá dar lugar a la obtención de una base liquidable general negativa, ni al incremento de la misma.

3. La base liquidable del ahorro será el resultado de disminuir la base imponible del ahorro en el remanente, si lo hubiera, de la reducción prevista en el artículo 69, sin que pueda resultar negativa como consecuencia de tal disminución.

## Interfaz pública

Metadata congelada del Planner, reproducida sin cambios.

```catala-metadata
declaration scope BizkaiaIncomeIntegration:
  # Art. 65.a) y b): rendimientos distintos de los de actividades económicas, actividades
  # económicas y ganancias y pérdidas patrimoniales no del ahorro (art. 63).
  input net_employment_income content money
  input net_business_income content money
  input net_real_estate_income content money
  input net_movable_capital_income content money
  input capital_gain_or_loss content money
  # Art. 62: imputaciones de renta de los arts. 51 y 52 y del capítulo III del título VI de la
  # Norma Foral del Impuesto sobre Sociedades.
  input imputed_income content money
  # Art. 66.1.a) y b): rentas del ahorro del art. 63 a), b) y c) ya compensadas en su letra.
  input savings_income_balance content money
  input savings_capital_gain_or_loss_balance content money
  # Arts. 65.b), 66.1 y 68: saldos negativos de ejercicios anteriores pendientes de compensar.
  input prior_years_business_income_loss content money
  input prior_years_general_capital_loss content money
  input prior_years_savings_income_loss content money
  input prior_years_savings_capital_loss content money
  internal general_income_balance content money
  internal business_income_balance content money
  internal general_capital_balance content money
  output general_tax_base content money
  output savings_tax_base content money
```

## Formalización

```catala
scope BizkaiaIncomeIntegration:
  definition general_income_balance equals
    net_employment_income + net_real_estate_income + net_movable_capital_income
      + imputed_income

  definition business_income_balance equals
    if net_business_income > $0
    then Money.max of $0, (net_business_income - prior_years_business_income_loss)
    else net_business_income

  definition general_capital_balance equals
    capital_gain_or_loss

  definition general_tax_base equals
    let positive_general_income equals
      (decimal of general_income_balance) + (decimal of business_income_balance) in
    let loss_pool equals
      (Decimal.max of 0.0, (decimal of ($0 - general_capital_balance)))
        + (decimal of (Money.max of $0, prior_years_general_capital_loss)) in
    money of (positive_general_income
      + (Decimal.max of 0.0, (decimal of general_capital_balance))
      - (Decimal.min of loss_pool, (Decimal.max of 0.0, (positive_general_income * 25%))))

  definition savings_tax_base equals
    money of ((Decimal.max of 0.0,
        ((decimal of savings_income_balance) - (decimal of prior_years_savings_income_loss)))
      + (Decimal.max of 0.0,
        ((decimal of savings_capital_gain_or_loss_balance) - (decimal of prior_years_savings_capital_loss))))
```
