> Module Fifty_limitedhousing

# F50-38

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1107-1114`

###### Artículo 14 septies. Bonificación autonómica en la adquisición de viviendas de precio limitado (VPL).

En las transmisiones onerosas de inmuebles que tengan la calificación de vivienda de precio limitado (VPL) a que se refiere el artículo 2 de la Ley 3/2024, de 3 de mayo, de medidas urgentes en materia de vivienda, se aplicará una bonificación del 50 % de la cuota tributaria.

    > <small>Se añade por la disposición final 67.5 de la Ley 4/2026, de 11 de junio. [Ref. BOE-A-2026-15579#df-67](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-15579)</small>

#### Sección 2.ª Actos jurídicos documentados

```catala-metadata
declaration scope FiftyLimitedHousing:
  input gross_tax content money
  input property_transfer content boolean
  input limited_price_housing content boolean
  output relief_amount content money

```

```catala
scope FiftyLimitedHousing:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (property_transfer and limited_price_housing)
    then $1.00 * ((decimal of gross_tax) * 0.50000) else $0
```
