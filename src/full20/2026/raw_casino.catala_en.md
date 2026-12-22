> Module Raw_casino

# R20-01

###### Artículo 140-6. Tasa fiscal sobre el juego relativa a casinos.

El tipo impositivo aplicable a la modalidad de juego celebrado en casinos será el que resulte de la siguiente escala de tarifas:

|  |  |
| --- | --- |
| Porción de la BI comprendida entre (euros) | Tipo reducido aplicable (porcentaje) |
| 0 y 2.000.000 | 18 por 100 |
| 2.000.000,01 y 3.000.000 | 30 por 100 |
| 3.000.000,01 y 5.000.000 | 40 por 100 |
| Más de 5.000.000 | 50 por 100 |

    > <small>Se modifica por el art. 4.5 de la Ley 10/2012, de 27 de diciembre. [Ref. BOE-A-2013-1424](https://www.boe.es/buscar/doc.php?id=BOE-A-2013-1424).</small>

    > <small>Se añade por el art. 7.2 de la Ley 3/2012, de 8 de marzo. [Ref. BOE-A-2012-5203](https://www.boe.es/buscar/doc.php?id=BOE-A-2012-5203).</small>

    > <small>Su anterior numeración era art. 140-3.</small>

```catala-metadata
declaration scope RawCasino:
  input casino_game content boolean
  input base_amount content money
  output applicable_rate content decimal
  output scale_gross_tax content money

```

```catala
scope RawCasino:
  input casino_game content boolean
  input base_amount content money
  output applicable_rate content decimal
  output scale_gross_tax content money

  definition applicable_rate equals
    if not casino_game then 0
    else if base_amount <= 2000000€ then 0.18
    else if base_amount <= 3000000€ then 0.30
    else if base_amount <= 5000000€ then 0.40
    else 0.50

  definition scale_gross_tax equals
    if not casino_game then 0€
    else
      (decimal of min(base_amount, 2000000€) * 0.18
       + decimal of max(min(base_amount - 2000000€, 1000000€), 0€) * 0.30
       + decimal of max(min(base_amount - 3000000€, 2000000€), 0€) * 0.40
       + decimal of max(base_amount - 5000000€, 0€) * 0.50)
      as money

  # El artículo 140-7 permite modificar tipos y cuotas en las Leyes de Presupuestos; no se aporta una modificación aplicable al ejercicio 2026.
  # El artículo 134.7 de la Constitución se menciona, pero su contenido no está disponible en la remisión.
```
