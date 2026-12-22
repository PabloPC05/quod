> Module Aplusmurciaip

# AplusMurciaIp

## CCAA_MURCIA (BOE-A-2011-10542)

###### Artículo 13. Tipo de gravamen.

Con efectos desde el 1 de enero de 2025, la cuota íntegra del impuesto regulada en el artículo 30 de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio, se obtendrá aplicando a la base liquidable los tipos que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 167.129,45 | 0,2 |
| 167.129,45 | 334,26 | 167.123,43 | 0,3 |
| 334.252,88 | 835,63 | 334.246,87 | 0,5 |
| 668.499,75 | 2.506,86 | 668.499,76 | 0,9 |
| 1.336.999,51 | 8.523,36 | 1.336.999,50 | 1,3 |
| 2.673.999,01 | 25.904,35 | 2.673.999,02 | 1,7 |
| 5.347.998,03 | 71.362,33 | 5.347.998,03 | 2,1 |
| 10.695.996,06 | 183.670,29 | En adelante | 3,5 |

    > <small>Se modifica, con efectos de 1 de enero de 2025, por el art. 55.17 de la Ley 3/2025, de 23 de julio. [Ref. BOE-A-2025-16147](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-16147)</small>

    > <small>Se modifica por el art. 1.6 de la Ley 6/2013, de 8 de julio. [Ref. BOE-A-2013-8990](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-8990).</small>

    > <small>Se añade por el art. 1.2 y 1.7 de la Ley 14/2012, de 27 de diciembre. [Ref. BOE-A-2013-1927](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-1927).</small>

    > <small>Su anterior numeración era art. 9.bis.</small>

## Contrato técnico

```catala-metadata
declaration scope AplusMurciaIp:
  input taxable_base content money
  output gross_charge content money
```

```catala
scope AplusMurciaIp:
  definition gross_charge equals
    if taxable_base <= $167129.45 then
      taxable_base * 0.002
    else if taxable_base <= $334252.88 then
      $334.26 + (taxable_base - $167129.45) * 0.003
    else if taxable_base <= $668499.75 then
      $835.63 + (taxable_base - $334252.88) * 0.005
    else if taxable_base <= $1336999.51 then
      $2506.86 + (taxable_base - $668499.75) * 0.009
    else if taxable_base <= $2673999.01 then
      $8523.36 + (taxable_base - $1336999.51) * 0.013
    else if taxable_base <= $5347998.03 then
      $25904.35 + (taxable_base - $2673999.01) * 0.017
    else if taxable_base <= $10695996.06 then
      $71362.33 + (taxable_base - $5347998.03) * 0.021
    else
      $183670.29 + (taxable_base - $10695996.06) * 0.035
```
