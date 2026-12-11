> Using Murcia_scale
> Using Fiscal_math

# Tests (Oracle) — W2-MU-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-MU-01` (art. 2 del Decreto Legislativo 1/2010 de la Región de Murcia y
arts. 56.2, 56.3, 73, 74, 75 y 76 LIRPF). Todos los valores esperados están deducidos **a mano** del
texto fijado y la aritmética va escrita junto a cada caso: ningún valor procede de una ejecución del
módulo.

Fuente fijada. Escala autonómica: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(BOE-A-2011-10542, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`), art. 2, líneas 719 a 742.
Escalas estatal y del ahorro y reparto del mínimo: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`,
arts. 56.2 y 56.3 (líneas 2100 a 2115), 74 (2634 a 2655), 75 (2656 a 2667) y 76 (2668 a 2703).

Dos reglas del proyecto gobiernan todos los valores esperados y se aplican en cada caso:

1. **En una tabla de escala el límite pertenece al tramo inferior** (ADR 003 §1.2, regla 2). No es
   una preferencia: es la aritmética interna del cuadro. La columna «Cuota íntegra» de una fila es
   la de la fila anterior más el tipo de esa fila por el «Resto b. liquidable», y eso solo cierra si
   el límite se grava una sola vez.
2. **`money` redondea en cada operación** (ADR 003 §3.d y `Fiscal_math` §4): cada producto y cada
   suma se redondean a céntimos alejándose de cero. Por eso `u - $0.01`, `u` y `u + $0.01` dan la
   misma cuota en los tramos bajos: un céntimo de exceso al 9,50 % son 0,00095 €, que redondea a
   `$0.00`. Es el valor esperado correcto, no un defecto de la tabla.

Vigencia en 2026: la escala aplicable es la del cuerpo del art. 2 (redacción del art. 56.2 de la Ley
14/2018). La disposición adicional quinta del texto refundido fija escalas «aplicable en los
ejercicios 2019, 2020, 2021 y 2022» y no rige en 2026; §1 la contrasta con un caso que distingue las
dos tablas al céntimo.

## 1. El cuadro del art. 2 y la coherencia de su columna «Cuota íntegra»

Texto literal del art. 2 (`sources/ccaa/2026/murcia/BOE-A-2011-10542.md`, líneas 723 a 731):

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto b. liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 11,20 |
| 20.200,00 | 2.050,75 | 13.800,00 | 13,30 |
| 34.000,00 | 3.886,15 | 26.000,00 | 17,90 |
| 60.000,00 | 8.540,15 | En adelante. | 22,50 |

Comprobación a mano de la columna «Cuota íntegra», fila a fila (es la columna que el modelo no
guarda y la que estos tests contrastan contra el cálculo):

- `12.450,00 × 9,50 % = 1.182,75` → `$1,182.75`.
- `7.750,00 × 11,20 % = 868,00`; `1.182,75 + 868,00 = 2.050,75`.
- `13.800,00 × 13,30 % = 1.835,40`; `2.050,75 + 1.835,40 = 3.886,15`.
- `26.000,00 × 17,90 % = 4.654,00`; `3.886,15 + 4.654,00 = 8.540,15`.

Las amplitudes encadenan con el límite siguiente, que es el contrato de la lista de tramos:
`0 + 12.450,00 = 12.450,00`; `12.450,00 + 7.750,00 = 20.200,00`;
`20.200,00 + 13.800,00 = 34.000,00`; `34.000,00 + 26.000,00 = 60.000,00`.

La escala se contrasta como dato con la lista que publica el *scope*: una errata en un límite, en una
amplitud o en un tipo rompe el caso, y con ella los cinco umbrales de porcentaje del backlog
(9,50 %, 11,20 %, 13,30 %, 17,90 % y 22,50 %).

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_2_Table_Transcription:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_2_Table_Transcription:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 11.2% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $13,800.00 -- applicable_rate: 13.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $34,000.00 -- bracket_width: Present content $26,000.00 -- applicable_rate: 17.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]
```

**La tabla vigente no es la de la disposición adicional quinta.** El apartado 4 de esa disposición
fija para 2022 los límites `12.960,45`, `21.028,20`, `35.394,00` y `60.000,00` con tipos
`9,60`, `11,46`, `13,74`, `18,22` y `22,70`. En `$21,028.20` la tabla del art. 2 da
`2.050,75 + (21.028,20 − 20.200,00) × 13,30 % = 2.050,75 + 828,20 × 13,30 % = 2.050,75 + 110,15
= $2,160.90`, mientras que la tabla de 2022 daría `$2,168.76` (su propia columna «Cuota íntegra»).
El caso fija la primera:

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_2_Vigencia_2026_Not_Disposicion_Adicional_Quinta:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_2_Vigencia_2026_Not_Disposicion_Adicional_Quinta:
  definition result.general_taxable_base equals $21,028.20
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,160.90
```

