> Module Fifty_grouponegift

# F50-21

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1491-1500`

###### Artículo 132-9. Bonificación en la cuota tributaria en la adquisición «inter vivos» por descendientes del donante menores veintiún años.

En las adquisiciones lucrativas *“inter vivos”* de los sujetos pasivos incluidos en el Grupo I de parentesco de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, les será de aplicación una bonificación del 99 por 100 en la cuota tributaria derivada de las mismas. Será requisito necesario para la aplicación de esta bonificación que la autoliquidación correspondiente a la donación se presente dentro del plazo para el pago del impuesto en período voluntario.

    > <small>Se añade por el art. 64.8 de la Ley 17/2023, de 22 de diciembre. [Ref. BOE-A-2024-903](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-903)</small>

#### Sección 3.ª Procedimientos tributarios

    > Téngase en cuenta que las referencias efectuadas en esta sección a las "declaraciones y declaraciones-liquidaciones" se entenderán realizadas a las correspondientes "autoliquidaciones", según establece la disposición adicional 1 de la Ley 8/2007, de 29 de diciembre. [Ref. BOE-A-2008-3309](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-3309).

```catala-metadata
declaration scope FiftyGroupOneGift:
  input gross_tax content money
  input gift content boolean
  input group_one content boolean
  input timely_filing content boolean
  output relief_amount content money

```

```catala
scope FiftyGroupOneGift:
  label article_amount
  definition relief_amount equals
    if (gross_tax > $0) and (gift and group_one and timely_filing)
    then $1.00 * ((decimal of gross_tax) * 0.99000) else $0
```
