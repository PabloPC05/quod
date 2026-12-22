> Module Balears_media_contest

# BalearsMediaContest

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 70. Tipo de gravamen aplicable a los concursos desarrollados en medios de comunicación social.

El tipo de gravamen del juego mediante concursos desarrollados en medios de comunicación social, siempre que no impliquen el uso de servicios de telecomunicaciones sobretarifados o con tarifación adicional, será del 20 %.

## Alcance técnico

media_contest indica concurso en medios de comunicación social. Los otros campos indican uso de servicios con las modalidades de tarificación descritas. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope BalearsMediaContest:
  input media_contest content boolean
  input premium_service content boolean
  input additional_tariff content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope BalearsMediaContest:
  definition applicable equals
    media_contest and (not premium_service) and (not additional_tariff)

  definition applicable_rate equals
    if applicable then 0.2 else 0.0
```
