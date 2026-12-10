> Using Madrid_regional_gross_tax

# Tests (Oracle) — W2-M-01 Escala autonómica, cuota íntegra autonómica general y del ahorro y modulación del mínimo (art. 1 del Decreto Legislativo 1/2010 y arts. 73, 74, 75 y 76 LIRPF)

Escenarios independientes con valores esperados calculados **a mano** desde el texto fijado, sin
mirar la implementación: el cuadro del art. 1 del texto refundido de la Comunidad de Madrid
(`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, BOCM-m-2010-90068, commit
`3541f55f01fc55603cde3709eb2757139a51af09`) y los arts. 73, 74, 75 y 76 LIRPF
(`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`), con el reparto del mínimo del art. 56.2 y el
mínimo autonómico de los arts. 2 a 2 quater de la norma madrileña.

Dos reglas del proyecto gobiernan los valores esperados y se aplican en todos los casos:

1. **El límite de un tramo pertenece al tramo inferior** (ADR 003 §1.2, regla 2), porque es la
   aritmética interna de la tabla del BOE: la cuota acumulada de una fila es la cuota del límite
   anterior más el tipo de la fila aplicado al *resto*.
2. **Redondeo nativo de `money` en cada operación** (ADR 003 §3.d y `Fiscal_math` §4): cada
   producto de un tipo por un importe y cada suma se redondean a céntimos alejándose de cero. Por
   eso el incremento de `$0.01` en un tramo al 8,50 % (0,00085 €) desaparece y `u - $0.01`, `u` y
   `u + $0.01` dan la misma cuota: la cuota es una función escalonada del céntimo, no una recta.
   Ese es el valor esperado correcto, no un defecto de la tabla.

## 1. La tabla del art. 1 y la coherencia de su columna «Cuota íntegra»

Texto literal del art. 1 (`sources/ccaa/2026/madrid/BOCM-m-2010-90068.md`, líneas 133 a 165):

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto Base Liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 13.362,22 | 8,50 |
| 13.362,22 | 1.135,79 | 5.642,41 | 10,70 |
| 19.004,63 | 1.739,53 | 16.421,05 | 12,80 |
| 35.425,68 | 3.841,42 | 21.894,72 | 17,40 |
| 57.320,40 | 7.651,10 | en adelante | 20,50 |

Comprobación a mano de la columna «Cuota íntegra», fila a fila (es la columna que **no** se guarda
en el modelo y la que estos tests contrastan):

- `13.362,22 × 8,50 % = 1.135,7887` → `$1,135.79`.
- `5.642,41 × 10,70 % = 603,73787` → `$603.74`; `1.135,79 + 603,74 = 1.739,53`.
- `16.421,05 × 12,80 % = 2.101,8944` → `$2,101.89`; `1.739,53 + 2.101,89 = 3.841,42`.
- `21.894,72 × 17,40 % = 3.809,68128` → `$3,809.68`; `3.841,42 + 3.809,68 = 7.651,10`.

Las cuatro filas cierran al céntimo con la columna del BOE y la amplitud de cada fila es
exactamente la diferencia entre su límite y el de la siguiente
(`0 + 13.362,22 = 13.362,22`, `13.362,22 + 5.642,41 = 19.004,63`,
`19.004,63 + 16.421,05 = 35.425,68`, `35.425,68 + 21.894,72 = 57.320,40`), que es el contrato de
la lista de tramos de `Fiscal_math.ScaleBracket`.

## 2. Art. 74.1.1.º — fronteras de la escala autonómica general

`minimum_in_general_base` a `$0.00` aísla la tabla del art. 1: la minoración del número 2.º es
`escala($0) = $0.00` y la cuota coincide con la columna «Cuota íntegra» en cada límite. Umbrales
del backlog: `$13,362.22`, `$19,004.63`, `$35,425.68` y `$57,320.40`, cada uno en `u - $0.01`, `u`
y `u + $0.01`. En `u = $0` no se evalúa `u - $0.01`: la base liquidable general no puede ser
negativa (arts. 48.a y 50.3 LIRPF) y el caso negativo se prueba en §7 como entrada fuera de
dominio.

```catala
#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_0_00:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00
  assertion result.general_average_tax_rate = Absent
```

`$0` se prueba en `$0.00` y en `$0.01`, el extremo superior del umbral: por debajo solo habría un
importe negativo, que no es una base liquidable (arts. 48.a y 50.3 LIRPF). En `$0.01` la cuota es
`8,50 % × $0.01 = 0,00085` → `$0.00` y el tipo medio del art. 74.2 es `0.0`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_0_01:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_0_01:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00
  assertion result.general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_13362_22_minus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_13362_22_minus_001:
  definition result.general_taxable_base equals $13,362.21
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,135.79

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_13362_22:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_13362_22:
  definition result.general_taxable_base equals $13,362.22
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,135.79
  assertion result.general_average_tax_rate = Present content 0.085

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_13362_22_plus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_13362_22_plus_001:
  definition result.general_taxable_base equals $13,362.23
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,135.79

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_19004_63_minus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_19004_63_minus_001:
  definition result.general_taxable_base equals $19,004.62
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_19004_63:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_19004_63:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53
  assertion result.general_average_tax_rate = Present content 0.0915

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_19004_63_plus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_19004_63_plus_001:
  definition result.general_taxable_base equals $19,004.64
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_35425_68_minus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_35425_68_minus_001:
  definition result.general_taxable_base equals $35,425.67
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,841.42

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_35425_68:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_35425_68:
  definition result.general_taxable_base equals $35,425.68
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,841.42

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_35425_68_plus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_35425_68_plus_001:
  definition result.general_taxable_base equals $35,425.69
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,841.42

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_57320_40_minus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_57320_40_minus_001:
  definition result.general_taxable_base equals $57,320.39
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,651.10

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_57320_40:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_57320_40:
  definition result.general_taxable_base equals $57,320.40
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,651.10

#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_57320_40_plus_001:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_57320_40_plus_001:
  definition result.general_taxable_base equals $57,320.41
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $7,651.10
```

Último tramo, «en adelante» al 20,50 %, sin techo. Base `$100,000.00`:
`1.135,79 + 603,74 + 2.101,89 + 3.809,68 + 20,50 % × (100.000,00 − 57.320,40 = 42.679,60)` =
`8.749,318` → `$8,749.32`; total `7.651,10 + 8.749,32 = $16,400.42`, y
`16.400,42 / 100.000,00 = 0,1640042` → `0.164`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_General_Scale_Base_100000_00:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_General_Scale_Base_100000_00:
  definition result.general_taxable_base equals $100,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $16,400.42
  assertion result.general_average_tax_rate = Present content 0.164
```

## 3. Art. 74.1.2.º y art. 74.2 — minoración por el mínimo autonómico y tipo medio

El art. 74.1.2.º ordena aplicar la escala **dos veces** y restar: `escala(base liquidable general)
− escala(parte de la base correspondiente al mínimo)`. No es `escala(base − mínimo)` aunque el
resultado coincida para una escala progresiva, y por eso se comprueba con el mínimo del art. 2 a)
de la norma madrileña (`5.956,65 €`), que es el importe que el art. 56.3 LIRPF remite a la
comunidad.

- `minimum_in_general_base = $5,956.65`: `5.956,65 × 8,50 % = 506,315250` → `$506.32` (mitad hacia
  arriba en valor absoluto, `Fiscal_types` §4).
- Base `$19,004.63`: `escala = $1,739.53`; cuota `1.739,53 − 506,32 = $1,233.21`;
  tipo medio `1.233,21 / 19.004,63 = 0,0648895…` → `0.0649` (cuatro decimales de fracción, dos
  decimales de porcentaje: art. 74.2 LIRPF y ADR 003 §3.e.2).
- Mínimo igual a la base (`$2,000.00`): `escala($2,000) = 170,00` en los dos lados y la cuota es
  `$0.00`, con tipo medio `0.0`. Es el límite del art. 56.2 en su párrafo segundo, ya recortado
  por el llamador.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Minimum_Subtraction_Base_19004_63:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Minimum_Subtraction_Base_19004_63:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,233.21
  assertion result.general_average_tax_rate = Present content 0.0649

#[test]
declaration scope Test_Oracle_Madrid_Minimum_Subtraction_Minimum_Equals_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Minimum_Subtraction_Minimum_Equals_Base:
  definition result.general_taxable_base equals $2,000.00
  definition result.minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00
  assertion result.general_average_tax_rate = Present content 0.0
```

## 4. Art. 75 — anualidades por alimentos a favor de los hijos

El art. 75 LIRPF (espejo autonómico del art. 64 estatal) exige tres hechos para aplicar la escala
**separadamente** a las anualidades y al resto de la base general: que se satisfagan anualidades
(importe positivo), que los hijos **no** tengan derecho al mínimo por descendientes del art. 58 y
que el importe de las anualidades sea **inferior** a la base liquidable general. La minoración se
aplica sobre el mínimo incrementado en `1.980 €` y «sin que pueda resultar negativa como
consecuencia de tal minoración».

Caso central, base `$40,000.00`, mínimo `$5,956.65`, anualidades `$12,000.00`:

- `escala(12.000,00) = 12.000 × 8,50 % = 1.020,00` → `$1,020.00`.
- Resto `28.000,00`: `1.135,79 + 603,74 + 12,80 % × (28.000,00 − 19.004,63 = 8.995,37)`
  (`= 1.151,40736` → `$1,151.41`) → `$2,890.94`.
- Minoración: mínimo incrementado `5.956,65 + 1.980,00 = 7.936,65` (inferior a la base, no se
  recorta); `escala(7.936,65) = 7.936,65 × 8,50 % = 674,615250` → `$674.62`.
- Cuota `1.020,00 + 2.890,94 − 674,62 = $3,236.32`; tipo medio `3.236,32 / 40.000,00 = 0,080908`
  → `0.0809`.

La misma base y el mismo mínimo **sin** el art. 75 (porque los hijos sí tienen derecho al mínimo por
descendientes, porque no hay anualidades, o porque las anualidades no son inferiores a la base) dan
`escala(40.000,00) − escala(5.956,65) = 4.637,35 − 506,32 = $4,131.03`; la diferencia de casi 900 €
es lo que hace visible si la excepción del art. 75 prevalece sobre la regla del art. 74.1 o no.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Applies_Base_40000:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Applies_Base_40000:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $3,236.32
  assertion result.general_average_tax_rate = Present content 0.0809

#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Children_Entitled_To_Descendants_Allowance:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Children_Entitled_To_Descendants_Allowance:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.general_base_regional_gross_tax = $4,131.03
  assertion result.general_average_tax_rate = Present content 0.1033

#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Zero:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Zero:
  definition result.general_taxable_base equals $40,000.00
  definition result.minimum_in_general_base equals $5,956.65
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $4,131.03
```

Frontera de «sea inferior a la base liquidable general», con base `$19,004.63` y mínimo `$0.00`
para que la comparación no se mezcle con la minoración del mínimo:

- Anualidades `$19,004.62` (un céntimo por debajo): aplica. `escala(19.004,62) = $1,739.53`;
  `escala(0,01) = 0,00085` → `$0.00`; mínimo incrementado `$1,980.00` (no hay mínimo que
  incrementar), `escala(1.980,00) = 168,30` → cuota `1.739,53 + 0,00 − 168,30 = $1,571.23`.
- Anualidades `$19,004.63` (igual a la base): **no** aplica, porque el texto dice «inferior» y no
  «igual o inferior»; cuota `$1,739.53`.
- Anualidades `$19,004.64` (un céntimo por encima): no aplica; cuota `$1,739.53`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Below_Base_By_One_Cent:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Below_Base_By_One_Cent:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $19,004.62
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,571.23

#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Equals_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Equals_Base:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $19,004.63
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53

#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Above_Base_By_One_Cent:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Above_Base_By_One_Cent:
  definition result.general_taxable_base equals $19,004.63
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $19,004.64
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $1,739.53
```

Cláusula «sin que pueda resultar negativa como consecuencia de tal minoración». Base `$13,400.00`,
anualidades `$1.00`, mínimo `$11,500.00`: el mínimo incrementado (`13.480,00`) se recorta a la base
(`$13,400.00`) y `escala(13.400,00) = 1.135,79 + 10,70 % × 37,78 (= 4,04246 → $4.04) = $1,139.83`,
mientras que la suma de las dos escalas es `0,09 + 1.139,73 = $1,139.82` (la de `$13,399.00` es
`1.135,79 + 10,70 % × 36,78 (= 3,93546 → $3.94) = $1,139.73`, más `escala($1.00) = $0.09`). La
diferencia es `−$0.01` y la ley manda que no resulte negativa: `$0.00`. No se alcanza con una
condición artificial sobre otra regla, sino con el suelo de la propia cláusula.

Base `$1,000.00`, anualidades `$999.99`, mínimo `$1,000.00`: el mínimo incrementado (`2.980,00`)
se recorta a la base y `escala($1,000.00) = $85.00 = escala($999.99) + escala($0.01)`
(`85,00 + 0,00`), de modo que la cuota es `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Floor_At_Zero:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Floor_At_Zero:
  definition result.general_taxable_base equals $13,400.00
  definition result.minimum_in_general_base equals $11,500.00
  definition result.food_annuities_to_children equals $1.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Madrid_Food_Annuities_Minimum_Increment_Clipped_To_Base:
  output result scope Madrid_regional_gross_tax.MadridGeneralScale

scope Test_Oracle_Madrid_Food_Annuities_Minimum_Increment_Clipped_To_Base:
  definition result.general_taxable_base equals $1,000.00
  definition result.minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.general_base_regional_gross_tax = $0.00
```

## 5. Art. 76 — base liquidable del ahorro

El art. 76 no cede la escala del ahorro: su tabla es la del art. 66.1 LIRPF y su cálculo es el
mismo esquema de dos aplicaciones del art. 66.1.1.º y 2.º. Límites: `$6,000.00`, `$50,000.00`,
`$200,000.00` y `$300,000.00`.

Comprobación a mano de la columna «Cuota íntegra» de esa tabla (idéntica a la del art. 66.1):

- `6.000,00 × 9,50 % = 570,00` → `$570.00`.
- `44.000,00 × 10,50 % = 4.620,00`; `570,00 + 4.620,00 = 5.190,00`.
- `150.000,00 × 11,50 % = 17.250,00`; `5.190,00 + 17.250,00 = 22.440,00`.
- `100.000,00 × 13,50 % = 13.500,00`; `22.440,00 + 13.500,00 = 35.940,00`.

`$5,999.99 × 9,50 % = 569,99905` → `$570.00`: por debajo del límite la cuota ya es la del límite, y
un céntimo por encima (`$6,000.01`) el tramo siguiente aporta `10,50 % × $0.01 = 0,00105` →
`$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_0_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_6000_00_minus_001:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_6000_00_minus_001:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_6000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_6000_00_plus_001:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_6000_00_plus_001:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_50000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_50000_00_plus_001:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_50000_00_plus_001:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_200000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Base_300000_00:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $35,940.00
```

Minoración del art. 76.2.º en la base del ahorro, con base `$50,000.00` y la parte del mínimo que el
art. 56.2 deja en el ahorro igual al mínimo del contribuyente del art. 2 a) (`$5,956.65`):
`escala(5.956,65) = 5.956,65 × 9,50 % = 565,88175` → `$565.88`; cuota
`5.190,00 − 565,88 = $4,624.12`. Con el mínimo igual a la base, `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_With_Minimum:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_With_Minimum:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $5,956.65
  assertion result.savings_base_regional_gross_tax = $4,624.12

#[test]
declaration scope Test_Oracle_Madrid_Savings_Scale_Minimum_Equals_Base:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Scale_Minimum_Equals_Base:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $50,000.00
  assertion result.savings_base_regional_gross_tax = $0.00
```

