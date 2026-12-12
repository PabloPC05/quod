> Using Galicia_isd_multiplier_coefficient
> Using Isd_state_tariff_and_tax

# Tests de frontera — `Galicia_isd_multiplier_coefficient` (W5-ISD-GA-06, art. 10 del Decreto Legislativo 1/2011 de Galicia)

Cubre la tabla del art. 10 —cuatro tramos de patrimonio preexistente por tres columnas de
coeficiente—, la lectura del coeficiente a partir de `relationship_group` y `preexisting_wealth`, y
la cuota tributaria que resulta de aplicarlo a la cuota íntegra.

Umbrales: los tres límites de tramo del texto fijado en `sources/ccaa/2026/galicia/BOE-A-2011-18161.md`
—`$402,678.11`, `$2,007,380.43` y `$4,020,770.98`— y el suelo `$0`. Cada límite `u` se prueba en
`u - $0.01`, `u` y `u + $0.01`, y el suelo en `$0` y `$0.01`, sobre las dos columnas que cambian de
coeficiente (III y IV): en `u = $0` no se evalúa `u - $0.01` porque el punto inferior sería un
importe negativo, que no es un patrimonio preexistente. La columna de los grupos I y II se prueba en
los cuatro tramos, porque su coeficiente constante es una afirmación del texto que hay que fijar.

Los importes esperados se calculan desde la tabla del BOE, no desde el código del módulo: en cada
límite el coeficiente es el del tramo inferior (`ADR 003` §1.2), de modo que el céntimo que falta o
que sobra en la frontera no cambia de coeficiente, y la cuota es el producto de la cuota íntegra por
el coeficiente del tramo, redondeado una sola vez al céntimo.

## 1. La tabla del art. 10, tramo a tramo

`1` en los cuatro tramos de los grupos I y II, `1,5882` / `1,6676` / `1,7471` / `1,9059` en el III y
`2` / `2,1` / `2,2` / `2,4` en el IV. Cada caso fija un tramo interior de su columna, de modo que una
errata en un límite o en un coeficiente rompe el caso.

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_I_Tramo_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_I_Tramo_1:
  # Art. 10, columna «I y II», tramo «De 0 a 402.678,11»: coeficiente 1.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.0000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_II_Tramo_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_II_Tramo_2:
  # Art. 10, columna «I y II», tramo «De más de 402.678,11 a 2.007.380,43»: sigue en 1, frente al
  # 1,0500 del art. 22.2 estatal.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,000,000.00
  assertion result.multiplier_coefficient = 1.0000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_I_Tramo_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_I_Tramo_3:
  # Art. 10, columna «I y II», tramo «De más de 2.007.380,43 a 4.020.770,98»: sigue en 1, frente al
  # 1,1000 del art. 22.2 estatal.
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $3,000,000.00
  assertion result.multiplier_coefficient = 1.0000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_II_Tramo_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_II_Tramo_4:
  # Art. 10, columna «I y II», tramo «Más de 4.020.770,98»: sigue en 1, frente al 1,2000 estatal.
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $5,000,000.00
  assertion result.multiplier_coefficient = 1.0000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_III_Tramo_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_III_Tramo_1:
  # Art. 10, columna «III», tramo «De 0 a 402.678,11»: coeficiente 1,5882.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_III_Tramo_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_III_Tramo_2:
  # Art. 10, columna «III», tramo «De más de 402.678,11 a 2.007.380,43»: coeficiente 1,6676.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,000,000.00
  assertion result.multiplier_coefficient = 1.6676
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_III_Tramo_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_III_Tramo_3:
  # Art. 10, columna «III», tramo «De más de 2.007.380,43 a 4.020.770,98»: coeficiente 1,7471.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,000,000.00
  assertion result.multiplier_coefficient = 1.7471
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_III_Tramo_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_III_Tramo_4:
  # Art. 10, columna «III», tramo «Más de 4.020.770,98»: coeficiente 1,9059.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $5,000,000.00
  assertion result.multiplier_coefficient = 1.9059
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_IV_Tramo_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_IV_Tramo_1:
  # Art. 10, columna «IV», tramo «De 0 a 402.678,11»: el texto publica «2», que es 2,0000.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 2.0000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_IV_Tramo_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_IV_Tramo_2:
  # Art. 10, columna «IV», tramo «De más de 402.678,11 a 2.007.380,43»: el texto publica «2,1».
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $1,000,000.00
  assertion result.multiplier_coefficient = 2.1000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_IV_Tramo_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_IV_Tramo_3:
  # Art. 10, columna «IV», tramo «De más de 2.007.380,43 a 4.020.770,98»: el texto publica «2,2».
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $3,000,000.00
  assertion result.multiplier_coefficient = 2.2000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Grupo_IV_Tramo_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Grupo_IV_Tramo_4:
  # Art. 10, columna «IV», tramo «Más de 4.020.770,98»: el texto publica «2,4».
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $5,000,000.00
  assertion result.multiplier_coefficient = 2.4000
