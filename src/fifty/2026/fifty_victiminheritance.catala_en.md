> Module Fifty_victiminheritance

# F50-41

`sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1261-1266`

###### Artículo 131-11. Reducción en la adquisición mortis causa por descendientes, ascendientes y cónyuge del causante fallecido por actos de terrorismo o violencia de género.

Con el carácter de reducción propia de la Comunidad Autónoma de Aragón, se aplicará en el Impuesto sobre Sucesiones y Donaciones una reducción de la base imponible del 100 por 100 del valor de esta a las adquisiciones hereditarias que correspondan a los descendientes, ascendientes y cónyuge del causante fallecido como consecuencia de actos de terrorismo o de violencia de género. La condición de víctima de terrorismo o de violencia de género será la reconocida en la normativa vigente aplicable en el momento del hecho causante.

    > <small>Se añade por el art. único.9 de la Ley 10/2018, de 6 de septiembre. [Ref. BOE-A-2018-14114](https://www.boe.es/buscar/doc.php?id=BOE-A-2018-14114)</small>

```catala-metadata
declaration scope FiftyVictimInheritance:
  input qualifying_value content money
  input qualifying_relative content boolean
  input recognised_terrorism_victim content boolean
  input recognised_gender_violence_victim content boolean
  output reduction_amount content money

```

```catala
scope FiftyVictimInheritance:
  label article_amount
  definition reduction_amount equals
    if (qualifying_value > $0) and (qualifying_relative and (recognised_terrorism_victim or recognised_gender_violence_victim))
    then $1.00 * ((decimal of qualifying_value) * 1.00000) else $0
```
