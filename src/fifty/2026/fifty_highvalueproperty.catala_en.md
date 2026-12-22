> Module Fifty_highvalueproperty

# F50-13

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1151-1158`

###### Artículo 17 bis. Tipo de gravamen incrementado para determinadas operaciones inmobiliarias.

Las primeras copias de escrituras y actas notariales, cuando tengan por objeto la transmisión onerosa o la constitución de derechos reales sobre bienes inmuebles, excepto los derechos reales de garantía, cuando el valor real o declarado –siempre que este último sea superior al real– del inmueble sea igual o superior a 1.000.000 de euros, tributan al tipo de gravamen del 2 %.

    > <small>Se modifica por la disposición final 2.19 de la Ley 12/2023, de 29 de diciembre. [Ref. BOE-A-2024-1569](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1569)</small>

    > <small>Se añade por la disposición final 4.18 de la Ley 11/2022, de 28 de diciembre. [Ref. BOE-A-2023-2980](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-2980)</small>

```catala-metadata
declaration scope FiftyHighValueProperty:
  input taxable_base content money
  input first_copy content boolean
  input qualifying_property_right content boolean
  input real_value content money
  input declared_value content money
  output tax_amount content money

```

```catala
scope FiftyHighValueProperty:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (first_copy and qualifying_property_right and ((Money.max of (real_value, declared_value)) >= $1,000,000.00))
    then $1.00 * ((decimal of taxable_base) * 0.02000) else $0
```
