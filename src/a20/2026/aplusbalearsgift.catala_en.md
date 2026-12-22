> Module Aplusbalearsgift

# AplusBalearsGift

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 51. Tarifa.

La cuota íntegra en las adquisiciones lucrativas entre vivos del impuesto sobre sucesiones y donaciones se obtendrá aplicando a la base liquidable, la siguiente escala:

| Base liquidable desde (euros) | Cuota íntegra (euros) | Resto de base liquidable hasta (euros) | Tipo aplicable (%) |
| --- | --- | --- | --- |
| 0 | 0 | 8.000 | 7,65 |
| 8.000 | 612 | 8.000 | 8,50 |
| 16.000 | 1.292 | 8.000 | 9,35 |
| 24.000 | 2.040 | 8.000 | 10,20 |
| 32.000 | 2.856 | 8.000 | 11,05 |
| 40.000 | 3.740 | 8.000 | 11,90 |
| 48.000 | 4.692 | 8.000 | 12,75 |
| 56.000 | 5.712 | 8.000 | 13,60 |
| 64.000 | 6.800 | 8.000 | 14,45 |
| 72.000 | 7.956 | 8.000 | 15,30 |
| 80.000 | 9.180 | 40.000 | 16,15 |
| 120.000 | 15.640 | 40.000 | 18,70 |
| 160.000 | 23.120 | 80.000 | 21,25 |
| 240.000 | 40.120 | 160.000 | 25,50 |
| 400.000 | 80.920 | 400.000 | 29,75 |
| 800.000 | 199.920 | En adelante | 34,00 |

## Contrato técnico

```catala-metadata
declaration scope AplusBalearsGift:
  input taxable_base content money
  output gross_charge content money
```

```catala
scope AplusBalearsGift:
  definition gross_charge equals
    if taxable_base < $8000.00 then
      taxable_base * 0.0765
    else if taxable_base < $16000.00 then
      $612.00 + (taxable_base - $8000.00) * 0.085
    else if taxable_base < $24000.00 then
      $1292.00 + (taxable_base - $16000.00) * 0.0935
    else if taxable_base < $32000.00 then
      $2040.00 + (taxable_base - $24000.00) * 0.102
    else if taxable_base < $40000.00 then
      $2856.00 + (taxable_base - $32000.00) * 0.1105
    else if taxable_base < $48000.00 then
      $3740.00 + (taxable_base - $40000.00) * 0.119
    else if taxable_base < $56000.00 then
      $4692.00 + (taxable_base - $48000.00) * 0.1275
    else if taxable_base < $64000.00 then
      $5712.00 + (taxable_base - $56000.00) * 0.136
    else if taxable_base < $72000.00 then
      $6800.00 + (taxable_base - $64000.00) * 0.1445
    else if taxable_base < $80000.00 then
      $7956.00 + (taxable_base - $72000.00) * 0.153
    else if taxable_base < $120000.00 then
      $9180.00 + (taxable_base - $80000.00) * 0.1615
    else if taxable_base < $160000.00 then
      $15640.00 + (taxable_base - $120000.00) * 0.187
    else if taxable_base < $240000.00 then
      $23120.00 + (taxable_base - $160000.00) * 0.2125
    else if taxable_base < $400000.00 then
      $40120.00 + (taxable_base - $240000.00) * 0.255
    else if taxable_base < $800000.00 then
      $80920.00 + (taxable_base - $400000.00) * 0.2975
    else
      $199920.00 + (taxable_base - $800000.00) * 0.34
```
