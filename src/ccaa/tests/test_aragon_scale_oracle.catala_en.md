> Using Aragon_scale
> Using Fiscal_math

# Tests (Oracle) — W2-AR-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-AR-01` (art. 110-1 del Decreto Legislativo 1/2005 de Aragón y arts. 73,
74, 75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto fijado,
con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se escala con
el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
b1bac943f0e5c237717b8bf1bf0cedca6b958352) para el art. 110-1 y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2 y 56.3, 57.1,
73, 74, 75 y 76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/aragon.json`, con huella
`3602d22747063dbfdc483b8c3d9f6fc4c9637a2032aad33e824625fe9bc64df8`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta. En el art. 110-1 se ve en la primera
  fila: 13.072,50 × 9,50 % = 1.241,8875, que la columna «Cuota íntegra» del BOE publica como 1.241,89,
  es decir el céntimo más próximo. Por eso un exceso de `$0.01` en un tramo al 9,5 % aporta
  0,00095 euros → `$0.00` y la cuota no se mueve entre `u - $0.01`, `u` y `u + $0.01`.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra – Euros» del BOE, comprobada fila a fila en §2.
- **La cuota de la base general es la resta de dos importes de escala** (ADR 003 §3.c.2, nota de la
  spec congelada): `escala(base) − escala(parte de la base correspondiente al mínimo)`. Los dos son
  importes legales ya redondeados al céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Tipo medio como fracción en `[0, 1]`**, redondeada una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2 / divergencia D-4), y **`Absent` cuando la base liquidable general es cero**
  (ADR 003 §3.e.4 / divergencia D-5).
- **Mínimo personal y familiar de referencia `$5,550.00`**: Aragón no aprueba importes propios de
  mínimo (el capítulo I del título I del Decreto Legislativo 1/2005 va del art. 110-1 al 110-22 y no
  contiene ningún artículo de mínimo), así que el mínimo que modula las dos escalas es el estatal del
  art. 56.3 LIRPF, cuyo mínimo del contribuyente con carácter general es el del art. 57.1 LIRPF. Es un
  `input` del llamador: los casos lo aportan junto con la parte que le corresponde en cada base, tal
  como la reparte el art. 56.2 LIRPF. `escala($5,550.00) = 5.550,00 × 9,50 % =` **`$527.25`** exactos,
  que es la minoración del art. 74.1.2.º de todo el fichero.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 110-1 del Decreto Legislativo 1/2005 — `sources/ccaa/2026/aragon/BOA-d-2005-90006.md:144-177`

```text
###### Artículo 110-1. Escala autonómica del impuesto.

La escala autonómica aplicable en el Impuesto sobre la Renta de las Personas Físicas será la siguiente:

| Base liquidable hasta – Euros | Cuota íntegra – Euros | Resto base liquidable hasta – Euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 13.072,50 | 9,50 |
| 13.072,50 | 1.241,89 | 8.137,50 | 12,00 |
| 21.210,00 | 2.218,39 | 15.750,00 | 15,00 |
| 36.960,00 | 4.580,89 | 15.540,00 | 18,50 |
| 52.500,00 | 7.455,79 | 7.500,00 | 20,50 |
| 60.000,00 | 8.993,29 | 20.000,00 | 23,00 |
| 80.000,00 | 13.593,29 | 10.000,00 | 24,00 |
| 90.000,00 | 15.993,29 | 40.000,00 | 25,00 |
| 130.000,00 | 25.993,29 | en adelante | 25,50 |
```

### Artículo 74 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2634-2655`

```text
###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.
```

### Artículo 75 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2656-2667`

```text
###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.
```

### Artículo 76 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2701`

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

### Artículo 56.2 y 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2100-2115`

```text
2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.
```

### Artículo 57.1 LIRPF (mínimo del contribuyente) — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2118`

```text
1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.
```

### Artículo 73 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2633`

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

## 2. Coherencia de las columnas «Cuota íntegra» y transcripción de las dos tablas

