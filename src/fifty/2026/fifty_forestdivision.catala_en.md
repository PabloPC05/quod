> Module Fifty_forestdivision

# F50-34

`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:1932-1943`

###### Artículo 642-10. Bonificación de las escrituras públicas de división, segregación, agregación y agrupación de fincas de dedicación forestal.

1\. Pueden disfrutar de una bonificación del 90% de la cuota gradual de la modalidad de actos jurídicos documentados las escrituras públicas que documenten actos de división, segregación, agregación y agrupación de fincas de dedicación forestal que dispongan de un instrumento de ordenación forestal aprobado por la Generalidad de Cataluña.

2\. Esta bonificación se aplica a los hechos imponibles devengados hasta el 31 de diciembre de 2030.

    > <small>Se añade por el art. 37.10 de la Ley 11/2026, de 9 de julio. [Ref. BOE-A-2026-24007](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24007)</small>

## TÍTULO V. Tributación sobre el juego (artículo 651-1 - artículo 653-1)

### CAPÍTULO I. Devengo

```catala-metadata
declaration scope FiftyForestDivision:
  input gross_tax content money
  input qualifying_reorganisation content boolean
  input forest_land content boolean
  input approved_management_plan content boolean
  output relief_amount content money

```

```catala
scope FiftyForestDivision:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (qualifying_reorganisation and forest_land and approved_management_plan)
    then $1.00 * ((decimal of gross_tax) * 0.90000) else $0
```
