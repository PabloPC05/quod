> Using Asturias_scale

# Tests (Oracle) — W2-AS-01 Escala autonómica: cuota íntegra de la base general y del ahorro (art. 2 del Decreto Legislativo 2/2014 y arts. 73, 74, 75 y 76 LIRPF)

Oracle ciego: cada valor esperado de este fichero está deducido a mano del texto legal fijado, sin
ejecutar el módulo y sin haber leído el código del Coder ni sus tests (`AGENTS.md` §5.2). Fuentes:

1. Asturias: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
   `f5bc52e42410dd553485148208fe2b952c8d15cc`), artículos 2 (líneas 172-190) y 2 bis (195-201).
2. LIRPF: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764), artículos 56.2
   (líneas 2104-2110), 73, 74 (2634-2654), 75 (2656-2666) y 76 (2679-2697).

La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`b2e4351041a8d74a211ef20dd6050ae1d3c574108fddc83d42851dd696701598`. Los cuatro *scopes* del
ticket son `AsturiasMinimumAllocation`, `AsturiasGeneralScale`, `AsturiasSavingsScale` y
`AsturiasGrossTax`, y todos los escenarios de este fichero se declaran con el prefijo
`Test_Oracle_Asturias_`.

## 1. Las dos tablas del texto fijado y la coherencia de su columna «Cuota íntegra»

Escala del art. 2 del Decreto Legislativo 2/2014, en la redacción del art. único.1 de la Ley
3/2025, de 19 de noviembre (efectos 1-1-2026), copiada del texto fijado:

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

Escala del art. 76.1.º LIRPF del texto estatal fijado —la base del ahorro no es competencia de la
Comunidad: el art. 2 de la norma asturiana solo fija la escala de la base general—:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

La columna «Cuota íntegra» **no** se guarda en el modelo (el tipo `Fiscal_math.ScaleBracket` tiene
tres campos, `bracket_floor`, `bracket_width` y `applicable_rate`); se contrasta aquí, fila a fila,
con la aritmética acumulada exacta. Comprobación a mano del art. 2:

- `12.450,00 × 9,00 % = 1.120,500` → `1.120,50`. Cierra.
- `5.257,20 × 12,00 % = 630,864`; `1.120,500 + 630,864 = 1.751,364` → el BOE publica `1.751,36`.
- `15.300,00 × 14,00 % = 2.142,000`; `1.751,364 + 2.142,000 = 3.893,364` → `3.893,36`.
- `20.400,00 × 19,20 % = 3.916,800`; `3.893,364 + 3.916,800 = 7.810,164` → `7.810,16`.
- `16.592,80 × 21,50 % = 3.567,452`; `7.810,164 + 3.567,452 = 11.377,616` → `11.377,62`.
- `20.000,00 × 22,50 % = 4.500,000`; `11.377,616 + 4.500,000 = 15.877,616` → `15.877,62`.
- `85.000,00 × 25,00 % = 21.250,000`; `15.877,616 + 21.250,000 = 37.127,616` → `37.127,62`.

Y la coherencia de la columna «Resto base liquidable» con los límites, que es el contrato de la
lista de tramos de `Fiscal_math.ScaleBracket`: `0 + 12.450,00 = 12.450,00`;
`12.450,00 + 5.257,20 = 17.707,20`; `17.707,20 + 15.300,00 = 33.007,20`;
`33.007,20 + 20.400,00 = 53.407,20`; `53.407,20 + 16.592,80 = 70.000,00`;
`70.000,00 + 20.000,00 = 90.000,00`; `90.000,00 + 85.000,00 = 175.000,00`; el último tramo es
«En adelante».

Comprobación de la columna del art. 76.1.º: `6.000 × 9,5 % = 570,00`;
`44.000 × 10,5 % = 4.620,00` y `570,00 + 4.620,00 = 5.190,00`;
`150.000 × 11,5 % = 17.250,00` y `5.190,00 + 17.250,00 = 22.440,00`;
`100.000 × 13,5 % = 13.500,00` y `22.440,00 + 13.500,00 = 35.940,00`. Cierra al céntimo en las
cuatro filas, y las amplitudes encajan igual (`0 + 6.000 = 6.000`; `6.000 + 44.000 = 50.000`;
`50.000 + 150.000 = 200.000`; `200.000 + 100.000 = 300.000`).

### Las dos cuotas con fracción de céntimo del art. 2

Dos tramos de la escala general publican una cuota acumulada con fracción de céntimo
(`5.257,20 × 12,00 % = 630,864` y `16.592,80 × 21,50 % = 3.567,452`). La columna del BOE solo
cierra con el cálculo acumulado **exacto** redondeado una vez (11.377,616 → 11.377,62), mientras
que un modelo que redondea cada tramo por separado suma `1.120,50 + 630,86 + 2.142,00 + 3.916,80 +
3.567,45 = 11.377,61`. El ADR 007 §5 resolvió el supuesto para toda la oleada a favor del cálculo
por tramos, y por eso los valores esperados de este fichero son los de la segunda columna:

| Base liquidable general | Cálculo por tramos (lo que se espera) | Columna del BOE | Diferencia |
| --- | ---: | ---: | ---: |
| 12.450,00 | $1,120.50 | 1.120,50 | 0,00 |
| 17.707,20 | $1,751.36 | 1.751,36 | 0,00 |
| 33.007,20 | $3,893.36 | 3.893,36 | 0,00 |
| 53.407,20 | $7,810.16 | 7.810,16 | 0,00 |
| 70.000,00 | $11,377.61 | 11.377,62 | −0,01 |
| 90.000,00 | $15,877.61 | 15.877,62 | −0,01 |
| 175.000,00 | $37,127.61 | 37.127,62 | −0,01 |

El caso de control que el ADR 007 §5 declara obligatorio —base `$70,000.00`, mínimo autonómico
`$0` y sin anualidades por alimentos— es el de §3 y espera **`$11,377.61`**:

| Tramo | Base del tramo | Tipo | Producto | Redondeo |
| --- | ---: | ---: | ---: | ---: |
| 0,00 – 12.450,00 | 12.450,00 | 9,00 % | 1.120,500 | 1.120,50 |
| 12.450,00 – 17.707,20 | 5.257,20 | 12,00 % | 630,864 | 630,86 |
| 17.707,20 – 33.007,20 | 15.300,00 | 14,00 % | 2.142,000 | 2.142,00 |
| 33.007,20 – 53.407,20 | 20.400,00 | 19,20 % | 3.916,800 | 3.916,80 |
| 53.407,20 – 70.000,00 | 16.592,80 | 21,50 % | 3.567,452 | 3.567,45 |
| **Suma** | | | | **11.377,61** |