Escala del art. 110-1, comprobada fila a fila desde las columnas «Resto base liquidable» y «Tipo
aplicable». La cuota acumulada en cada límite es la suma de los productos de todos los tramos
anteriores y coincide al céntimo con la columna «Cuota íntegra» del BOE: 13.072,50 × 9,50 % =
1.241,8875 → **1.241,89**; 8.137,50 × 12,00 % = 976,50 y 1.241,89 + 976,50 = **2.218,39**;
15.750,00 × 15,00 % = 2.362,50 y 2.218,39 + 2.362,50 = **4.580,89**; 15.540,00 × 18,50 % = 2.874,90 y
4.580,89 + 2.874,90 = **7.455,79**; 7.500,00 × 20,50 % = 1.537,50 y 7.455,79 + 1.537,50 = **8.993,29**;
20.000,00 × 23,00 % = 4.600,00 y 8.993,29 + 4.600,00 = **13.593,29**; 10.000,00 × 24,00 % = 2.400,00 y
13.593,29 + 2.400,00 = **15.993,29**; 40.000,00 × 25,00 % = 10.000,00 y 15.993,29 + 10.000,00 =
**25.993,29**. Las amplitudes encadenan con el límite del tramo siguiente: 0 + 13.072,50 = 13.072,50;
13.072,50 + 8.137,50 = 21.210,00; 21.210,00 + 15.750,00 = 36.960,00; 36.960,00 + 15.540,00 = 52.500,00;
52.500,00 + 7.500,00 = 60.000,00; 60.000,00 + 20.000,00 = 80.000,00; 80.000,00 + 10.000,00 = 90.000,00;
90.000,00 + 40.000,00 = 130.000,00.

Escala del art. 76.1.º: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620 y 570 + 4.620 = 5.190;
150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440; 100.000 × 13,5 % = 13.500 y 22.440 + 13.500 =
35.940; las amplitudes encadenan 0 + 6.000 = 6.000, 6.000 + 44.000 = 50.000, 50.000 + 150.000 = 200.000
y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso. Como Aragón no aporta escala propia
del ahorro (el art. 76 LIRPF no es competencia autonómica), la segunda tabla es la del texto estatal
fijado.

```catala
#[test]
declaration scope Test_Aragon_Scale_Table_Transcription_General:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Table_Transcription_General:
  definition result.general_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $13,072.50 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $13,072.50 -- bracket_width: Present content $8,137.50 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $21,210.00 -- bracket_width: Present content $15,750.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $36,960.00 -- bracket_width: Present content $15,540.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $52,500.00 -- bracket_width: Present content $7,500.00 -- applicable_rate: 20.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 23% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 24% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $40,000.00 -- applicable_rate: 25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $130,000.00 -- bracket_width: Absent -- applicable_rate: 25.5% }
  ]

#[test]
declaration scope Test_Aragon_Scale_Table_Transcription_Savings:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Table_Transcription_Savings:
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

## 3. `AragonMinimumAllocation` — art. 56.2 LIRPF: reparto del mínimo entre las dos bases

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base, y una parte no
puede exceder su todo. En Aragón el mínimo es el estatal (art. 56.3 LIRPF), así que los casos usan
`$5,550.00` (art. 57.1 LIRPF) salvo donde se aísla otra cifra.

```catala
#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_General_Base_Above_Minimum:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.550: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_General_Base_Below_Minimum:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.550: 2.000 en la general y 5.550 - 2.000 = 3.550 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_Without_General_Base:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_General_Base_Equals_Minimum:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos párrafos dan el mismo reparto, 5.550 y 0.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,550.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.550 - 1.000 = 4.550 de resto, pero la base del ahorro solo tiene 2.000: el mínimo
  # no puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_Without_Any_Base:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_Without_Minimum:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_Without_Minimum:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Clase de entrada `negative_money`: la base liquidable general puede ser negativa (arts. 48.a y 50.3
LIRPF) y obra como base general nula a efectos del art. 56.2, con el mínimo íntegro en la del ahorro;
la parte de una base negativa que puede corresponder al mínimo es cero.

