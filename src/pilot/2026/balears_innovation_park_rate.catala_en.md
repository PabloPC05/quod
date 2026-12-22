> Module Balears_innovation_park_rate

# BalearsInnovationParkRate

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 12. Tipo de gravamen reducido aplicable a la transmisión onerosa de inmuebles situados en el ámbito territorial del Parque Balear de Innovación Tecnológica.

El tipo de gravamen aplicable a las transmisiones onerosas de inmuebles y a la constitución y cesión de derechos reales, excepto los derechos reales de garantía, sobre inmuebles situados en el ámbito territorial del Parque Balear de Innovación Tecnológica será del 0,5 %.

## Alcance técnico

park_property identifica inmueble situado en el parque especificado. Operaciones excluyentes de transmisión onerosa, constitución y cesión de derechos reales sobre el inmueble. security_right solo para derechos. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope BalearsInnovationParkRate:
  input park_property content boolean
  input onerous_transfer content boolean
  input right_creation content boolean
  input right_assignment content boolean
  input security_right content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope BalearsInnovationParkRate:
  definition applicable equals
    park_property and
    (onerous_transfer or
      ((right_creation or right_assignment) and not security_right))

  definition applicable_rate equals
    if applicable then 0.005 else 0.0
```