## 2. Art. 74.1.1.º — fronteras de la escala autonómica general

Con `minimum_in_general_base` a `$0.00` y sin anualidades, la cuota es la escala sobre toda la base
y coincide con la columna «Cuota íntegra» en cada límite. Umbrales del backlog:
`$12,450.00`, `$20,200.00`, `$34,000.00` y `$60,000.00`, cada uno en `u - $0.01`, `u` y
`u + $0.01`, más `$0` en `$0.00` y en `$0.01`. En `u = $0` no se evalúa `u - $0.01`: la base
liquidable general no puede ser negativa (art. 50.1 y 50.2 LIRPF) y el importe negativo se prueba en
§7 como entrada fuera de dominio.

`$0.00` con mínimo `$0.00` no tiene cociente en el art. 74.2 y el tipo medio es `Absent` (ADR 003
§3.e.4); con `$0.01` la cuota es `9,50 % × $0.01 = 0,00095` → `$0.00` y el tipo medio existe y vale
`0,0`, porque el denominador no es cero.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_0_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_0_01:
  definition result.general_taxable_base equals $0.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0
```

Frontera de `$12,450.00`: `12.449,99 × 9,50 % = 1.182,74905` → `$1,182.75`; en el límite exacto,
`$1,182.75`; un céntimo más, `1.182,75 + 0,01 × 11,20 % = 1.182,75 + 0,00112` → `$1,182.75`. El tipo
medio en el límite es `1.182,75 ÷ 12.450,00 = 0,095`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_12450_00_minus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_12450_00_minus_0_01:
  definition result.general_taxable_base equals $12,449.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_12450_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75
  assertion result.regional_general_average_tax_rate = Present content 0.095

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_12450_00_plus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_12450_00_plus_0_01:
  definition result.general_taxable_base equals $12,450.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,182.75
```

Frontera de `$20,200.00`: `1.182,75 + 7.749,99 × 11,20 % = 1.182,75 + 867,99888` → `$2,050.75`;
en el límite, `1.182,75 + 868,00 = $2,050.75`; un céntimo más, `2.050,75 + 0,01 × 13,30 % =
2.050,75 + 0,00133` → `$2,050.75`. Tipo medio en el límite: `2.050,75 ÷ 20.200,00 = 0,101522…` →
`0,1015`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_20200_00_minus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_20200_00_minus_0_01:
  definition result.general_taxable_base equals $20,199.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.75

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_20200_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.75
  assertion result.regional_general_average_tax_rate = Present content 0.1015

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_20200_00_plus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_20200_00_plus_0_01:
  definition result.general_taxable_base equals $20,200.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,050.75
```

Frontera de `$34,000.00`: `2.050,75 + 13.799,99 × 13,30 % = 2.050,75 + 1.835,398670` →
`$3,886.15`; en el límite, `2.050,75 + 1.835,40 = $3,886.15`; un céntimo más,
`3.886,15 + 0,01 × 17,90 % = 3.886,15 + 0,00179` → `$3,886.15`. Tipo medio en el límite:
`3.886,15 ÷ 34.000,00 = 0,1142985…` → `0,1143`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_34000_00_minus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_34000_00_minus_0_01:
  definition result.general_taxable_base equals $33,999.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,886.15

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_34000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_34000_00:
  definition result.general_taxable_base equals $34,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,886.15
  assertion result.regional_general_average_tax_rate = Present content 0.1143

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_34000_00_plus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_34000_00_plus_0_01:
  definition result.general_taxable_base equals $34,000.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,886.15
```