## 6. Arts. 56.2 y 73 — reparto del mínimo entre las dos bases y cuota íntegra autonómica

El art. 56.3 LIRPF forma el mínimo autonómico sumando los cuatro mínimos de los arts. 2 a 2 quater
de la norma madrileña; el art. 56.2 lo reparte entre las dos bases y el art. 73 suma las dos cuotas
de los arts. 74 y 76.

Caso con base general por encima del mínimo (`$40,000.00` general, `$10,000.00` ahorro, mínimo del
contribuyente del art. 2 a) `$5,956.65` y los otros tres mínimos a cero):

- Mínimo personal y familiar `$5,956.65`; base general superior a él → **todo** el mínimo forma
  parte de la base general y `minimum_in_savings_base = $0.00` (art. 56.2, párrafo primero).
- Cuota general `4.637,35 − 506,32 = $4,131.03`; cuota del ahorro
  `escala(10.000,00) − escala(0) = 570,00 + 10,50 % × 4.000,00 (= 420,00) = $990.00`.
- Cuota íntegra autonómica `4.131,03 + 990,00 = $5,121.03`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Gross_Tax_General_Above_Minimum:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Gross_Tax_General_Above_Minimum:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $0.00
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $5,956.65
  assertion result.minimum_in_general_base = $5,956.65
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $4,131.03
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,121.03
```

Base general inferior al mínimo (art. 56.2, párrafo segundo): `$2,000.00` general, `$10,000.00`
ahorro, mínimo del contribuyente `$5,956.65` más el primer descendiente del art. 2 bis a)
(`$2,575.85`), total `$8,532.50`.

- El mínimo forma parte de la base general por el importe de esta (`$2,000.00`) y de la del ahorro
  por el resto (`6.532,50`), que cabe en la base del ahorro. `minimum_in_savings_base = $6,532.50`.
- Cuota general `escala(2.000,00) − escala(2.000,00) = 170,00 − 170,00 = $0.00`.
- Cuota del ahorro `escala(10.000,00) − escala(6.532,50) = 990,00 − (570,00 + 10,50 % × 532,50
  (= 55,9125 → $55.91) = 625,91) = $364.09`.
- Cuota íntegra `$364.09`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Gross_Tax_General_Below_Minimum:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Gross_Tax_General_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $8,532.50
  assertion result.minimum_in_general_base = $2,000.00
  assertion result.minimum_in_savings_base = $6,532.50
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $364.09
  assertion result.regional_gross_tax = $364.09
```

