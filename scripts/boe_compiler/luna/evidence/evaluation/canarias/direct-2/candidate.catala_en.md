###### Artículo 18 bis. Escala autonómica.

La escala autonómica aplicable a la base liquidable general, a la que se refiere el artículo 74.1 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, en redacción dada por la Ley 39/2010, de 22 de diciembre, de Presupuestos Generales del Estado para el año 2011, será la siguiente:

| Tramos | Base liquidable – Desde euros | Cuota íntegra – En euros | Resto base liquidable – Hasta euros | Tipo aplicable – % |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 13.748,00 | 9,00 |
| 2 | 13.748,00 | 1.237,32 | 5.674,00 | 11,50 |
| 3 | 19.422,00 | 1.889,83 | 16.502,00 | 14,00 |
| 4 | 35.924,00 | 4.200,11 | 21.642,00 | 18,50 |
| 5 | 57.566,00 | 8.203,88 | 35.702,00 | 23,50 |
| 6 | 93.268,00 | 16.593,85 | 30.477,00 | 25,00 |
| 7 | 123.745,00 | 24.213,1 | en adelante | 26,00 |

> <small>Se modifica, con efectos de 1 de enero de 2025, por la disposición final 11.17 de la Ley 9/2025, de 23 de diciembre. [Ref. BOE-A-2026-7560](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-7560)</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2024, por la disposición final 10.23 de la Ley 5/2024, de 26 de diciembre. [Ref. BOE-A-2025-4913](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-4913)</small>

> <small>Se modifica por la disposición final 7.6 de la Ley 19/2019, de 30 de diciembre. [Ref. BOE-A-2020-1566](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1566)</small>

> <small>Se modifica por la disposición final 8.2 de la Ley 7/2018, de 28 de diciembre. [Ref. BOE-A-2019-860](https://www.boe.es/buscar/doc.php?id=BOE-A-2019-860)</small>

> <small>Se modifica por la disposición final 2.1 de la Ley 11/2014, de 26 de diciembre. [Ref. BOE-A-2015-1113](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1113).</small>

> <small>Se modifica por el art. 45.12 de la Ley 4/2012, de 25 de junio. [Ref. BOE-A-2012-9282](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-9282).</small>

> <small>Esta modificación tiene efectos desde el 1 de enero de 2012, según establece la disposición final 9.2.</small>

> <small>Se añade por el art. 3.4 de la Ley 11/2011, de 28 de diciembre. [Ref. BOE-A-2012-1256#a3](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-1256).</small>



```catala-metadata
scope ProgressiveScale
input base_amount content money
output scale_gross_tax content money
```

```catala
# Línies 1–3: escala aplicable a la base liquidable general, amb remissió a l'article 74.1 de la Llei 35/2006. La pertinença de base_amount a aquesta base i la remissió no es poden donar per complertes.
# Línies 5–13: trams, quotes íntegres, restes i tipus publicats. S'apliquen les quotes inicials i el tipus de cada tram al seu excés.
# Línies 15–29: notes de modificació i efectes; no són regles de càlcul. El text no permet determinar la vigència temporal aplicable.
# No s'expressen excepcions en les línies 1–29. La qualificació de base liquidable general i la dependència de l'article 74.1 resten pendents.
scope ProgressiveScale:
  definition scale_gross_tax equals
    if base_amount <= 13748 EUR then
      base_amount * 9 / 100
    else if base_amount <= 19422 EUR then
      1237.32 EUR + (base_amount - 13748 EUR) * 11.5 / 100
    else if base_amount <= 35924 EUR then
      1889.83 EUR + (base_amount - 19422 EUR) * 14 / 100
    else if base_amount <= 57566 EUR then
      4200.11 EUR + (base_amount - 35924 EUR) * 18.5 / 100
    else if base_amount <= 93268 EUR then
      8203.88 EUR + (base_amount - 57566 EUR) * 23.5 / 100
    else if base_amount <= 123745 EUR then
      16593.85 EUR + (base_amount - 93268 EUR) * 25 / 100
    else
      24213.1 EUR + (base_amount - 123745 EUR) * 26 / 100
```
