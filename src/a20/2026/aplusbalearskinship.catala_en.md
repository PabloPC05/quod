> Module Aplusbalearskinship

# AplusBalearsKinship

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 21. Reducción por parentesco.

Por razón del parentesco con el causante, se aplicará la reducción que corresponda de las siguientes:

a) Grupo I. Adquisiciones por descendientes menores de 21 años: 25.000 euros, más 6.250 euros por cada año menor de 21 que tenga el causahabiente. La reducción, sin embargo, no puede exceder de 50.000 euros.

b) Grupo II. Adquisiciones por descendientes de 21 o más años, cónyuges y ascendientes: 25.000 euros.

c) Grupo III. Adquisiciones por colaterales de segundo y tercer grado, ascendientes y descendientes por afinidad: 8.000 euros.

d) Grupo IV. Adquisiciones por colaterales de cuarto grado, grados más distantes y extraños: 1.000 euros.

## Contrato técnico

```catala-metadata
declaration scope AplusBalearsKinship:
  input relationship content integer
  input degree content integer
  input age content integer
  output kinship_group content integer
  output reduction content money
```

```catala
scope AplusBalearsKinship:
  definition kinship_group equals
    if relationship = 1 and age < 21 then 1
    else if relationship = 1 or relationship = 2 or relationship = 3 then 2
    else if (relationship = 4 and (degree = 2 or degree = 3)) or relationship = 5 or relationship = 6 then 3
    else 4

  definition reduction equals
    if relationship = 1 and age < 21 then
      if $25000.00 + ($6250.00 * (21 - age)) > $50000.00 then $50000.00
      else $25000.00 + ($6250.00 * (21 - age))
    else if relationship = 1 or relationship = 2 or relationship = 3 then $25000.00
    else if (relationship = 4 and (degree = 2 or degree = 3)) or relationship = 5 or relationship = 6 then $8000.00
    else $1000.00
```
