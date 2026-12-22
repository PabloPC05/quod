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
  definition applicable_rate equals if casino_game then (if base_amount <= $2,000,000.00 then 0.18000000 else (if base_amount <= $3,000,000.00 then 0.30000000 else (if base_amount <= $5,000,000.00 then 0.40000000 else (0.50000000)))) else 0.0
  definition scale_gross_tax equals if casino_game then $1.00 * ((Decimal.max of (0.0, (Decimal.min of ((decimal of base_amount), 2000000.00000000)) - 0.00)) * 0.18000000 + (Decimal.max of (0.0, (Decimal.min of ((decimal of base_amount), 3000000.00000000)) - 2000000.00)) * 0.30000000 + (Decimal.max of (0.0, (Decimal.min of ((decimal of base_amount), 5000000.00000000)) - 3000000.00)) * 0.40000000 + (Decimal.max of (0.0, (decimal of base_amount) - 5000000.00)) * 0.50000000) else $0
```
