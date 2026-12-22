> Module Canarias_age_reduction

# CanariasAgeReduction

## CCAA_CANARIAS (BOC-j-2009-90008)

###### Artículo 20 ter. Reducción por edad.

1\. En las adquisiciones mortis causa por parte de personas de setenta y cinco años o más de edad, se aplica una reducción de 125.000 euros.

2\. La presente reducción es incompatible con la reducción por discapacidad, y compatible con las restantes reducciones.

## Alcance técnico

inheritance indica adquisición mortis causa. Edad en años cumplidos. El interesado opta por la reducción de edad salvo si ya aplica la de discapacidad; no decidir qué opción le conviene. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CanariasAgeReduction:
  input inheritance content boolean
  input completed_years content integer
  input disability_reduction_applied content boolean
  output applicable content boolean
  output reduction_amount content money
```

```catala
scope CanariasAgeReduction:
  definition applicable equals
    inheritance and (completed_years >= 75) and (not disability_reduction_applied)

  definition reduction_amount equals
    if applicable then $125000.00 else $0.00
```