La divergencia no se limita a los límites publicados: aparece en cualquier base en la que las
fracciones de céntimo se acumulen (`$20,000.00` da `$2,072.35` por tramos frente a 2.072,36 del
acumulado exacto) y desaparece hasta `$53,407.20`. Es un artefacto del redondeo por tramo, no un
error de la escala.

## 2. Convenciones aplicadas (todas de ADR aceptados, ninguna deducida del módulo)

- **El límite de un tramo pertenece al tramo inferior** (ADR 003 §1.2): la fila `12.450,00` del
  BOE grava el tramo que empieza en ese límite, porque la cuota acumulada de una fila es la cuota
  de la fila anterior más el tipo de la fila aplicado al *resto*. Por eso `$12,450.00` da la misma
  cuota que un céntimo por debajo.
- **Redondeo nativo de `money`, operación a operación** (ADR 003 §3.d, ADR 007 §5 y
  `Fiscal_math` §4): cada producto de un tipo por un importe se redondea a céntimos alejándose de
  cero y la cuota de la escala es la suma de esos productos ya redondeados. Consecuencia que se ve
  en todo el recorrido: un céntimo más de base multiplicado por un tipo menor que el 50 % produce
  menos de medio céntimo y desaparece, así que `u - $0.01`, `u` y `u + $0.01` dan la misma cuota
  salvo cuando el producto cae al otro lado del medio céntimo (es el caso de `$16,592.80` en §4,
  donde la cuota pasa de `$1,617.63` a `$1,617.64`).
- **El tipo medio del art. 74.2 es una fracción en `[0, 1]` con cuatro decimales** —los dos
  decimales del porcentaje—, redondeada (ADR 003 §3.e.2 y divergencia D-4), y `Absent` cuando la
  base liquidable general es cero, porque el cociente no existe y la ley no define el tipo en ese
  supuesto (ADR 003 §3.e.4, divergencia D-5).
- **La parte de la base que corresponde al mínimo se acota por los dos extremos**: nunca supera la
  base a la que pertenece (art. 56.2: «formará parte de la base liquidable general por el importe
  de esta última y de la base liquidable del ahorro por el resto») y nunca es negativa, porque una
  base liquidable negativa equivale a «no existe base liquidable general» (arts. 48.a y 50.3
  LIRPF; ADR 003 §4.1).
- **El suelo `$0` del art. 75** se aplica al resultado de la minoración, no a sus sumandos: el
  texto dice «sin que pueda resultar negativa **como consecuencia de tal minoración**».
- **Los importes de la columna «Resto base liquidable» no son umbrales de base**, son amplitudes.
  Se prueban en §4 y §5 porque el backlog los declara como umbrales del ticket, y sirven para fijar
  que el modelo no los confunde con límites de tramo.

## 3. `AsturiasGeneralScale` — fronteras de los límites de tramo (art. 74.1.1.º)

Con `regional_minimum_in_general_base` a `$0.00` el *scope* devuelve la tabla del art. 2 sin
minoración, que es lo que permite contrastarla con la columna «Cuota íntegra». Umbrales del
backlog: `$0`, `$12,450.00`, `$17,707.20`, `$33,007.20`, `$53,407.20`, `$70,000.00`,
`$90,000.00` y `$175,000.00`, cada uno en `u - $0.01`, `u` y `u + $0.01`. En `u = $0` no se evalúa
`u - $0.01`: por debajo solo hay un importe negativo, que no es una base liquidable (arts. 48.a y
50.3 LIRPF), y la clase `negative_money` se prueba en §9.

Frontera `$0`.

La base `$0.00` es el umbral `$0` del backlog: no hay base, la cuota es `$0.00` y el
tipo medio es `Absent` (ADR 003 §3.e.4). `$0.01` es el otro punto del umbral: `9,00 % × $0.01 =
0,0009` desaparece en el redondeo y la cuota sigue en `$0.00`, con tipo medio `0.0`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$0.00` | `$0.00` | Absent |
| `$0.01` | `$0.00` | `0.0` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_0_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_0_exact:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_0_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_0_plus:
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0
```

Frontera `$12,450.00`.

`$12,450.00 × 9,00 % = $1,120.50`, la cuota publicada en la fila `12.450,00`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$12,449.99` | `$1,120.50` | `0.09` |
| `$12,450.00` | `$1,120.50` | `0.09` |
| `$12,450.01` | `$1,120.50` | `0.09` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_12450_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_12450_00_minus:
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50
  assertion result.regional_general_average_tax_rate = Present content 0.09

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_12450_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_12450_00_exact:
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50
  assertion result.regional_general_average_tax_rate = Present content 0.09

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_12450_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_12450_00_plus:
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,120.50
  assertion result.regional_general_average_tax_rate = Present content 0.09
```

Frontera `$17,707.20`.

`$1,120.50 + 5.257,20 × 12,00 % (= 630,864 → $630.86) = $1,751.36`, la cuota
publicada en la fila `17.707,20`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$17,707.19` | `$1,751.36` | `0.0989` |
| `$17,707.20` | `$1,751.36` | `0.0989` |
| `$17,707.21` | `$1,751.36` | `0.0989` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_17707_20_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_17707_20_minus:
  definition result.general_taxable_base equals $17,707.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,751.36
  assertion result.regional_general_average_tax_rate = Present content 0.0989

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_17707_20_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_17707_20_exact:
  definition result.general_taxable_base equals $17,707.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,751.36
  assertion result.regional_general_average_tax_rate = Present content 0.0989

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_17707_20_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_17707_20_plus:
  definition result.general_taxable_base equals $17,707.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,751.36
  assertion result.regional_general_average_tax_rate = Present content 0.0989
```

Frontera `$33,007.20`.

`$1,751.36 + 15.300,00 × 14,00 % (= $2,142.00) = $3,893.36`, la cuota publicada
en la fila `33.007,20`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$33,007.19` | `$3,893.36` | `0.118` |
| `$33,007.20` | `$3,893.36` | `0.118` |
| `$33,007.21` | `$3,893.36` | `0.118` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_33007_20_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_33007_20_minus:
  definition result.general_taxable_base equals $33,007.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,893.36
  assertion result.regional_general_average_tax_rate = Present content 0.118

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_33007_20_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_33007_20_exact:
  definition result.general_taxable_base equals $33,007.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,893.36
  assertion result.regional_general_average_tax_rate = Present content 0.118

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_33007_20_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_33007_20_plus:
  definition result.general_taxable_base equals $33,007.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,893.36
  assertion result.regional_general_average_tax_rate = Present content 0.118
```

