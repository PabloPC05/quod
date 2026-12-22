> Module Andalucia_transport_rate

# AndaluciaTransportRate

## CCAA_ANDALUCIA (BOE-A-2021-17915)

###### Artículo 57. Tipo de gravamen del impuesto especial sobre determinados medios de transporte.

En el impuesto especial sobre determinados medios de transporte, la Comunidad Autónoma de Andalucía fija el tipo de gravamen aplicable a los medios de transporte de los epígrafes 4.º y 9.º del artículo 70.1 de la Ley 38/1992, de 28 de diciembre, de Impuestos Especiales, en el 14,75% y en el 12% el tipo de gravamen aplicable al epígrafe 5.º del mismo artículo.

## Alcance técnico

heading es el número del epígrafe del artículo citado. Seleccionar solo el tipo autonómico. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AndaluciaTransportRate:
  input heading content integer
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope AndaluciaTransportRate:
  definition applicable equals
    heading = 4 or heading = 9 or heading = 5

  definition applicable_rate equals
    if heading = 4 or heading = 9 then 0.1475
    else if heading = 5 then 0.12
    else 0.0
```
