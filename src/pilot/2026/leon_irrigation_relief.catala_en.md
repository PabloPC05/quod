> Module Leon_irrigation_relief

# LeonIrrigationRelief

## CCAA_CASTILLA_Y_LEON (BOCL-h-2013-90254)

###### Artículo 27. Bonificaciones de la cuota de las Comunidades de Regantes.

Se establece una bonificación en la cuota del impuesto del 100 por 100 aplicable en aquellos actos y negocios jurídicos realizados por las comunidades de regantes de la Comunidad de Castilla y León relacionados con obras que hayan sido declaradas de interés general.

## Alcance técnico

Acto o negocio jurídico. regional_irrigators acredita una comunidad de regantes de Castilla y León. related_to_works indica relación del acto con las obras y general_interest_declared su declaración de interés general. Devolver el importe de la bonificación o deducción sobre la cuota imputable tax_charge. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope LeonIrrigationRelief:
  input regional_irrigators content boolean
  input related_to_works content boolean
  input general_interest_declared content boolean
  input tax_charge content money
  output applicable content boolean
  output relief content money
```

```catala
scope LeonIrrigationRelief:
  definition applicable equals
    regional_irrigators and related_to_works and general_interest_declared

  definition relief equals
    if applicable then tax_charge else $0.00
```
