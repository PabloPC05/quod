> Module Valencia_wealth_allowance

# ValenciaWealthAllowance

## CCAA_COMUNITAT_VALENCIANA (BOE-A-1998-8202)

###### Artículo 8. Mínimo exento.

La base imponible de los sujetos pasivos por obligación personal del impuesto que residan habitualmente en la Comunitat Valenciana se reduce, en concepto de mínimo exento, en 2.000.000 euros.

## Alcance técnico

Importe nominal del mínimo exento, sin calcular la base resultante. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope ValenciaWealthAllowance:
  input personal_obligation content boolean
  input habitual_residence_valencia content boolean
  output applicable content boolean
  output exemption content money
```

```catala
scope ValenciaWealthAllowance:
  definition applicable equals personal_obligation and habitual_residence_valencia
  definition exemption equals if applicable then $2000000.00 else $0.00
```
