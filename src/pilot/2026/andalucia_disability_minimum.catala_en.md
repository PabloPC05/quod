> Module Andalucia_disability_minimum

# AndaluciaDisabilityMinimum

## CCAA_ANDALUCIA (BOE-A-2021-17915)

###### Artículo 24. Mínimo exento para los contribuyentes con discapacidad.

Cuando el contribuyente tenga la consideración de persona con discapacidad, el mínimo exento en el impuesto sobre el patrimonio se fija en:

a) 1.250.000 euros, si el grado de discapacidad fuera igual o superior al 33% e inferior al 65%.

b) 1.500.000 euros, si el grado de discapacidad fuera igual o superior al 65%.

## Alcance técnico

disability_status indica la consideración de persona con discapacidad. disability_percent es el grado en puntos porcentuales entre 0 y 100. Determinar el mínimo autonómico especial. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AndaluciaDisabilityMinimum:
  input disability_status content boolean
  input disability_percent content decimal
  output applicable content boolean
  output minimum_amount content money
```

```catala
scope AndaluciaDisabilityMinimum:
  definition applicable equals
    disability_status
    and ((disability_percent >= 33.0 and disability_percent < 65.0)
      or disability_percent >= 65.0)

  definition minimum_amount equals
    if applicable then
      if disability_percent >= 65.0 then $1500000.00
      else $1250000.00
    else $0.00
```
