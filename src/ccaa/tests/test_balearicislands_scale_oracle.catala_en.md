> Using BalearicIslands_scale
> Using Fiscal_math

# Tests (Oracle) — W2-IB-01 Escala autonómica del IRPF de Illes Balears: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-IB-01` (art. 1 del Decreto Legislativo 1/2014 de Illes Balears y arts. 74
y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto fijado, con la
aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se escala con
el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (BOE-A-2014-6925, commit
7662a9e5c3e3b2220359bd58185c68a1ce678915) para los arts. 1 y 2 del Decreto Legislativo 1/2014 y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2 y 56.3, 57.1,
73, 74, 75 y 76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/illes_balears.json`, con huella
`899e519791044cf51aeefc47028ad150dc246748aba95ca0a6b452f4258f6a09`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta. La tabla del art. 1 tiene amplitudes en
  euros enteros y tipos que dan céntimos exactos, de modo que en los límites coincide al céntimo con
  la columna «Cuota íntegra» del BOE; fuera de los límites, un exceso de `$0.01` en un tramo del
  9 % al 24,75 % aporta entre 0,0009 y 0,002475 euros → `$0.00`, así que la cuota no se mueve entre
  `u - $0.01`, `u` y `u + $0.01`.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra – Euros» del BOE, comprobada fila a fila en §2.
- **La cuota de la base general es la resta de dos importes de escala** (ADR 003 §3.c.2, nota de la
  spec congelada): `escala(base) − escala(parte de la base correspondiente al mínimo)`. Los dos son
  importes legales ya redondeados al céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta;
  no hay cadena en `decimal` que redondear.
- **Tipo medio como fracción en `[0, 1]`**, redondeado una sola vez a cuatro decimales de fracción
  (art. 74.2 LIRPF «se expresará con dos decimales», ADR 003 §3.e.2 / divergencia D-4), y **`Absent`
  cuando la base liquidable general es cero** (ADR 003 §3.e.4 / divergencia D-5). Ninguno de los
  tipos medios afirmados en este fichero cae en una frontera de redondeo dudosa: se han elegido bases
  cuyo cociente no es un empate en la cuarta cifra, y por eso las bases `$10,000.00` y `$18,000.00`
  llevan un céntimo de más cuando se afirma su tipo medio (§5).
- **Mínimo autonómico de referencia `$5,550.00`**: el mínimo del contribuyente con carácter general
  del art. 57.1 LIRPF (5.550 euros anuales), que el art. 2 del Decreto Legislativo 1/2014 **no**
  incrementa (ADR 007 §4: la enumeración del art. 2 es cerrada y el mínimo general no está en ella;
  el 10 % alcanza solo al incremento por mayor de 65 años, al adicional por mayor de 75, al segundo,
  tercero y cuarto y siguientes descendientes, a los ascendientes y a la discapacidad). Es un `input`
  del llamador: los casos lo aportan junto con la parte que le corresponde en cada base, tal como la
  reparte el art. 56.2. `escala($5,550.00) = 5.550,00 × 9 % =` **`$499.50`** exactos, que es la
  minoración del art. 74.1.2.º de toda la escala general, y `escala($6,815.00) = 6.815,00 × 9 % =`
  **`$613.35`**, la del caso de control del ADR 007 (mínimo de un contribuyente de 66 años:
  `5.550,00 + 1.265,00 = 6.815,00`). En la escala del ahorro, `escala($5,550.00) = 5.550,00 × 9,5 % =`
  **`$527.25`**.
- **La escala del ahorro no es competencia autonómica** (art. 76 LIRPF): es la tabla del texto estatal
  fijado, idéntica a la del art. 66.1 LIRPF en la redacción de la disposición final 7.2 de la Ley
  7/2024 (5 tramos del 9,5 % al 15 %).

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 1 del Decreto Legislativo 1/2014 — `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:200-221`

```text
###### Artículo 1. Escala autonómica del impuesto aplicable a la base liquidable general.

La escala autonómica del impuesto sobre la renta de las personas físicas aplicable a la base liquidable general es la siguiente:

| Base liquidable desde – Euros | Cuota íntegra – Euros | Resto de base liquidable hasta – Euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 10.000 | 9 |
| 10.000 | 900 | 8.000 | 11,25 |
| 18.000 | 1.800 | 12.000 | 14,25 |
| 30.000 | 3.510 | 18.000 | 17,50 |
| 48.000 | 6.660 | 22.000 | 19 |
| 70.000 | 10.840 | 20.000 | 21,75 |
| 90.000 | 15.190 | 30.000 | 22,75 |
| 120.000 | 22.015 | 55.000 | 23,75 |
| 175.000 | 35.077,50 | En adelante | 24,75 |

