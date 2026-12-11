> Using LaRioja_scale
> Using Fiscal_math

# Tests (Oracle) — W2-LR-01 Escala autonómica del IRPF riojano: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-LR-01` (art. 31 de la Ley 10/2017 de La Rioja y arts. 56.2, 56.3, 57.1,
73, 74, 75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto
fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del
módulo (`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se
escala con el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
6342b51e829deabc0e0147bf848b84ec08e7c152) para el art. 31 y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 56.3, 57.1,
73, 74, 75 y 76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/la_rioja.json`, con huella
`bda2d98d2c4d0f72b7ebcfcaea05390f0d327699def76f3ac7b7c314a11826fe`.

Los cuatro *scopes* que se prueban son `LaRiojaMinimumAllocation`, `LaRiojaGeneralScale`,
`LaRiojaSavingsScale` y `LaRiojaGrossTax`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta. En la tabla riojana eso es inocuo: las
  amplitudes que se consumen enteras dan productos exactos al céntimo (12.450,00 × 8,00 % = 996,00;
  7.750,00 × 10,60 % = 821,50; 15.000,00 × 13,60 % = 2.040,00; 4.800,00 × 17,80 % = 854,40;
  10.000,00 × 18,30 % = 1.830,00; 10.000,00 × 19,00 % = 1.900,00; 60.000,00 × 24,50 % = 14.700,00),
  así que como mucho hay un tramo con fracción de céntimo y el redondeo por operación coincide con el
  redondeo único.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra» del BOE, comprobada fila a fila en §2.
- **La cuota de la base general es la resta de dos importes de escala** (ADR 003 §3.c.2, nota de la
  spec congelada): `escala(base) − escala(parte de la base correspondiente al mínimo)`. Los dos son
  importes legales ya redondeados al céntimo y la resta es exacta. El primer número del art. 74.1
  exige que la base **exceda** del mínimo; cuando no lo excede la cuota es `$0.00` y nunca negativa.
- **Tipo medio como fracción en `[0, 1]`**, redondeada una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2 / divergencia D-4), y **`Absent` cuando la base liquidable general es cero**
  (ADR 003 §3.e.4 / divergencia D-5).
- **Mínimo personal y familiar de referencia `$5,550.00`**: La Rioja no aprueba importes propios de
  mínimo del contribuyente ni por descendientes o ascendientes; el art. 31 bis de la Ley 10/2017 solo
  incrementa un 10 % el mínimo por discapacidad de descendientes del art. 60.2 LIRPF (3.300 y 9.900
  euros), que ningún caso de este fichero activa. El mínimo que modula las dos escalas es, por tanto,
  el estatal del art. 56.3 LIRPF, cuyo mínimo del contribuyente con carácter general es el del
  art. 57.1 LIRPF. Es un `input` del llamador: los casos lo aportan junto con la parte que le
  corresponde en cada base, tal como la reparte el art. 56.2 LIRPF. `escala($5,550.00)` = 5.550,00 ×
  8,00 % = **`$444.00`** exactos, que es la minoración del art. 74.1.2.º de la base general de todo el
  fichero; `escala_ahorro($5,550.00)` = 5.550,00 × 9,50 % = **`$527.25`**, la del art. 76.1.2.º.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 31 de la Ley 10/2017 — `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:388-405`

```text
###### Artículo 31. Escala autonómica.

Conforme a lo previsto en la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, la escala autonómica en el impuesto sobre la renta de las personas físicas será la siguiente (en euros):

| Base liquidable hasta | Cuota íntegra | Resto base liquidable hasta | Tipo porcentaje aplicable |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 8,00 |
| 12.450,00 | 996,00 | 7.750,00 | 10,60 |
| 20.200,00 | 1.817,50 | 15.000,00 | 13,60 |
| 35.200,00 | 3.857,50 | 4.800,00 | 17,80 |
| 40.000,00 | 4.711,90 | 10.000,00 | 18,30 |
| 50.000,00 | 6.541,90 | 10.000,00 | 19,00 |
| 60.000,00 | 8.441,90 | 60.000,00 | 24,50 |
| 120.000,00 | 23.141,90 | En adelante | 27,00 |

<small>Se modifica por el art. 1.1 de la Ley 13/2023, de 28 de diciembre. [Ref. BOE-A-2024-1778](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1778)</small>

<small>Se modifica el apartado 1 por el art. 1.1 de la Ley 2/2020, de 30 de enero. [Ref. BOE-A-2020-1939](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-1939)</small>
```

