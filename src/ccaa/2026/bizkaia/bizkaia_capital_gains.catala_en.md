> Module Bizkaia_capital_gains
> Using Fiscal_types

# W2-BI-09 — Ganancias y pérdidas patrimoniales, arts. 44, 45 y 46

Texto literal de `sources/ccaa/2026/bizkaia/NF-13-2013.md`, consolidada a 1 de enero de 2026.

```catala-metadata
declaration scope BizkaiaCapitalGainOrLoss:
  # Art. 44.1.a) y art. 45: importe real de adquisición y de transmisión, gastos y tributos
  # inherentes (excluidos los intereses) y amortizaciones, computando la amortización mínima.
  input real_acquisition_amount content money
  input acquisition_expenses_and_taxes content money
  input improvements_and_investments content money
  input accumulated_depreciation content money
  input real_transmission_amount content money
  input transmission_expenses_and_taxes content money
  input normal_market_value content money
  # Art. 45.2: coeficientes de actualización aprobados reglamentariamente, por año.
  input updating_coefficient_for_acquisition content decimal
  input updating_coefficient_for_depreciation content decimal
  # Art. 46: los valores de las transmisiones lucrativas son los del Impuesto sobre Sucesiones
  # y Donaciones, que el llamador aporta ya calculados.
  input lucrative_acquisition_value content money
  output acquisition_value content money
  output transmission_value content money
  output capital_gain_or_loss content money
```

## Artículo 44. Importe de las ganancias o pérdidas patrimoniales. Norma general.

1. El importe de las ganancias o pérdidas patrimoniales será:

a) En el supuesto de transmisión onerosa o lucrativa, la diferencia entre los valores de adquisición, actualizado cuando proceda de conformidad con lo dispuesto en el artículo siguiente, y transmisión de los elementos patrimoniales.

b) En los demás supuestos, el valor de mercado de los elementos patrimoniales o partes proporcionales, en su caso.

2. Si se hubiesen efectuado mejoras en los elementos patrimoniales transmitidos, se distinguirá la parte del valor de enajenación que corresponda a cada componente del mismo.

## Artículo 45. Transmisiones a título oneroso.

1. El valor de adquisición estará formado por la suma de:

a) El importe real por el que dicha adquisición se hubiere efectuado.

b) El coste de las inversiones y mejoras efectuadas en los bienes adquiridos y los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el adquirente.

Este valor se minorará, cuando proceda, en el importe de las amortizaciones reglamentariamente practicadas, computándose, en todo caso, la amortización mínima.

2. El valor de adquisición a que se refiere el apartado anterior se actualizará mediante la aplicación de los coeficientes que se aprueben reglamentariamente, atendiendo principalmente a la evolución del índice de precios del consumo producido desde la fecha de adquisición de los elementos patrimoniales y de la estimada para el ejercicio de su transmisión. Los coeficientes se aplicarán de la siguiente manera:

a) Sobre los importes a que se refieren las letras a) y b) del apartado anterior, atendiendo al año en que se hayan satisfecho.

b) Sobre las amortizaciones, atendiendo al año al que correspondan.

3. El valor de transmisión será el importe real por el que la enajenación se hubiese efectuado. De este valor se deducirán los gastos y tributos a que se refiere la letra b) del apartado 1 anterior en cuanto resulten satisfechos por el transmitente.

Por importe real del valor de enajenación se tomará el efectivamente satisfecho, siempre que no resulte inferior al normal de mercado, en cuyo caso prevalecerá éste.

## Artículo 46. Transmisiones a título lucrativo.

Cuando la adquisición o la transmisión hubiere sido a título lucrativo se aplicarán las reglas del artículo anterior, tomando por importe real de los valores respectivos aquellos que resulten de la aplicación de las normas del Impuesto sobre Sucesiones y Donaciones.

En las adquisiciones lucrativas por título sucesorio con eficacia de presente a que se refiere la letra b) del apartado 2 del artículo 41 de esta Norma Foral, se tomará como valor de adquisición de los bienes a efectos de futuras transmisiones el que tuvieran en el momento de la entrega de los bienes por parte del donante al donatario, excepto que el donatario transmita los mismos bienes antes de que se produzca el fallecimiento del donante, en cuyo caso el donatario se subrogará, respecto de los valores y fechas de adquisición de dichos bienes, en la posición del donante, conservando los que tuviera éste con anterioridad al pacto sucesorio con eficacia de presente.

En las adquisiciones a que se refieren las letras c), d) y f) del apartado 2 del artículo 41 de esta Norma Foral, que sean lucrativas, el donatario se subrogará, respecto de los valores y fechas de adquisición de dichos bienes, en la posición del donante.

```catala
scope BizkaiaCapitalGainOrLoss:
  # Los importes compuestos se llevan en decimal y se convierten una vez en cada salida. La pérdida
  # conserva signo por ADR 003 §4.1.
  definition acquisition_value equals
    if lucrative_acquisition_value > $0
    then lucrative_acquisition_value
    else $1.00 * (((decimal of (real_acquisition_amount + acquisition_expenses_and_taxes + improvements_and_investments))
      * updating_coefficient_for_acquisition)
      - ((decimal of accumulated_depreciation) * updating_coefficient_for_depreciation))

  definition transmission_value equals
    (Money.max of real_transmission_amount, normal_market_value)
      - transmission_expenses_and_taxes

  definition capital_gain_or_loss equals
    transmission_value - acquisition_value
```
