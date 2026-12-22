> Module Canarias_wealth_allowance

# CanariasWealthAllowance

## CCAA_CANARIAS (BOC-j-2009-90008)

###### Artículo 29. Base liquidable en el Impuesto sobre el Patrimonio.

En el supuesto de obligación personal, la base liquidable del Impuesto sobre Patrimonio se reducirá, en concepto de mínimo exento, en 700.000 euros.

## Alcance técnico

Importe nominal del mínimo exento en este supuesto, sin determinar la base resultante. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CanariasWealthAllowance:
  input personal_obligation content boolean
  output applicable content boolean
  output exemption content money
```

```catala
scope CanariasWealthAllowance:
  definition applicable equals personal_obligation
  definition exemption equals if personal_obligation then $700000.00 else $0.00
```