```

## 2. Fronteras del patrimonio preexistente

Los tres límites de la tabla, en las dos columnas que cambian de coeficiente. En `u` el coeficiente
es el del tramo inferior: el texto dice «De más de» en el tramo siguiente (`ADR 003` §1.2).

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_402678_11_III_Menos:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_402678_11_III_Menos:
  # u = $402,678.11, grupo III, en u - $0.01: primer tramo, 1,5882.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.10
  assertion result.multiplier_coefficient = 1.5882
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_402678_11_III_Igual:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_402678_11_III_Igual:
  # u = $402,678.11, grupo III, en u: «De 0 a 402.678,11» incluye el límite, así que sigue 1,5882.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 1.5882
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_402678_11_III_Mas:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_402678_11_III_Mas:
  # u = $402,678.11, grupo III, en u + $0.01: segundo tramo, 1,6676.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 1.6676
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_402678_11_IV_Menos:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_402678_11_IV_Menos:
  # u = $402,678.11, grupo IV, en u - $0.01: primer tramo, 2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.10
  assertion result.multiplier_coefficient = 2.0000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_402678_11_IV_Igual:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_402678_11_IV_Igual:
  # u = $402,678.11, grupo IV, en u: el límite pertenece al tramo inferior, 2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.11
  assertion result.multiplier_coefficient = 2.0000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_402678_11_IV_Mas:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_402678_11_IV_Mas:
  # u = $402,678.11, grupo IV, en u + $0.01: segundo tramo, 2,1.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 2.1000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_2007380_43_III_Menos:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_2007380_43_III_Menos:
  # u = $2,007,380.43, grupo III, en u - $0.01: segundo tramo, 1,6676.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.42
  assertion result.multiplier_coefficient = 1.6676
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_2007380_43_III_Igual:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_2007380_43_III_Igual:
  # u = $2,007,380.43, grupo III, en u: «De más de 402.678,11 a 2.007.380,43» incluye el límite.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 1.6676
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_2007380_43_III_Mas:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_2007380_43_III_Mas:
  # u = $2,007,380.43, grupo III, en u + $0.01: tercer tramo, 1,7471.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 1.7471
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_2007380_43_IV_Menos:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_2007380_43_IV_Menos:
  # u = $2,007,380.43, grupo IV, en u - $0.01: segundo tramo, 2,1.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.42
  assertion result.multiplier_coefficient = 2.1000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_2007380_43_IV_Igual:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_2007380_43_IV_Igual:
  # u = $2,007,380.43, grupo IV, en u: 2,1.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.43
  assertion result.multiplier_coefficient = 2.1000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_2007380_43_IV_Mas:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_2007380_43_IV_Mas:
  # u = $2,007,380.43, grupo IV, en u + $0.01: tercer tramo, 2,2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 2.2000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_4020770_98_III_Menos:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_4020770_98_III_Menos:
  # u = $4,020,770.98, grupo III, en u - $0.01: tercer tramo, 1,7471.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.97
  assertion result.multiplier_coefficient = 1.7471
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_4020770_98_III_Igual:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_4020770_98_III_Igual:
  # u = $4,020,770.98, grupo III, en u: el límite cierra el tercer tramo, 1,7471.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 1.7471
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_4020770_98_III_Mas:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_4020770_98_III_Mas:
  # u = $4,020,770.98, grupo III, en u + $0.01: tramo «Más de», 1,9059.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.9059
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_4020770_98_IV_Menos:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_4020770_98_IV_Menos:
  # u = $4,020,770.98, grupo IV, en u - $0.01: tercer tramo, 2,2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.97
  assertion result.multiplier_coefficient = 2.2000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_4020770_98_IV_Igual:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_4020770_98_IV_Igual:
  # u = $4,020,770.98, grupo IV, en u: 2,2.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.98
  assertion result.multiplier_coefficient = 2.2000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_4020770_98_IV_Mas:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_4020770_98_IV_Mas:
  # u = $4,020,770.98, grupo IV, en u + $0.01: tramo «Más de», 2,4.
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 2.4000
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_Zero_III_Igual:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_Zero_III_Igual:
  # u = $0, grupo III, en u: primer tramo, 1,5882. No se evalúa u - $0.01 porque el punto inferior
  # sería un patrimonio preexistente negativo.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Frontera_Zero_III_Mas:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdMultiplierCoefficient

scope Test_W5ISDGA06_Frontera_Zero_III_Mas:
  # u = $0, grupo III, en u + $0.01: sigue en el primer tramo, 1,5882.
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.01
  assertion result.multiplier_coefficient = 1.5882
```

## 3. La cuota tributaria

