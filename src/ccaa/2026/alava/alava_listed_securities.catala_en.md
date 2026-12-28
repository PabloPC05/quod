> Module Alava_listed_securities

```catala-metadata
declaration scope AlavaListedSecuritiesSpecialLevy:
  # DA 20. Total de valores elegibles, excluidos los derechos de suscripción.
  input transmission_value_of_listed_securities content money
  input ordinary_listed_capital_gain_or_loss content money
  input option_for_the_special_levy content boolean
  output special_levy_applies content boolean
  output listed_securities_special_levy content money
  output listed_gain_or_loss_in_savings content money
```

## NF-33-2013 · 4037-4037

Vigésima. Régimen opcional de tributación para las ganancias patrimoniales derivadas de valores admitidos a negociación.

## NF-28-2026 · 131-131

Tercero. Con efectos desde el 1 de enero de 2026, se introducen las siguientes modificaciones en la Norma Foral 33/2013, de 27 de noviembre, del Impuesto sobre la Renta de las Personas Físicas:

## NF-28-2026 · 608-614

Veintiséis. Se modifica el apartado Uno de la Disposición Adicional Vigésima, que queda redactado como sigue:

“Uno. Las personas contribuyentes que transmitan a título oneroso los valores a los que se refiere la letra a) del apartado 1 del artículo 47 de esta Norma Foral, podrán optar entre aplicar lo dispuesto en dicho artículo para el cálculo de la ganancia patrimonial derivada de la transmisión, o aplicar un gravamen especial del 3 por ciento sobre el valor de transmisión, siempre que dicho valor sea inferior a 15.000 euros en cada periodo impositivo para el conjunto de valores transmitidos.

Lo previsto en esta Disposición Adicional no es de aplicación a la transmisión de derechos de suscripción procedentes de estos valores, y su valor de transmisión tampoco computará a los efectos de determinar el valor de transmisión del conjunto de valores transmitidos citado en el párrafo anterior. La ganancia patrimonial derivada de la transmisión de estos derechos de suscripción se determinará con arreglo a lo previsto en el segundo párrafo de la referida letra a) del apartado 1 del artículo 47 de esta Norma Foral.

Cuando la persona contribuyente se acoja a la aplicación de este régimen opcional y existan valores homogéneos, se considerará que los transmitidos por la persona contribuyente son los que adquirió en primer lugar.”

## NF-33-2013 · 4045-4045

Dos. (24) El importe resultante de la aplicación del gravamen especial no se integrará en la base imponible del ahorro, a que se refiere el artículo 66 de esta Norma Foral, y se adicionará a la cuota íntegra, conforme a lo establecido en el artículo 74 de la misma.

## W2-VI-04 · Opción por el gravamen especial de valores cotizados

```catala
scope AlavaListedSecuritiesSpecialLevy:
  definition special_levy_applies equals
    option_for_the_special_levy
    and transmission_value_of_listed_securities > $0
    and transmission_value_of_listed_securities < $15,000

  label ordinary_levy
  definition listed_securities_special_levy equals $0
  exception ordinary_levy
  definition listed_securities_special_levy
  under condition special_levy_applies
  consequence equals $1 * ((decimal of transmission_value_of_listed_securities) * 3%)

  label ordinary_balance
  definition listed_gain_or_loss_in_savings equals ordinary_listed_capital_gain_or_loss
  exception ordinary_balance
  definition listed_gain_or_loss_in_savings
  under condition special_levy_applies
  consequence equals $0
```
