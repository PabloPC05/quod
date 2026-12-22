> Module Balears_vehicle_rate

# BalearsVehicleRate

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 74. Tipo de gravamen en el impuesto especial sobre determinados medios de transporte.

De acuerdo con el artículo 51 de la Ley 22/2009, en el impuesto especial sobre determinados medios de transporte el tipo de gravamen aplicable a los medios de transporte del epígrafe 4º del artículo 70.1 de la Ley 38/1992 será del 16 %.

## Alcance técnico

heading es el número del epígrafe del art. 70.1. Determinar exclusivamente este tipo autonómico. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope BalearsVehicleRate:
  input heading content integer
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope BalearsVehicleRate:
  definition applicable equals heading = 4
  definition applicable_rate equals if applicable then 0.16 else 0.0
```
