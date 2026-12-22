> Module Aragon_housing_assignment

# AragonHousingAssignment

## CCAA_ARAGON (BOA-d-2005-90006)

###### Artículo 121-8. Bonificación de la cuota tributaria en la cesión de derechos sobre viviendas de protección oficial.

La cesión total o parcial a un tercero de los derechos sobre una vivienda de protección oficial en construcción, antes de la calificación definitiva, tendrá una bonificación del 100 por 100 por el concepto "transmisiones patrimoniales onerosas".

## Alcance técnico

Cesión a tercero total o parcial de derechos, sobre vivienda de protección oficial. Los otros indicadores describen la situación en la fecha de cesión. Devolver el importe de la bonificación o deducción sobre la cuota imputable tax_charge. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AragonHousingAssignment:
  input third_party_assignment content boolean
  input protected_housing content boolean
  input under_construction content boolean
  input before_final_classification content boolean
  input tax_charge content money
  output applicable content boolean
  output relief content money
```

```catala
scope AragonHousingAssignment:
  definition applicable equals
    third_party_assignment and protected_housing and under_construction and before_final_classification

  definition relief equals
    if applicable then tax_charge else $0.00
```
