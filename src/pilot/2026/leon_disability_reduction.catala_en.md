> Module Leon_disability_reduction

# LeonDisabilityReduction

## CCAA_CASTILLA_Y_LEON (BOCL-h-2013-90254)

###### Artículo 12. Reducción por discapacidad.

1\. En las adquisiciones por personas con discapacidad física, psíquica o sensorial, con un grado de discapacidad igual o superior al 33 por 100 e inferior al 65 por 100 se aplicará una reducción de 125.000 euros. La reducción será de 225.000 euros para aquellas personas que acrediten un grado de discapacidad igual o superior al 65 por 100.

2\. Esta reducción se aplicará además de las que pudieran corresponder en función del grado de parentesco con el causante.

## Alcance técnico

Adquisición mortis causa. Grado de discapacidad acreditado en puntos porcentuales en el intervalo cerrado de 0 a 100. kinship_reduction recoge la reducción de parentesco ya determinada. Devolver el importe adicional por discapacidad (cero si no corresponde) y el agregado de ambas reducciones antes de aplicar a la base. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope LeonDisabilityReduction:
  input disability_percent content decimal
  input kinship_reduction content money
  output disability_reduction content money
  output total_reduction content money
```

```catala
scope LeonDisabilityReduction:
  definition disability_reduction equals
    if (disability_percent >= 33.0) and (disability_percent < 65.0) then
      $125000.00
    else if disability_percent >= 65.0 then
      $225000.00
    else
      $0.00

  definition total_reduction equals
    kinship_reduction + disability_reduction
```
