> Module Fifty_protectedgift

# F50-50

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1821-1824`

###### Artículo 49. Reducción en las donaciones a patrimonios protegidos titularidad de personas con discapacidad.

En las donaciones que constituyan aportaciones a los patrimonios protegidos regulados en la Ley 41/2003, de 18 de noviembre, de protección patrimonial de las personas con discapacidad y de modificación del Código Civil, de la Ley de Enjuiciamiento Civil y de la normativa tributaria con esta finalidad, se aplicará una reducción del 99 %, que será incompatible con la reducción establecida en el artículo 48 anterior.

```catala-metadata
declaration scope FiftyProtectedGift:
  input qualifying_value content money
  input protected_estate content boolean
  input article_48_applied content boolean
  output reduction_amount content money

```

```catala
scope FiftyProtectedGift:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (protected_estate)
    then $1.00 * ((decimal of qualifying_value) * 0.99000) else $0

  exception article_amount
  definition reduction_amount under condition article_48_applied
  consequence equals $0
```
