> Module Cataluna_age_reduction

# CatalunaAgeReduction

## CCAA_CATALUNA (BOE-A-2024-6951)

###### Artículo 631-4. Reducción para personas mayores.

1\. En les adquisiciones por causa de muerte por personas del grupo II de setenta y cinco años o más se aplica una reducción de 275.000 euros.

2\. Esta reducción es incompatible con la reducción por discapacidad que establece el artículo 631-3.

## Alcance técnico

inheritance indica adquisición por causa de muerte. group_two acredita grupo II y completed_years la edad cumplida. Se solicita la reducción por edad salvo si se aplica la del artículo 631-3, indicada por disability_reduction_applied. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CatalunaAgeReduction:
  input inheritance content boolean
  input group_two content boolean
  input completed_years content integer
  input disability_reduction_applied content boolean
  output applicable content boolean
  output reduction_amount content money
```

```catala
scope CatalunaAgeReduction:
  definition applicable equals inheritance and group_two and (completed_years >= 75) and (not disability_reduction_applied)

  definition reduction_amount equals if applicable then $275000.00 else $0.00
```