Frontera `$53,407.20`.

`$3,893.36 + 20.400,00 × 19,20 % (= $3,916.80) = $7,810.16`, la cuota publicada
en la fila `53.407,20`: hasta aquí el modelo coincide con el BOE.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$53,407.19` | `$7,810.16` | `0.1462` |
| `$53,407.20` | `$7,810.16` | `0.1462` |
| `$53,407.21` | `$7,810.16` | `0.1462` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_53407_20_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_53407_20_minus:
  definition result.general_taxable_base equals $53,407.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,810.16
  assertion result.regional_general_average_tax_rate = Present content 0.1462

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_53407_20_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_53407_20_exact:
  definition result.general_taxable_base equals $53,407.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,810.16
  assertion result.regional_general_average_tax_rate = Present content 0.1462

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_53407_20_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_53407_20_plus:
  definition result.general_taxable_base equals $53,407.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,810.16
  assertion result.regional_general_average_tax_rate = Present content 0.1462
```

Frontera `$70,000.00`.

`$7,810.16 + 16.592,80 × 21,50 % (= 3.567,452 → $3,567.45) = $11,377.61`, que es
el caso de control del ADR 007 §5 y no los 11.377,62 de la columna publicada.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$69,999.99` | `$11,377.61` | `0.1625` |
| `$70,000.00` | `$11,377.61` | `0.1625` |
| `$70,000.01` | `$11,377.61` | `0.1625` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_70000_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_70000_00_minus:
  definition result.general_taxable_base equals $69,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,377.61
  assertion result.regional_general_average_tax_rate = Present content 0.1625

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_70000_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_70000_00_exact:
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,377.61
  assertion result.regional_general_average_tax_rate = Present content 0.1625

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_70000_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_70000_00_plus:
  definition result.general_taxable_base equals $70,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,377.61
  assertion result.regional_general_average_tax_rate = Present content 0.1625
```

Frontera `$90,000.00`.

`$11,377.61 + 20.000,00 × 22,50 % (= $4,500.00) = $15,877.61`, frente a los
15.877,62 de la columna.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$89,999.99` | `$15,877.61` | `0.1764` |
| `$90,000.00` | `$15,877.61` | `0.1764` |
| `$90,000.01` | `$15,877.61` | `0.1764` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_90000_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_90000_00_minus:
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,877.61
  assertion result.regional_general_average_tax_rate = Present content 0.1764

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_90000_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_90000_00_exact:
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,877.61
  assertion result.regional_general_average_tax_rate = Present content 0.1764

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_90000_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_90000_00_plus:
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,877.61
  assertion result.regional_general_average_tax_rate = Present content 0.1764
```

Frontera `$175,000.00`.

`$15,877.61 + 85.000,00 × 25,00 % (= $21,250.00) = $37,127.61`, frente a los
37.127,62 de la columna. El tramo siguiente es «En adelante», así que `$175,000.01` ya paga el
26,00 % sobre un céntimo: `0,0026` → `$0.00` y la cuota no se mueve.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$174,999.99` | `$37,127.61` | `0.2122` |
| `$175,000.00` | `$37,127.61` | `0.2122` |
| `$175,000.01` | `$37,127.61` | `0.2122` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_175000_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_175000_00_minus:
  definition result.general_taxable_base equals $174,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $37,127.61
  assertion result.regional_general_average_tax_rate = Present content 0.2122

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_175000_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_175000_00_exact:
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $37,127.61
  assertion result.regional_general_average_tax_rate = Present content 0.2122

#[test]
declaration scope Test_Oracle_Asturias_General_Scale_175000_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_175000_00_plus:
  definition result.general_taxable_base equals $175,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $37,127.61
  assertion result.regional_general_average_tax_rate = Present content 0.2122
```

## 4. `AsturiasGeneralScale` — los importes de la columna «Resto base liquidable»

Estos seis importes del backlog (`$5,257.20`, `$15,300.00`, `$20,400.00`, `$16,592.80`,
`$20,000.00` y `$85,000.00`) son **amplitudes** de tramo, no límites de base: usados como base
liquidable no tienen ningún escalón en su entorno. La prueba fija dos cosas a la vez: que el valor
de la cuota a esa base es el que sale de la tabla —y no un valor especial por «tocar un umbral del
backlog»— y que la única discontinuidad de céntimo del recorrido está en `$16,592.80`, donde
`12,00 % × 4.142,79 = 497,1348` redondea a `$497.13` y `12,00 % × 4.142,80 = 497,136` a `$497.14`.

Amplitud `$5,257.20` usada como base.

`9,00 % × $5,257.20 = 473,148` → `$473.15`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$5,257.19` | `$473.15` | `0.09` |
| `$5,257.20` | `$473.15` | `0.09` |
| `$5,257.21` | `$473.15` | `0.09` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Width_5257_20_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_5257_20_minus:
  definition result.general_taxable_base equals $5,257.19
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $473.15
  assertion result.regional_general_average_tax_rate = Present content 0.09

#[test]
declaration scope Test_Oracle_Asturias_General_Width_5257_20_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_5257_20_exact:
  definition result.general_taxable_base equals $5,257.20
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $473.15
  assertion result.regional_general_average_tax_rate = Present content 0.09

#[test]
declaration scope Test_Oracle_Asturias_General_Width_5257_20_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_5257_20_plus:
  definition result.general_taxable_base equals $5,257.21
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $473.15
  assertion result.regional_general_average_tax_rate = Present content 0.09
```

Amplitud `$15,300.00` usada como base.

`$1,120.50 + 12,00 % × 2.850,00 (= $342.00) = $1,462.50`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$15,299.99` | `$1,462.50` | `0.0956` |
| `$15,300.00` | `$1,462.50` | `0.0956` |
| `$15,300.01` | `$1,462.50` | `0.0956` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Width_15300_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_15300_00_minus:
  definition result.general_taxable_base equals $15,299.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,462.50
  assertion result.regional_general_average_tax_rate = Present content 0.0956

#[test]
declaration scope Test_Oracle_Asturias_General_Width_15300_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_15300_00_exact:
  definition result.general_taxable_base equals $15,300.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,462.50
  assertion result.regional_general_average_tax_rate = Present content 0.0956

#[test]
declaration scope Test_Oracle_Asturias_General_Width_15300_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_15300_00_plus:
  definition result.general_taxable_base equals $15,300.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,462.50
  assertion result.regional_general_average_tax_rate = Present content 0.0956
```