Mínimo que supera las dos bases (`$1,000.00` + `$1,000.00`), sumando los cuatro mínimos
autonómicos: contribuyente `$5,956.65` + primer descendiente `$2,575.85` + ascendiente del art. 2
ter a) `$1,234.26` + discapacidad del contribuyente del art. 2 quater a) `$3,219.81` =
`$12,986.57`. El resto que no cabe en la base general (`$11,986.57`) se recorta a la base del
ahorro (`$1,000.00`): la parte del mínimo correspondiente al ahorro es una parte de esa base y no
puede excederla. Las dos cuotas son `escala($1,000.00) − escala($1,000.00) = $0.00`
(`85,00` en las dos bases) y la cuota íntegra autonómica es `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Gross_Tax_Minimum_Exceeds_Both_Bases:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Gross_Tax_Minimum_Exceeds_Both_Bases:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $2,575.85
  definition result.regional_ascendants_allowance equals $1,234.26
  definition result.regional_disability_allowance equals $3,219.81
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $12,986.57
  assertion result.minimum_in_general_base = $1,000.00
  assertion result.minimum_in_savings_base = $1,000.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

Anualidades por alimentos a través del *scope* de cierre (art. 75 sobre la base general y nada en el
ahorro): base general `$40,000.00`, mínimo `$5,956.65`, anualidades `$12,000.00`. La cuota general
es la de §4 (`$3,236.32`), la del ahorro `$0.00` y la íntegra autonómica `$3,236.32`. Con los hijos
con derecho al mínimo por descendientes, la cuota vuelve a `$4,131.03`: el art. 75 no prevalece.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Gross_Tax_Food_Annuities_Applies:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Gross_Tax_Food_Annuities_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $0.00
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $5,956.65
  assertion result.minimum_in_general_base = $5,956.65
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $3,236.32
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,236.32

#[test]
declaration scope Test_Oracle_Madrid_Gross_Tax_Food_Annuities_Children_Entitled:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Gross_Tax_Food_Annuities_Children_Entitled:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $0.00
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.minimum_in_general_base = $5,956.65
  assertion result.regional_general_gross_tax = $4,131.03
  assertion result.regional_gross_tax = $4,131.03
```