Frontera de `$60,000.00` (fin del último tramo con «Resto»): `3.886,15 + 25.999,99 × 17,90 % =
3.886,15 + 4.653,998210` → `$8,540.15`; en el límite, `3.886,15 + 4.654,00 = $8,540.15`; un céntimo
más, `8.540,15 + 0,01 × 22,50 % = 8.540,15 + 0,00225` → `$8,540.15`. Tipo medio en el límite:
`8.540,15 ÷ 60.000,00 = 0,1423358…` → `0,1423`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_60000_00_minus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_60000_00_minus_0_01:
  definition result.general_taxable_base equals $59,999.99
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,540.15

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_60000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,540.15
  assertion result.regional_general_average_tax_rate = Present content 0.1423

#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_60000_00_plus_0_01:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_60000_00_plus_0_01:
  definition result.general_taxable_base equals $60,000.01
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,540.15
```

El tramo «En adelante.» del art. 2 no tiene techo: `$100,000.00` da
`8.540,15 + 40.000,00 × 22,50 % = 8.540,15 + 9.000,00 = $17,540.15` y el tipo medio
`17.540,15 ÷ 100.000,00 = 0,1754015` → `0,1754`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Base_100000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Base_100000_00:
  definition result.general_taxable_base equals $100,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,540.15
  assertion result.regional_general_average_tax_rate = Present content 0.1754
```

## 3. Art. 74.1.2.º — minoración por el mínimo personal y familiar

El número 2.º del art. 74.1 no resta el mínimo de la base —eso cambiaría los tipos aplicados—: resta
de la cuota el importe de aplicar **la misma escala** a la parte de la base general que corresponde
al mínimo. La diferencia entre las dos lecturas es visible en cuanto el mínimo atraviesa un límite.
Con base `$30,000.00` y mínimo `$5,790.00`:

- `escala(30.000,00) = 1.182,75 + 868,00 + (30.000,00 − 20.200,00) × 13,30 % = 1.182,75 + 868,00 +
  1.303,40 = $3,354.15`.
- `escala(5.790,00) = 5.790,00 × 9,50 % = $550.05`.
- Cuota `3.354,15 − 550,05 = $2,804.10`. La lectura que restase la base daría
  `escala(24.210,00) = 1.182,75 + 868,00 + 533,30 = $2,584.05`, que no es el valor de la norma.
- Tipo medio del art. 74.2: `2.804,10 ÷ 30.000,00 = 0,09347` → `0,0935`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Minimum_5790_00_Base_30000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Minimum_5790_00_Base_30000_00:
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,804.10
  assertion result.regional_general_average_tax_rate = Present content 0.0935
```

Con base `$60,000.00` y el mismo mínimo: `escala(60.000,00) = $8,540.15`, `escala(5.790,00) =
$550.05`, cuota `$7,990.10` y tipo medio `7.990,10 ÷ 60.000,00 = 0,1331683…` → `0,1332`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Minimum_5790_00_Base_60000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Minimum_5790_00_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,990.10
  assertion result.regional_general_average_tax_rate = Present content 0.1332
```

Si la parte de la base correspondiente al mínimo es la base entera —el mínimo la absorbe toda, que es
el reparto del art. 56.2 cuando la base general no supera el mínimo—, la dos escalas coinciden y la
cuota es `$0.00` con tipo medio `0,0`. Es también el caso que prueba el límite del art. 74.1.2.º sin
restar dos veces el mínimo.

```catala
#[test]
declaration scope Test_Oracle_Murcia_General_Scale_Minimum_Equals_Base_12450_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_General_Scale_Minimum_Equals_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.minimum_in_general_base equals $12,450.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0
```

## 4. Art. 75 — anualidades por alimentos a favor de los hijos

El art. 75 es una especialidad del art. 74 y prevalece cuando concurren sus tres hechos: se satisfacen
anualidades por alimentos del art. 7.k), los hijos **no** tienen derecho al mínimo por descendientes
del art. 58 y el importe de las anualidades es **inferior** a la base liquidable general. Entonces la
escala se aplica por separado a las anualidades y al resto, la cuota total se minora en la escala del
mínimo **incrementado en 1.980 euros anuales** y «sin que pueda resultar negativa».

Caso con base `$30,000.00`, mínimo `$5,790.00` y anualidades `$6,000.00`:

- Anualidades: `6.000,00 × 9,50 % = $570.00`.
- Resto `30.000,00 − 6.000,00 = 24.000,00`: `1.182,75 + 868,00 + 3.800,00 × 13,30 % = 1.182,75 +
  868,00 + 505,40 = $2,556.15`.