Amplitud `$20,400.00` usada como base.

`$1,120.50 + $630.86 + 14,00 % × 2.692,80 (= 376,992 → $376.99) = $2,128.35`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$20,399.99` | `$2,128.35` | `0.1043` |
| `$20,400.00` | `$2,128.35` | `0.1043` |
| `$20,400.01` | `$2,128.35` | `0.1043` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Width_20400_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_20400_00_minus:
  definition result.general_taxable_base equals $20,399.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,128.35
  assertion result.regional_general_average_tax_rate = Present content 0.1043

#[test]
declaration scope Test_Oracle_Asturias_General_Width_20400_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_20400_00_exact:
  definition result.general_taxable_base equals $20,400.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,128.35
  assertion result.regional_general_average_tax_rate = Present content 0.1043

#[test]
declaration scope Test_Oracle_Asturias_General_Width_20400_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_20400_00_plus:
  definition result.general_taxable_base equals $20,400.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,128.35
  assertion result.regional_general_average_tax_rate = Present content 0.1043
```

Amplitud `$16,592.80` usada como base.

`$1,120.50 + 12,00 % × 4.142,80 (= 497,136 → $497.14) = $1,617.64`; un céntimo
menos de base da `497,1348 → $497.13` y la cuota baja a `$1,617.63`. Es el único punto del
recorrido donde los tres valores del umbral no coinciden.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$16,592.79` | `$1,617.63` | `0.0975` |
| `$16,592.80` | `$1,617.64` | `0.0975` |
| `$16,592.81` | `$1,617.64` | `0.0975` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Width_16592_80_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_16592_80_minus:
  definition result.general_taxable_base equals $16,592.79
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,617.63
  assertion result.regional_general_average_tax_rate = Present content 0.0975

#[test]
declaration scope Test_Oracle_Asturias_General_Width_16592_80_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_16592_80_exact:
  definition result.general_taxable_base equals $16,592.80
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,617.64
  assertion result.regional_general_average_tax_rate = Present content 0.0975

#[test]
declaration scope Test_Oracle_Asturias_General_Width_16592_80_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_16592_80_plus:
  definition result.general_taxable_base equals $16,592.81
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,617.64
  assertion result.regional_general_average_tax_rate = Present content 0.0975
```

Amplitud `$20,000.00` usada como base.

`$1,120.50 + $630.86 + 14,00 % × 2.292,80 (= 320,992 → $320.99) = $2,072.35`, que
coincide con el cálculo por tramos de la nota del backlog.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$19,999.99` | `$2,072.35` | `0.1036` |
| `$20,000.00` | `$2,072.35` | `0.1036` |
| `$20,000.01` | `$2,072.35` | `0.1036` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Width_20000_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_20000_00_minus:
  definition result.general_taxable_base equals $19,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,072.35
  assertion result.regional_general_average_tax_rate = Present content 0.1036

#[test]
declaration scope Test_Oracle_Asturias_General_Width_20000_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_20000_00_exact:
  definition result.general_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,072.35
  assertion result.regional_general_average_tax_rate = Present content 0.1036

#[test]
declaration scope Test_Oracle_Asturias_General_Width_20000_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_20000_00_plus:
  definition result.general_taxable_base equals $20,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,072.35
  assertion result.regional_general_average_tax_rate = Present content 0.1036
```

Amplitud `$85,000.00` usada como base.

`$11,377.61 + 22,50 % × 15.000,00 (= $3,375.00) = $14,752.61`.

| Base liquidable general | Cuota íntegra | Tipo medio |
| ---: | ---: | ---: |
| `$84,999.99` | `$14,752.61` | `0.1736` |
| `$85,000.00` | `$14,752.61` | `0.1736` |
| `$85,000.01` | `$14,752.61` | `0.1736` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Width_85000_00_minus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_85000_00_minus:
  definition result.general_taxable_base equals $84,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,752.61
  assertion result.regional_general_average_tax_rate = Present content 0.1736

#[test]
declaration scope Test_Oracle_Asturias_General_Width_85000_00_exact:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_85000_00_exact:
  definition result.general_taxable_base equals $85,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,752.61
  assertion result.regional_general_average_tax_rate = Present content 0.1736

#[test]
declaration scope Test_Oracle_Asturias_General_Width_85000_00_plus:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Width_85000_00_plus:
  definition result.general_taxable_base equals $85,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,752.61
  assertion result.regional_general_average_tax_rate = Present content 0.1736
```

## 5. `AsturiasSavingsScale` — fronteras del art. 76.1.º

La escala del ahorro no es competencia de la Comunidad Autónoma: el art. 2 de la norma asturiana
solo fija la escala de la base general, así que se aplica la del art. 76.1.º LIRPF del texto
estatal fijado, modulada por la parte del mínimo autonómico que el art. 56.2 deja en la base del
ahorro. Con `regional_minimum_in_savings_base` a `$0.00` el *scope* devuelve la tabla pura.
Umbrales del backlog: `$0`, `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00`, cada uno en
`u - $0.01`, `u` y `u + $0.01`, y las amplitudes `$44,000.00`, `$150,000.00` y `$100,000.00` al
final del apartado.

Frontera `$0.00`.

Sin base del ahorro la cuota es `$0.00`; con `$0.01`, `9,5 % × $0.01 = 0,00095`
desaparece en el redondeo y sigue en `$0.00`.

| Base liquidable del ahorro | Cuota íntegra |
| ---: | ---: |
| `$0.00` | `$0.00` |
| `$0.01` | `$0.00` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_0_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_0_exact:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_0_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_0_plus:
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

Frontera `$6,000.00`.

`$6,000.00 × 9,5 % = $570.00`, la cuota publicada en la fila `6.000,00`.

| Base liquidable del ahorro | Cuota íntegra |
| ---: | ---: |
| `$5,999.99` | `$570.00` |
| `$6,000.00` | `$570.00` |
| `$6,000.01` | `$570.00` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_6000_00_minus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_6000_00_minus:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_6000_00_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_6000_00_exact:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_6000_00_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_6000_00_plus:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00
```

