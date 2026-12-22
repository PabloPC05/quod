> Module Aplusandaluciaisd

# AplusAndaluciaIsd

## CCAA_ANDALUCIA (BOE-A-2021-17915)

###### Artículo 37. Tarifa.

La cuota íntegra del impuesto regulada en el artículo 21.1 de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, se obtendrá aplicando sobre la base liquidable los tipos de gravamen que se indican en la siguiente escala:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 8.000 | 7 |
| 8.000 | 560 | 7.000 | 8 |
| 15.000 | 1.120 | 15.000 | 10 |
| 30.000 | 2.620 | 20.000 | 12 |
| 50.000 | 5.020 | 20.000 | 14 |
| 70.000 | 7.820 | 30.000 | 16 |
| 100.000 | 12.620 | 50.000 | 18 |
| 150.000 | 21.620 | 50.000 | 20 |
| 200.000 | 31.620 | 200.000 | 22 |
| 400.000 | 75.620 | 400.000 | 24 |
| 800.000 | 171.620 | En adelante | 26 |

#### Sección 4.ª Cuota tributaria

## Contrato técnico

```catala-metadata
declaration scope AplusAndaluciaIsd:
  input taxable_base content money
  output gross_charge content money
```

```catala
scope AplusAndaluciaIsd:
  definition gross_charge equals
    if taxable_base <= $8,000.00 then
      taxable_base * 0.07
    else if taxable_base <= $15,000.00 then
      $560.00 + (taxable_base - $8,000.00) * 0.08
    else if taxable_base <= $30,000.00 then
      $1,120.00 + (taxable_base - $15,000.00) * 0.10
    else if taxable_base <= $50,000.00 then
      $2,620.00 + (taxable_base - $30,000.00) * 0.12
    else if taxable_base <= $70,000.00 then
      $5,020.00 + (taxable_base - $50,000.00) * 0.14
    else if taxable_base <= $100,000.00 then
      $7,820.00 + (taxable_base - $70,000.00) * 0.16
    else if taxable_base <= $150,000.00 then
      $12,620.00 + (taxable_base - $100,000.00) * 0.18
    else if taxable_base <= $200,000.00 then
      $21,620.00 + (taxable_base - $150,000.00) * 0.20
    else if taxable_base <= $400,000.00 then
      $31,620.00 + (taxable_base - $200,000.00) * 0.22
    else if taxable_base <= $800,000.00 then
      $75,620.00 + (taxable_base - $400,000.00) * 0.24
    else
      $171,620.00 + (taxable_base - $800,000.00) * 0.26
```
