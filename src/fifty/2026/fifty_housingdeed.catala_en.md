> Module Fifty_housingdeed

# F50-39

`sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:1231-1242`

###### Artículo 19 quinquies. Bonificación autonómica en escrituras notariales que documenten la adquisición de viviendas de precio tasado y de precio limitado (VPL).

En las primeras copias de escrituras que documenten la transmisión de bienes inmuebles que tengan la calificación de vivienda de precio tasado a que se refiere el artículo 1.4 de la Ley 5/2008, de 14 de mayo, de actuaciones urgentes destinadas a la obtención de suelo para viviendas de protección pública, o de vivienda de precio limitado (VPL) a que refiere el artículo 2 de la Ley 3/2024, de 3 de mayo, de medidas urgentes en materia de vivienda, se aplicará una bonificación del 50 % de la cuota tributaria.

    > <small>Se añade por la disposición final 67.8 de la Ley 4/2026, de 11 de junio. [Ref. BOE-A-2026-15579#df-67](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-15579)</small>

### CAPÍTULO IV. Impuesto sobre sucesiones y donaciones

#### Sección 1.ª Adquisiciones por causa de muerte

##### Subsección 1.ª Reducciones de la base imponible

```catala-metadata
declaration scope FiftyHousingDeed:
  input gross_tax content money
  input first_copy content boolean
  input property_transfer content boolean
  input assessed_price_housing content boolean
  input limited_price_housing content boolean
  output relief_amount content money

```

```catala
scope FiftyHousingDeed:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (first_copy and property_transfer and (assessed_price_housing or limited_price_housing))
    then $1.00 * ((decimal of gross_tax) * 0.50000) else $0
```
