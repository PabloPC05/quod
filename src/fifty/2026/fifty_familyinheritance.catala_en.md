> Module Fifty_familyinheritance

# F50-35

`sources/ccaa/2026/extremadura/BOE-A-2018-8159.md:894-899`

###### Artículo 20. Bonificación en la cuota en las adquisiciones «mortis causa».

1\. En las adquisiciones «mortis causa» por sujetos pasivos incluidos en los grupos I y II del artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, incluidas las cantidades percibidas por las personas beneficiarias de seguros sobre la vida, se practicará una bonificación autonómica del 99 % del importe de la cuota.

2\. El disfrute de este beneficio fiscal requiere que los obligados tributarios realicen la presentación de la declaración o autoliquidación del impuesto en el plazo reglamentariamente establecido.

```catala-metadata
declaration scope FiftyFamilyInheritance:
  input gross_tax content money
  input inheritance_or_life_insurance content boolean
  input group_one_or_two content boolean
  input timely_filing content boolean
  output relief_amount content money

```

```catala
scope FiftyFamilyInheritance:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (inheritance_or_life_insurance and group_one_or_two and timely_filing)
    then $1.00 * ((decimal of gross_tax) * 0.99000) else $0
```
