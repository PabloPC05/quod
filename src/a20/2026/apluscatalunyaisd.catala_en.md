> Module Apluscatalunyaisd

# AplusCatalunyaIsd

## CCAA_CATALUNA (BOE-A-2024-6951)

###### Artículo 633-1. Tarifa general.

La cuota íntegra del impuesto sobre sucesiones y donaciones se obtiene como resultado de aplicar a la base liquidable la siguiente escala:

| Base liquidable Hasta (euros) | Cuota íntegra (euros) | Resto base liquidable Hasta (euros) | Tipo aplicable (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 50.000,00 | 7 |
| 50.000,00 | 3.500,00 | 150.000,00 | 11 |
| 150.000,00 | 14.500,00 | 400.000,00 | 17 |
| 400.000,00 | 57.000,00 | 800.000,00 | 24 |
| 800.000,00 | 153.000,00 | En adelante | 32 |

## Contrato técnico

```catala-metadata
declaration scope AplusCatalunyaIsd:
  input taxable_base content money
  output gross_charge content money
```

```catala
scope AplusCatalunyaIsd:
  definition gross_charge equals
    if taxable_base <= $50000.00 then
      taxable_base * 0.07
    else if taxable_base <= $150000.00 then
      $3500.00 + (taxable_base - $50000.00) * 0.11
    else if taxable_base <= $400000.00 then
      $14500.00 + (taxable_base - $150000.00) * 0.17
    else if taxable_base <= $800000.00 then
      $57000.00 + (taxable_base - $400000.00) * 0.24
    else
      $153000.00 + (taxable_base - $800000.00) * 0.32
```
