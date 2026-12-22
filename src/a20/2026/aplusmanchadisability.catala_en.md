> Module Aplusmanchadisability

# AplusManchaDisability

## CCAA_CASTILLA_LA_MANCHA (BOE-A-2014-1368)

###### Artículo 15. Reducciones por discapacidad.

1\. En las adquisiciones «mortis causa» por personas con un grado de discapacidad acreditado igual o superior al 33 por ciento e inferior al 65 por ciento se aplicará una reducción de 125.000 euros. La reducción será de 225.000 euros para aquellas personas que acrediten un grado de discapacidad igual o superior 65 por ciento.

2\. Estas reducciones se aplicarán además de las que pudieran corresponder en función del grado de parentesco con el causante.

3\. Las reducciones de la base imponible reguladas en este artículo constituyen mejoras de las reducciones estatales, en los términos previstos en el artículo 48.1.a) de la Ley 22/2009, de 18 de diciembre.

## Contrato técnico

```catala-metadata
declaration scope AplusManchaDisability:
  input acquisition content integer
  input disability_kind content integer
  input degree content decimal
  input kinship_reduction content money
  output reduction content money
  output combined content money
```

```catala
scope AplusManchaDisability:
  definition reduction equals
    if acquisition = 1 and degree >= 0.33 and degree < 0.65 then $125000.00
    else if acquisition = 1 and degree >= 0.65 then $225000.00
    else $0.00

  definition combined equals kinship_reduction + reduction
```
