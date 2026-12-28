> Module Alava_income_integration

```catala-metadata
declaration scope AlavaIncomeIntegration:
  # Arts. 65 y 66. Saldos actuales con signo, pérdidas pendientes vigentes en magnitud positiva.
  input net_employment_income content money
  input other_general_income_and_imputations content money
  input net_business_income content money
  input general_capital_gain_or_loss content money
  input savings_income_balance content money
  input other_savings_capital_gain_or_loss content money
  input listed_gain_or_loss_in_savings content money
  input prior_years_business_income_loss content money
  input prior_years_general_capital_loss content money
  input prior_years_savings_income_loss content money
  input prior_years_savings_capital_loss content money
  output general_tax_base content money
  output savings_tax_base content money
  output business_loss_offset content money
  output unused_business_loss content money
  output unused_general_capital_loss content money
  output unused_savings_income_loss content money
  output unused_savings_capital_loss content money
```

## NF-33-2013 · 2053-2069

Artículo 61. Clases de renta.

A efectos del cálculo del Impuesto, las rentas del contribuyente se clasificarán, según proceda, como renta general o como renta del ahorro.

Artículo 62. Renta general.

Formarán la renta general los rendimientos y las ganancias y pérdidas patrimoniales, que con arreglo a lo dispuesto en el artículo siguiente no tengan la consideración de renta del ahorro, así como las imputaciones de renta a que se refieren los artículos 51 y 52 de esta Norma Foral y el Capítulo III del Título VI de la Norma Foral del Impuesto sobre Sociedades.

Artículo 63. Renta del ahorro.

Constituyen la renta del ahorro:

a) (35) Los rendimientos del capital inmobiliario procedentes de viviendas a las que se refieren los apartados 1 y 2 del artículo 32 de esta Norma Foral.

b) (24) (35) Los rendimientos del capital mobiliario previstos en los artículos 34, 35, 36 y en la letra e) del artículo 37 de esta Norma Foral. No obstante, salvo en los supuestos que se establezcan reglamentariamente, los rendimientos del capital mobiliario previstos en el artículo 35 procedentes de entidades vinculadas con la o el contribuyente, en el sentido del artículo 42 de la Norma Foral del Impuesto sobre Sociedades y en el párrafo tercero del artículo 54 de esta Norma Foral, formarán parte de la renta general.

c) (34) Las ganancias y pérdidas patrimoniales que se pongan de manifiesto con ocasión de transmisiones de elementos patrimoniales, así como las ganancias patrimoniales derivadas de la percepción de intereses de demora de naturaleza indemnizatoria.

## NF-33-2013 · 2075-2117

Artículo 64. Integración y compensación de rentas.

1. Para el cálculo de la base imponible, las cuantías positivas o negativas de las rentas del contribuyente se integrarán y compensarán de acuerdo con lo previsto en esta Norma Foral.

2. Atendiendo a la clasificación de la renta, la base imponible se dividirá en dos partes:

La base imponible general.

La base imponible del ahorro.

Artículo 65. Integración y compensación de rentas en la base imponible general.

La base imponible general será el resultado de sumar los siguientes saldos:

a) El saldo resultante de integrar y compensar entre sí, sin limitación alguna, en cada período impositivo, los rendimientos, excepto los derivados de actividades económicas, y las imputaciones de renta a que se refiere el artículo 62 de esta Norma Foral.

b) (10) El saldo resultante de integrar y compensar entre sí, sin limitación alguna, en cada período impositivo, los rendimientos derivados de actividades económicas. Si el resultado arrojase saldo negativo su importe se compensará con el saldo positivo de los rendimientos derivados de actividades económicas obtenidos en los treinta años siguientes, en los términos señalados en el artículo 55 de la Norma Foral del Impuesto sobre Sociedades.

(16)

c) (34) El saldo y/o resultado positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, las ganancias y pérdidas patrimoniales, excluidas las previstas en el artículo siguiente.

(34) Si el resultado de la integración y compensación a que se refiere esta letra c) arrojase saldo negativo, su importe se compensará con el saldo positivo resultante de la suma de las rentas previstas en las letras a) y b) de este artículo, obtenido en el mismo período impositivo, con el límite del 25 por ciento de dicho saldo positivo.

Si tras dicha compensación quedase saldo negativo, su importe se compensará, en los cuatro años siguientes, en el mismo orden establecido en las letras anteriores de este artículo.

