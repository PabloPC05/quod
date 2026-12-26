> Module Navarre_tax_bases

# Navarre_tax_bases

Base imponible general y parte especial del ahorro (arts. 12, 53 y 54).

```catala-metadata
declaration scope NavarreGeneralTaxBase:
  # Art. 12: la base imponible es el importe de la renta del período y se divide en parte
  # general (art. 53) y parte especial del ahorro (art. 54).
  input net_employment_income content money
  input net_real_estate_income content money
  input net_movable_capital_income content money
  input net_business_income content money
  input capital_gain_or_loss_balance content money
  input attributed_and_imputed_income content money
  # Art. 53.1.b), párrafo 4.º: el saldo negativo se compensa hasta el 25 % del saldo positivo.
  input prior_years_negative_capital_balance content money
  internal income_balance content decimal
  internal compensation_coefficient content decimal
  output general_tax_base content money
  output pending_negative_capital_balance content money

declaration scope NavarreSavingsTaxBase:
  # Art. 54.1: rendimientos del capital mobiliario del ahorro (arts. 28, 29 y 30.1, 30.2 y
  # 30.3.e) y ganancias derivadas de transmisiones.
  input savings_mobiliary_income content money
  input savings_capital_variation content money
  input prior_years_negative_savings_balance content money
  internal savings_balance content decimal
  internal savings_compensation_coefficient content decimal
  output savings_tax_base content money
  output pending_negative_savings_balance content money
```

## Texto legal literal de sources/

Fuente: sources/ccaa/2026/navarra/BON-n-2008-90013.md.

###### Artículo 12. Base imponible. Norma general.

1\. La base imponible estará constituida por el importe de la renta del período impositivo determinado conforme a lo dispuesto en esta Ley Foral.

2\. La base imponible se dividirá, en su caso, en una parte general y otra especial del ahorro, de acuerdo con lo dispuesto en los artículos 53 y 54.

3\. La cuantía de los distintos componentes de la renta se determinará, con carácter general, por el régimen de estimación directa.

4\. El régimen de estimación indirecta se aplicará de conformidad con las normas reguladoras del mismo.

###### Artículo 53. Parte general.

La parte general de la base imponible estará constituida por los rendimientos y los incrementos y disminuciones de patrimonio que con arreglo a lo dispuesto en el artículo siguiente no se incluyan en la parte especial del ahorro, y estará formada por:

a) El saldo resultante de sumar, sin limitación alguna, en cada periodo impositivo los rendimientos y las imputaciones de renta a que se refieren los artículos 51, 52.4 y 52 bis de esta ley foral, y el capítulo III del título VIII de la Ley Foral 26/2016, de 28 de diciembre, del Impuesto sobre Sociedades.

b) El saldo positivo de los incrementos y disminuciones de patrimonio que resulte de lo previsto en los párrafos siguientes.

Se sumarán los incrementos y disminuciones de patrimonio del periodo impositivo, excluidos los previstos en el artículo siguiente.

Si el resultado fuese positivo se compensarán los saldos negativos de la misma naturaleza provenientes ejercicios anteriores, compensando en primer lugar los más antiguos, sin que en ningún caso el resultado de esta compensación pueda ser negativo.

Si el resultado fuese negativo, su importe se compensará con el saldo positivo resultante de la letra a) de este apartado, con el límite del 25 por 100 de dicho saldo positivo.

Si tras la aplicación de lo establecido en esta letra quedase saldo negativo, su importe se compensará en los cuatro años siguientes en el mismo orden establecido en los párrafos anteriores.

La compensación deberá efectuarse en la cuantía máxima que permita cada uno de los años siguientes y sin que pueda practicarse fuera del plazo a que se refiere el párrafo anterior mediante la acumulación a disminuciones patrimoniales de años posteriores.





###### Artículo 54. Parte especial del ahorro.

1\. La parte especial del ahorro de la base imponible estará constituida:

a) Por los rendimientos del capital mobiliario previstos en los artículos 28 y 29, así como en los dos primeros apartados y en la letra e) del apartado 3 del artículo 30 de esta ley foral.

No obstante, se integrarán en la parte general de la base imponible los rendimientos del capital mobiliario previstos en el artículo 29 de esta ley foral correspondientes al exceso del importe de los capitales propios cedidos a una entidad vinculada respecto del resultado de multiplicar por tres los fondos propios de esta última, en la parte que corresponda a la participación del sujeto pasivo.

A efectos de computar dicho exceso se tendrá en consideración el importe de los fondos propios de la entidad vinculada, reflejados en el balance correspondiente al último ejercicio cerrado con anterioridad a la fecha del devengo del impuesto y el porcentaje de participación del sujeto pasivo existente en esa misma fecha.

En los supuestos en los que la vinculación no se defina en función de la relación socios o partícipes-entidad, el porcentaje de participación a considerar será el 25 por 100.

b) Por los incrementos y disminuciones de patrimonio que se pongan de manifiesto con ocasión de transmisiones de elementos patrimoniales.

También se integrarán en la parte especial del ahorro los incrementos de patrimonio derivados de la percepción de subvenciones en forma de capital por la adquisición o rehabilitación de la vivienda habitual.

