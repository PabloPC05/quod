###### Artículo 2. Escala autonómica aplicable a la base liquidable general.

La escala autonómica aplicable a la base liquidable general del impuesto sobre la renta de las personas físicas será la siguiente:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| – | 0,00 | 12 450,00 | 9,00 |
| 12 450,00 | 1 120,50 | 5 257,20 | 12,00 |
| 17 707,20 | 1 751,36 | 15 300,00 | 14,00 |
| 33 007,20 | 3 893,36 | 20 400,00 | 19,20 |
| 53 407,20 | 7 810,16 | 16 592,80 | 21,50 |
| 70 000,00 | 11 377,62 | 20 000,00 | 22,50 |
| 90 000,00 | 15 877,62 | 85 000,00 | 25,00 |
| 175 000,00 | 37 127,62 | En adelante | 26,00 |

> <small>Se modifica por el art. único.1 de la Ley 3/2025, de 19 de noviembre. [Ref. BOE-A-2025-25707](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-25707)</small>

> <small>Se modifica por el art. 39.1 de la Ley 11/2014, de 29 de diciembre. [Ref. BOE-A-2015-1764](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1764).</small>



```catala-metadata
declaration scope ProgressiveScale
input base_amount content money
output scale_gross_tax content money
```

```catala
# Líneas 1 y 3: la escala se aplica a la base liquidable general; el artículo no añade
# aquí requisitos ni dependencias para determinar esa base.
# Líneas 5–14: cuota íntegra publicada, calculada por tramo con el tipo aplicable
# al resto de base. Los importes se mantienen sin redondeo intermedio.
# Líneas 15–16: notas de modificación; no son reglas.
# Pendiente: el texto no especifica redondeo ni tratamiento de importes negativos.
# La última fila se extiende «En adelante»; no queda tramo superior sin cubrir.

definition scale_gross_tax content money equals
  if base_amount <= 12450.00 then
    base_amount * 0.09
  else if base_amount <= 17707.20 then
    1120.50 + (base_amount - 12450.00) * 0.12
  else if base_amount <= 33007.20 then
    1751.36 + (base_amount - 17707.20) * 0.14
  else if base_amount <= 53407.20 then
    3893.36 + (base_amount - 33007.20) * 0.192
  else if base_amount <= 70000.00 then
    7810.16 + (base_amount - 53407.20) * 0.215
  else if base_amount <= 90000.00 then
    11377.62 + (base_amount - 70000.00) * 0.225
  else if base_amount <= 175000.00 then
    15877.62 + (base_amount - 90000.00) * 0.25
  else
    37127.62 + (base_amount - 175000.00) * 0.26
```