Frontera `$50,000.00`.

`$570.00 + 44.000,00 × 10,5 % (= $4,620.00) = $5,190.00`, la cuota publicada en
la fila `50.000,00`.

| Base liquidable del ahorro | Cuota íntegra |
| ---: | ---: |
| `$49,999.99` | `$5,190.00` |
| `$50,000.00` | `$5,190.00` |
| `$50,000.01` | `$5,190.00` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_50000_00_minus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_50000_00_minus:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_50000_00_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_50000_00_exact:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_50000_00_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_50000_00_plus:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

Frontera `$200,000.00`.

`$5,190.00 + 150.000,00 × 11,5 % (= $17,250.00) = $22,440.00`, la cuota
publicada en la fila `200.000,00`.

| Base liquidable del ahorro | Cuota íntegra |
| ---: | ---: |
| `$199,999.99` | `$22,440.00` |
| `$200,000.00` | `$22,440.00` |
| `$200,000.01` | `$22,440.00` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_200000_00_minus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_200000_00_minus:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_200000_00_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_200000_00_exact:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_200000_00_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_200000_00_plus:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00
```

Frontera `$300,000.00`.

`$22,440.00 + 100.000,00 × 13,5 % (= $13,500.00) = $35,940.00`, la cuota
publicada en la fila `300.000,00`. El tramo siguiente es «En adelante» al 15 %: `$300,000.01`
aporta `0,0015` → `$0.00` y la cuota no se mueve.

| Base liquidable del ahorro | Cuota íntegra |
| ---: | ---: |
| `$299,999.99` | `$35,940.00` |
| `$300,000.00` | `$35,940.00` |
| `$300,000.01` | `$35,940.00` |

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_300000_00_minus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_300000_00_minus:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_300000_00_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_300000_00_exact:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_300000_00_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_300000_00_plus:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00
```

Las tres amplitudes del art. 76.1.º, usadas como base del ahorro:

- `$44,000.00`: `9,5 % × 6.000,00 (= $570.00) + 10,5 % × 38.000,00 (= $3,990.00) = $4,560.00`.
- `$150,000.00`: `$570.00 + $4,620.00 + 11,5 % × 100.000,00 (= $11,500.00) = $16,690.00`.
- `$100,000.00`: `$570.00 + $4,620.00 + 11,5 % × 50.000,00 (= $5,750.00) = $10,940.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_44000_00_minus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_44000_00_minus:
  definition result.savings_taxable_base equals $43,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_44000_00_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_44000_00_exact:
  definition result.savings_taxable_base equals $44,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_44000_00_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_44000_00_plus:
  definition result.savings_taxable_base equals $44,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $4,560.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_150000_00_minus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_150000_00_minus:
  definition result.savings_taxable_base equals $149,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_150000_00_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_150000_00_exact:
  definition result.savings_taxable_base equals $150,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_150000_00_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_150000_00_plus:
  definition result.savings_taxable_base equals $150,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $16,690.00
```

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_100000_00_minus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_100000_00_minus:
  definition result.savings_taxable_base equals $99,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_100000_00_exact:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_100000_00_exact:
  definition result.savings_taxable_base equals $100,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00

#[test]
declaration scope Test_Oracle_Asturias_Savings_Width_100000_00_plus:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Width_100000_00_plus:
  definition result.savings_taxable_base equals $100,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $10,940.00
```

## 6. Art. 74.1.2.º y 74.2 — minoración por el mínimo autonómico y tipo medio

El art. 74.1 ordena aplicar la escala **dos veces** y restar: «A la base liquidable general se le
aplicarán los tipos de la escala» (número 1.º) y «La cuantía resultante se minorará en el importe
derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y
familiar […] la escala prevista en el número 1.º anterior» (número 2.º). El mínimo autonómico del
art. 56.3 LIRPF lo publican los arts. 2 bis a 2 quinquies de la norma asturiana: el mínimo general
del contribuyente es de `$6,105.00` (art. 2 bis.1).

Caso central, base `$40,000.00` y mínimo `$6,105.00`:

- `escala(40.000) = 1.120,50 + 630,86 + 2.142,00 + 19,20 % × 6.992,80 (= 1.342,6176 → $1,342.62)
  = $5,235.98`.
- `escala(6.105) = 9,00 % × 6.105,00 = $549.45`.
- Cuota `5.235,98 − 549,45 = $4,686.53`; tipo medio `4.686,53 / 40.000,00 = 0,11716325` →
  `0.1172`.

Con el mínimo igual a la base (`$2,000.00`) las dos aplicaciones de la escala valen `9,00 % ×
2.000,00 = $180.00` y la cuota es `$0.00`, con tipo medio `0.0`: es el límite del art. 56.2 en su
párrafo segundo, ya recortado por el llamador.

`$40,000.00` con mínimo `$6,105.00` da `$4,686.53` y tipo medio `0.1172`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Minimum_Subtraction_Base_40000_00:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Minimum_Subtraction_Base_40000_00:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,686.53
  assertion result.regional_general_average_tax_rate = Present content 0.1172
```

`$2,000.00` con mínimo `$2,000.00` da `$0.00` y tipo medio `0.0`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Minimum_Subtraction_Minimum_Equals_Base:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Minimum_Subtraction_Minimum_Equals_Base:
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $2,000.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0
```

## 7. Art. 75 LIRPF — anualidades por alimentos a favor de los hijos

El art. 75 exige tres hechos para aplicar la escala **separadamente** a las anualidades y al resto
de la base liquidable general: que se satisfagan anualidades por alimentos a los hijos del art. 7.k,
que los hijos **no** tengan derecho al mínimo por descendientes del art. 58 y que «el importe de
aquellas sea inferior a la base liquidable general». La cuantía total se minora en la escala
aplicada a la parte de la base correspondiente al mínimo «incrementado en 1.980 euros anuales», y
«sin que pueda resultar negativa como consecuencia de tal minoración».

Caso central, base `$40,000.00`, mínimo `$6,105.00`, anualidades `$12,000.00`, hijos sin derecho al
mínimo por descendientes:

- `escala(12.000) = 9,00 % × 12.000,00 = $1,080.00`.
- Resto `28.000,00`: `1.120,50 + 630,86 + 14,00 % × 10.292,80 (= 1.440,992 → $1,440.99) =
  $3,192.35`.
- Mínimo incrementado `6.105,00 + 1.980,00 = 8.085,00` (inferior a la base, no se recorta):
  `escala(8.085) = 9,00 % × 8.085,00 = $727.65`.
- Cuota `1.080,00 + 3.192,35 − 727,65 = $3,544.70`; tipo medio `3.544,70 / 40.000,00 = 0,0886175`
  → `0.0886`.

La misma base y el mismo mínimo **sin** la excepción del art. 75 dan `$4,686.53` (§6): la diferencia
de más de mil euros es lo que hace visible si la excepción prevalece sobre el art. 74.1 o no.

Con anualidades `$12,000.00` y sin derecho al mínimo por descendientes: `$3,544.70`, tipo medio
`0.0886`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_Applies_Base_40000:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_Applies_Base_40000:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,544.70
  assertion result.regional_general_average_tax_rate = Present content 0.0886
```