## 7. Clases de entrada obligatorias (`edge_classes_strict: true`)

### `negative_money`

La base liquidable general negativa es el supuesto de los arts. 48.a y 50.3 LIRPF en su lectura
literal («sin que pueda resultar negativa»): no existe y el mínimo no puede formar parte de ella
por un importe negativo, de modo que pasa íntegro a la base del ahorro (art. 56.2, párrafo
tercero). Base general `-$5,000.00`, base del ahorro `$20,000.00`, mínimo `$5,956.65`:

- `minimum_in_general_base = $0.00`; `minimum_in_savings_base = min(5.956,65, 20.000,00) = $5,956.65`.
- Cuota general `escala(-5.000,00) − escala(0) = $0.00 − $0.00 = $0.00`.
- Cuota del ahorro `escala(20.000,00) − escala(5.956,65) = (570,00 + 10,50 % × 14.000,00
  (= 1.470,00) = 2.040,00) − 565,88 = $1,474.12`.
- Cuota íntegra autonómica `$1,474.12`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Gross_Tax_Negative_General_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Gross_Tax_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $0.00
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $5,956.65
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $5,956.65
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,474.12
  assertion result.regional_gross_tax = $1,474.12
```

### `zero_divisor`

El art. 74.2 LIRPF divide la cuota entre la base liquidable general: sin base no hay cociente y el
precepto no fija ningún tipo medio, así que la salida es `Absent` (ADR 003 §3.e.4). Sin base
general ni base del ahorro, el mínimo pasa íntegro al ahorro y se recorta a `$0.00`
(`minimum_in_savings_base = min(5.956,65, 0) = $0.00`): las dos cuotas son `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Gross_Tax_No_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Gross_Tax_No_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $0.00
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