2\. La parte especial del ahorro será el resultado de la suma de los saldos positivos resultantes de las letras a) y b) de este apartado.

a) Se sumarán los rendimientos del capital mobiliario a que se refiere la letra a) del apartado anterior, que se integren en la parte especial del ahorro, correspondientes al periodo impositivo.

Si el resultado fuera positivo se compensarán los saldos negativos de la misma naturaleza provenientes ejercicios anteriores, compensando en primer lugar los más antiguos, sin que en ningún caso el resultado de esta compensación pueda ser negativo.

Si el resultado fuese negativo, su importe se compensará con el saldo positivo resultante de la letra b) de este apartado, con el límite del 25 por 100 de dicho saldo positivo.

Si tras la aplicación de las reglas establecidas en esta letra quedase saldo negativo, su importe se compensará en los cuatro años siguientes en el mismo orden establecido en los párrafos anteriores.

b) Se sumarán los incrementos y disminuciones de patrimonio a que se refiere la letra b) del apartado anterior obtenidos en el periodo impositivo.

Si el resultado fuese positivo se compensarán los saldos negativos de la misma naturaleza provenientes de ejercicios anteriores, compensando en primer lugar los más antiguos, sin que en ningún caso el resultado de esta compensación pueda ser negativo.

Si el resultado fuese negativo, su importe se compensará con el saldo positivo resultante de la letra a) de este apartado, con el límite del 25 por 100 de dicho saldo positivo.

Si tras la aplicación de las reglas establecidas en esta letra quedase saldo negativo, su importe se compensará en los cuatro años siguientes en el mismo orden establecido en los párrafos anteriores.

3\. Las compensaciones previstas en el apartado anterior habrán de efectuarse en la cuantía máxima que permita cada uno de los años siguientes y sin que puedan practicarse fuera del plazo a que se refiere dicho apartado mediante la acumulación a rendimientos negativos o a disminuciones patrimoniales de años posteriores.







```catala
scope NavarreGeneralTaxBase:
  definition income_balance equals
    (decimal of net_employment_income)
    + (decimal of net_real_estate_income)
    + (decimal of net_movable_capital_income)
    + (decimal of net_business_income)
    + (decimal of attributed_and_imputed_income)
  definition compensation_coefficient equals 25%
  definition general_tax_base equals
    $1.00 * (
      income_balance
      + (Decimal.max of 0.0, ((decimal of capital_gain_or_loss_balance) - (decimal of prior_years_negative_capital_balance)))
      - Decimal.min of
        (Decimal.max of 0.0, (0.0 - ((decimal of capital_gain_or_loss_balance) - (decimal of prior_years_negative_capital_balance)))),
        ((Decimal.max of 0.0, income_balance) * compensation_coefficient))
  definition pending_negative_capital_balance equals
    $1.00 * (
      (Decimal.min of 0.0, ((decimal of capital_gain_or_loss_balance) - (decimal of prior_years_negative_capital_balance)))
      + Decimal.min of
        (Decimal.max of 0.0, (0.0 - ((decimal of capital_gain_or_loss_balance) - (decimal of prior_years_negative_capital_balance)))),
        ((Decimal.max of 0.0, income_balance) * compensation_coefficient))

scope NavarreSavingsTaxBase:
  definition savings_compensation_coefficient equals 25%
  definition savings_balance equals
    (Decimal.max of 0.0, ((decimal of savings_mobiliary_income) - (decimal of prior_years_negative_savings_balance)))
    + (Decimal.max of 0.0, (decimal of savings_capital_variation))
    - (Decimal.min of
        (Decimal.max of 0.0, (0.0 - ((decimal of savings_mobiliary_income) - (decimal of prior_years_negative_savings_balance)))),
        ((Decimal.max of 0.0, (decimal of savings_capital_variation)) * savings_compensation_coefficient))
    - (Decimal.min of
        (Decimal.max of 0.0, (0.0 - (decimal of savings_capital_variation))),
        ((Decimal.max of 0.0, ((decimal of savings_mobiliary_income) - (decimal of prior_years_negative_savings_balance))) * savings_compensation_coefficient))
  definition savings_tax_base equals $1.00 * savings_balance
  definition pending_negative_savings_balance equals
    $1.00 * (
      (Decimal.min of 0.0, ((decimal of savings_mobiliary_income) - (decimal of prior_years_negative_savings_balance)))
      + (Decimal.min of
        (Decimal.max of 0.0, (0.0 - ((decimal of savings_mobiliary_income) - (decimal of prior_years_negative_savings_balance)))),
        ((Decimal.max of 0.0, (decimal of savings_capital_variation)) * savings_compensation_coefficient))
      + (Decimal.min of 0.0, (decimal of savings_capital_variation))
      + (Decimal.min of
        (Decimal.max of 0.0, (0.0 - (decimal of savings_capital_variation))),
        ((Decimal.max of 0.0, ((decimal of savings_mobiliary_income) - (decimal of prior_years_negative_savings_balance))) * savings_compensation_coefficient)))
```
