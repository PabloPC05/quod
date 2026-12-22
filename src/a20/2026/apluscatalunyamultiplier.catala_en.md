> Module Apluscatalunyamultiplier

# AplusCatalunyaMultiplier

## CCAA_CATALUNA (BOE-A-2024-6951)

###### Artículo 633-3. Cuota tributaria.

La cuota tributaria por el impuesto sobre sucesiones y donaciones se obtiene aplicando a la cuota íntegra el coeficiente multiplicador que corresponda de los que se indican a continuación, establecidos en función del patrimonio preexistente del contribuyente y del grupo, según el grado de parentesco señalado en el artículo 631-2:

| Patrimonio preexistente (euros) | I y II | III | IV |
| --- | --- | --- | --- |
| Patrimonio preexistente (euros) | Grupos de parentesco | Grupos de parentesco | Grupos de parentesco |
| De 0 a 500.000. | 1,0000 | 1,5882 | 2,0000 |
| De 500.000,01 a 2.000.000,00. | 1,1000 | 1,5882 | 2,0000 |
| De 2.000.000,01 a 4.000.000,00. | 1,1500 | 1,5882 | 2,0000 |
| Más de 4.000.000,00. | 1,2000 | 1,5882 | 2,0000 |

## Contrato técnico

```catala-metadata
declaration scope AplusCatalunyaMultiplier:
  input gross_charge content money
  input prior_wealth content money
  input kinship_group content integer
  output tax_charge content money
```

```catala
scope AplusCatalunyaMultiplier:
  definition tax_charge equals
    if prior_wealth <= $500000.00 then
      if kinship_group = 1 or kinship_group = 2 then gross_charge * 1.0000
      else if kinship_group = 3 then gross_charge * 1.5882
      else gross_charge * 2.0000
    else if prior_wealth <= $2000000.00 then
      if kinship_group = 1 or kinship_group = 2 then gross_charge * 1.1000
      else if kinship_group = 3 then gross_charge * 1.5882
      else gross_charge * 2.0000
    else if prior_wealth <= $4000000.00 then
      if kinship_group = 1 or kinship_group = 2 then gross_charge * 1.1500
      else if kinship_group = 3 then gross_charge * 1.5882
      else gross_charge * 2.0000
    else
      if kinship_group = 1 or kinship_group = 2 then gross_charge * 1.2000
      else if kinship_group = 3 then gross_charge * 1.5882
      else gross_charge * 2.0000
```