> <small>Se modifica por la disposición final 2.1 de la Ley 12/2023, de 29 de diciembre. [Ref. BOE-A-2024-1569](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1569)</small>

> <small>Se modifica por la disposición final 2.1 de la Ley 12/2015, de 29 de diciembre. [Ref. BOE-A-2016-824](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-824).</small>

> <small>Se modifica por la disposición final 2.1 de la Ley 13/2014, de 29 de diciembre. [Ref. BOE-A-2015-1059](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1059).</small>
```

### Artículo 2 del Decreto Legislativo 1/2014 — `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md:226-234`

```text
###### Artículo 2. Incremento del mínimo personal y familiar.

Se incrementan en un 10 % los importes correspondientes a los mínimos del contribuyente, por descendientes y por discapacidad, que forman parte del mínimo personal y familiar, siguientes:

a) El mínimo del contribuyente mayor de sesenta y cinco años y mayor de setenta y cinco años.

b) El mínimo por el segundo, el mínimo por el tercero y el mínimo por el cuarto y siguientes descendientes.

c) El mínimo por ascendientes.

d) El mínimo por discapacidad.
```

### Artículo 56.2 y 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2100-2112`

```text
###### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.
```

### Artículo 57.1 LIRPF (mínimo del contribuyente) — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2118`

```text
1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.
```

### Artículo 73 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2632`

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### Artículo 74 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2634-2648`

```text
###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.
```

### Artículo 75 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2656-2658`

```text
###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.
```

### Artículo 76 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2690`

```text
###### Artículo 76. Tipo de gravamen del ahorro.

La parte de base liquidable del ahorro que exceda, en su caso, del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, será gravada de la siguiente forma:

1.º A la base liquidable del ahorro se le aplicarán los tipos que se indican en la siguiente escala:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta ley, la escala prevista en el número 1.º anterior.
```

## 2. Coherencia de la columna «Cuota íntegra» y transcripción de las dos tablas

Escala del art. 1, comprobada fila a fila desde las columnas «Resto de base liquidable hasta» y «Tipo
aplicable». La cuota acumulada en cada límite es la suma de los productos de todos los tramos
anteriores y coincide al céntimo con la columna «Cuota íntegra» del BOE: 10.000,00 × 9 % = **900,00**;
8.000,00 × 11,25 % = 900,00 y 900,00 + 900,00 = **1.800,00**; 12.000,00 × 14,25 % = 1.710,00 y
1.800,00 + 1.710,00 = **3.510,00**; 18.000,00 × 17,50 % = 3.150,00 y 3.510,00 + 3.150,00 =
**6.660,00**; 22.000,00 × 19 % = 4.180,00 y 6.660,00 + 4.180,00 = **10.840,00**; 20.000,00 × 21,75 % =
4.350,00 y 10.840,00 + 4.350,00 = **15.190,00**; 30.000,00 × 22,75 % = 6.825,00 y 15.190,00 + 6.825,00
= **22.015,00**; 55.000,00 × 23,75 % = 13.062,50 y 22.015,00 + 13.062,50 = **35.077,50**. Las
amplitudes encadenan con el límite del tramo siguiente: 0 + 10.000 = 10.000; 10.000 + 8.000 = 18.000;
18.000 + 12.000 = 30.000; 30.000 + 18.000 = 48.000; 48.000 + 22.000 = 70.000; 70.000 + 20.000 =
90.000; 90.000 + 30.000 = 120.000; 120.000 + 55.000 = 175.000.

Escala del art. 76: 6.000 × 9,5 % = **570,00**; 44.000 × 10,5 % = 4.620,00 y 570,00 + 4.620,00 =
**5.190,00**; 150.000 × 11,5 % = 17.250,00 y 5.190,00 + 17.250,00 = **22.440,00**; 100.000 × 13,5 % =
13.500,00 y 22.440,00 + 13.500,00 = **35.940,00**; las amplitudes encadenan 0 + 6.000 = 6.000;
6.000 + 44.000 = 50.000; 50.000 + 150.000 = 200.000; 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_Table_Transcription_General:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Table_Transcription_General:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18,000.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 14.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $18,000.00 -- applicable_rate: 17.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $22,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 21.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 22.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 23.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 24.75% }
  ]