Con los mismos datos y los hijos **con** derecho al mínimo por descendientes la excepción no
se aplica: `$4,686.53`, tipo medio `0.1172`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_Children_Entitled:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_Children_Entitled:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,686.53
  assertion result.regional_general_average_tax_rate = Present content 0.1172
```

Sin anualidades (`$0.00`) tampoco se aplica: `$4,686.53`, tipo medio `0.1172`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_Zero:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_Zero:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,686.53
  assertion result.regional_general_average_tax_rate = Present content 0.1172
```

Frontera de «sea inferior a la base liquidable general», con base `$19,000.00` y mínimo
`$0.00` para que la comparación no se mezcle con la minoración del mínimo:

- Anualidades `$18,999.99` (un céntimo por debajo): aplica. `escala(18.999,99) = 1.120,50 + 630,86 +
  14,00 % × 1.292,79 (= 180,9906 → $180.99) = $1,932.35`; el resto de la base es `$0.01` y
  `escala($0.01) = $0.00`; el mínimo incrementado del art. 75 es `$0.00 + $1,980.00 = $1,980.00` y
  `escala(1.980) = 9,00 % × 1.980,00 = $178.20`; cuota
  `1.932,35 + 0,00 − 178,20 = $1,754.15`.
- Anualidades `$19,000.00` (igual a la base): **no** aplica, porque el texto dice «inferior» y no
  «igual o inferior»; cuota `escala(19.000) = $1,932.35`.
- Anualidades `$19,000.01` (un céntimo por encima): no aplica; cuota `$1,932.35`.

Anualidades `$18,999.99` (un céntimo por debajo de la base: aplica): `$1,754.15`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_18999_99_Of_Base_19000:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_18999_99_Of_Base_19000:
  definition result.general_taxable_base equals $19,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $18,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,754.15
  assertion result.regional_general_average_tax_rate = Present content 0.0923
```

Anualidades `$19,000.00` (igual a la base: no aplica): `$1,932.35`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_19000_00_Of_Base_19000:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_19000_00_Of_Base_19000:
  definition result.general_taxable_base equals $19,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $19,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,932.35
  assertion result.regional_general_average_tax_rate = Present content 0.1017
```

Anualidades `$19,000.01` (un céntimo por encima: no aplica): `$1,932.35`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_19000_01_Of_Base_19000:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_19000_01_Of_Base_19000:
  definition result.general_taxable_base equals $19,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $19,000.01
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,932.35
  assertion result.regional_general_average_tax_rate = Present content 0.1017
```

Cláusula «sin que pueda resultar negativa como consecuencia de tal minoración». Base
`$13,400.00`, mínimo `$11,500.00`, anualidades `$1.00`:

- `escala($1.00) = 9,00 % × 1,00 = $0.09`.
- Resto `$13,399.00`: `1.120,50 + 12,00 % × 949,00 (= $113.88) = $1,234.38`.
- Mínimo incrementado `11.500,00 + 1.980,00 = 13.480,00`, recortado a la base `$13,400.00`;
  `escala(13.400) = 1.120,50 + 12,00 % × 950,00 (= $114.00) = $1,234.50`.
- Suma `0,09 + 1.234,38 = $1,234.47`; minoración `1.234,47 − 1.234,50 = −$0.03`, que la cláusula
  lleva a **`$0.00`**.

La minoración no puede taparse con una condición negativa sobre la regla general del art. 74.1
(`AGENTS.md` §1.2): es el suelo del propio art. 75 el que fija el `$0.00`. Con los hijos con
derecho al mínimo por descendientes la excepción no se aplica y la cuota es la del art. 74.1.2.º:
`escala(13.400) − escala(11.500) = 1.234,50 − 1.035,00 = $199.50`.

El suelo del art. 75 deja la cuota en `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_Floor_At_Zero:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_Floor_At_Zero:
  definition result.general_taxable_base equals $13,400.00
  definition result.regional_personal_and_family_allowance equals $11,500.00
  definition result.regional_minimum_in_general_base equals $11,500.00
  definition result.food_annuities_to_children equals $1.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0
```

Sin la excepción, la misma base paga `$199.50`, que es `escala(13.400) − escala(11.500)`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Food_Annuities_Floor_Not_Reached:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_Food_Annuities_Floor_Not_Reached:
  definition result.general_taxable_base equals $13,400.00
  definition result.regional_personal_and_family_allowance equals $11,500.00
  definition result.regional_minimum_in_general_base equals $11,500.00
  definition result.food_annuities_to_children equals $1.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $199.50
  assertion result.regional_general_average_tax_rate = Present content 0.0149
```

## 8. Arts. 56.2 y 73 — reparto del mínimo entre las dos bases y cuota íntegra autonómica

El art. 56.3 LIRPF forma el mínimo personal y familiar sumando el mínimo del contribuyente y los
mínimos por descendientes, ascendientes y discapacidad, con los importes que apruebe la Comunidad;
el art. 56.2 lo reparte entre las dos bases y el art. 73 suma las dos cuotas de los arts. 74 y 76.
Primero el reparto solo, en `AsturiasMinimumAllocation`, con el mínimo general del contribuyente
`$6,105.00`:

- Base general `$40,000.00` (superior al mínimo): todo el mínimo forma parte de la base general y
  nada queda para el ahorro.
- Base general `$5,000.00` (inferior): forma parte de la general por `$5,000.00` y del ahorro por
  el resto, `$1,105.00`.
- Base general `$6,105.00` (igual): el mínimo cabe entero en la general y no queda resto; el
  párrafo segundo solo habla de «inferior», y el reparto continuo de los tres párrafos da la misma
  solución por cualquiera de los dos lados.
