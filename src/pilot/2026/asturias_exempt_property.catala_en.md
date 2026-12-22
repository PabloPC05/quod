> Module Asturias_exempt_property

# AsturiasExemptProperty

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 29. Tipo de gravamen aplicable a las transmisiones en que se haga uso del derecho a exención de IVA.

Se aplicará el tipo de gravamen del 2 por ciento en la transmisión de inmuebles adquiridos por un sujeto pasivo del impuesto sobre el valor añadido siempre que resulte aplicable alguna de las exenciones previstas en el apartado Uno del artículo 20, números 20.º, 21.º y 22.º, de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido y que no se haya renunciado a la misma.

## Alcance técnico

exemption_N significa que resulta aplicable la exención del art. 20.Uno.N. waiver indica renuncia a la exención aplicable. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasExemptProperty:
  input property_transfer content boolean
  input acquirer_vat_taxpayer content boolean
  input exemption_20 content boolean
  input exemption_21 content boolean
  input exemption_22 content boolean
  input waiver content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope AsturiasExemptProperty:
  definition applicable equals property_transfer and acquirer_vat_taxpayer and (exemption_20 or exemption_21 or exemption_22) and not waiver
  definition applicable_rate equals if applicable then 0.02 else 0.0
```