```catala
#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_Negative_General_Base:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Aragon_Scale_Minimum_Split_Negative_Both_Bases:
  output result scope Aragon_scale.AragonMinimumAllocation

scope Test_Aragon_Scale_Minimum_Split_Negative_Both_Bases:
  # Base general -1.500 y base del ahorro -800: el mínimo de 4.000 pasa íntegro al ahorro y
  # la parte que cabe en una base negativa es 0,00; con solo el recorte superior el importe
  # sería -800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 4. `AragonGeneralScale` — art. 110-1 y 74.1.1.º: fronteras de los ocho límites y del tramo abierto

Escala del art. 110-1 aplicada a la base liquidable general, con el mínimo de `$5,550.00`, cuya parte
en la base general es el propio mínimo cuando la base lo alcanza y la base cuando no. La minoración del
número 2.º es `escala($5,550.00) = 5.550,00 × 9,50 % = $527.25`.

Umbrales `$0.00`, `$13,072.50`, `$21,210.00`, `$36,960.00`, `$52,500.00`, `$60,000.00`, `$80,000.00`,
`$90,000.00` y `$130,000.00`; cada uno en `u - $0.01`, `u` y `u + $0.01`, más la base `$0.00`, `$0.01`
y el tramo «en adelante». Cálculo a mano (la cuota de escala en cada límite es la columna «Cuota
íntegra» del BOE, §2; el exceso de `$0.01` que abre el tramo siguiente aporta 0,01 × tipo = 0,00095 euros a
0,00255 euros, que redondea a `$0.00`, así que la cuota no se mueve alrededor del límite):

- `u = $13,072.50`: escala = 1.241,89; cuota = 1.241,89 − 527,25 = **714,64**.
- `u = $21,210.00`: escala = 2.218,39; cuota = 2.218,39 − 527,25 = **1,691.14**.
- `u = $36,960.00`: escala = 4.580,89; cuota = 4.580,89 − 527,25 = **4,053.64**.
- `u = $52,500.00`: escala = 7.455,79; cuota = 7.455,79 − 527,25 = **6,928.54**.
- `u = $60,000.00`: escala = 8.993,29; cuota = 8.993,29 − 527,25 = **8,466.04**.
- `u = $80,000.00`: escala = 13.593,29; cuota = 13.593,29 − 527,25 = **13,066.04**.
- `u = $90,000.00`: escala = 15.993,29; cuota = 15.993,29 − 527,25 = **15,466.04**.
- `u = $130,000.00`: escala = 25.993,29; cuota = 25.993,29 − 527,25 = **25,466.04**.
- Tramo «en adelante» en `$200,000.00`: escala = 25.993,29 + 70.000,00 × 25,50 % (17.850,00) =
  43.843,29; cuota = 43.843,29 − 527,25 = **43,316.04**.

```catala
#[test]
declaration scope Test_Aragon_Scale_General_Base_0_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Aragon_Scale_General_Base_0_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_0_01:
  # 0,01 × 9,50 % = 0,00095 euros → las dos escalas dan $0.00: no hay cuota por debajo del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Aragon_Scale_General_Base_13072_50_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_13072_50_minus_001:
  # 13.072,49 × 9,50 % = 1.241,88655 → 1.241,89; cuota = 1.241,89 - 527,25.
  definition result.general_taxable_base equals $13,072.49
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $714.64

#[test]
declaration scope Test_Aragon_Scale_General_Base_13072_50:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_13072_50:
  definition result.general_taxable_base equals $13,072.50
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $714.64

#[test]
declaration scope Test_Aragon_Scale_General_Base_13072_50_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_13072_50_plus_001:
  # El exceso de 0,01 en el tramo del 12 % aporta 0,0012 euros → $0.00.
  definition result.general_taxable_base equals $13,072.51
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $714.64

#[test]
declaration scope Test_Aragon_Scale_General_Base_21210_00_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_21210_00_minus_001:
  # 8.137,49 × 12 % = 976,4988 → 976,50 y 1.241,89 + 976,50 = 2.218,39.
  definition result.general_taxable_base equals $21,209.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,691.14

#[test]
declaration scope Test_Aragon_Scale_General_Base_21210_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_21210_00:
  definition result.general_taxable_base equals $21,210.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,691.14

#[test]
declaration scope Test_Aragon_Scale_General_Base_21210_00_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_21210_00_plus_001:
  # 0,01 × 15 % = 0,0015 euros → $0.00.
  definition result.general_taxable_base equals $21,210.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,691.14

