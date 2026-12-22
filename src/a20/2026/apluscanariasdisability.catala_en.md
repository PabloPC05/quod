> Module Apluscanariasdisability

# AplusCanariasDisability

## CCAA_CANARIAS (BOC-j-2009-90008)

###### Artículo 20 bis. Reducción por discapacidad.

1\. En las adquisiciones mortis causa por parte de personas con discapacidad física, psíquica o sensorial, con un grado de discapacidad igual o superior al 33 por ciento e inferior al 65 por ciento, se aplica una reducción de 72.000 euros. Caso de que el grado de discapacidad sea igual o superior al 65 por ciento, se aplicará una reducción de 400.000 euros.

A los efectos de la presente reducción, los grados de discapacidad son los que establezca la normativa general de la Seguridad Social.

2\. La reducción establecida por el presente artículo es compatible con la que en su caso corresponda por razón de parentesco.

    > <small>Se añade por el art. 46 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

## Contrato técnico

```catala-metadata
declaration scope AplusCanariasDisability:
  input acquisition content integer
  input disability_kind content integer
  input degree content decimal
  input kinship_reduction content money
  output reduction content money
  output combined content money
```

```catala
scope AplusCanariasDisability:
  definition reduction equals
    if acquisition = 1 and (disability_kind = 1 or disability_kind = 2 or disability_kind = 3) and degree >= 0.65 then $400000.00
    else if acquisition = 1 and (disability_kind = 1 or disability_kind = 2 or disability_kind = 3) and degree >= 0.33 and degree < 0.65 then $72000.00
    else $0.00

  definition combined equals kinship_reduction + reduction
```