El divisor a cero del art. 74.2 se prueba también en el *scope* de la escala, que es donde vive el
cociente: base `$0.00` con mínimo `$0.00` da `general_average_tax_rate = Absent`
(`Test_Oracle_Madrid_General_Scale_Base_0_00`, §2). No hay en el módulo ningún otro divisor: las
amplitudes de la tabla son constantes del art. 1 y no se dividen por ningún dato de entrada.

### Clases no aplicables a este ticket

`empty_and_singleton_list` y `boundary_dates` no las declara el backlog de `W2-M-01` y no tienen
entrada que las ejercite: los tres *scope* del módulo reciben solo `money` y `boolean` (no hay
ninguna fecha ni ninguna lista como entrada; la única lista, `regional_general_scale`, es una
salida) y las anualidades por alimentos se reciben ya calculadas. No se inventan casos de esas dos
clases.

## 8. Saneamiento de la tanda 2B — la parte del mínimo del ahorro nunca es negativa

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76.1.2.º resta la cuota de la escala sobre
la parte del ahorro. Esa parte se acota por arriba con la base del ahorro —es, por definición, una
parte de la base— y por abajo con `$0`: el importe que restan los arts. 76 y 74.1.2.º no puede
convertirse en una suma cuando el dato del llamador llega fuera de dominio. Los arts. 50.1 y 50.2
LIRPF describen la base del ahorro como un saldo positivo, así que una base del ahorro negativa es la
clase de entrada `negative_money` y no un supuesto regulado.

