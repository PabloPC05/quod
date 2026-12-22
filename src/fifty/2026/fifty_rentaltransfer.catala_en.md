> Module Fifty_rentaltransfer

# F50-04

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:1706-1709`

###### Artículo 641-6. Tipo de gravamen de los arrendamientos de inmuebles.

El tipo de gravamen aplicable a los arrendamientos es del 0,5 %. El pago del impuesto se debe efectuar mediante autoliquidación, en el modelo aprobado por orden del consejero o consejera del departamento competente en materia tributaria.

```catala-metadata
declaration scope FiftyRentalTransfer:
  input taxable_base content money
  input lease content boolean
  output tax_amount content money

```

```catala
scope FiftyRentalTransfer:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (lease)
    then $1.00 * ((decimal of taxable_base) * 0.00500) else $0
```
