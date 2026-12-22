> Module Fifty_vatwaiver

# F50-09

`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1540-1545`

###### Artículo 51. Tipo de gravamen incrementado aplicable a las escrituras públicas que formalicen transmisiones de inmuebles en que se realiza la renuncia a la exención del Impuesto sobre el Valor Añadido.

Se aplicará el tipo de gravamen del 3 % en las primeras copias de escrituras que documenten transmisiones de bienes inmuebles en las que se haya procedido a renunciar a la exención del Impuesto sobre el Valor Añadido, tal y como se prevé en el artículo 20. Dos de la Ley 37/1992, de 28 de diciembre, del Impuesto sobre el Valor Añadido.

#### Sección 3.ª Normas comunes

```catala-metadata
declaration scope FiftyVatWaiver:
  input taxable_base content money
  input first_copy content boolean
  input property_transfer content boolean
  input vat_exemption_waived content boolean
  output tax_amount content money

```

```catala
scope FiftyVatWaiver:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (first_copy and property_transfer and vat_exemption_waived)
    then $1.00 * ((decimal of taxable_base) * 0.03000) else $0
```
