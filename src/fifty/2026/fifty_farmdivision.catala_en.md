> Module Fifty_farmdivision

# F50-33

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:1922-1931`

###### Artículo 642-9. Bonificación de las escrituras públicas de división, segregación, agregación y agrupación de fincas integradas en explotaciones agrarias.

Puede disfrutar de una bonificación del 90% de la cuota gradual de la modalidad de actos jurídicos documentados la escritura pública que documente actas de división, segregación, agregación y agrupación de fincas integradas en explotaciones agrarias.

Al efecto de esta bonificación, se considera explotación agraria la definida en el artículo 631-22.

    > <small>Se modifica por el art. 16.6 de la Ley 5/2026, de 20 de mayo. [Ref. BOE-A-2026-15679](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-15679)</small>

    > <small>Se añade por el art. 16.6 del Decreto-ley 21/2025, de 14 de octubre. [Ref. BOE-A-2026-561](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-561)</small>

```catala-metadata
declaration scope FiftyFarmDivision:
  input gross_tax content money
  input qualifying_reorganisation content boolean
  input farm_property content boolean
  output relief_amount content money

```

```catala
scope FiftyFarmDivision:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (qualifying_reorganisation and farm_property)
    then $1.00 * ((decimal of gross_tax) * 0.90000) else $0
```
