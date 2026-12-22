> Module Fifty_concession

# F50-07

`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:1264-1269`

###### Artículo 37. Tipo de gravamen incrementado de las concesiones administrativas y actos administrativos asimilados.

1\. El tipo impositivo aplicable a las concesiones administrativas y a los actos y negocios administrativos fiscalmente equiparados a aquellas, como constitución de derechos, será el 8 %, siempre que dichos actos lleven aparejada una concesión demanial, derechos de uso o facultades de utilización sobre bienes de titularidad de entidades públicas calificables como inmuebles conforme al artículo 334 del Código Civil.

2\. La ulterior transmisión onerosa por actos «inter vivos» de las concesiones y actos asimilados del apartado anterior tributará, asimismo, al tipo impositivo del 8 %.

```catala-metadata
declaration scope FiftyConcession:
  input taxable_base content money
  input qualifying_concession content boolean
  input subsequent_transfer content boolean
  output tax_amount content money

```

```catala
scope FiftyConcession:
  label article_amount
  definition tax_amount equals
    if (taxable_base > $0) and (qualifying_concession)
    then $1.00 * ((decimal of taxable_base) * 0.08000) else $0
```
