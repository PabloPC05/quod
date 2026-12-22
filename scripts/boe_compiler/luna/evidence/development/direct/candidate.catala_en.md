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

```catala-metadata
scope ProgressiveScale
input base_amount content money
output scale_gross_tax content money
```

```catala
scope ProgressiveScale:
  # Línia 3: la tarifa s'aplica sobre la base liquidable.
  # Línies 6-16: llindars, quotes acumulades i tipus marginals de l'escala.
  # La conversió percentual es fa en cada tram sense arrodoniment intermedi.
  # Pendent: remissió a l'article 21.1 de la Llei 29/1987 (línia 3);
  # el text no aporta els requisits d'aquesta remissió ni defineix la base liquidable.
  # Pendent: el text no especifica el tractament de bases negatives.

  output scale_gross_tax content money =
    if base_amount <= 8000 then
      base_amount * 7 / 100
    else if base_amount <= 15000 then
      560 + (base_amount - 8000) * 8 / 100
    else if base_amount <= 30000 then
      1120 + (base_amount - 15000) * 10 / 100
    else if base_amount <= 50000 then
      2620 + (base_amount - 30000) * 12 / 100
    else if base_amount <= 70000 then
      5020 + (base_amount - 50000) * 14 / 100
    else if base_amount <= 100000 then
      7820 + (base_amount - 70000) * 16 / 100
    else if base_amount <= 150000 then
      12620 + (base_amount - 100000) * 18 / 100
    else if base_amount <= 200000 then
      21620 + (base_amount - 150000) * 20 / 100
    else if base_amount <= 400000 then
      31620 + (base_amount - 200000) * 22 / 100
    else if base_amount <= 800000 then
      75620 + (base_amount - 400000) * 24 / 100
    else
      171620 + (base_amount - 800000) * 26 / 100
```

