> Module Fifty_leasetransfer

# F50-01

`sources/ccaa/2026/andalucia/BOE-A-2021-17915.md:922-927`

###### Artículo 42. Tipo aplicable en los arrendamientos.

En la modalidad de transmisiones patrimoniales onerosas del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados se aplicará el tipo de gravamen del 0,3% en los arrendamientos.

En el caso de arrendamientos de inmuebles no será necesario presentar, junto con la autoliquidación del impuesto, copia del contrato del alquiler, siempre que el mismo se haya presentado en la Administración con ocasión del depósito de la fianza establecida en el artículo 36 de la Ley 29/1994, de 24 de noviembre, de Arrendamientos Urbanos, o norma que la sustituya.

```catala-metadata
declaration scope FiftyLeaseTransfer:
  input taxable_base content money
  input lease content boolean
  output tax_amount content money

```

```catala
scope FiftyLeaseTransfer:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (lease)
    then $1.00 * ((decimal of taxable_base) * 0.00300) else $0
```