El producto de la cuota íntegra por el coeficiente, con el sufijo del art. 10: el coeficiente del
tramo que corresponda, aplicado una sola vez y redondeado al céntimo.

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Grupo_I_Coincide_Con_Integra:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Grupo_I_Coincide_Con_Integra:
  # Art. 10: en el grupo I el coeficiente es 1 en el tramo «Más de 4.020.770,98», así que la cuota
  # tributaria coincide con la cuota íntegra.
  definition result.gross_tax equals $73,456.78
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $73,456.78
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Grupo_II_Coincide_Con_Integra:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Grupo_II_Coincide_Con_Integra:
  # Art. 10: en el grupo II el coeficiente también es 1 en los cuatro tramos.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,000,000.00
  assertion result.multiplier_coefficient = 1.0000
  assertion result.tax_liability = $100,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Grupo_III_Tramo_1:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Grupo_III_Tramo_1:
  # Art. 10, grupo III, primer tramo: 1,5882 × 100.000,00 = 158.820,00.
  definition result.gross_tax equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $158,820.00
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Grupo_III_Tramo_2:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Grupo_III_Tramo_2:
  # Art. 10, grupo III, segundo tramo: 1,6676 × 50.000,00 = 83.380,00.
  definition result.gross_tax equals $50,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $402,678.12
  assertion result.multiplier_coefficient = 1.6676
  assertion result.tax_liability = $83,380.00
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Grupo_IV_Tramo_3:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Grupo_IV_Tramo_3:
  # Art. 10, grupo IV, tercer tramo: 2,2 × 10.000,00 = 22.000,00.
  definition result.gross_tax equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,007,380.44
  assertion result.multiplier_coefficient = 2.2000
  assertion result.tax_liability = $22,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Grupo_IV_Tramo_4:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Grupo_IV_Tramo_4:
  # Art. 10, grupo IV, cuarto tramo: 2,4 × 10.000,00 = 24.000,00.
  definition result.gross_tax equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,020,770.99
  assertion result.multiplier_coefficient = 2.4000
  assertion result.tax_liability = $24,000.00
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Redondeo_Al_Centimo:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Redondeo_Al_Centimo:
  # Art. 10: 1,5882 × 1.000,01 = 1.588,215882, que redondea al céntimo en 1.588,22. Es el único
  # redondeo de la magnitud (ADR 003 §3.c.1).
  definition result.gross_tax equals $1,000.01
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.tax_liability = $1,588.22
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Redondeo_Grupo_IV:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Redondeo_Grupo_IV:
  # Art. 10: 2,4 × 1.234,57 = 2.962,968, que redondea al céntimo en 2.962,97.
  definition result.gross_tax equals $1,234.57
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $5,000,000.00
  assertion result.multiplier_coefficient = 2.4000
  assertion result.tax_liability = $2,962.97
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Integra_Cero:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Integra_Cero:
  # Clase de frontera del suelo `$0`: una cuota íntegra de cero no genera cuota tributaria por
  # mucha que sea la tabla, porque el producto es cero.
  definition result.gross_tax equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.00
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Cuota_Integra_Un_Centimo:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Cuota_Integra_Un_Centimo:
  # Suelo `$0` en `$0.01`: un céntimo de cuota íntegra por el coeficiente 2 sigue siendo un
  # céntimo, porque 0,01 × 2 = 0,02.
  definition result.gross_tax equals $0.01
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = $0.02
```

## 4. Clases de entrada obligatorias

`negative_money`: el art. 10 no acota el patrimonio preexistente ni la cuota íntegra en `$0`.
Un patrimonio preexistente negativo es menor que el límite del primer tramo y recibe su coeficiente;
una cuota íntegra negativa —dato fuera de dominio del llamador— conserva su signo en el producto,
porque el art. 10 no contiene ninguna cláusula de no negatividad (`ADR 012` §11.3 y `ADR 003` §4.1).

```catala
#[test]
declaration scope Test_W5ISDGA06_Negative_Money_Patrimonio:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Negative_Money_Patrimonio:
  # Patrimonio preexistente negativo: cae en el primer tramo del grupo III, 1,5882, y la cuota
  # tributaria es 1,5882 × 1.000,00 = 1.588,20.
  definition result.gross_tax equals $1,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals -$1,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $1,588.20
```

```catala
#[test]
declaration scope Test_W5ISDGA06_Negative_Money_Cuota_Integra:
  output result scope Galicia_isd_multiplier_coefficient.GaliciaIsdDonationTaxLiability

scope Test_W5ISDGA06_Negative_Money_Cuota_Integra:
  # Cuota íntegra negativa, fuera de dominio: el producto conserva el signo, -2 × 1.000,00.
  definition result.gross_tax equals -$1,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $1,000.00
  assertion result.multiplier_coefficient = 2.0000
  assertion result.tax_liability = -$2,000.00
```