Cálculo a mano con el mínimo del contribuyente `$5,956.65` (art. 2 a), base general `$30,000.00` y
base del ahorro `$1,000.00`:

- La base general supera el mínimo, luego el mínimo forma parte de la general por sus `$5,956.65` y
  el resto es `$0.00`; `minimum_in_savings_base = $0.00` (art. 56.2, párrafo primero).
- Cuota general `escala(30.000,00) − escala(5.956,65) = 3.146,94 − 506,32 = $2,640.62`, con
  escala(30.000,00) = 1.135,79 + 603,74 + (30.000,00 − 19.004,63) × 12,8 % = 3.146,94.
- Cuota del ahorro `escala(1.000,00) − escala(0) = 95,00 − 0,00 = $95.00`; cuota íntegra `$2,735.62`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Savings_Minimum_At_Zero:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Savings_Minimum_At_Zero:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $0.00
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $5,956.65
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $2,640.62
  assertion result.regional_savings_gross_tax = $95.00
  assertion result.regional_gross_tax = $2,735.62
```

Base del ahorro negativa (`-$3,000.00`) sin base general y con el mínimo de `$5,956.65`: el párrafo
tercero del art. 56.2 manda el mínimo íntegro al ahorro y la parte que cabe en una base negativa es
`$0.00`; con solo el recorte superior el importe sería `-$3,000.00` y la cuota del art. 76 se sumaría
a la íntegra. Las dos cuotas quedan en `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Savings_Negative_Base:
  output result scope Madrid_regional_gross_tax.MadridGrossTax

