> Module Fifty_nonprofitincome

# F50-17

`sources/aux/2026/BOE-A-2002-25039.md:393-396`

###### Artículo 10. Tipo de gravamen.

La base imponible positiva que corresponda a las rentas derivadas de explotaciones económicas no exentas será gravada al tipo del 10 por 100.

```catala-metadata
declaration scope FiftyNonprofitIncome:
  input taxable_base content money
  input non_exempt_business content boolean
  output tax_amount content money

```

```catala
scope FiftyNonprofitIncome:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (non_exempt_business)
    then $1.00 * ((decimal of taxable_base) * 0.10000) else $0
```
