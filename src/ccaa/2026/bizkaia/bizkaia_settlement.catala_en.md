> Module Bizkaia_settlement
> Using Fiscal_types

TÍTULO VIII CUOTA DIFERENCIAL Artículo 95. Cuota diferencial.

1. La cuota diferencial será el resultado de minorar la cuota líquida en las siguientes cuantías:

a) Las retenciones, los ingresos a cuenta y los pagos fraccionados previstos en la normativa tributaria.

b) Las retenciones a que se refiere el apartado 3 del artículo 106 de esta Norma Foral.

c) Cuando el contribuyente adquiera su condición por cambio de residencia, las retenciones e ingresos a cuenta a que se refiere el apartado 2 del artículo 106 de la presente Norma Foral, así como las cuotas satisfechas del Impuesto sobre la Renta de no Residentes y devengadas durante el período impositivo en que se produzca el cambio de residencia.

2. La deducción de las cantidades citadas en el apartado anterior estará condicionada, en todo caso, a la justificación documental de las mismas.

Disposición Adicional Vigesimocuarta. Régimen opcional de tributación para las ganancias patrimoniales derivadas de valores admitidos a negociación.

Uno. Los contribuyentes que transmitan a título oneroso los valores a los que se refiere la letra a) del apartado 1 del artículo 47 de esta Norma Foral, podrán optar entre aplicar lo dispuesto en dicho artículo para el cálculo de la ganancia patrimonial derivada de la transmisión, o aplicar un gravamen especial del 3 por ciento sobre el valor de transmisión, siempre que dicho valor sea inferior a 10.000 euros en cada ejercicio para el conjunto de valores transmitidos.

Lo previsto en esta disposición no es de aplicación a la transmisión de derechos de suscripción procedentes de estos valores, y su valor de transmisión tampoco computará a los efectos de determinar el valor de transmisión del conjunto de valores transmitidos citado en el párrafo anterior. La ganancia patrimonial derivada de la transmisión de estos derechos de suscripción se determinará con arreglo a lo previsto en el segundo párrafo de la referida letra a) del apartado 1 del artículo 47 de esta Norma Foral.

Esta opción de tributación se hará constar expresamente al presentar la declaración del periodo impositivo en que se aplique, a efectos de lo dispuesto en el artículo 105 de esta Norma Foral. La opción ejercitada para un período impositivo no podrá ser modificada una vez finalizado el plazo voluntario de declaración del Impuesto.

Cuando el contribuyente se acoja a la aplicación de este régimen opcional y existan valores homogéneos, se considerará que los transmitidos por el contribuyente son los que adquirió en primer lugar.

Dos. El importe resultante de la aplicación del gravamen especial no se integrará en la base imponible del ahorro, a que se refiere el artículo 66 de esta Norma Foral, y se adicionará a la cuota íntegra, conforme a lo establecido en el artículo 74 de la misma.

Tres. A efectos de lo previsto en el artículo 111 de esta Norma Foral, la Administración Tributaria podrá practicar liquidación provisional aplicando lo dispuesto en esta Disposición Adicional, en los siguientes supuestos:

a) cuando el contribuyente no haya presentado autoliquidación o no haya computado ganancia o pérdida patrimonial derivada de dichas transmisiones en la autoliquidación.

b) cuando ante requerimiento de la Administración Tributaria el contribuyente no justifique suficientemente la ganancia o pérdida computada.

La Administración Tributaria podrá enviar propuestas de liquidación provisional aplicando lo dispuesto en esta Disposición Adicional.
```catala-metadata
declaration scope BizkaiaListedSecuritiesSpecialLevy:
  # Disposición adicional vigesimocuarta: 3 % sobre el valor de transmisión cuando el conjunto de
  # los valores transmitidos en el ejercicio es inferior a 10.000 euros.
  input transmission_value_of_listed_securities content money
  input option_for_the_special_levy content boolean
  output listed_securities_special_levy content money

declaration scope BizkaiaSettlement:
  # Art. 95: cuota líquida menos retenciones, ingresos a cuenta, pagos fraccionados y, en su caso,
  # cuotas del Impuesto sobre la Renta de no Residentes del período del cambio de residencia.
  input net_tax content money
  input withholdings_and_payments_on_account content money
  input non_resident_tax_paid_on_residence_change content money
  input territory content Fiscal_types.BasqueHistoricalTerritory
  output residence_territory content Fiscal_types.ForalTerritory
  output differential_tax content money
```

```catala
scope BizkaiaListedSecuritiesSpecialLevy:
  label no_listed_securities_special_levy_da_24
  definition listed_securities_special_levy equals $0

  label elected_listed_securities_special_levy_da_24
  exception no_listed_securities_special_levy_da_24
  definition listed_securities_special_levy
  under condition option_for_the_special_levy and transmission_value_of_listed_securities < $10,000.00
  consequence equals
    Money.max of $0,
      ($1.00 * ((decimal of (Money.max of $0, transmission_value_of_listed_securities)) * 3%))

scope BizkaiaSettlement:
  definition residence_territory equals
    match territory with pattern
    -- Alava: Basque content Alava
    -- Bizkaia: Basque content Bizkaia
    -- Gipuzkoa: Basque content Gipuzkoa

  # Art. 95: the differential tax can be negative, so it has no zero floor.
  definition differential_tax equals
    ($1.00 * ((decimal of net_tax)
      - (decimal of withholdings_and_payments_on_account)
      - (decimal of non_resident_tax_paid_on_residence_change)))
```
