> Module Catalunya_vehicle_rate

# CatalunyaVehicleRate

## CCAA_CATALUNA (BOE-A-2024-6951)

###### Artículo 661-1. Tipo de gravamen.

El tipo aplicable a los medios de transporte de los epígrafes 4.º y 9.º del artículo 70.1 de la Ley 38/1992, de 28 de diciembre, de impuestos especiales, se fija en el 16 %.

## Alcance técnico

heading es el número del epígrafe del art. 70.1. Determinar exclusivamente este tipo autonómico. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CatalunyaVehicleRate:
  input heading content integer
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope CatalunyaVehicleRate:
  definition applicable equals (heading = 4) or (heading = 9)
  definition applicable_rate equals if applicable then 0.16 else 0.0
```
