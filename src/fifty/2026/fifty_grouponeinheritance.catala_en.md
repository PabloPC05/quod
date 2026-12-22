> Module Fifty_grouponeinheritance

# F50-20

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1267-1274`

###### Artículo 131-12. Bonificación en la cuota tributaria en la adquisición “mortis causa” por descendientes del causante menores de veintiún años.

En las adquisiciones lucrativas *“mortis causa”*, incluidas las de los beneficiarios de pólizas de seguro de vida, de los sujetos pasivos incluidos en el Grupo I de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, les será de aplicación una bonificación del 99 % en la cuota tributaria derivada de las mismas.

    > <small>Se modifica por el art. 64.3 de la Ley 17/2023, de 22 de diciembre. [Ref. BOE-A-2024-903](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-903)</small>

    > <small>Se añade por la disposición final 4.1 de la Ley 4/2020, de 30 de diciembre. [Ref. BOE-A-2021-2768](https://www.boe.es/buscar/doc.php?id=BOE-A-2021-2768)</small>

```catala-metadata
declaration scope FiftyGroupOneInheritance:
  input gross_tax content money
  input inheritance_or_life_insurance content boolean
  input group_one content boolean
  output relief_amount content money

```

```catala
scope FiftyGroupOneInheritance:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (inheritance_or_life_insurance and group_one)
    then $1.00 * ((decimal of gross_tax) * 0.99000) else $0
```