#[test]
declaration scope Test_Aragon_Scale_General_Base_36960_00_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_36960_00_minus_001:
  # 15.749,99 × 15 % = 2.362,4985 → 2.362,50 y 2.218,39 + 2.362,50 = 4.580,89.
  definition result.general_taxable_base equals $36,959.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,053.64

#[test]
declaration scope Test_Aragon_Scale_General_Base_36960_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_36960_00:
  definition result.general_taxable_base equals $36,960.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,053.64

#[test]
declaration scope Test_Aragon_Scale_General_Base_36960_00_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_36960_00_plus_001:
  # 0,01 × 18,50 % = 0,00185 euros → $0.00.
  definition result.general_taxable_base equals $36,960.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,053.64

#[test]
declaration scope Test_Aragon_Scale_General_Base_52500_00_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_52500_00_minus_001:
  # 15.539,99 × 18,50 % = 2.874,89815 → 2.874,90 y 4.580,89 + 2.874,90 = 7.455,79.
  definition result.general_taxable_base equals $52,499.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,928.54

#[test]
declaration scope Test_Aragon_Scale_General_Base_52500_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_52500_00:
  definition result.general_taxable_base equals $52,500.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,928.54

#[test]
declaration scope Test_Aragon_Scale_General_Base_52500_00_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_52500_00_plus_001:
  # 0,01 × 20,50 % = 0,00205 euros → $0.00.
  definition result.general_taxable_base equals $52,500.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,928.54

#[test]
declaration scope Test_Aragon_Scale_General_Base_60000_00_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_60000_00_minus_001:
  # 7.499,99 × 20,50 % = 1.537,497950 → 1.537,50 y 7.455,79 + 1.537,50 = 8.993,29.
  definition result.general_taxable_base equals $59,999.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_60000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_60000_00_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_60000_00_plus_001:
  # 0,01 × 23 % = 0,0023 euros → $0.00.
  definition result.general_taxable_base equals $60,000.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_80000_00_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_80000_00_minus_001:
  # 19.999,99 × 23 % = 4.599,9977 → 4.600,00 y 8.993,29 + 4.600,00 = 13.593,29.
  definition result.general_taxable_base equals $79,999.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $13,066.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_80000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_80000_00:
  definition result.general_taxable_base equals $80,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $13,066.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_80000_00_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_80000_00_plus_001:
  # 0,01 × 24 % = 0,0024 euros → $0.00.
  definition result.general_taxable_base equals $80,000.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $13,066.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_90000_00_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_90000_00_minus_001:
  # 9.999,99 × 24 % = 2.399,9976 → 2.400,00 y 13.593,29 + 2.400,00 = 15.993,29.
  definition result.general_taxable_base equals $89,999.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_90000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_90000_00:
  definition result.general_taxable_base equals $90,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_90000_00_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_90000_00_plus_001:
  # 0,01 × 25 % = 0,0025 euros → $0.00.
  definition result.general_taxable_base equals $90,000.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_130000_00_minus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_130000_00_minus_001:
  # 39.999,99 × 25 % = 9.999,9975 → 10.000,00 y 15.993,29 + 10.000,00 = 25.993,29.
  definition result.general_taxable_base equals $129,999.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_130000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_130000_00:
  definition result.general_taxable_base equals $130,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_130000_00_plus_001:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_130000_00_plus_001:
  # 0,01 × 25,50 % = 0,00255 euros → $0.00: el tramo «en adelante» arranca en el límite.
  definition result.general_taxable_base equals $130,000.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,466.04

#[test]
declaration scope Test_Aragon_Scale_General_Base_200000_00_Open_Bracket:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_200000_00_Open_Bracket:
  # 25.993,29 + 70.000,00 × 25,50 % (17.850,00) = 43.843,29; cuota = 43.843,29 - 527,25.
  definition result.general_taxable_base equals $200,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $43,316.04
```

## 5. `AragonGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; restar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero.

