> Module Fifty_gaming

# F50-14

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:2091-2094`

###### Artículo 64. Tipo de gravamen general.

El tipo de gravamen general de la tasa fiscal sobre los juegos de suerte, envite o azar será del 21 %.

```catala-metadata
declaration scope FiftyGaming:
  input taxable_base content money
  input general_gaming content boolean
  output tax_amount content money

```

```catala
scope FiftyGaming:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (general_gaming)
    then $1.00 * ((decimal of taxable_base) * 0.21000) else $0
```
