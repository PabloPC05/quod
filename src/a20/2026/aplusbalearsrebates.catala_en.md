> Module Aplusbalearsrebates

# AplusBalearsRebates

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 35. Cuota bonificada.

En las adquisiciones por causa de muerte, la cuota bonificada será el resultado de aplicar sobre la cuota íntegra corregida las bonificaciones estatales que procedan y, posteriormente, las establecidas en esta subsección.

## Contrato técnico

```catala-metadata
declaration scope AplusBalearsRebates:
  input corrected_charge content money
  input state_amount content money
  input regional_amount content money
  output after_state content money
  output rebated_charge content money
```

```catala
scope AplusBalearsRebates:
  definition after_state equals corrected_charge - state_amount
  definition rebated_charge equals after_state - regional_amount
```