El bloque `escala_31` de los `source_lines` del ticket son exactamente esas líneas del fichero fijado,
copiadas sin el `>` inicial de las dos notas de consolidación, que no son directivas Catala.

### Artículo 31 bis de la Ley 10/2017 (mínimo por discapacidad de descendientes) — `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md:415-422`

```text
###### Artículo 31 bis. Modificación del mínimo por descendientes discapacitados.

De conformidad con lo dispuesto en el artículo 46.1.a) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se incrementa en un 10 % el mínimo por discapacidad de descendientes establecido en el artículo 60.2 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.

Así, el mínimo por discapacidad de descendientes será de 3.300 euros anuales. Dicho importe será de 9.900 euros anuales cuando se acredite un grado de discapacidad igual o superior al 65 %.
```

### Artículo 56.2 y 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2104-2110`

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

Los otros dos bloques de los `source_lines` del ticket no contienen los preceptos de los arts. 73, 74
y 76: `cuota_integra_73_74` (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2470-2530`) recorre el
art. 68 —rentas de Ceuta y Melilla y deducciones del Patrimonio Histórico y por alquiler de vivienda
habitual— y `escala_ahorro_76` (`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2560-2600`) los
arts. 70, 71 y 72 —comprobación patrimonial, normas comunes del gravamen autonómico y residencia
habitual—. El texto de los arts. 73 a 76 se transcribe arriba de su ubicación real en el mismo fichero
fijado, con las líneas de su bloque; ninguna cifra de este fichero de tests procede de los dos bloques
citados.

## 2. Coherencia de la columna «Cuota íntegra» y transcripción de las dos tablas

Escala del art. 31, comprobada fila a fila desde las columnas «Resto base liquidable hasta» y «Tipo
porcentaje aplicable». La cuota acumulada en cada límite es la suma de los productos de todos los
tramos anteriores y coincide al céntimo con la columna «Cuota íntegra» del BOE: 12.450,00 × 8,00 % =
996,00; 7.750,00 × 10,60 % = 821,50 y 996,00 + 821,50 = **1.817,50**; 15.000,00 × 13,60 % = 2.040,00 y
1.817,50 + 2.040,00 = **3.857,50**; 4.800,00 × 17,80 % = 854,40 y 3.857,50 + 854,40 = **4.711,90**;
10.000,00 × 18,30 % = 1.830,00 y 4.711,90 + 1.830,00 = **6.541,90**; 10.000,00 × 19,00 % = 1.900,00 y
6.541,90 + 1.900,00 = **8.441,90**; 60.000,00 × 24,50 % = 14.700,00 y 8.441,90 + 14.700,00 =
**23.141,90**. Las amplitudes encadenan con el límite del tramo siguiente: 0,00 + 12.450,00 =
12.450,00; 12.450,00 + 7.750,00 = 20.200,00; 20.200,00 + 15.000,00 = 35.200,00; 35.200,00 + 4.800,00 =
40.000,00; 40.000,00 + 10.000,00 = 50.000,00; 50.000,00 + 10.000,00 = 60.000,00; 60.000,00 +
60.000,00 = 120.000,00. El último tramo es «En adelante» al 27,00 %.

Escala del ahorro del art. 76.1.º: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620 y 570 + 4.620 =
**5.190**; 150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = **22.440**; 100.000 × 13,5 % = 13.500 y 22.440
+ 13.500 = **35.940**; las amplitudes encadenan 0 + 6.000 = 6.000, 6.000 + 44.000 = 50.000, 50.000 +
150.000 = 200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso. Como La Rioja no aprueba escala
propia de la base del ahorro (el art. 76 LIRPF no es competencia autonómica), la segunda tabla es la
del texto estatal fijado, que el *scope* publica como `regional_savings_scale`.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Table_Transcription_General:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Table_Transcription_General:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 10.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 13.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $4,800.00 -- applicable_rate: 17.8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $40,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 18.3% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $60,000.00 -- applicable_rate: 24.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Absent -- applicable_rate: 27% }
  ]

#[test]
declaration scope Test_LaRioja_Scale_Table_Transcription_Savings:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Table_Transcription_Savings:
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

## 3. `LaRiojaMinimumAllocation` — art. 56.2 LIRPF: reparto del mínimo entre las dos bases

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base, y una parte no
puede exceder su todo. Los casos usan el mínimo de referencia `$5,550.00` (arts. 56.3 y 57.1 LIRPF)
salvo donde aíslan otra cifra.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_General_Base_Above_Minimum:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.550: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_General_Base_Below_Minimum:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.550: 2.000 en la general y 5.550 - 2.000 = 3.550 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_Without_General_Base:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_General_Base_Equals_Minimum:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos párrafos dan el mismo reparto, 5.550 y 0.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,550.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  # Simétrico del anterior: con 5.550,01 la base ya supera el mínimo y no queda resto.
  definition result.general_taxable_base equals $5,550.01
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.550 - 1.000 = 4.550 de resto, pero la base del ahorro solo tiene 2.000: el mínimo
  # no puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_Without_Any_Base:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_Without_Minimum:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_Without_Minimum:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Clase de entrada `negative_money`: la base liquidable general puede ser negativa (arts. 48.a y 50.3
LIRPF) y obra como base general nula a efectos del art. 56.2, con el mínimo íntegro en la del ahorro;
la parte de una base negativa que puede corresponder al mínimo es cero.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_Negative_General_Base:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_LaRioja_Scale_Minimum_Split_Negative_Both_Bases:
  output result scope LaRioja_scale.LaRiojaMinimumAllocation

scope Test_LaRioja_Scale_Minimum_Split_Negative_Both_Bases:
  # Base general -1.500 y base del ahorro -800: el mínimo de 4.000 pasa íntegro al ahorro y
  # la parte que cabe en una base negativa es 0,00; con solo el recorte superior el importe
  # sería -800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 4. `LaRiojaGeneralScale` — arts. 31 y 74.1.1.º: fronteras de los ocho límites y del tramo abierto

Escala del art. 31 aplicada a la base liquidable general, con el mínimo de `$5,550.00`, cuya parte en
la base general es el propio mínimo cuando la base lo alcanza y la base cuando no. La minoración del
número 2.º es `escala($5,550.00) = 5.550,00 × 8,00 % = $444.00`.

Umbrales `$0.00`, `$12,450.00`, `$20,200.00`, `$35,200.00`, `$40,000.00`, `$50,000.00`, `$60,000.00` y
`$120,000.00`; cada uno en `u - $0.01`, `u` y `u + $0.01`, más la base `$0.00`, `$0.01` y el tramo «en
adelante». Cálculo a mano (la cuota de escala en cada límite es la columna «Cuota íntegra» del BOE,
§2; el exceso de `$0.01` que abre el tramo siguiente aporta 0,01 × tipo = 0,0008 a 0,0027 euros, que
redondea a `$0.00`, así que la cuota no se mueve alrededor del límite):

- `u = $12,450.00`: escala = 996,00; cuota = 996,00 − 444,00 = **552,00**. En `u - 0,01`, 12.449,99 ×
  8,00 % = 995,9992 → 996,00, la misma cuota.
- `u = $20,200.00`: escala = 1.817,50; cuota = 1.817,50 − 444,00 = **1.373.50**. En `u - 0,01`: 996,00
  + 7.749,99 × 10,60 % = 821,498940 → 821,50, luego 1.817,50.
- `u = $35,200.00`: escala = 3.857,50; cuota = **3,413.50**. En `u - 0,01`: 1.817,50 + 14.999,99 ×
  13,60 % = 2.039,998640 → 2.040,00, luego 3.857,50.
- `u = $40,000.00`: escala = 4.711,90; cuota = **4,267.90**. En `u - 0,01`: 3.857,50 + 4.799,99 ×
  17,80 % = 854,398220 → 854,40, luego 4.711,90.
- `u = $50,000.00`: escala = 6.541,90; cuota = **6,097.90**. En `u - 0,01`: 4.711,90 + 9.999,99 ×
  18,30 % = 1.829,998170 → 1.830,00, luego 6.541,90.
- `u = $60,000.00`: escala = 8.441,90; cuota = **7,997.90**. En `u - 0,01`: 6.541,90 + 9.999,99 ×
  19,00 % = 1.899,998100 → 1.900,00, luego 8.441,90.
- `u = $120,000.00`: escala = 23.141,90; cuota = **22,697.90**. En `u - 0,01`: 8.441,90 + 59.999,99 ×
  24,50 % = 14.699,997550 → 14.700,00, luego 23.141,90.
- Tramo «en adelante» en `$200,000.00`: escala = 23.141,90 + 80.000,00 × 27,00 % (21.600,00) =
  44.741,90; cuota = 44.741,90 − 444,00 = **44,297.90**.

```catala
#[test]
declaration scope Test_LaRioja_Scale_General_Base_0_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_LaRioja_Scale_General_Base_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_0_01:
  # 0,01 × 8,00 % = 0,0008 euros → las dos escalas dan $0.00: no hay cuota por debajo del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_LaRioja_Scale_General_Base_12450_00_minus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_12450_00_minus_001:
  # 12.449,99 × 8,00 % = 995,9992 → 996,00; cuota = 996,00 - 444,00.
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $552.00

#[test]
declaration scope Test_LaRioja_Scale_General_Base_12450_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_12450_00:
  # 12.450,00 × 8,00 % = 996,00 exactos: el límite pertenece al tramo inferior.
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $552.00

#[test]
declaration scope Test_LaRioja_Scale_General_Base_12450_00_plus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_12450_00_plus_001:
  # 996,00 + 0,01 × 10,60 % = 0,00106 euros → $0.00: el tramo siguiente arranca en el límite.
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $552.00

#[test]
declaration scope Test_LaRioja_Scale_General_Base_20200_00_minus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_20200_00_minus_001:
  # 996,00 + 7.749,99 × 10,60 % = 996,00 + 821,498940 → 821,50 = 1.817,50.
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,373.50

#[test]
declaration scope Test_LaRioja_Scale_General_Base_20200_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,373.50

#[test]
declaration scope Test_LaRioja_Scale_General_Base_20200_00_plus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_20200_00_plus_001:
  # 0,01 × 13,60 % = 0,00136 euros → $0.00.
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,373.50

#[test]
declaration scope Test_LaRioja_Scale_General_Base_35200_00_minus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_35200_00_minus_001:
  # 1.817,50 + 14.999,99 × 13,60 % = 1.817,50 + 2.039,998640 → 2.040,00 = 3.857,50.
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,413.50

#[test]
declaration scope Test_LaRioja_Scale_General_Base_35200_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,413.50

#[test]
declaration scope Test_LaRioja_Scale_General_Base_35200_00_plus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_35200_00_plus_001:
  # 0,01 × 17,80 % = 0,00178 euros → $0.00.
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,413.50

#[test]
declaration scope Test_LaRioja_Scale_General_Base_40000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_40000_00_minus_001:
  # 3.857,50 + 4.799,99 × 17,80 % = 3.857,50 + 854,398220 → 854,40 = 4.711,90.
  definition result.general_taxable_base equals $39,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,267.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_40000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_40000_00:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,267.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_40000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_40000_00_plus_001:
  # 0,01 × 18,30 % = 0,00183 euros → $0.00.
  definition result.general_taxable_base equals $40,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,267.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_50000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_50000_00_minus_001:
  # 4.711,90 + 9.999,99 × 18,30 % = 4.711,90 + 1.829,998170 → 1.830,00 = 6.541,90.
  definition result.general_taxable_base equals $49,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,097.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_50000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_50000_00:
  definition result.general_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,097.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_50000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_50000_00_plus_001:
  # 0,01 × 19,00 % = 0,0019 euros → $0.00.
  definition result.general_taxable_base equals $50,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,097.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_60000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_60000_00_minus_001:
  # 6.541,90 + 9.999,99 × 19,00 % = 6.541,90 + 1.899,998100 → 1.900,00 = 8.441,90.
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,997.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_60000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,997.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_60000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_60000_00_plus_001:
  # 0,01 × 24,50 % = 0,00245 euros → $0.00.
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,997.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_120000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_120000_00_minus_001:
  # 8.441,90 + 59.999,99 × 24,50 % = 8.441,90 + 14.699,997550 → 14.700,00 = 23.141,90.
  definition result.general_taxable_base equals $119,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,697.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_120000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_120000_00:
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,697.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_120000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_120000_00_plus_001:
  # 0,01 × 27,00 % = 0,0027 euros → $0.00: el tramo «en adelante» arranca en el límite.
  definition result.general_taxable_base equals $120,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,697.90

#[test]
declaration scope Test_LaRioja_Scale_General_Base_200000_00_Open_Bracket:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_200000_00_Open_Bracket:
  # 23.141,90 + 80.000,00 × 27,00 % (21.600,00) = 44.741,90; cuota = 44.741,90 - 444,00.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $44,297.90
```

## 5. `LaRiojaGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; restar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero.

Tipos medios, con la cuota del art. 74.1 y la base liquidable general (cuatro decimales de fracción,
ADR 003 §3.e.2): 552,00 ÷ 12.450,00 = 0,044337… → **0,0443**; 1.373,50 ÷ 20.200,00 = 0,067995… →
**0,068**; 3.413,50 ÷ 35.200,00 = 0,096974… → **0,097**; 4.267,90 ÷ 40.000,00 = 0,106697… →
**0,1067**; 6.097,90 ÷ 50.000,00 = 0,121958… → **0,122**; 7.997,90 ÷ 60.000,00 = 0,133298… →
**0,1333**; 22.697,90 ÷ 120.000,00 = 0,189149… → **0,1891**; 44.297,90 ÷ 200.000,00 = 0,221489… →
**0,2215**.

```catala
#[test]
declaration scope Test_LaRioja_Scale_General_Base_Equals_Minimum:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_Equals_Minimum:
  # Escala(5.550) - escala(5.550) = 444,00 - 444,00 = 0,00; el tipo medio es 0,00 / 5.550.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_LaRioja_Scale_General_Base_One_Cent_Below_Minimum:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_One_Cent_Below_Minimum:
  # 5.549,99 × 8,00 % = 443,9992 → 444,00: la cuota es 444,00 - 444,00 = 0,00.
  definition result.general_taxable_base equals $5,549.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,549.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_LaRioja_Scale_General_Base_Below_Minimum:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.550: la parte del mínimo en la base general es 2.000 (art. 56.2),
  # y escala(2.000) - escala(2.000) = 160,00 - 160,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_0_01:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_0_01:
  # La base no es cero, así que el cociente existe: 0,00 / 0,01 = 0,0000.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_12450_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $552.00
  assertion result.regional_general_average_tax_rate = Present content 0.0443

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_20200_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.068

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_35200_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.097

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_40000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_40000_00:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1067

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_50000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_50000_00:
  definition result.general_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.122

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_60000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1333

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_120000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_120000_00:
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1891

#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Base_200000_00:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Base_200000_00:
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2215
```

## 6. `LaRiojaGeneralScale` — el valor aplicado de cada uno de los ocho tipos

Los ocho tipos del art. 31 son umbrales del backlog además de los límites en euros. Aquí se fija su
valor aplicado aislando un tramo: con mínimo y parte del mínimo en la base general nulos, la cuota es
la escala sin minorar, y la base de cada caso cae 100,00 euros por encima del límite del tramo, de modo
que la cuota es la columna «Cuota íntegra» del límite más 100,00 × tipo:

- 8,00 %: 100,00 × 8,00 % = **8,00**.
- 10,60 %: 996,00 + 100,00 × 10,60 % (10,60) = **1.006,60**.
- 13,60 %: 1.817,50 + 13,60 = **1.831,10**.
- 17,80 %: 3.857,50 + 17,80 = **3.875,30**.
- 18,30 %: 4.711,90 + 18,30 = **4.730,20**.
- 19,00 %: 6.541,90 + 19,00 = **6.560,90**.
- 24,50 %: 8.441,90 + 24,50 = **8.466,40**.
- 27,00 %: 23.141,90 + 27,00 = **23.168,90**.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Rate_8_Percent_Widens_From_Zero:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_8_Percent_Widens_From_Zero:
  definition result.general_taxable_base equals $100.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8.00

#[test]
declaration scope Test_LaRioja_Scale_Rate_10_6_Percent_Widens_From_12450:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_10_6_Percent_Widens_From_12450:
  definition result.general_taxable_base equals $12,550.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,006.60

#[test]
declaration scope Test_LaRioja_Scale_Rate_13_6_Percent_Widens_From_20200:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_13_6_Percent_Widens_From_20200:
  definition result.general_taxable_base equals $20,300.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,831.10

#[test]
declaration scope Test_LaRioja_Scale_Rate_17_8_Percent_Widens_From_35200:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_17_8_Percent_Widens_From_35200:
  definition result.general_taxable_base equals $35,300.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,875.30

#[test]
declaration scope Test_LaRioja_Scale_Rate_18_3_Percent_Widens_From_40000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_18_3_Percent_Widens_From_40000:
  definition result.general_taxable_base equals $40,100.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,730.20

#[test]
declaration scope Test_LaRioja_Scale_Rate_19_Percent_Widens_From_50000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_19_Percent_Widens_From_50000:
  definition result.general_taxable_base equals $50,100.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,560.90

#[test]
declaration scope Test_LaRioja_Scale_Rate_24_5_Percent_Widens_From_60000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_24_5_Percent_Widens_From_60000:
  definition result.general_taxable_base equals $60,100.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,466.40

#[test]
declaration scope Test_LaRioja_Scale_Rate_27_Percent_Widens_From_120000:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Rate_27_Percent_Widens_From_120000:
  definition result.general_taxable_base equals $120,100.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,168.90
```

## 7. `LaRiojaGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos
no tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total se
minora en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo
personal y familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como
consecuencia de tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus escalones: la regla
general del art. 74.1 vale salvo que concurran a la vez todas las condiciones del art. 75 (anualidades
positivas e inferiores a la base, e hijos sin derecho al mínimo por descendientes), y el suelo en cero
del último inciso es la excepción final sobre la cuantía. Con base `$40,000.00`, mínimo `$5,550.00` y
parte del mínimo en la base general `$5,550.00`:

- Regla general (art. 74.1): escala(40.000) = 4.711,90; 4.711,90 − 444,00 = **4,267.90**.
- Art. 75 con anualidades de `$10,000.00`: escala(10.000) = 10.000,00 × 8,00 % = 800,00;
  escala(30.000) = 996,00 + 821,50 + 9.800,00 × 13,60 % (1.332,80) = 3.150,30; suma 3.950,30;
  minoración escala(5.550 + 1.980 = 7.530) = 7.530,00 × 8,00 % = 602,40; cuota = 3.950,30 − 602,40 =
  **3,347.90**.
- Anualidades de `$39,999.99` (un céntimo por debajo de la base): escala(39.999,99) = 4.711,90 y
  escala(0,01) = 0,00; cuota = 4.711,90 − 602,40 = **4,109.50**.
- Suelo en cero: base `$1,000.00`, parte del mínimo `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 40,00 + 40,00 = 80,00 y la minoración es escala(2.980) = 238,40, luego
  la cuota no puede ser negativa → **$0.00**.
- Mínimo nulo: la minoración es escala(1.980,00) = 158,40 y la cuota es 3.950,30 − 158,40 =
  **3,791.90**, que es el valor con el que se fija el incremento de 1.980 euros del precepto.
- Parte del mínimo de `$11,092.00`: la base de la minoración es 11.092,00 + 1.980,00 = 13.072,00, cuyo
  exceso sobre el primer límite es 622,00 × 10,60 % = 65,932 → 65,93, luego
  escala(13.072,00) = 996,00 + 65,93 = 1.061,93; cuota = 3.950,30 − 1.061,93 = **2,888.37**.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Specialty_Applies:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,347.90

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo
  # del art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,267.90

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,267.90

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,267.90

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Zero_Amount:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,267.90

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,109.50

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Quota_Never_Negative:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo el incremento del precepto se aísla: escala(1.980,00) = 158,40.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,791.90

#[test]
declaration scope Test_LaRioja_Scale_Food_Annuities_Subtraction_Base_Inside_Second_Bracket:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Food_Annuities_Subtraction_Base_Inside_Second_Bracket:
  # 11.092,00 + 1.980,00 = 13.072,00 → 996,00 + 622,00 × 10,60 % = 996,00 + 65,932 → 65,93.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $11,092.00
  definition result.regional_minimum_in_general_base equals $11,092.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,888.37
```

## 8. `LaRiojaSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con el mínimo del art. 57.1 en la base del ahorro, `escala($5,550.00)` = 5.550,00
× 9,50 % = **$527.25** (importe exacto).

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`,
más `$0.00`, `$0.01`, la base igual al mínimo y el tramo «en adelante». Cálculo a mano, con la columna
del BOE y la minoración de 527,25: 570,00 − 527,25 = **42,75**; 5.190,00 − 527,25 = **4,662.75**;
22.440,00 − 527,25 = **21,912.75**; 35.940,00 − 527,25 = **35,412.75**; en 400.000,00, 35.940,00 +
100.000,00 × 15 % = 50.940,00 − 527,25 = **50,412.75**. En `u - $0.01` el tramo que se cierra aporta
0,01 × tipo = 0,00115 / 0,00105 / 0,00135 / 0,0015 euros → `$0.00`, y en `u + $0.01` el exceso aporta
lo mismo, de modo que la cuota no se mueve alrededor del límite.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_0_00:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_0_01:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 euros → $0.00 en las dos escalas.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Savings_Minimum_Equals_Base:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(6.000) - escala(6.000) = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_6000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_6000_00_minus_001:
  # 5.999,99 × 9,5 % = 569,99905 → 570,00; cuota = 570,00 - 527,25.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_6000_00:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_6000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_6000_00_plus_001:
  # 0,01 × 10,5 % = 0,00105 euros → $0.00.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_50000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_50000_00_minus_001:
  # 43.999,99 × 10,5 % = 4.619,998950 → 4.620,00 y 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_50000_00:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_50000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_50000_00_plus_001:
  # 0,01 × 11,5 % = 0,00115 euros → $0.00.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_200000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_200000_00_minus_001:
  # 149.999,99 × 11,5 % = 17.249,998850 → 17.250,00 y 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_200000_00:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_200000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_200000_00_plus_001:
  # 0,01 × 13,5 % = 0,00135 euros → $0.00.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_300000_00_minus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_300000_00_minus_001:
  # 99.999,99 × 13,5 % = 13.499,998650 → 13.500,00 y 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_300000_00:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_300000_00_plus_001:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_300000_00_plus_001:
  # 0,01 × 15 % = 0,0015 euros → $0.00.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Base_400000_00_Open_Bracket:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Base_400000_00_Open_Bracket:
  # 35.940,00 + 100.000,00 × 15 % (15.000,00) = 50.940,00; cuota = 50.940,00 - 527,25.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $50,412.75

#[test]
declaration scope Test_LaRioja_Scale_Savings_Without_Minimum:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Without_Minimum:
  # Parte del mínimo en la base del ahorro nula: la cuota es la escala del art. 76.1.º sin minorar.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

Clase de entrada `negative_money`: la base liquidable del ahorro también puede ser negativa (arts. 48.b
y 50.3 LIRPF) y la escala no aporta nada sobre ella, porque el recorte `base - límite` de cada tramo
nunca es positivo.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Savings_Negative_Base:
  output result scope LaRioja_scale.LaRiojaSavingsScale

scope Test_LaRioja_Scale_Savings_Negative_Base:
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 9. `LaRiojaGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y
del ahorro, respectivamente». El *scope* recibe las dos cuotas y las publica por separado y sumadas; la
suma es exacta porque son importes de `money` ya redondeados al céntimo por las dos escalas.

- Cuota general `$7,997.90` (base general `$60,000.00` con mínimo `$5,550.00`) y cuota del ahorro
  `$4,662.75` (base del ahorro `$50,000.00` con la parte del mínimo en esa base): total **12,660.65**.
- Cuota general `$552.00` (base general `$12,450.00`) y ahorro `$42.75` (base `$6,000.00`): total
  **594,75**.
- Cuota general `$22,697.90` (base general `$120,000.00`) y ahorro `$0.00`: total **22,697.90**.
- Cuota general `$0.00` y ahorro `$42.75`: total **42,75**.
- Cuota general `$44,297.90` (base general `$200,000.00`) y ahorro `$50,412.75` (base del ahorro
  `$400,000.00`): total **94,710.65**.
- Las dos cuotas en cero: total **$0.00**.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Gross_Tax_General_And_Savings_Quotas:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LaRioja_Scale_Gross_Tax_General_And_Savings_Quotas:
  definition result.general_base_regional_gross_tax equals $7,997.90
  definition result.savings_base_regional_gross_tax equals $4,662.75
  assertion result.regional_general_gross_tax = $7,997.90
  assertion result.regional_savings_gross_tax = $4,662.75
  assertion result.regional_gross_tax = $12,660.65

#[test]
declaration scope Test_LaRioja_Scale_Gross_Tax_Low_Bases:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LaRioja_Scale_Gross_Tax_Low_Bases:
  definition result.general_base_regional_gross_tax equals $552.00
  definition result.savings_base_regional_gross_tax equals $42.75
  assertion result.regional_general_gross_tax = $552.00
  assertion result.regional_savings_gross_tax = $42.75
  assertion result.regional_gross_tax = $594.75

#[test]
declaration scope Test_LaRioja_Scale_Gross_Tax_Without_Savings_Quota:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LaRioja_Scale_Gross_Tax_Without_Savings_Quota:
  definition result.general_base_regional_gross_tax equals $22,697.90
  definition result.savings_base_regional_gross_tax equals $0.00
  assertion result.regional_general_gross_tax = $22,697.90
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $22,697.90

#[test]
declaration scope Test_LaRioja_Scale_Gross_Tax_Without_General_Quota:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LaRioja_Scale_Gross_Tax_Without_General_Quota:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $42.75
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $42.75
  assertion result.regional_gross_tax = $42.75

#[test]
declaration scope Test_LaRioja_Scale_Gross_Tax_Top_Brackets:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LaRioja_Scale_Gross_Tax_Top_Brackets:
  # 44.297,90 + 50.412,75: la suma de los dos importes del tramo «en adelante» de las dos escalas.
  definition result.general_base_regional_gross_tax equals $44,297.90
  definition result.savings_base_regional_gross_tax equals $50,412.75
  assertion result.regional_general_gross_tax = $44,297.90
  assertion result.regional_savings_gross_tax = $50,412.75
  assertion result.regional_gross_tax = $94,710.65

#[test]
declaration scope Test_LaRioja_Scale_Gross_Tax_Without_Any_Quota:
  output result scope LaRioja_scale.LaRiojaGrossTax

scope Test_LaRioja_Scale_Gross_Tax_Without_Any_Quota:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

## 10. Clases de entrada `zero_divisor` y `negative_money`, y su cierre

Clase de entrada `zero_divisor`: el único cociente de los cuatro *scopes* es el del art. 74.2, que
divide la cuota por la base liquidable general, y esa base es un campo del llamador que puede llegar a
`$0.00`. Con base cero el cociente no existe y el tipo medio es `Absent` (ADR 003 §3.e.4 / D-5): un
tipo cero sería una afirmación sobre el gravamen que la ley no hace. La cuota, en cambio, sí está
definida y es `$0.00`. La base del ahorro no se divide en ningún *scope*.

```catala
#[test]
declaration scope Test_LaRioja_Scale_Average_Rate_Without_General_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

Clase de entrada `negative_money` sobre la base general: con base `-$5,000.00` (arts. 48.a y 50.3
LIRPF) ningún tramo aporta, la parte del mínimo en esa base es cero y la cuota general es `$0.00`. El
tipo medio no se afirma en este caso: el texto legal no lo regula para una base negativa y este
fichero no inventa el valor (duda del cierre).

```catala
#[test]
declaration scope Test_LaRioja_Scale_Negative_General_Base:
  output result scope LaRioja_scale.LaRiojaGeneralScale

scope Test_LaRioja_Scale_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```
