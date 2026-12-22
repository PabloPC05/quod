> Module Raw_balearic

# R20-14

###### Artículo 8. Mínimo exento.

La base imponible de los sujetos pasivos por obligación personal de contribuir que residen habitualmente en las Illes Balears se reducirá, en concepto de mínimo exento, en el importe de 3.000.000 de euros.

    > <small>Se modifica por la disposición final 2.13 de la Ley 12/2023, de 29 de diciembre. [Ref. BOE-A-2024-1569](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1569)</small>

    > <small>Se modifica por la disposición final 2.8 de la Ley 12/2015, de 29 de diciembre. [Ref. BOE-A-2016-824](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-824).</small>

    > <small>Se modifica por la disposición final 2.12 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>

```catala-metadata
declaration scope RawBalearic:
  input habitual_residence content integer
  input taxable_base content money
  output applicable content boolean
  output exempt_minimum content money
  output reduced_base content money

```

```catala
scope RawBalearic:
  input habitual_residence content integer
  input taxable_base content money
  output applicable content boolean
  output exempt_minimum content money
  output reduced_base content money

  definition applicable equals habitual_residence = 1

  definition exempt_minimum equals
    if applicable then 3000000.00 € else 0.00 €

  definition reduced_base equals
    if applicable then
      decimal of taxable_base - decimal of exempt_minimum
    else
      taxable_base

# Omitted: the supplied article does not specify a floor of zero for the reduced base.
# Omitted: dependency Article 5 provisions beyond habitual residence and Article 28 provisions not needed to implement this regional minimum.
```
