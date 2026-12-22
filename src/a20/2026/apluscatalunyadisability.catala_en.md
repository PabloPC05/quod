> Module Apluscatalunyadisability

# AplusCatalunyaDisability

## CCAA_CATALUNA (BOE-A-2024-6951)

###### Artículo 631-3. Reducción por discapacidad.

Junto con las reducciones que puedan corresponder en función del grado de parentesco entre el adquirente y el causante, en las adquisiciones por causa de muerte por parte de personas con discapacidad física, psíquica o sensorial con un grado de discapacidad igual o superior al 33 % se aplica una reducción de 275.000 euros. Si el grado de discapacidad es igual o superior al 65 %, la reducción es de 650.000 euros. A tales efectos, los grados de discapacidad son los que se establezcan de acuerdo con el baremo a que se refiere la normativa estatal que establece el procedimiento para el reconocimiento, declaración y calificación del grado de discapacidad.

## Contrato técnico

```catala-metadata
declaration scope AplusCatalunyaDisability:
  input acquisition content integer
  input disability_kind content integer
  input degree content decimal
  input kinship_reduction content money
  output reduction content money
  output combined content money
```

```catala
scope AplusCatalunyaDisability:
  definition reduction equals
    if acquisition = 1 and (disability_kind = 1 or disability_kind = 2 or disability_kind = 3) and degree >= 0.65 then
      $650000.00
    else if acquisition = 1 and (disability_kind = 1 or disability_kind = 2 or disability_kind = 3) and degree >= 0.33 then
      $275000.00
    else
      $0.00

  definition combined equals kinship_reduction + reduction
```
