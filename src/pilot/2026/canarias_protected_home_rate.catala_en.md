> Module Canarias_protected_home_rate

# CanariasProtectedHomeRate

## CCAA_CANARIAS (BOC-j-2009-90008)

###### Artículo 34. Tipo de gravamen reducido aplicable en la transmisión de vivienda protegida que tenga la consideración de vivienda habitual para el contribuyente.

El tipo de gravamen aplicable en la transmisión de una vivienda protegida, ya sea de promoción pública o privada, que vaya a constituir la primera vivienda habitual del contribuyente será del 0%.

## Alcance técnico

Transmisión de vivienda. protected_public y protected_private identifican vivienda protegida de las dos modalidades de promoción. first_habitual_home acredita el destino exigido. Distinguir la aplicabilidad aunque el tipo sea nulo. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CanariasProtectedHomeRate:
  input transfer content boolean
  input protected_public content boolean
  input protected_private content boolean
  input first_habitual_home content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope CanariasProtectedHomeRate:
  definition applicable equals
    transfer and (protected_public or protected_private) and first_habitual_home

  definition applicable_rate equals
    if applicable then 0.0 else 0.0
```
