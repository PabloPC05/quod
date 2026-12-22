> Module Aplusasturiasip

# AplusAsturiasIp

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 15. Escala aplicable a la base liquidable.

La cuota íntegra del impuesto regulada en el artículo 30 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se obtendrá aplicando a la base liquidable los tipos que se indican en la siguiente escala:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0,00 |  | 167.129,45 | 0,22 |
| 167.129,45 | 367,68 | 167.123,43 | 0,33 |
| 334.252,88 | 919,19 | 334.246,87 | 0,56 |
| 668.499,75 | 2.790,97 | 668.499,76 | 1,02 |
| 1.336.999,51 | 9.609,67 | 1.336.999,50 | 1,48 |
| 2.673.999,01 | 29.397,26 | 2.673.999,02 | 1,97 |
| 5.347.998,03 | 82.075,05 | 5.347.998,03 | 2,48 |
| 10.695.996,06 | 214.705,40 | en adelante | 3,00 |

## Contrato técnico

```catala-metadata
declaration scope AplusAsturiasIp:
  input taxable_base content money
  output gross_charge content money
```

```catala
scope AplusAsturiasIp:
  definition gross_charge equals
    if taxable_base < $167129.45 then
      taxable_base * 0.0022
    else if taxable_base < $334252.88 then
      $367.68 + (taxable_base - $167129.45) * 0.0033
    else if taxable_base < $668499.75 then
      $919.19 + (taxable_base - $334252.88) * 0.0056
    else if taxable_base < $1336999.51 then
      $2790.97 + (taxable_base - $668499.75) * 0.0102
    else if taxable_base < $2673999.01 then
      $9609.67 + (taxable_base - $1336999.51) * 0.0148
    else if taxable_base < $5347998.03 then
      $29397.26 + (taxable_base - $2673999.01) * 0.0197
    else if taxable_base < $10695996.06 then
      $82075.05 + (taxable_base - $5347998.03) * 0.0248
    else
      $214705.40 + (taxable_base - $10695996.06) * 0.03
```
