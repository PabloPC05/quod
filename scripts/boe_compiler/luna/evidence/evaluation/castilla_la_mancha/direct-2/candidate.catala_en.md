###### Artículo 13 bis. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas.

La escala autonómica del Impuesto sobre la Renta de las Personas Físicas aplicable a la base liquidable general es la siguiente:

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |

> <small>Se añade por el art. 1 de la Ley 9/2014, de 4 de diciembre. [Ref. BOE-A-2015-1628](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1628).</small>



```catala-metadata
declaration scope ProgressiveScale
  input base_amount content money
  output scale_gross_tax content money
```

```catala
scope ProgressiveScale:
  input base_amount content money
  output scale_gross_tax content money

  # Línies 1-3: escala aplicable a la base liquidable general.
  # Línies 7-11: trams, quotes íntegres i tipus publicats.
  # Línia 12: nota informativa, no és una regla de càlcul.
  # Pendent: falta l'import de base_amount per obtenir una quota numèrica.
  scale_gross_tax =
    if base_amount <= 12450.00 EUR then
      base_amount * 9.50 / 100
    else if base_amount <= 20200.00 EUR then
      1182.75 EUR + (base_amount - 12450.00 EUR) * 12.00 / 100
    else if base_amount <= 35200.00 EUR then
      2112.75 EUR + (base_amount - 20200.00 EUR) * 15.00 / 100
    else if base_amount <= 60000.00 EUR then
      4362.75 EUR + (base_amount - 35200.00 EUR) * 18.50 / 100
    else
      8950.75 EUR + (base_amount - 60000.00 EUR) * 22.50 / 100
```
