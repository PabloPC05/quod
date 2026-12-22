> Module Balears_telecom_game

# BalearsTelecomGame

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 71. Tipo de gravamen aplicable a juegos practicados por medio de servicios de telecomunicación sobretarifados o con tarifación adicional.

El tipo de gravamen para cualquiera de los juegos gravados por este tributo en los que se participe, totalmente o en parte, mediante servicios de telecomunicación sobretarifados o con tarifación adicional será del 12 %.

## Alcance técnico

Juego gravado por el tributo e indicadores de uso total o parcial de telecomunicaciones de cada modalidad descrita. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope BalearsTelecomGame:
  input taxed_game content boolean
  input premium_service content boolean
  input additional_tariff content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope BalearsTelecomGame:
  definition applicable equals taxed_game and (premium_service or additional_tariff)

  definition applicable_rate equals
    if applicable then 0.12
    else 0.0
```