#[test]
declaration scope Test_BalearicIslands_Scale_Table_Transcription_Savings:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Table_Transcription_Savings:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]
```

La misma tabla del art. 1, aplicada por `Fiscal_math.ProgressiveScale` en dos límites, reproduce la
columna «Cuota íntegra» del BOE: en 120.000,00 → **22.015,00** y en 175.000,00 → **35.077,50**. Con
base `$0.00` la cuota es `$0.00`, que es el suelo implícito de la tabla (primera fila: 0 | 0).

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_ProgressiveScale_Limit_120000:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_BalearicIslands_Scale_ProgressiveScale_Limit_120000:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18,000.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 14.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $18,000.00 -- applicable_rate: 17.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $22,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 21.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 22.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 23.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 24.75% }
  ]
  definition scale.base_amount equals $120,000.00
  assertion scale.scale_gross_tax = $22,015.00

#[test]
declaration scope Test_BalearicIslands_Scale_ProgressiveScale_Limit_175000:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_BalearicIslands_Scale_ProgressiveScale_Limit_175000:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18,000.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 14.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $18,000.00 -- applicable_rate: 17.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $22,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 21.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 22.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 23.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 24.75% }
  ]
  definition scale.base_amount equals $175,000.00
  assertion scale.scale_gross_tax = $35,077.50

#[test]
declaration scope Test_BalearicIslands_Scale_ProgressiveScale_Base_Zero:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_BalearicIslands_Scale_ProgressiveScale_Base_Zero:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $10,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $18,000.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 14.25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $30,000.00 -- bracket_width: Present content $18,000.00 -- applicable_rate: 17.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $48,000.00 -- bracket_width: Present content $22,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $70,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 21.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 22.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 23.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 24.75% }
  ]
  definition scale.base_amount equals $0.00
  assertion scale.scale_gross_tax = $0.00
```

Los dos extremos del recorrido de la lista de tramos. Una lista vacía no aporta ningún tramo y la
cuota es `$0.00`; una lista de un solo tramo con amplitud `Absent` es un tipo único, y con el tipo
máximo del art. 1 (24,75 %) y base `$40,000.00` da 40.000,00 × 24,75 % = **9.900,00**.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_BalearicIslands_Scale_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $30,000.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_BalearicIslands_Scale_ProgressiveScale_Single_Absent_Bracket:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 24.75% }
  ]
  definition scale.base_amount equals $40,000.00
  assertion scale.scale_gross_tax = $9,900.00
```

## 3. `BalearicIslandsMinimumAllocation` — art. 56.2 LIRPF: reparto del mínimo entre las dos bases

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. La parte que toca a
cada base no puede exceder su importe: el precepto dice que el mínimo «formará parte de» una base, y
una parte no puede exceder su todo. La base general negativa obra como base general nula (ADR 003 §4:
«una base general negativa equivale a "no existe base liquidable general" a efectos del art. 56.2,
párrafo tercero») y la parte que cabe en una base negativa es cero.

En Illes Balears el mínimo es el autonómico del art. 2 del Decreto Legislativo 1/2014 (ADR 007 §4):
5.550,00 euros con carácter general y 6.815,00 euros para un contribuyente de 66 años
(`5.550,00 + 1.265,00`). Los casos usan esas dos cifras y aíslan el 10 % del art. 2 en el último.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_Above_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.550: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_Below_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.550: 2.000 en la general y 5.550 - 2.000 = 3.550 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_Without_General_Base:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_Equals_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos párrafos dan el mismo reparto, 5.550 y 0.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,550.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_0_01:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_General_Base_0_01:
  # 5.550 - 0,01 = 5.549,99 en la base del ahorro.
  definition result.general_taxable_base equals $0.01
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.01
  assertion result.regional_minimum_in_savings_base = $5,549.99

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.550 - 1.000 = 4.550 de resto, pero la base del ahorro solo tiene 2.000: el mínimo no
  # puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_Without_Any_Base:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_Without_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_Without_Minimum:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Clase de entrada `negative_money`: la base liquidable general puede ser negativa (arts. 48.a y 50.3
LIRPF) y obra como base general nula a efectos del art. 56.2, con el mínimo íntegro en la del ahorro;
la parte de una base negativa que puede corresponder al mínimo es cero. El último caso es el del
ADR 007 §4, con el mínimo autonómico de 6.815,00 euros.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_Negative_General_Base:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_Negative_Both_Bases:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_Negative_Both_Bases:
  # Base general -1.500 y base del ahorro -800: el mínimo de 4.000 no cabe en ninguna de las
  # dos y la parte que corresponde a cada una es 0,00; con solo el recorte superior el importe
  # sería -800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Minimum_Split_Control_ADR_007_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsMinimumAllocation

scope Test_BalearicIslands_Scale_Minimum_Split_Control_ADR_007_Minimum:
  # Caso de control del ADR 007 §4: contribuyente de 66 años, 5.550,00 + 1.265,00 = 6.815,00.
  # Sin base general, el mínimo autonómico entero alimenta la base del ahorro.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,815.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,815.00
```

## 4. `BalearicIslandsGeneralScale` — art. 1 y 74.1: fronteras de los ocho límites y del tramo abierto

