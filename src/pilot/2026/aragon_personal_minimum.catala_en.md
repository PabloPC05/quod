> Module Aragon_personal_minimum

# AragonPersonalMinimum

## CCAA_ARAGON (BOA-d-2005-90006)

###### Artículo 150-2. Mínimo exento.

En el supuesto de obligación personal por el Impuesto sobre el Patrimonio, la base imponible se reducirá, en concepto de mínimo exento, en 700.000 euros.

## Alcance técnico

Importe nominal del mínimo exento en obligación personal (personal_liability). No liquidar el impuesto. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AragonPersonalMinimum:
  input personal_liability content boolean
  output applicable content boolean
  output minimum_amount content money
```

```catala
scope AragonPersonalMinimum:
  definition applicable equals personal_liability
  definition minimum_amount equals if applicable then $700000.00 else $0.00
```