- Base general `$0.00` (no existe): el mínimo pasa íntegro al ahorro (párrafo tercero).
- Base general `$3,000.00` y base del ahorro `$500.00`: el resto del mínimo son `$3,105.00`, pero la
  parte del ahorro no puede superar la base del ahorro, así que se queda en `$500.00`.
- Base general `$20,000.00` y mínimo `$0.00`: no hay nada que repartir.

Base general superior al mínimo: todo el mínimo en la general. Esperado: general `$6,105.00`, ahorro `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Allocation_General_Above_Minimum:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_Oracle_Asturias_Allocation_General_Above_Minimum:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Base general inferior al mínimo: `$5,000.00` en la general y `$1,105.00` en el ahorro. Esperado: general `$5,000.00`, ahorro `$1,105.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Allocation_General_Below_Minimum:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_Oracle_Asturias_Allocation_General_Below_Minimum:
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $5,000.00
  assertion result.regional_minimum_in_savings_base = $1,105.00
```

Base general igual al mínimo: el mínimo cabe entero en la general. Esperado: general `$6,105.00`, ahorro `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Allocation_General_Equals_Minimum:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_Oracle_Asturias_Allocation_General_Equals_Minimum:
  definition result.general_taxable_base equals $6,105.00
  definition result.savings_taxable_base equals $5,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Sin base general (art. 56.2, párrafo tercero): el mínimo íntegro al ahorro. Esperado: general `$0.00`, ahorro `$6,105.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Allocation_No_General_Base:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_Oracle_Asturias_Allocation_No_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00
```

El resto del mínimo (`$3,105.00`) se recorta a la base del ahorro (`$500.00`). Esperado: general `$3,000.00`, ahorro `$500.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Allocation_Savings_Base_Caps_Rest:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_Oracle_Asturias_Allocation_Savings_Base_Caps_Rest:
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $500.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $500.00
```

Mínimo `$0.00`: las dos partes son `$0.00`. Esperado: general `$0.00`, ahorro `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Allocation_Zero_Minimum:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_Oracle_Asturias_Allocation_Zero_Minimum:
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Caso con base general por encima del mínimo (`$40,000.00`), base del ahorro `$10,000.00` y
mínimo del contribuyente `$6,105.00` (los otros tres mínimos a cero):

- Mínimo personal y familiar `$6,105.00`; la base general lo supera, así que el mínimo forma parte
  de la general por sus `$6,105.00` y `regional_minimum_in_savings_base = $0.00` (art. 56.2,
  párrafo primero).
- Cuota general `$4,686.53` (§6); cuota del ahorro `escala(10.000) − escala(0) = $570.00 +
  10,5 % × 4.000,00 (= $420.00) = $990.00`.
- Cuota íntegra autonómica `4.686,53 + 990,00 = $5,676.53`.

Esperado: general `$4,686.53`, ahorro `$990.00`, total `$5,676.53`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_General_Above_Minimum:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_General_Above_Minimum:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $4,686.53
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,676.53
```

Base general `$5,000.00` (inferior al mínimo de `$6,105.00`) y base del ahorro
`$10,000.00`:

- El mínimo forma parte de la general por `$5,000.00` y del ahorro por `$1,105.00` (art. 56.2,
  párrafo segundo).
- Cuota general `escala(5.000) − escala(5.000) = $0.00`.
- Cuota del ahorro `escala(10.000) − escala(1.105)`: `9,5 % × 1.105,00 = 104,975 → $104.98`, de modo
  que la cuota es `990,00 − 104,98 = $885.02`. La mitad exacta del céntimo (`104,975`) se aleja de
  cero, que es el redondeo nativo de `money` (`Fiscal_types` §4.2).
- Cuota íntegra autonómica `$885.02`.

Esperado: general `$0.00`, ahorro `$885.02`, total `$885.02`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_General_Below_Minimum:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_General_Below_Minimum:
  definition result.general_taxable_base equals $5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $885.02
  assertion result.regional_gross_tax = $885.02
```

Los cuatro mínimos autonómicos se suman en `regional_personal_and_family_allowance`
(art. 56.3 LIRPF), con las cuantías asturianas: contribuyente `$6,105.00` (art. 2 bis.1),
ascendientes `$1,265.00` (art. 2 quater.1), y dos importes de los tickets `W2-AS-03` y `W2-AS-04`
que se toman como datos (`$2,400.00` y `$3,000.00`), porque sus cuantías no son de este ticket:

- Mínimo personal y familiar `6.105,00 + 1.265,00 + 2.400,00 + 3.000,00 = $12,770.00`.
- Base general `$40,000.00`, base del ahorro `$0.00`: el mínimo cabe entero en la general.
- Cuota general `escala(40.000) − escala(12.770)`, con `escala(12.770) = 1.120,50 + 12,00 % × 320,00
  (= $38.40) = $1,158.90`: `5.235,98 − 1.158,90 = $4,077.08`; cuota del ahorro `$0.00`.
- Cuota íntegra autonómica `$4,077.08`.

Esperado: mínimo `$12,770.00`, general `$4,077.08`, ahorro `$0.00`, total `$4,077.08`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_Four_Minimums:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_Four_Minimums:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $1,265.00
  definition result.regional_descendants_minimum equals $2,400.00
  definition result.regional_disability_minimum equals $3,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $12,770.00
  assertion result.regional_general_gross_tax = $4,077.08
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $4,077.08
```

Sin base liquidable general y con base del ahorro `$20,000.00` y mínimo `$6,105.00` (art.
56.2, párrafo tercero): el mínimo pasa íntegro al ahorro y la cuota es
`escala(20.000) − escala(6.105) = [570,00 + 10,5 % × 14.000,00 (= $1,470.00) = 2.040,00] − 581,03 =
$1,458.97`. El mínimo de `$6,105.00` cruza el límite de `$6,000.00` de la escala del ahorro, de modo
que su cuota es `570,00 + 10,5 % × 105,00 (= 11,025 → $11.03) = $581.03`.

Esperado: general `$0.00`, ahorro `$1,458.97`, total `$1,458.97`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_No_General_Base:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_No_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,458.97
  assertion result.regional_gross_tax = $1,458.97
