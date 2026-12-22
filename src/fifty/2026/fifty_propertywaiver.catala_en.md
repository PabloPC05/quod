> Module Fifty_propertywaiver

# F50-15

`sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:1277-1280`

###### Artículo 52. Tipo impositivo incrementado aplicable a las escrituras notariales que formalicen transmisiones de inmuebles en las que se realiza la renuncia a la exención en el impuesto sobre el valor añadido.

La cuota tributaria se obtendrá aplicando sobre la base liquidable el tipo del 1,5% en las primeras copias de escrituras que documenten transmisiones de bienes inmuebles en las que se haya renunciado a la exención del impuesto sobre el valor añadido, tal y como se contiene en el artículo 20.Dos de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido.

```catala-metadata
declaration scope FiftyPropertyWaiver:
  input taxable_base content money
  input first_copy content boolean
  input property_transfer content boolean
  input vat_exemption_waived content boolean
  output tax_amount content money

```

```catala
scope FiftyPropertyWaiver:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (first_copy and property_transfer and vat_exemption_waived)
    then $1.00 * ((decimal of taxable_base) * 0.01500) else $0
```
