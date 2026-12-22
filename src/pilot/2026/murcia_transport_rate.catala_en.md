> Module Murcia_transport_rate

# MurciaTransportRate

## CCAA_MURCIA (BOE-A-2011-10542)

###### Artículo 14. Tipo de gravamen.

El tipo impositivo aplicable a los medios de transporte de los epígrafes 4.º y 9.º del artículo 70.1 de la Ley 38/1992, de 28 de diciembre, de Impuestos Especiales, se fija en el 15,90%.

## Alcance técnico

heading es el número del epígrafe del artículo 70.1 indicado. Determinar el tipo autonómico de este artículo. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope MurciaTransportRate:
  input heading content integer
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope MurciaTransportRate:
  definition applicable equals (heading = 4) or (heading = 9)
  definition applicable_rate equals if applicable then 0.159 else 0.0
```
