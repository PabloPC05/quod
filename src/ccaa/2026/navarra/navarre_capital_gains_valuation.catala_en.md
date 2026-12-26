> Module Navarre_capital_gains_valuation
> Using Fiscal_types

# W2-NA-18 — Valores de adquisición y transmisión, y título lucrativo (arts. 41 y 42)

## Artículo 41

###### Artículo 41. Valores de adquisición y transmisión.

1\. El valor de adquisición estará formado por la suma de:

a) El importe real por el que dicha adquisición se hubiere efectuado o, en su caso, el valor a que se refiere el artículo siguiente.

b) El coste de las inversiones y mejoras efectuadas en los bienes adquiridos y los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieren sido satisfechos por el adquirente.

El valor así obtenido se minorará, cuando proceda, en el importe de las amortizaciones que reglamentariamente se determinen.

2\. El valor de transmisión será el importe real por el que la enajenación se hubiese efectuado o, en su caso, el valor a que se refiere el artículo siguiente. De este valor se deducirán los gastos y tributos a que se refiere la letra b) del apartado anterior en cuanto resulten satisfechos por el transmitente.

3\. Por importe real del valor de enajenación se tomará el efectivamente percibido, siempre que no resulte inferior al normal de mercado, en cuyo caso prevalecerá éste.

## Artículo 42

###### Artículo 42. Adquisición o transmisión a título lucrativo.

Cuando la adquisición o la transmisión hubiere sido a título lucrativo, constituirán los valores respectivos aquellos que corresponderían por aplicación de las normas del Impuesto sobre Sucesiones y Donaciones, sin que puedan exceder del valor de mercado.

No obstante, en las adquisiciones lucrativas por causa de muerte derivadas de contratos o pactos sucesorios con efectos de presente, el beneficiario de los mismos que transmitiera, antes del transcurso de cinco años desde la celebración del pacto sucesorio o del fallecimiento del causante, si fuera anterior, los bienes adquiridos, se subrogará en la posición de este, respecto al valor y fecha de adquisición de aquellos, cuando este valor fuera inferior al previsto en el párrafo anterior.

A los citados valores les será de aplicación, en su caso, lo dispuesto en los apartados 1.b) y 2 del artículo 41.

En las adquisiciones lucrativas a que se refiere el artículo 39.4.c), el donatario se subrogará, respecto de los valores y fechas de adquisición de dichos bienes, en la posición del donante.


## Spec congelada

```catala-metadata
declaration scope NavarreCapitalGainsValuation:
  # Art. 41.1: valor de adquisición = importe real + inversiones y mejoras + gastos y
  # tributos inherentes - amortizaciones.
  input real_acquisition_price content money
  input improvements_cost content money
  input acquisition_expenses_and_taxes content money
  input accumulated_depreciation content money
  # Art. 41.2: valor de transmisión = importe real - gastos y tributos del transmitente.
  input real_transmission_price content money
  input transmission_expenses_and_taxes content money
  input normal_market_value content money
  # Art. 42: adquisición o transmisión a título lucrativo, con el valor del Impuesto sobre
  # Sucesiones y Donaciones y la subrogación en pactos sucesorios.
  input is_lucrative_acquisition content boolean
  input inheritance_tax_assessed_value content money
  input pacto_sucesorio_with_present_effects content boolean
  input years_since_pact_or_death content integer
  internal acquisition_amount content decimal
  internal transmission_amount content decimal
  output acquisition_value content money
  output transmission_value content money
```

## Implementación

```catala
scope NavarreCapitalGainsValuation:
  # Arts. 41.1 and 42: importe real o valor lucrativo del ISD, sin exceder el valor de mercado.
  label real_acquisition_price_rule_art_41_1
  definition acquisition_amount equals decimal of real_acquisition_price

  label inheritance_tax_value_rule_art_42
  exception real_acquisition_price_rule_art_41_1
  definition acquisition_amount
  under condition is_lucrative_acquisition
  consequence equals
    if inheritance_tax_assessed_value <= normal_market_value then decimal of inheritance_tax_assessed_value
    else decimal of normal_market_value

  label pacto_sucesorio_subrogation_rule_art_42
  exception inheritance_tax_value_rule_art_42
  definition acquisition_amount
  under condition pacto_sucesorio_with_present_effects and years_since_pact_or_death < 5
  consequence equals
    if inheritance_tax_assessed_value <= normal_market_value then decimal of inheritance_tax_assessed_value
    else decimal of normal_market_value

  # Art. 41.1.b): gastos, tributos y mejoras se suman y amortizaciones se restan antes de
  # la única conversión a money (ADR 003 §3.d).
  definition acquisition_value equals
    $1 * (acquisition_amount + (decimal of improvements_cost)
      + (decimal of acquisition_expenses_and_taxes) - (decimal of accumulated_depreciation))

  # Arts. 41.2-3: prevalece el mercado si el precio real es inferior; se deducen costes de venta.
  label real_transmission_price_rule_art_41_2
  definition transmission_amount equals
    if real_transmission_price >= normal_market_value then (decimal of real_transmission_price)
    else (decimal of normal_market_value)

  definition transmission_value equals
    $1 * (transmission_amount - (decimal of transmission_expenses_and_taxes))
```
