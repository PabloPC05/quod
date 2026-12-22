> Module Aragon_sibling_reduction

# AragonSiblingReduction

## CCAA_ARAGON (BOA-d-2005-90006)

###### Artículo 131-9. Reducción en la adquisición mortis causa por hermanos de la persona fallecida.

La reducción prevista en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, para los hermanos del causante se fija, con el carácter de mejora, en el ámbito de la Comunidad Autónoma de Aragón, en 15.000 euros.

## Alcance técnico

Importe nominal de la mejora. sibling acredita hermandad con el causante, inheritance adquisición mortis causa. No aplicar a la base. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AragonSiblingReduction:
  input sibling content boolean
  input inheritance content boolean
  output applicable content boolean
  output reduction_amount content money
```

```catala
scope AragonSiblingReduction:
  definition applicable equals sibling and inheritance
  definition reduction_amount equals if applicable then $15000.00 else $0.00
```