Escala del art. 1 aplicada a la base liquidable general, con el mínimo de `$5,550.00`, cuya parte en
la base general es el propio mínimo cuando la base lo alcanza y la base cuando no. La minoración del
número 2.º es `escala($5,550.00) = 5.550,00 × 9 % = $499.50`.

En cada umbral `u` de la tabla la cuota es la columna «Cuota íntegra» del BOE menos la minoración:

| `u` | «Cuota íntegra» del BOE | cuota del art. 74.1 |
| ---: | ---: | ---: |
| $10,000.00 | 900,00 | 900,00 − 499,50 = **400,50** |
| $18,000.00 | 1.800,00 | 1.800,00 − 499,50 = **1.300,50** |
| $30,000.00 | 3.510,00 | 3.510,00 − 499,50 = **3.010,50** |
| $48,000.00 | 6.660,00 | 6.660,00 − 499,50 = **6.160,50** |
| $70,000.00 | 10.840,00 | 10.840,00 − 499,50 = **10.340,50** |
| $90,000.00 | 15.190,00 | 15.190,00 − 499,50 = **14.690,50** |
| $120,000.00 | 22.015,00 | 22.015,00 − 499,50 = **21.515,50** |
| $175,000.00 | 35.077,50 | 35.077,50 − 499,50 = **34.578,00** |

En `u - $0.01` el tramo que se cierra pierde `0,01 × tipo` (0,0009 a 0,002375 euros) y en `u + $0.01`
el tramo que se abre gana lo mismo; los dos redondean a `$0.00`, así que los tres puntos de cada
umbral dan la misma cuota. Es la propiedad que el BOE sostiene con la continuidad de la columna
«Cuota íntegra» y la que el ADR 003 §1.2.2 fija como «el límite pertenece al tramo inferior».

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_General_10000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_10000_00_minus_001:
  # 9.999,99 × 9 % = 899,9991 → 900,00; 900,00 - 499,50.
  definition result.general_taxable_base equals $9,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $400.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_10000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_10000_00:
  # 10.000,00 × 9 % = 900,00; 900,00 - 499,50.
  definition result.general_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $400.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_10000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_10000_00_plus_001:
  # 900,00 + 0,01 × 11,25 % (0,001125 → 0,00) = 900,00; 900,00 - 499,50.
  definition result.general_taxable_base equals $10,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $400.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_18000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_18000_00_minus_001:
  # 900,00 + 7.999,99 × 11,25 % (899,998875 → 900,00) = 1.800,00; 1.800,00 - 499,50.
  definition result.general_taxable_base equals $17,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,300.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_18000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_18000_00:
  # 900,00 + 8.000,00 × 11,25 % = 900,00 + 900,00 = 1.800,00; 1.800,00 - 499,50.
  definition result.general_taxable_base equals $18,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,300.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_18000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_18000_00_plus_001:
  # 1.800,00 + 0,01 × 14,25 % (0,001425 → 0,00) = 1.800,00; 1.800,00 - 499,50.
  definition result.general_taxable_base equals $18,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,300.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_30000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_30000_00_minus_001:
  # 1.800,00 + 11.999,99 × 14,25 % (1.709,998575 → 1.710,00) = 3.510,00; 3.510,00 - 499,50.
  definition result.general_taxable_base equals $29,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_30000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_30000_00:
  # 1.800,00 + 12.000,00 × 14,25 % = 1.800,00 + 1.710,00 = 3.510,00; 3.510,00 - 499,50.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_30000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_30000_00_plus_001:
  # 3.510,00 + 0,01 × 17,50 % (0,00175 → 0,00) = 3.510,00; 3.510,00 - 499,50.
  definition result.general_taxable_base equals $30,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_48000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_48000_00_minus_001:
  # 3.510,00 + 17.999,99 × 17,50 % (3.149,998250 → 3.150,00) = 6.660,00; 6.660,00 - 499,50.
  definition result.general_taxable_base equals $47,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,160.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_48000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_48000_00:
  # 3.510,00 + 18.000,00 × 17,50 % = 3.510,00 + 3.150,00 = 6.660,00; 6.660,00 - 499,50.
  definition result.general_taxable_base equals $48,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,160.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_48000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_48000_00_plus_001:
  # 6.660,00 + 0,01 × 19 % (0,0019 → 0,00) = 6.660,00; 6.660,00 - 499,50.
  definition result.general_taxable_base equals $48,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,160.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_70000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_70000_00_minus_001:
  # 6.660,00 + 21.999,99 × 19 % (4.179,9981 → 4.180,00) = 10.840,00; 10.840,00 - 499,50.
  definition result.general_taxable_base equals $69,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,340.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_70000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_70000_00:
  # 6.660,00 + 22.000,00 × 19 % = 6.660,00 + 4.180,00 = 10.840,00; 10.840,00 - 499,50.
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,340.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_70000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_70000_00_plus_001:
  # 10.840,00 + 0,01 × 21,75 % (0,002175 → 0,00) = 10.840,00; 10.840,00 - 499,50.
  definition result.general_taxable_base equals $70,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,340.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_90000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_90000_00_minus_001:
  # 10.840,00 + 19.999,99 × 21,75 % (4.349,997825 → 4.350,00) = 15.190,00; 15.190,00 - 499,50.
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,690.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_90000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_90000_00:
  # 10.840,00 + 20.000,00 × 21,75 % = 10.840,00 + 4.350,00 = 15.190,00; 15.190,00 - 499,50.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,690.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_90000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_90000_00_plus_001:
  # 15.190,00 + 0,01 × 22,75 % (0,002275 → 0,00) = 15.190,00; 15.190,00 - 499,50.
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,690.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_120000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_120000_00_minus_001:
  # 15.190,00 + 29.999,99 × 22,75 % (6.824,997725 → 6.825,00) = 22.015,00; 22.015,00 - 499,50.
  definition result.general_taxable_base equals $119,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,515.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_120000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_120000_00:
  # 15.190,00 + 30.000,00 × 22,75 % = 15.190,00 + 6.825,00 = 22.015,00; 22.015,00 - 499,50.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,515.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_120000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_120000_00_plus_001:
  # 22.015,00 + 0,01 × 23,75 % (0,002375 → 0,00) = 22.015,00; 22.015,00 - 499,50.
  definition result.general_taxable_base equals $120,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,515.50