Tipos medios, con la cuota del art. 74.1 y la base liquidable general (cuatro decimales de fracción,
ADR 003 §3.e.2): 714,64 ÷ 13.072,50 = 0,054666… → **0,0547**; 1.691,14 ÷ 21.210,00 = 0,079733… →
**0,0797**; 4.053,64 ÷ 36.960,00 = 0,109676… → **0,1097**; 6.928,54 ÷ 52.500,00 = 0,131972… →
**0,132**; 8.466,04 ÷ 60.000,00 = 0,141100… → **0,1411**; 13.066,04 ÷ 80.000,00 = 0,163325… →
**0,1633**; 15.466,04 ÷ 90.000,00 = 0,171844… → **0,1718**; 25.466,04 ÷ 130.000,00 = 0,195892… →
**0,1959**; 43.316,04 ÷ 200.000,00 = 0,216580… → **0,2166**.

```catala
#[test]
declaration scope Test_Aragon_Scale_General_Base_Equals_Minimum:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_Equals_Minimum:
  # Escala(5.550) - escala(5.550) = 527,25 - 527,25 = 0,00; el tipo medio es 0,00 / 5.550.
  definition result.general_taxable_base equals $5,550.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Aragon_Scale_General_Base_One_Cent_Below_Minimum:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_One_Cent_Below_Minimum:
  # 5.549,99 × 9,50 % = 527,24905 → 527,25: la cuota es 527,25 - 527,25 = 0,00.
  definition result.general_taxable_base equals $5,549.99
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,549.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Aragon_Scale_General_Base_Below_Minimum:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.550: la parte del mínimo en la base general es 2.000 (art. 56.2),
  # y escala(2.000) - escala(2.000) = 190,00 - 190,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_0_01:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_0_01:
  # La base no es cero, así que el cociente existe: 0,00 / 0,01 = 0,0000.
  definition result.general_taxable_base equals $0.01
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_13072_50:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_13072_50:
  definition result.general_taxable_base equals $13,072.50
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $714.64
  assertion result.regional_general_average_tax_rate = Present content 0.0547

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_21210_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_21210_00:
  definition result.general_taxable_base equals $21,210.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0797

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_36960_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_36960_00:
  definition result.general_taxable_base equals $36,960.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1097

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_52500_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_52500_00:
  definition result.general_taxable_base equals $52,500.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.132

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_60000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1411

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_80000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_80000_00:
  definition result.general_taxable_base equals $80,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1633

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_90000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_90000_00:
  definition result.general_taxable_base equals $90,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1718

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_130000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_130000_00:
  definition result.general_taxable_base equals $130,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1959

#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Base_200000_00:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Base_200000_00:
  definition result.general_taxable_base equals $200,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2166
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4 / D-5): un tipo cero sería una afirmación
sobre el gravamen que la ley no hace. La cuota, en cambio, sí está definida y es `$0.00`.

```catala
#[test]
declaration scope Test_Aragon_Scale_Average_Rate_Without_General_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

La base general negativa (arts. 48.a y 50.3 LIRPF) deja la cuota de escala en cero, porque ningún tramo
aporta con base negativa y la parte del mínimo en esa base es cero. El tipo medio no se afirma en este
caso: el texto legal no lo regula para una base negativa y este fichero no inventa el valor (duda del
cierre).

```catala
#[test]
declaration scope Test_Aragon_Scale_Negative_General_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Negative_General_Base:
  # Clase de entrada `negative_money`: cuota 0,00 con base -5.000,00.
  definition result.general_taxable_base equals -$5,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 6. `AragonGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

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

- Regla general (art. 74.1): escala(40.000) = 4.580,89 + 3.040,00 × 18,50 % (562,40) = 5.143,29;
  5.143,29 − 527,25 = **4,616.04**.
- Art. 75 con anualidades de `$10,000.00`: escala(10.000) = 950,00; escala(30.000) = 2.218,39 +
  8.790,00 × 15 % (1.318,50) = 3.536,89; suma 4.486,89; minoración escala(5.550 + 1.980 = 7.530) =
  715,35; cuota = 4.486,89 − 715,35 = **3,771.54**.
- Anualidades de `$39,999.99` (un céntimo por debajo de la base): escala(39.999,99) = 4.580,89 +
  3.039,99 × 18,50 % = 562,39815 → 562,40, luego 5.143,29; escala(0,01) = 0,00; cuota = 5.143,29 −
  715,35 = **4,427.94**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 47,50 + 47,50 = 95,00 y la minoración es escala(2.980) = 283,10, luego
  la cuota no puede ser negativa → **$0.00**.