- Suma: `570,00 + 2.556,15 = $3,126.15`.
- Mínimo incrementado: `5.790,00 + 1.980,00 = 7.770,00`; `escala(7.770,00) = 7.770,00 × 9,50 % =
  $738.15`.
- Cuota: `3.126,15 − 738,15 = $2,388.00` (frente a los `$2,804.10` del art. 74 sin la especialidad).
- Tipo medio del art. 74.2 sobre la cuota del apartado anterior: `2.388,00 ÷ 30.000,00 = 0,0796`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_75_Annuities_6000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Annuities_6000_00:
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,388.00
  assertion result.regional_general_average_tax_rate = Present content 0.0796
```

El mismo precepto con anualidades que atraviesan varios tramos: base `$60,000.00`, mínimo
`$5,790.00`, anualidades `$20,000.00`.

- `escala(20.000,00) = 1.182,75 + 7.550,00 × 11,20 % = 1.182,75 + 845,60 = $2,028.35`.
- Resto `40.000,00`: `1.182,75 + 868,00 + 1.835,40 + 6.000,00 × 17,90 % = 1.182,75 + 868,00 +
  1.835,40 + 1.074,00 = $4,960.15`.
- Suma `2.028,35 + 4.960,15 = $6,988.50`; menos `$738.15` → `$6,250.35`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_75_Annuities_20000_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Annuities_20000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $20,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,250.35
```

El incremento de `$1,980.00` del mínimo se observa aislado con mínimo `$0.00`: la minoración es
`escala(0 + 1.980,00) = 1.980,00 × 9,50 % = $188.10`. Base `$20,000.00` y anualidades `$5,000.00`:

- `escala(5.000,00) = $475.00`; resto `15.000,00` → `1.182,75 + 2.550,00 × 11,20 % = 1.182,75 +
  285,60 = $1,468.35`; suma `$1,943.35`.
- `1.943,35 − 188,10 = $1,755.25`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_75_Fixed_Amount_1980_00:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Fixed_Amount_1980_00:
  definition result.general_taxable_base equals $20,000.00
  definition result.minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,755.25
```

La cláusula «sin que pueda resultar negativa como consecuencia de tal minoración» solo se observa
cuando el mínimo incrementado supera la base: base `$10,000.00`, mínimo `$9,000.00`, anualidades
`$1,000.00`.

- `escala(1.000,00) = $95.00`; resto `9.000,00` → `$855.00`; suma `$950.00`.
- Mínimo incrementado `10.980,00`: `escala(10.980,00) = 10.980,00 × 9,50 % = $1,043.10`.
- `950,00 − 1.043,10 = −$93.10`, que la norma prohíbe: la cuota es `$0.00`. Si la minoración se
  calculase sobre el mínimo incrementado recortado a la base (`min(10.980,00, 10.000,00) = 10.000,00`,
  `escala = $950.00`) el resultado también sería `$0.00`: el valor esperado es el mismo con las dos
  lecturas del recorte.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_75_Never_Negative:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Never_Negative:
  definition result.general_taxable_base equals $10,000.00
  definition result.minimum_in_general_base equals $9,000.00
  definition result.food_annuities_to_children equals $1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

Las dos condiciones que el art. 75 exige y que, faltando, devuelven el caso al art. 74:

- **Los hijos tienen derecho al mínimo por descendientes** (`children_entitled_to_descendants_allowance
  = true`): el precepto dice «sin derecho a la aplicación por estos últimos del mínimo por
  descendientes previsto en el artículo 58». Con las demás entradas del primer caso, la cuota es la
  del art. 74, `$2,804.10`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_75_Not_Applicable_Children_Entitled:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Not_Applicable_Children_Entitled:
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,804.10
```

- **Las anualidades no son inferiores a la base** («cuando el importe de aquellas sea inferior a la
  base liquidable general»). En la igualdad no se aplica la especialidad, porque igual no es inferior;
  el caso devuelve el art. 74 con `$2,804.10`. Con un céntimo más de anualidades que de base ocurre lo
  mismo.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_75_Not_Applicable_Annuities_Equal_Base:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Not_Applicable_Annuities_Equal_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,804.10