#[test]
declaration scope Test_BalearicIslands_Scale_General_175000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_175000_00_minus_001:
  # 22.015,00 + 54.999,99 × 23,75 % (13.062,4976250 → 13.062,50) = 35.077,50; 35.077,50 - 499,50.
  definition result.general_taxable_base equals $174,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $34,578.00

#[test]
declaration scope Test_BalearicIslands_Scale_General_175000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_175000_00:
  # 22.015,00 + 55.000,00 × 23,75 % = 22.015,00 + 13.062,50 = 35.077,50; 35.077,50 - 499,50.
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $34,578.00

#[test]
declaration scope Test_BalearicIslands_Scale_General_175000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_175000_00_plus_001:
  # Primer importe del tramo «En adelante»: 35.077,50 + 0,01 × 24,75 % (0,002475 → 0,00).
  definition result.general_taxable_base equals $175,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $34,578.00
```

## 5. `BalearicIslandsGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; restar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero.

Tipos medios, con la cuota del art. 74.1 y la base liquidable general (cuatro decimales de fracción,
ADR 003 §3.e.2): 400,50 ÷ 10.000,01 = 0,040049… → **0,0400**; 1.300,50 ÷ 18.000,01 = 0,072249… →
**0,0722**; 3.010,50 ÷ 30.000,01 = 0,100349… → **0,1003**; 6.160,50 ÷ 48.000,00 = 0,128343… →
**0,1283**; 10.340,50 ÷ 70.000,00 = 0,147721… → **0,1477**; 14.690,50 ÷ 90.000,00 = 0,163227… →
**0,1632**; 21.515,50 ÷ 120.000,00 = 0,179295… → **0,1793**; 34.578,00 ÷ 175.000,00 = 0,197588… →
**0,1976**; 90.265,50 ÷ 400.000,00 = 0,225663… → **0,2257**. Las bases `$10,000.00` y `$18,000.00`
darían 0,04005 y 0,07225, un empate exacto en la cuarta cifra que el texto no resuelve; por eso las
bases de esos dos casos llevan un céntimo de más.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_General_Base_Equals_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Base_Equals_Minimum:
  # Escala(5.550) - escala(5.550) = 499,50 - 499,50 = 0,00; el tipo medio es 0,00 / 5.550.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_BalearicIslands_Scale_General_Base_One_Cent_Below_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Base_One_Cent_Below_Minimum:
  # 5.549,99 × 9 % = 499,4991 → 499,50: la cuota es 499,50 - 499,50 = 0,00.
  definition result.general_taxable_base equals $5,549.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,549.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_BalearicIslands_Scale_General_Base_Below_Minimum:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.550: la parte del mínimo en la base general es 2.000 (art. 56.2),
  # y escala(2.000) - escala(2.000) = 180,00 - 180,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_0_01:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_0_01:
  # La base no es cero, así que el cociente existe: 0,00 / 0,01 = 0,0000.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_Zero:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_Zero:
  # Clase de entrada `zero_divisor`: sin base liquidable general el cociente del art. 74.2 no
  # existe y la salida es `Absent`, no un tipo cero inventado (ADR 003 §3.e.4 / divergencia D-5).
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Absent

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_10000_01:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_10000_01:
  definition result.general_taxable_base equals $10,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $400.50
  assertion result.regional_general_average_tax_rate = Present content 0.0400

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_18000_01:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_18000_01:
  definition result.general_taxable_base equals $18,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,300.50
  assertion result.regional_general_average_tax_rate = Present content 0.0722

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_30000_01:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_30000_01:
  definition result.general_taxable_base equals $30,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50
  assertion result.regional_general_average_tax_rate = Present content 0.1003

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_48000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_48000_00:
  definition result.general_taxable_base equals $48,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,160.50
  assertion result.regional_general_average_tax_rate = Present content 0.1283

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_70000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_70000_00:
  definition result.general_taxable_base equals $70,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $10,340.50
  assertion result.regional_general_average_tax_rate = Present content 0.1477

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_90000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_90000_00:
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,690.50
  assertion result.regional_general_average_tax_rate = Present content 0.1632

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_120000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_120000_00:
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,515.50
  assertion result.regional_general_average_tax_rate = Present content 0.1793

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_175000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_175000_00:
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $34,578.00
  assertion result.regional_general_average_tax_rate = Present content 0.1976

