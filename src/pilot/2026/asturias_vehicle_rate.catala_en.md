> Module Asturias_vehicle_rate

# AsturiasVehicleRate

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 50. Tipos de gravamen.

El tipo de gravamen aplicable a los medios de transporte definidos en los epígrafes 4.º y 9.º del artículo 70.1 de la Ley de Impuestos Especiales, será del 16 por ciento.

## Alcance técnico

heading es el número del epígrafe del art. 70.1. Determinar exclusivamente este tipo autonómico. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasVehicleRate:
  input heading content integer
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope AsturiasVehicleRate:
  definition applicable equals (heading = 4) or (heading = 9)
  definition applicable_rate equals if applicable then 0.16 else 0.0
```
