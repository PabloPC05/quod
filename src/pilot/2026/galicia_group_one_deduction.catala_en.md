> Module Galicia_group_one_deduction

# GaliciaGroupOneDeduction

## CCAA_GALICIA (BOE-A-2011-18161)

###### Artículo 11. Deducciones en la cuota tributaria.

En las adquisiciones mortis causa por sujetos pasivos incluidos en el Grupo I del artículo 6.Dos del presente texto refundido, incluidas las cantidades percibidas por las personas beneficiarias de seguros sobre la vida, se practicará una deducción del 99 % del importe de la cuota.

## Alcance técnico

group_one acredita el grupo I definido por el artículo 6.Dos. Se distinguen las adquisiciones mortis causa y, como alternativa incluida en el artículo, el seguro de vida por fallecimiento. Devolver el importe de la bonificación o deducción sobre la cuota imputable tax_charge. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope GaliciaGroupOneDeduction:
  input group_one content boolean
  input inheritance content boolean
  input life_insurance_death content boolean
  input tax_charge content money
  output applicable content boolean
  output relief content money
```

```catala
scope GaliciaGroupOneDeduction:
  definition applicable equals group_one and (inheritance or life_insurance_death)
  definition relief equals if applicable then tax_charge * 0.99 else $0.00
```