#[test]
declaration scope Test_BalearicIslands_Scale_General_Average_Rate_Base_400000_00:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Average_Rate_Base_400000_00:
  # Tramo «En adelante»: 35.077,50 + 225.000,00 × 24,75 % = 35.077,50 + 55.687,50 = 90.765,00;
  # 90.765,00 - 499,50 = 90.265,50 y 90.265,50 ÷ 400.000,00 = 0,22566375 → 0,2257.
  definition result.general_taxable_base equals $400,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $90,265.50
  assertion result.regional_general_average_tax_rate = Present content 0.2257

#[test]
declaration scope Test_BalearicIslands_Scale_General_Control_ADR_007_Minimum_6815:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_General_Control_ADR_007_Minimum_6815:
  # Caso de control del ADR 007 §4: contribuyente de 66 años, mínimo 5.550,00 + 1.265,00 = 6.815,00.
  # escala(6.815,00) = 6.815,00 × 9 % = 613,35; 22.015,00 - 613,35 = 21.401,65, y
  # 21.401,65 ÷ 120.000,00 = 0,17834708… → 0,1783. Con el mínimo incrementado en el 10 % del
  # art. 2 (7.370,00) la cuota sería 21.351,70: los 9,65 euros de diferencia son la huella del
  # ADR 007 §4 en esta escala.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.regional_minimum_in_general_base equals $6,815.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $21,401.65
  assertion result.regional_general_average_tax_rate = Present content 0.1783
```

## 6. `BalearicIslandsGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos
no tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total se
minora en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo
personal y familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como
consecuencia de tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus tres escalones: la regla
general del art. 74.1 vale salvo que concurran a la vez todas las condiciones del art. 75 (anualidades
positivas e inferiores a la base, e hijos sin derecho al mínimo por descendientes). Con base
`$40,000.00` y mínimo `$5,550.00`:

- Regla general (art. 74.1): escala(40.000) = 3.510,00 + 10.000,00 × 17,50 % (1.750,00) = 5.260,00;
  5.260,00 − 499,50 = **4,760.50**.
- Art. 75 con anualidades de `$10,000.00`: escala(10.000) = 900,00; escala(30.000) = 3.510,00; suma
  4.410,00; minoración escala(5.550 + 1.980 = 7.530) = 677,70; cuota = 4.410,00 − 677,70 =
  **3,732.30**.
- Anualidades de `$39,999.99` (un céntimo por debajo de la base): escala(39.999,99) = 3.510,00 +
  9.999,99 × 17,50 % = 1.749,99825 → 1.750,00, luego 5.260,00; escala(0,01) = 0,00; cuota =
  5.260,00 − 677,70 = **4,582.30**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 45,00 + 45,00 = 90,00 y la minoración es escala(2.980) = 268,20, luego
  la cuota no puede ser negativa → **$0.00**.
- Mínimo nulo: la minoración es escala(1.980,00) = 178,20 y la cuota es 4.410,00 − 178,20 =
  **4,231.80**, que es el valor con el que se fija el incremento de 1.980 euros del precepto.
- Mínimo de `$8,020.00`: la base de la minoración es 8.020,00 + 1.980,00 = 10.000,00, el primer
  límite de la tabla, y escala(10.000,00) = 900,00; cuota = 4.410,00 − 900,00 = **3,510.00**.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Specialty_Applies:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,732.30
  # Art. 74.2: el tipo medio es la cuota efectivamente liquidada de la base general
  # —aquí la del art. 75— dividida por esa base (ADR 007 §1 y ADR 005 §9): el
  # precepto no pide una segunda cuota que la ley no liquida. 3.732,30 ÷ 40.000,00 =
  # 0,0933075, que a cuatro decimales de fracción (dos del porcentaje, ADR 003 §3.e.2)
  # es 0,0933.
  assertion result.regional_general_average_tax_rate = Present content 0.0933

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo
  # del art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,760.50

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,760.50

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,760.50

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Zero_Amount:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,760.50

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,582.30

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Quota_Never_Negative:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo el incremento del precepto se aísla: escala(1.980,00) = 178,20.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,231.80

