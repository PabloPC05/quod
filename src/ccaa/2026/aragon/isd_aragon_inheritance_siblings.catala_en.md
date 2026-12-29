> Module Isd_aragon_inheritance_siblings

# W8-AR-06 · ISD 2026 · Aragón · Sucesiones · hermanos

## `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:1243-1245`

###### Artículo 131-9. Reducción en la adquisición mortis causa por hermanos de la persona fallecida.

La reducción prevista en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, para los hermanos del causante se fija, con el carácter de mejora, en el ámbito de la Comunidad Autónoma de Aragón, en 15.000 euros.


```catala-metadata
declaration scope AragonIsdInheritanceSiblings:
  input sibling content boolean
  input state_relationship content money
  output relationship_reduction content money
  output relationship_reduction_exact content decimal
```

```catala
scope AragonIsdInheritanceSiblings:
  label state_amount
  definition relationship_reduction_exact equals Decimal.max of 0.0, (decimal of state_relationship)
  exception state_amount
  definition relationship_reduction_exact
  under condition sibling
  consequence equals 15000.0
  definition relationship_reduction equals money of relationship_reduction_exact
```