scope Test_Oracle_Madrid_Savings_Negative_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals -$3,000.00
  definition result.regional_taxpayer_personal_allowance equals $5,956.65
  definition result.regional_descendants_allowance equals $0.00
  definition result.regional_ascendants_allowance equals $0.00
  definition result.regional_disability_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

Mínimo que supera una base del ahorro positiva: `$5,956.65` de mínimo con base general `$0.00` y base
del ahorro `$4,000.00` dejan la parte del mínimo en toda la base y la cuota del ahorro en
`380,00 − 380,00 = $0.00`.

```catala
#[test]
declaration scope Test_Oracle_Madrid_Savings_Minimum_Above_Base:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Minimum_Above_Base:
  definition result.savings_taxable_base equals $4,000.00
  definition result.minimum_in_savings_base equals $4,000.00
  assertion result.savings_base_regional_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Madrid_Savings_Negative_Base_Scale:
  output result scope Madrid_regional_gross_tax.MadridSavingsScale

scope Test_Oracle_Madrid_Savings_Negative_Base_Scale:
  # La escala del art. 66.1 no aporta cuota por debajo de $0: base del ahorro negativa y
  # parte del mínimo a $0 dejan la cuota del ahorro en cero.
  definition result.savings_taxable_base equals -$3,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.savings_base_regional_gross_tax = $0.00
```

## 9. Qué no se prueba aquí

- La tabla de tramos como lista (`regional_general_scale`): es una salida de tipo
  `list of Fiscal_math.ScaleBracket` y el lenguaje de tests del proyecto no expresa aserciones
  sobre listas de estructuras; la tabla se contrasta por sus efectos, límite a límite, en §2 y §5.
- El reparto del mínimo **estatal** del art. 56.2, que es de `State_gross_tax` (Oleada 1) y aquí se
  recibe ya resuelto como los cuatro mínimos autonómicos.
- Las deducciones de los arts. 3 y siguientes y los mínimos de los arts. 2 a 2 quater: son entradas
  de `MadridGrossTax` y materia de los tickets `W2-M-02` a `W2-M-04` y `W2-M-14`.
- El cálculo de Renta WEB o del Manual de la AEAT para una declaración completa: `W2-M-01` no
  publica casillas del Modelo 100, así que el contraste al céntimo con un caso oficial corresponde
  a la integración de la Oleada 2.
