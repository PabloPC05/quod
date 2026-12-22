> Module Aplusbalearsip

# AplusBalearsIp

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 9. Tipo de gravamen.

La base liquidable del impuesto se grava de acuerdo con la escala siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable desde (euros) | Cuota íntegra (euros) | Resto de base liquidable hasta (euros) | Tipo aplicable (%) |
| 0 | 0 | 170.472,04 | 0,28 |
| 170.472,04 | 477,32 | 170.465 | 0,41 |
| 340.937,04 | 1.176,23 | 340.932,71 | 0,69 |
| 681.869,75 | 3.528,67 | 654.869,76 | 1,24 |
| 1.336.739,51 | 11.649,06 | 1.390.739,49 | 1,79 |
| 2.727.479 | 36.543,30 | 2.727.479 | 2,35 |
| 5.454.958 | 100.639,06 | 5.454.957,99 | 2,90 |
| 10.909.915,99 | 258.832,84 | En adelante | 3,45 |

    > <small>Se modifica por la disposición final 2.9 de la Ley 12/2015, de 29 de diciembre. [Ref. BOE-A-2016-824](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-824).</small>

## Contrato técnico

```catala-metadata
declaration scope AplusBalearsIp:
  input taxable_base content money
  output gross_charge content money
```

```catala
scope AplusBalearsIp:
  definition gross_charge equals
    if taxable_base <= $170472.04 then
      taxable_base * 0.0028
    else if taxable_base <= $340937.04 then
      $477.32 + (taxable_base - $170472.04) * 0.0041
    else if taxable_base <= $681869.75 then
      $1176.23 + (taxable_base - $340937.04) * 0.0069
    else if taxable_base <= $1336739.51 then
      $3528.67 + (taxable_base - $681869.75) * 0.0124
    else if taxable_base <= $2727479.00 then
      $11649.06 + (taxable_base - $1336739.51) * 0.0179
    else if taxable_base <= $5454958.00 then
      $36543.30 + (taxable_base - $2727479.00) * 0.0235
    else if taxable_base <= $10909915.99 then
      $100639.06 + (taxable_base - $5454958.00) * 0.029
    else
      $258832.84 + (taxable_base - $10909915.99) * 0.0345
```