La compensación deberá efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que pueda practicarse fuera del plazo de cuatro años, mediante la acumulación a pérdidas patrimoniales de ejercicios posteriores.

Artículo 66. Integración y compensación de rentas en la base imponible del ahorro.

1. La base imponible del ahorro estará constituida por el saldo positivo de sumar los siguientes saldos:

a) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, los rendimientos a que se refieren las letras a) y b) del artículo 63 de esta Norma Foral.

Si el resultado de la integración y compensación a que se refiere esta letra a) arrojase saldo negativo, su importe sólo se podrá compensar con el saldo positivo de los rendimientos a que se refiere esta letra a) que se pongan de manifiesto durante los cuatro años siguientes.

b) El saldo positivo resultante de integrar y compensar, exclusivamente entre sí, en cada período impositivo, las ganancias y pérdidas patrimoniales obtenidas en el mismo a que se refiere la letra c) del artículo 63 de esta Norma Foral.

Si el resultado de la integración y compensación a que se refiere esta letra b) arrojase saldo negativo, su importe sólo se podrá compensar con el saldo positivo de las ganancias y pérdidas a que se refiere esta letra b) que se pongan de manifiesto durante los cuatro años siguientes.

2. Las compensaciones previstas en el apartado anterior deberán efectuarse en la cuantía máxima que permita cada uno de los ejercicios siguientes y sin que puedan practicarse fuera del plazo a que se refiere dicho apartado mediante la acumulación a rentas negativas de ejercicios posteriores.

El contribuyente deberá acreditar, en su caso, mediante la oportuna justificación documental, la procedencia y cuantía de los saldos negativos cuya compensación pretenda, cualquiera que sea el ejercicio en que se originaron.

## W2-VI-05 · Integración y compensación en las dos bases imponibles

```catala
declaration positive content decimal
  depends on amount content money
  equals Decimal.max of 0.0, (decimal of amount)

# Art. 65.c). Un solo límite para la pérdida del ejercicio y los arrastres.
declaration general_offset content decimal
  depends on income content decimal,
    capital_balance content decimal
  equals Decimal.min of
    (Decimal.max of 0.0, (income * 25%)),
    (Decimal.max of 0.0, (0.0 - capital_balance))

scope AlavaIncomeIntegration:
  definition business_loss_offset equals
    $1 * (Decimal.min of (positive of net_business_income), (positive of prior_years_business_income_loss))
  definition unused_business_loss equals
    $1 * ((positive of prior_years_business_income_loss) - (decimal of business_loss_offset)
      + (Decimal.max of 0.0, (0.0 - (decimal of net_business_income))))

  definition general_tax_base equals
    let income equals (decimal of net_employment_income) + (decimal of other_general_income_and_imputations)
      + (positive of net_business_income) - (decimal of business_loss_offset) in
    let balance equals (decimal of general_capital_gain_or_loss) - (positive of prior_years_general_capital_loss) in
    $1 * (income + (Decimal.max of 0.0, balance) - (general_offset of income, balance))

  definition unused_general_capital_loss equals
    let income equals (decimal of net_employment_income) + (decimal of other_general_income_and_imputations)
      + (positive of net_business_income) - (decimal of business_loss_offset) in
    let balance equals (decimal of general_capital_gain_or_loss) - (positive of prior_years_general_capital_loss) in
    $1 * ((Decimal.max of 0.0, (0.0 - balance)) - (general_offset of income, balance))

  definition savings_tax_base equals
    let income equals (decimal of savings_income_balance) - (positive of prior_years_savings_income_loss) in
    let gains equals (decimal of other_savings_capital_gain_or_loss)
      + (decimal of listed_gain_or_loss_in_savings) - (positive of prior_years_savings_capital_loss) in
    $1 * ((Decimal.max of 0.0, income) + (Decimal.max of 0.0, gains))
  definition unused_savings_income_loss equals
    $1 * (Decimal.max of 0.0,
      ((positive of prior_years_savings_income_loss) - (decimal of savings_income_balance)))
  definition unused_savings_capital_loss equals
    $1 * (Decimal.max of 0.0, ((positive of prior_years_savings_capital_loss)
      - (decimal of other_savings_capital_gain_or_loss) - (decimal of listed_gain_or_loss_in_savings)))
```