#[test]
declaration scope Test_Oracle_Murcia_Art_75_Not_Applicable_Annuities_Above_Base:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Not_Applicable_Annuities_Above_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $30,000.01
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,804.10
```

- **No hay anualidades**: sin importe satisfecho no hay especialidad. Un `$0.00` da el art. 74 con
  `$2,804.10`, que es el mismo valor que sin el dato.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Art_75_Not_Applicable_No_Annuities:
  output result scope Murcia_scale.MurciaGeneralScale

scope Test_Oracle_Murcia_Art_75_Not_Applicable_No_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,804.10
```

## 5. Art. 76 — base liquidable del ahorro

La escala del ahorro no es competencia autonómica: la tabla del art. 76.1.º es la del art. 66.1 LIRPF
y la publica `State_gross_tax.StateSavingsScale`. Se transcribe aquí para poder calcular a mano:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de la columna «Cuota íntegra»: `6.000 × 9,5 % = 570`; `44.000 × 10,5 % = 4.620` y
`570 + 4.620 = 5.190`; `150.000 × 11,5 % = 17.250` y `5.190 + 17.250 = 22.440`;
`100.000 × 13,5 % = 13.500` y `22.440 + 13.500 = 35.940`. Las amplitudes encadenan:
`0 + 6.000 = 6.000`; `6.000 + 44.000 = 50.000`; `50.000 + 150.000 = 200.000`;
`200.000 + 100.000 = 300.000`.

Los cinco umbrales del backlog (`$6,000.00`, `$50,000.00`, `$200,000.00`, `$300,000.00` y `$0`) se
prueban en `u - $0.01`, `u` y `u + $0.01`, con `minimum_in_savings_base` a `$0.00` para aislar la
tabla. La cuota coincide con la columna «Cuota íntegra» del art. 76 en cada límite.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_0_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_0_01:
  definition result.savings_taxable_base equals $0.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_6000_00_minus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_6000_00_minus_0_01:
  definition result.savings_taxable_base equals $5,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_6000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_6000_00_plus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_6000_00_plus_0_01:
  definition result.savings_taxable_base equals $6,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_50000_00_minus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_50000_00_minus_0_01:
  definition result.savings_taxable_base equals $49,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_50000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_50000_00_plus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_50000_00_plus_0_01:
  definition result.savings_taxable_base equals $50,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_200000_00_minus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_200000_00_minus_0_01:
  definition result.savings_taxable_base equals $199,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_200000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_200000_00_plus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_200000_00_plus_0_01:
  definition result.savings_taxable_base equals $200,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_300000_00_minus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_300000_00_minus_0_01:
  definition result.savings_taxable_base equals $299,999.99
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_300000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_300000_00_plus_0_01:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_300000_00_plus_0_01:
  definition result.savings_taxable_base equals $300,000.01
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

El tramo «En adelante» del 15 %: `$400,000.00` da `35.940,00 + 100.000,00 × 15 % = $50,940.00`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Base_400000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Base_400000_00:
  definition result.savings_taxable_base equals $400,000.00
  definition result.minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00
```

La minoración del art. 76.2.º resta la escala sobre la parte del mínimo que el art. 56.2 deja en la
base del ahorro. Con base `$50,000.00` y mínimo `$10,000.00`:
`escala(50.000,00) = $5,190.00`, `escala(10.000,00) = 570,00 + 4.000,00 × 10,5 % = 570,00 + 420,00 =
$990.00`, cuota `$4,200.00`. Con el mínimo igual a la base la cuota es `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Minimum_10000_00_Base_50000_00:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Minimum_10000_00_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.minimum_in_savings_base equals $10,000.00
  assertion result.regional_savings_gross_tax = $4,200.00

#[test]
declaration scope Test_Oracle_Murcia_Savings_Scale_Minimum_Equals_Base:
  output result scope Murcia_scale.MurciaSavingsScale

scope Test_Oracle_Murcia_Savings_Scale_Minimum_Equals_Base:
  definition result.savings_taxable_base equals $20,000.00
  definition result.minimum_in_savings_base equals $20,000.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 6. Arts. 56.2 y 56.3 — reparto del mínimo entre las dos bases

El art. 56.2 reparte el mínimo en tres supuestos y el art. 56.3 deja el importe en el mínimo estatal,
sin incremento ni disminución, porque el capítulo I del título I del Decreto Legislativo 1/2010 no
aprueba ningún mínimo autonómico (solo los arts. 1 y 2: deducciones y escala).

- Base general superior al mínimo: el mínimo forma parte de la base general por su importe y no toca
  la del ahorro.