#[test]
declaration scope Test_BalearicIslands_Scale_Food_Annuities_Subtraction_Base_Reaches_First_Limit:
  output result scope BalearicIslands_scale.BalearicIslandsGeneralScale

scope Test_BalearicIslands_Scale_Food_Annuities_Subtraction_Base_Reaches_First_Limit:
  # 8.020,00 + 1.980,00 = 10.000,00: la base de la minoración cae en el primer límite del art. 1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $8,020.00
  definition result.regional_minimum_in_general_base equals $8,020.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,510.00
```

## 7. `BalearicIslandsSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con el mínimo del art. 57.1 en la base del ahorro, `escala($5,550.00)` =
5.550,00 × 9,5 % = **$527.25** (importe exacto). Con el mínimo del ADR 007 (6.815,00) sería
6.815,00 × 9,5 % = 647,425 → 647,43.

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`,
más `$0.00`, `$0.01`, la base igual al mínimo y el tramo «en adelante». Cálculo a mano, con la columna
del BOE y la minoración de 527,25: 570,00 − 527,25 = **42,75**; 5.190,00 − 527,25 = **4,662.75**;
22.440,00 − 527,25 = **21,912.75**; 35.940,00 − 527,25 = **35,412.75**; en 400.000, 35.940,00 +
100.000,00 × 15 % = 50.940,00 − 527,25 = **50,412.75**. En `u - $0.01` el tramo que se cierra aporta
0,01 × tipo = 0,00105 / 0,00115 / 0,00135 / 0,0015 euros → `$0.00` y en `u + $0.01` el exceso aporta lo
mismo, de modo que la cuota no se mueve alrededor del límite.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_0_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_0_01:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 euros → $0.00 en las dos escalas.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Minimum_Equals_Base:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(5.550) - escala(5.550) = 0.
  definition result.savings_taxable_base equals $5,550.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Minimum_Equals_First_Limit:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Minimum_Equals_First_Limit:
  # Mínimo igual al primer límite del art. 76: escala(6.000) - escala(6.000) = 570,00 - 570,00 = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_6000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_6000_00_minus_001:
  # 5.999,99 × 9,5 % = 569,99905 → 570,00; cuota = 570,00 - 527,25.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_6000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_6000_00:
  # 6.000,00 × 9,5 % = 570,00; cuota = 570,00 - 527,25.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_6000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_6000_00_plus_001:
  # 570,00 + 0,01 × 10,5 % = 0,00105 → $0.00; cuota = 570,00 - 527,25.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_50000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_50000_00_minus_001:
  # 570,00 + 43.999,99 × 10,5 % = 4.619,99895 → 4.620,00, luego 5.190,00 - 527,25.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_50000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_50000_00:
  # 570,00 + 44.000,00 × 10,5 % = 570,00 + 4.620,00 = 5.190,00; 5.190,00 - 527,25.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_50000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_50000_00_plus_001:
  # 5.190,00 + 0,01 × 11,5 % = 0,00115 → $0.00; cuota = 5.190,00 - 527,25.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_200000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_200000_00_minus_001:
  # 5.190,00 + 149.999,99 × 11,5 % = 17.249,99885 → 17.250,00, luego 22.440,00 - 527,25.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_200000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_200000_00:
  # 5.190,00 + 150.000,00 × 11,5 % = 5.190,00 + 17.250,00 = 22.440,00; 22.440,00 - 527,25.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_200000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_200000_00_plus_001:
  # 22.440,00 + 0,01 × 13,5 % = 0,00135 → $0.00; cuota = 22.440,00 - 527,25.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_300000_00_minus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_300000_00_minus_001:
  # 22.440,00 + 99.999,99 × 13,5 % = 13.499,99865 → 13.500,00, luego 35.940,00 - 527,25.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_300000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_300000_00:
  # 22.440,00 + 100.000,00 × 13,5 % = 22.440,00 + 13.500,00 = 35.940,00; 35.940,00 - 527,25.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_300000_00_plus_001:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_300000_00_plus_001:
  # 35.940,00 + 0,01 × 15 % = 0,0015 → $0.00; cuota = 35.940,00 - 527,25.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Base_400000_00:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Base_400000_00:
  # Tramo «En adelante»: 35.940,00 + 100.000,00 × 15 % = 50.940,00 - 527,25.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $50,412.75

#[test]
declaration scope Test_BalearicIslands_Scale_Savings_Negative_Base:
  output result scope BalearicIslands_scale.BalearicIslandsSavingsScale

scope Test_BalearicIslands_Scale_Savings_Negative_Base:
  # Clase de entrada `negative_money`: la base del ahorro puede ser negativa (arts. 48.b y 50.3
  # LIRPF) y no hay mínimo que quepa en ella, así que las dos escalas dan 0,00.
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 8. `BalearicIslandsGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable
general y del ahorro, respectivamente». Cada sumando es una cuota ya calculada por su escala, sin
minoraciones cruzadas.

