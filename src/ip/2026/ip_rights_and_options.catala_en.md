> Module Ip_rights_and_options

# W5-IP-13 — Valoración y reglas de los artículos IP 20, IP 23

Fuente fijada: `sources/ip_19_1991/2026/BOE-A-1991-14392.md`.

###### Artículo 20. Derechos reales.

Los derechos reales de disfrute y la nuda propiedad se valorarán con arreglo a los criterios señalados en el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados, tomando, en su caso, como referencia el valor asignado al correspondiente bien de acuerdo con las reglas contenidas en la presente Ley.

###### Artículo 23. Opciones contractuales.

Las opciones de contratos se valorarán, de acuerdo con lo que establece el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentos.

```catala-metadata
# Arts. 20 y 23 de la Ley 19/1991: derechos reales de disfrute y nuda propiedad, y opciones de
# contrato. Los dos artículos remiten a los criterios del Impuesto sobre Transmisiones
# Patrimoniales y Actos Jurídicos Documentados, que no forma parte de esta oleada: el valor entra
# calculado por el llamador y el scope lo publica con el bien de referencia.
declaration scope IpRightsAndOptionsValue:
  # Art. 20 LIP: «Los derechos reales de disfrute y la nuda propiedad se valorarán con arreglo a los
  # criterios señalados en el Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos
  # Documentados, tomando, en su caso, como referencia el valor asignado al correspondiente bien».
  input usufruct_value_per_itp content money
  input nude_property_value_per_itp content money
  input underlying_asset_value content money
  # Art. 23 LIP: «Las opciones de contratos se valorarán, de acuerdo con lo que establece el
  # Impuesto sobre Transmisiones Patrimoniales y Actos Jurídicos Documentados».
  input option_value_per_itp content money
  output rights_value content money
  output options_value content money
```

```catala
scope IpRightsAndOptionsValue:
  definition rights_value equals usufruct_value_per_itp + nude_property_value_per_itp
  definition options_value equals option_value_per_itp
```
