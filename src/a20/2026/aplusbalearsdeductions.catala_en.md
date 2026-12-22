> Module Aplusbalearsdeductions

# AplusBalearsDeductions

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 37. Cuota líquida.

En las adquisiciones por causa de muerte, la cuota líquida será el resultado de aplicar sobre la cuota bonificada las deducciones estatales que procedan y, posteriormente, las establecidas en esta subsección.

## Contrato técnico

```catala-metadata
declaration scope AplusBalearsDeductions:
  input rebated_charge content money
  input state_amount content money
  input regional_amount content money
  output after_state content money
  output net_charge content money
```

```catala
scope AplusBalearsDeductions:
  definition after_state equals rebated_charge - state_amount
  definition net_charge equals after_state - regional_amount
```