- Base general `$30,000.00` y del ahorro `$10,000.00`, mínimo `$5,550.00`: el mínimo cabe entero en la
  base general, así que la del ahorro no lleva mínimo. General = 3.510,00 − 499,50 = 3.010,50; ahorro
  = 570,00 + 4.000,00 × 10,5 % (420,00) = 990,00 − 0,00 = 990,00; total **4,000.50**.
- Base general `$2,000.00`: el mínimo se reparte 2.000 / 3.550 (art. 56.2, párrafo segundo). General =
  180,00 − 180,00 = 0,00; ahorro = 990,00 − 337,25 = 652,75; total **652.75**.
- Sin base general: el mínimo va íntegro al ahorro. 990,00 − 527,25 = 462,75; total **462.75**.
- Sin ninguna base, la cuota íntegra autonómica es **$0.00**.
- Con anualidades por alimentos de `$10,000.00` (art. 75), base general `$40,000.00` y base del ahorro
  `$20,000.00`: general = 900,00 + 3.510,00 − 677,70 = 3.732,30; ahorro = 570,00 + 14.000,00 × 10,5 %
  (1.470,00) = 2.040,00; total **5,772.30**.
- Mínimo del ADR 007 (`$6,815.00`) con base general `$30,000.00`: general = 3.510,00 − 613,35 =
  2.896,65; ahorro = 990,00; total **3,886.65**.

```catala
#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_General_And_Savings:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_General_And_Savings:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $4,000.50

#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_Minimum_Split_Between_Bases:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_Minimum_Split_Between_Bases:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_Without_General_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_Without_Any_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_With_Food_Annuities:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,732.30
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $5,772.30

#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_Negative_General_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_Negative_General_Base:
  # Clase de entrada `negative_money`: con base general negativa (arts. 48.a y 50.3 LIRPF) el
  # mínimo va íntegro a la base del ahorro y la cuota general es cero.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_Negative_Savings_Base:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_Negative_Savings_Base:
  # Clase de entrada `negative_money`: con base del ahorro negativa y base general de 30.000,00
  # la cuota del ahorro es cero y la íntegra autonómica es la sola cuota general.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.50
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,010.50

#[test]
declaration scope Test_BalearicIslands_Scale_Gross_Tax_Control_ADR_007_Minimum_6815:
  output result scope BalearicIslands_scale.BalearicIslandsGrossTax

scope Test_BalearicIslands_Scale_Gross_Tax_Control_ADR_007_Minimum_6815:
  # Mínimo autonómico del ADR 007 §4 para 66 años: 5.550,00 + 1.265,00 = 6.815,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,815.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,896.65
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $3,886.65
```

## 9. Cobertura de fronteras y clases de entrada

Los nueve umbrales del backlog (`$0`, `$10,000.00`, `$18,000.00`, `$30,000.00`, `$48,000.00`,
`$70,000.00`, `$90,000.00`, `$120,000.00` y `$175,000.00`) se prueban en `u - $0.01`, `u` y `u + $0.01`
en §4; `$0` se prueba en `$0.00` y `$0.01` en §5. Los nueve tipos del art. 1 (9 %, 11,25 %, 14,25 %,
17,50 %, 19 %, 21,75 %, 22,75 %, 23,75 % y 24,75 %) aparecen en la transcripción de la tabla de §2 y se
ejercitan uno a uno en los cuatro límites que abren cada tramo y en el tramo «En adelante» de §4 y §5.

Clases de entrada del ticket:

- `negative_money`: `-$5,000.00` y `-$1,500.00` / `-$800.00` en el reparto del mínimo (§3), `-$5,000.00`
  y `-$1,000.00` en la cuota íntegra autonómica (§8) y `-$1,000.00` en la escala del ahorro (§7).
- `zero_divisor`: la base liquidable general `$0.00` de §5, que deja el tipo medio del art. 74.2 en
  `Absent`.

Además se prueban los dos extremos del recorrido de la lista de tramos (§2: lista vacía y lista de un
solo tramo) y el mínimo del art. 2 en sus dos lecturas numéricas del ADR 007 §4 (5.550,00 y 6.815,00).