- Mínimo nulo: la minoración es escala(1.980,00) = 188,10 y la cuota es 4.486,89 − 188,10 =
  **4,298.79**, que es el valor con el que se fija el incremento de 1.980 euros del precepto.
- Mínimo de `$11,092.50`: la base de la minoración es 11.092,50 + 1.980,00 = 13.072,50, el primer
  límite de la tabla, y escala(13.072,50) = 1.241,89; cuota = 4.486,89 − 1.241,89 = **3,245.00**.

```catala
#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Specialty_Applies:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,771.54

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo
  # del art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,616.04

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,616.04

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,616.04

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Zero_Amount:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,616.04

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,427.94

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Quota_Never_Negative:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo el incremento del precepto se aísla: escala(1.980,00) = 188,10.
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,298.79

#[test]
declaration scope Test_Aragon_Scale_Food_Annuities_Subtraction_Base_At_First_Threshold:
  output result scope Aragon_scale.AragonGeneralScale

scope Test_Aragon_Scale_Food_Annuities_Subtraction_Base_At_First_Threshold:
  # 11.092,50 + 1.980,00 = 13.072,50, el límite del primer tramo: la minoración es 1.241,89.
  definition result.general_taxable_base equals $40,000.00
  definition result.personal_and_family_allowance equals $11,092.50
  definition result.regional_minimum_in_general_base equals $11,092.50
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,245.00
```

## 7. `AragonSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con el mínimo del art. 57.1 en la base del ahorro, `escala($5,550.00)` =
5.550,00 × 9,5 % = **$527.25** (importe exacto).

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`,
más `$0.00`, `$0.01`, la base igual al mínimo y el tramo «en adelante». Cálculo a mano, con la columna
del BOE y la minoración de 527,25: 570,00 − 527,25 = **42,75**; 5.190,00 − 527,25 = **4,662.75**;
22.440,00 − 527,25 = **21,912.75**; 35.940,00 − 527,25 = **35,412.75**; en 400.000, 35.940,00 +
100.000,00 × 15 % = 50.940,00 − 527,25 = **50,412.75**. En `u - $0.01` el tramo que se cierra aporta
0,01 × tipo = 0,00115 euros / 0,00105 euros / 0,00135 euros / 0,0015 euros → `$0.00` y en `u + $0.01` el exceso aporta
lo mismo, de modo que la cuota no se mueve alrededor del límite.

```catala
#[test]
declaration scope Test_Aragon_Scale_Savings_Base_0_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_0_01:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 euros → $0.00 en las dos escalas.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Aragon_Scale_Savings_Minimum_Equals_Base:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(6.000) - escala(6.000) = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_6000_00_minus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_6000_00_minus_001:
  # 5.999,99 × 9,5 % = 569,99905 → 570,00; cuota = 570,00 - 527,25.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_6000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_6000_00_plus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_6000_00_plus_001:
  # 0,01 × 10,5 % = 0,00105 euros → $0.00.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_50000_00_minus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_50000_00_minus_001:
  # 43.999,99 × 10,5 % = 4.619,998950 → 4.620,00 y 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_50000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_50000_00_plus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_50000_00_plus_001:
  # 0,01 × 11,5 % = 0,00115 euros → $0.00.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_200000_00_minus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_200000_00_minus_001:
  # 149.999,99 × 11,5 % = 17.249,99885 → 17.250,00 y 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_200000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_200000_00_plus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_200000_00_plus_001:
  # 0,01 × 13,5 % = 0,00135 euros → $0.00.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_300000_00_minus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_300000_00_minus_001:
  # 99.999,99 × 13,5 % = 13.499,99865 → 13.500,00 y 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_300000_00:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_300000_00_plus_001:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_300000_00_plus_001:
  # 0,01 × 15 % = 0,0015 euros → $0.00.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Base_400000_00_Open_Bracket:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Base_400000_00_Open_Bracket:
  # 35.940,00 + 100.000,00 × 15 % (15.000,00) = 50.940,00; cuota = 50.940,00 - 527,25.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $50,412.75

#[test]
declaration scope Test_Aragon_Scale_Savings_Without_Minimum:
  output result scope Aragon_scale.AragonSavingsScale