- Base general inferior: forma parte de la general «por el importe de esta última» y de la del ahorro
  «por el resto».
- Sin base general: pasa íntegro a la del ahorro.
- El resto no puede exceder la base del ahorro: el precepto dice que el mínimo «formará parte de»
  esa base, de modo que se recorta a su importe.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_General_Above_Minimum:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_General_Above_Minimum:
  # 30.000,00 > 5.790,00: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  assertion result.minimum_in_general_base = $5,790.00
  assertion result.minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_General_Below_Minimum:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_General_Below_Minimum:
  # 2.000,00 < 5.790,00: 2.000,00 en la general y 5.790,00 - 2.000,00 = 3.790,00 en el ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  assertion result.minimum_in_general_base = $2,000.00
  assertion result.minimum_in_savings_base = $3,790.00

#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_General_One_Cent_Below_Minimum:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_General_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,790.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,789.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  assertion result.minimum_in_general_base = $5,789.99
  assertion result.minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_General_Equals_Minimum:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_General_Equals_Minimum:
  # Base igual al mínimo: los dos párrafos dan el mismo reparto, 5.790,00 y 0,00.
  definition result.general_taxable_base equals $5,790.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  assertion result.minimum_in_general_base = $5,790.00
  assertion result.minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_Without_General_Base:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $5,790.00

#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_Savings_Base_Below_Remainder:
  # El resto 5.790,00 - 1.000,00 = 4.790,00 no cabe en una base del ahorro de 2.000,00.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  assertion result.minimum_in_general_base = $1,000.00
  assertion result.minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_Without_Any_Base:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Oracle_Murcia_Minimum_Split_Allowance_Zero:
  output result scope Murcia_scale.MurciaMinimumAllocation

scope Test_Oracle_Murcia_Minimum_Split_Allowance_Zero:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $0.00
  assertion result.minimum_in_general_base = $0.00
  assertion result.minimum_in_savings_base = $0.00
```

## 7. Art. 73 — cuota íntegra autonómica

El art. 73 suma las dos cuotas: la del art. 74 sobre la base general y la del art. 76 sobre la del
ahorro. Los casos encadenan el reparto del mínimo del art. 56.2 con las dos escalas.

Caso con base general `$30,000.00`, base del ahorro `$15,000.00` y mínimo `$5,790.00`: el mínimo cabe
entero en la general, así que la del ahorro no se minora.

- General: `escala(30.000,00) = $3,354.15` menos `escala(5.790,00) = $550.05` → `$2,804.10`.
- Ahorro: `570,00 + 9.000,00 × 10,5 % = 570,00 + 945,00 = $1,515.00`.
- Cuota íntegra autonómica: `2.804,10 + 1.515,00 = $4,319.10`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Gross_Tax_Minimum_Inside_General_Base:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_Oracle_Murcia_Gross_Tax_Minimum_Inside_General_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $15,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,804.10
  assertion result.regional_savings_gross_tax = $1,515.00
  assertion result.regional_gross_tax = $4,319.10
```

Caso con base general `$3,000.00`, base del ahorro `$10,000.00` y mínimo `$5,790.00`: el mínimo llena
la general (`3.000,00`) y el resto (`2.790,00`) pasa al ahorro.

- General: `escala(3.000,00) − escala(3.000,00) = $285.00 − $285.00 = $0.00`.
- Ahorro: `escala(10.000,00) = $990.00` menos `escala(2.790,00) = 2.790,00 × 9,5 % = $265.05` →
  `$724.95`.
- Cuota íntegra autonómica: `$724.95`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Gross_Tax_Minimum_Spills_To_Savings:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_Oracle_Murcia_Gross_Tax_Minimum_Spills_To_Savings:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $724.95
  assertion result.regional_gross_tax = $724.95
```

Caso con el mínimo por encima de las dos bases: general `$1,000.00`, ahorro `$2,000.00`, mínimo
`$5,790.00`. El resto (`4.790,00`) se recorta a la base del ahorro (`2.000,00`) y las dos escalas se
aplican a lo mismo, así que las dos cuotas son `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Gross_Tax_Minimum_Covers_Both_Bases:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_Oracle_Murcia_Gross_Tax_Minimum_Covers_Both_Bases:
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