```

El art. 75 atraviesa también `AsturiasGrossTax`: base general `$40,000.00`, base del ahorro
`$0.00`, mínimo `$6,105.00`, anualidades `$12,000.00` y hijos sin derecho al mínimo por
descendientes dan la cuota de §7, `$3,544.70`, sin cuota del ahorro.

Esperado: general `$3,544.70`, ahorro `$0.00`, total `$3,544.70`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_Food_Annuities:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_Food_Annuities:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $12,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $3,544.70
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,544.70
```

## 9. Clases de entrada obligatorias (`edge_classes_strict: true`)

El backlog de `W2-AS-01` declara `negative_money` y `zero_divisor`. `empty_and_singleton_list` y
`boundary_dates` no se declaran y no se inventan: ninguno de los cuatro *scopes* recibe una lista ni
una fecha —la única lista, `regional_general_scale`, es una salida, y las anualidades por alimentos
llegan ya calculadas—, así que esas dos clases no tienen entrada que las ejercite.

### `negative_money`

La base liquidable general negativa es el supuesto de los arts. 48.a y 50.3 LIRPF en su lectura
literal («sin que pueda resultar negativa»): no existe base general y el mínimo pasa íntegro al
ahorro (art. 56.2, párrafo tercero). Base general `-$5,000.00`, base del ahorro `$20,000.00` y
mínimo `$6,105.00`:

- `regional_minimum_in_general_base = $0.00` y `regional_minimum_in_savings_base = $6,105.00`.
- Cuota general `escala(-5.000) − escala(0) = $0.00`: la escala no aporta nada por debajo de cero y
  la base negativa no se grava, pero tampoco se convierte en una devolución.
- Cuota del ahorro `$1,458.97`, la de §8 en este mismo reparto.
- Cuota íntegra autonómica `$1,458.97`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Allocation_Negative_General_Base:
  output result scope Asturias_scale.AsturiasMinimumAllocation

scope Test_Oracle_Asturias_Allocation_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00
```

En la cuota íntegra: general `$0.00`, ahorro `$1,458.97`, total `$1,458.97`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_Negative_General_Base:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $1,458.97
  assertion result.regional_gross_tax = $1,458.97
```

Base del ahorro negativa (`-$3,000.00`) sin base general: la parte del mínimo que cabe en una
base negativa es `$0.00` (ADR 003 §4.1) y las dos cuotas quedan en `$0.00`, porque la escala
no aporta cuota por debajo de cero ni un importe negativo se convierte en devolución.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_Negative_Savings_Base:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_Negative_Savings_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals -$3,000.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

### `zero_divisor`

El art. 74.2 divide la cuota entre la base liquidable general para obtener el tipo medio: sin base
general no hay cociente y el precepto no fija ningún tipo, así que la salida es `Absent`
(ADR 003 §3.e.4). Es el caso `$0.00` de §3 y también el de una base negativa, que es «no existe base
liquidable general». Sin base general **ni** base del ahorro, el mínimo no cabe en ninguna parte y
las dos cuotas son `$0.00`.

Mínimo `$6,105.00` sin ninguna base: general `$0.00`, ahorro `$0.00`, total `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Gross_Tax_No_Base_At_All:
  output result scope Asturias_scale.AsturiasGrossTax

scope Test_Oracle_Asturias_Gross_Tax_No_Base_At_All:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_taxpayer_minimum equals $6,105.00
  definition result.regional_ascendants_minimum equals $0.00
  definition result.regional_descendants_minimum equals $0.00
  definition result.regional_disability_minimum equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_personal_and_family_allowance = $6,105.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

Base negativa en la escala: cuota `$0.00` y tipo medio `Absent`, porque el cociente
del art. 74.2 solo existe con base positiva.

```catala
#[test]
declaration scope Test_Oracle_Asturias_General_Scale_Negative_Base_Rate:
  output result scope Asturias_scale.AsturiasGeneralScale

scope Test_Oracle_Asturias_General_Scale_Negative_Base_Rate:
  definition result.general_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Absent
```

La escala del ahorro tampoco aporta cuota por debajo de `$0.00`: base `-$3,000.00` y parte del
mínimo a `$0.00` dejan la cuota en `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Asturias_Savings_Scale_Negative_Base:
  output result scope Asturias_scale.AsturiasSavingsScale

scope Test_Oracle_Asturias_Savings_Scale_Negative_Base:
  definition result.savings_taxable_base equals -$3,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 10. Qué no se prueba aquí

- Las dos tablas como listas (`regional_general_scale` y `regional_savings_scale`): son salidas de
  tipo `list of Fiscal_math.ScaleBracket` y el lenguaje de tests del proyecto no expresa aserciones
  sobre listas de estructuras. La tabla se contrasta por sus efectos, límite a límite, en §3, §4
  y §5, y su coherencia aritmética en §1.
- Los importes de los mínimos de los arts. 2 bis a 2 quinquies, que son entradas del ticket: son
  materia de `W2-AS-02`, `W2-AS-03` y `W2-AS-04` y aquí se reciben ya sumados (o, en
  `AsturiasGrossTax`, como los cuatro sumandos con los importes que el propio llamador entrega).
- El reparto del mínimo **estatal** del art. 56.2, que es de `State_gross_tax` (Oleada 1) y aquí solo
  se recibe resuelto como la parte autonómica.
- Las casillas del Modelo 100 y el contraste al céntimo con Renta WEB o el Manual de la AEAT: el
  ticket no publica casillas, así que ese cotejo corresponde a la integración de la oleada.

## 11. Ficheros de frontera del ticket

Los umbrales en dinero del backlog de `W2-AS-01` que este fichero cubre, cada uno en `u - $0.01`,
`u` y `u + $0.01`: `$0` (en `$0` y `$0.01`), `$12,450.00`, `$5,257.20`, `$17,707.20`, `$15,300.00`,
`$33,007.20`, `$20,400.00`, `$53,407.20`, `$16,592.80`, `$70,000.00`, `$20,000.00`, `$90,000.00`,
`$85,000.00`, `$175,000.00`, `$6,000.00`, `$50,000.00`, `$200,000.00`, `$300,000.00`,
`$44,000.00`, `$150,000.00` y `$100,000.00`. Los porcentajes (`9,00 %`, `12,00 %`, `14,00 %`,
`19,20 %`, `21,50 %`, `22,50 %`, `25,00 %`, `26,00 %`, `9,5 %`, `10,5 %`, `11,5 %`, `13,5 %` y
`15 %`) no son fronteras de entrada: la ley no condiciona ningún resultado a superarlos, y cada uno
se verifica por el importe que produce en el tramo en que actúa (§1, §3 y §5).

