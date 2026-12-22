> Module Fifty_housingcooperative

# F50-30

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:1834-1841`

###### Artículo 641-17. Bonificación de la cuota en las escrituras públicas relativas a la promoción y explotación de viviendas en régimen de cesión de uso.

Pueden disfrutar de una bonificación del 100% en la cuota del impuesto sobre transmisiones patrimoniales y actos jurídicos documentados, en la modalidad de actos jurídicos documentados, las escrituras públicas que documenten actos y contratos en los que intervengan cooperativas de vivienda sin ánimo de lucro y de iniciativa social relacionados con la promoción y explotación de viviendas en régimen de cesión de uso, bien para uso habitual y permanente o bien destinados a residencias para personas mayores o con discapacidad.

    > <small>Se añade por el art. 37.8 de la Ley 11/2026, de 9 de julio. [Ref. BOE-A-2026-24007](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24007)</small>

### CAPÍTULO II. Actos jurídicos documentados

```catala-metadata
declaration scope FiftyHousingCooperative:
  input gross_tax content money
  input qualifying_cooperative content boolean
  input qualifying_housing_operation content boolean
  output relief_amount content money

```

```catala
scope FiftyHousingCooperative:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (qualifying_cooperative and qualifying_housing_operation)
    then $1.00 * ((decimal of gross_tax) * 1.00000) else $0
```