scope Test_Aragon_Scale_Savings_Without_Minimum:
  # Parte del mínimo en la base del ahorro nula: la cuota es la escala del art. 76.1.º sin minorar.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

## 8. `AragonGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y
del ahorro, respectivamente». La suma es exacta: las dos cuotas son importes de `money` ya redondeados
al céntimo por las escalas.

- Base general `$40,000.00` y base del ahorro `$10,000.00` con mínimo `$5,550.00`: el mínimo entero va
  a la general (art. 56.2), luego la cuota general es 5.143,29 − 527,25 = **4,616.04** y la del ahorro
  570,00 + 4.000,00 × 10,5 % (420,00) = **990,00**; total **5,606.04**.
- Base general `$2,000.00` y del ahorro `$10,000.00`: el mínimo se reparte 2.000 / 3.550, la cuota
  general es 190,00 − 190,00 = **0,00** y la del ahorro 990,00 − 3.550,00 × 9,5 % (337,25) =
  **652,75**; total **652,75**.
- Sin base general y `$10,000.00` de ahorro, el mínimo va íntegro al ahorro (párrafo tercero):
  990,00 − 527,25 = **462,75**.
- Base general `$30,000.00` con anualidades de `$5,000.00` y base del ahorro `$20,000.00`: del art. 75,
  escala(5.000) + escala(25.000) = 475,00 + (2.218,39 + 3.790,00 × 15 % = 2.786,89) = 3.261,89,
  menos escala(7.530) = 715,35 → **2,546.54**; el ahorro es 570,00 + 14.000,00 × 10,5 % (1.470,00) =
  **2,040.00**; total **4,586.54**.
- Base general `$22,210.00` y del ahorro `$50,000.00`: cuota general = 2.218,39 + 1.000,00 × 15 %
  (150,00) = 2.368,39 − 527,25 = **1,841.14**; la cuota del ahorro es la del límite de 50.000,00,
  **5,190.00**; total **7,031.14**.

```catala
#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_General_And_Savings_Base:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_General_And_Savings_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,616.04
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,606.04

#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_General_Base_Below_Minimum:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_General_Base_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_Without_General_Base:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_With_Food_Annuities:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,546.54
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,586.54

#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_Savings_Base_At_Threshold:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_Savings_Base_At_Threshold:
  definition result.general_taxable_base equals $22,210.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,841.14
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $7,031.14

#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_Without_Any_Base:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

Clase de entrada `negative_money`. Con base general negativa (arts. 48.a y 50.3 LIRPF) el mínimo va
íntegro a la base del ahorro y la cuota general es cero. Con base del ahorro negativa, base general
`$30,000.00` y mínimo `$4,000.00`, la cuota del ahorro es cero y la íntegra autonómica es la sola cuota
general: escala(30.000) = 2.218,39 + 8.790,00 × 15 % (1.318,50) = 3.536,89, menos
escala(4.000,00) = 380,00 → **3,156.89**.

```catala
#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_Negative_General_Base:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_Aragon_Scale_Gross_Tax_Negative_Savings_Base:
  output result scope Aragon_scale.AragonGrossTax

scope Test_Aragon_Scale_Gross_Tax_Negative_Savings_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.personal_and_family_allowance equals $4,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,156.89
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,156.89
```

## 9. Clases de entrada sobre la lista de tramos: vacía y de un solo elemento

`Fiscal_math.ProgressiveScale` es la aritmética a la que `AragonGeneralScale` y `AragonSavingsScale`
delegan la tabla (su contrato está en `src/core/fiscal_math.catala_en.md` §2–3). Una lista vacía no
aporta ningún tramo y una lista de un solo tramo con amplitud `Absent` es un tipo único, que es la
forma que tendría una escala autonómica de un solo tramo. Con el tramo único al 25,50 % (el tipo
máximo del art. 110-1) y base `$13,072.50`: 13.072,50 × 25,50 % = 3.333,4875 → **3,333.49**.

```catala
#[test]
declaration scope Test_Aragon_Scale_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Aragon_Scale_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $13,072.50
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Aragon_Scale_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Aragon_Scale_ProgressiveScale_Single_Absent_Bracket:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 25.5% }
  ]
  definition scale.base_amount equals $13,072.50
  assertion scale.scale_gross_tax = $3,333.49
```