Sin mínimo (contribuyente sin mínimo personal y familiar, imposible en la práctica pero entrada
legítima del contrato) las dos cuotas son las de las escalas: general `$20,000.00` da
`$2,028.35` y no hay base del ahorro.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Gross_Tax_Without_Allowance:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_Oracle_Murcia_Gross_Tax_Without_Allowance:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,028.35
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,028.35
```

Con anualidades por alimentos, el art. 75 gobierna la cuota general: base `$30,000.00`, ahorro
`$15,000.00`, mínimo `$5,790.00` y anualidades `$6,000.00` dan `$2,388.00` de cuota general (§4) y
`$1,515.00` de ahorro, total `$3,903.00`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Gross_Tax_With_Art_75_Annuities:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_Oracle_Murcia_Gross_Tax_With_Art_75_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $15,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,388.00
  assertion result.regional_savings_gross_tax = $1,515.00
  assertion result.regional_gross_tax = $3,903.00
```

## 8. Clases de entrada obligatorias (`edge_classes_strict: true`)

### `negative_money`

La base liquidable general negativa es el supuesto de los arts. 50.1 y 50.2 LIRPF en su lectura
literal («sin que pueda resultar negativa»): no existe, y el mínimo no puede formar parte de ella por
un importe negativo. Con base general `-$1,234.56`, base del ahorro `$5,000.00` y mínimo `$5,790.00`:

- `minimum_in_general_base = $0.00`; el resto `5.790,00` se recorta a la base del ahorro:
  `minimum_in_savings_base = min(5.790,00, 5.000,00) = $5,000.00`.
- Cuota general `escala(-1.234,56) − escala(0) = $0.00 − $0.00 = $0.00`: ningún tramo aporta nada
  sobre una base negativa.
- Cuota del ahorro `escala(5.000,00) − escala(5.000,00) = $475.00 − $475.00 = $0.00`.
- Cuota íntegra autonómica `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Gross_Tax_Negative_General_Base:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_Oracle_Murcia_Gross_Tax_Negative_General_Base:
  definition result.general_taxable_base equals -$1,234.56
  definition result.savings_taxable_base equals $5,000.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

### `zero_divisor`

El art. 74.2 LIRPF divide la cuota entre la base liquidable general: sin base no hay cociente y el
precepto no fija ningún tipo medio, así que la salida es `Absent` (ADR 003 §3.e.4). Es el caso
`Test_Oracle_Murcia_General_Scale_Base_0_00` de §2. Sin base general ni base del ahorro, el mínimo se
recorta a `$0.00` y las dos cuotas son `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Murcia_Gross_Tax_No_Base:
  output result scope Murcia_scale.MurciaGrossTax

scope Test_Oracle_Murcia_Gross_Tax_No_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.state_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

No hay en el módulo ningún otro divisor: las amplitudes de las escalas son constantes de la tabla y
no se dividen por ningún dato de entrada, y el incremento del art. 75 es una suma, no un cociente.

### Clases no aplicables a este ticket

`empty_and_singleton_list` y `boundary_dates` no las declara el backlog de `W2-MU-01` y no tienen
entrada que las ejercite: los cuatro *scope* reciben solo `money` y `boolean` —la única lista,
`regional_general_scale`, es una salida— y ninguna entrada del módulo es una fecha. No se inventan
casos de esas dos clases.

## 9. Qué no se prueba aquí y por qué

- **La escala del ahorro como dato.** El art. 76 no es competencia autonómica y su tabla la publica
  `State_gross_tax.StateSavingsScale` (Oleada 1), ya fijada en `src/lirpf/tests/test_state_gross_tax.catala_en.md`.
  Aquí se contrastan los importes que resultan de aplicarla, umbral a umbral, no la tabla.
- **Los mínimos por descendientes, ascendientes y discapacidad.** Son la suma de los arts. 57 a 60
  LIRPF, que el módulo recibe ya calculados como `state_personal_and_family_allowance`.
- **La calificación jurídica de las anualidades del art. 7.k).** El módulo recibe el importe y el
  hecho del derecho al mínimo por descendientes; no decide si la anualidad está en el supuesto.
- **El tipo medio como casilla del Modelo 100.** El art. 74.2 fija la magnitud y el ADR 003 §3.e.2 su
  unidad (fracción en `[0, 1]` con cuatro decimales); la casilla no está en `sources/`.
- **La base liquidable negativa como ingreso válido.** Se prueba como entrada fuera de dominio en §8,
  no como base de un cálculo legal.
