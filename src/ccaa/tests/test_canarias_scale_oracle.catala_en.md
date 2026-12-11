> Using Canarias_scale
> Using Fiscal_math

# Tests (Oracle) — W2-CA-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-CA-01` (art. 18 bis del Texto Refundido de las disposiciones legales de
la Comunidad Autónoma de Canarias en materia de tributos cedidos por el Estado, aprobado por el
Decreto Legislativo 1/2009, y arts. 56.2, 73, 74, 75 y 76 de la Ley 35/2006 LIRPF). Los valores
esperados de este fichero están deducidos a mano del texto fijado, con la aritmética escrita junto a
cada caso, y **no** proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2).

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008) para el art. 18 bis
y `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 74, 75 y
76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/canarias.json`, con huella
`e25450bf9370c1d1f4b6149c2e427234411f673219d855df15c59ace1337c84a`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta. Como los tipos del art. 18 bis y del
  art. 76 se aplican sobre tramos de euros enteros y producen importes exactos en céntimos, aquí no
  hay desviación frente a la columna «Cuota íntegra» del BOE; y como un céntimo de exceso aporta
  0,0009 a 0,0026 euros, el exceso de `$0.01` que abre un tramo se redondea a `$0.00` y la cuota no se
  mueve entre `u - $0.01`, `u` y `u + $0.01`.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra» del BOE, y la comprobación aritmética de la tabla
  (§2) lo demuestra fila a fila.
- **La cuota es la resta de dos importes de escala** (ADR 003 §3.c.2): la escala del art. 18 bis
  aplicada a la base liquidable general, menos la aplicada a la parte de esa base que corresponde al
  mínimo personal y familiar (art. 74.1.2.º). Los dos importes están ya redondeados al céntimo por
  `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Art. 75 LIRPF**: cuando procede, la escala se aplica por separado a las anualidades por alimentos
  y al resto de la base general, la suma se minora en la escala del mínimo incrementado en 1.980,00
  euros y **nunca** resulta negativa.
- **Tipo medio del art. 74.2 como fracción en `[0, 1]`**, redondeada a cuatro decimales de fracción
  (dos del porcentaje, ADR 003 §3.e.2) y **`Absent` cuando la base liquidable general es cero**
  (ADR 003 §3.e.4).
- **Reparto del mínimo, art. 56.2 LIRPF**: con base general superior al mínimo, el mínimo entero es
  parte de la base general; con base inferior, forma parte de la general «por el importe de esta
  última y de la base liquidable del ahorro por el resto»; sin base general, íntegro en la del
  ahorro. Una parte no puede exceder su todo, de modo que el resto se acota a la base del ahorro y la
  parte de una base negativa (arts. 48.a y 50.3 LIRPF) es cero (ADR 003 §4.1).
- **Mínimo de referencia `$5,550.00`**: el art. 57.1 LIRPF («con carácter general, de 5.550 euros
  anuales»), porque el mínimo autonómico del art. 18 quater es `input` del llamador y este fichero no
  lo recalcula. Donde un caso quiere aislar la tabla, el mínimo vale `$0.00`.
- **La cuota íntegra autonómica es la suma de las dos cuotas** (art. 73 LIRPF) y las dos son importes
  de `money` ya redondeados al céntimo.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 18 bis — `sources/ccaa/2026/canarias/BOC-j-2009-90008.md:793-821`

```text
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
```

### Artículo 74 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2634-2655`

```text
###### Artículo 74. Escala autonómica del Impuesto.

1\. La parte de la base liquidable general que exceda del importe del mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, será gravada de la siguiente forma:

1.º A la base liquidable general se le aplicarán los tipos de la escala autonómica del Impuesto que, conforme a lo previsto en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobadas por la Comunidad Autónoma.

2.º La cuantía resultante se minorará en el importe derivado de aplicar a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3 de esta Ley, la escala prevista en el número 1.º anterior.

2\. Se entenderá por tipo medio de gravamen general autonómico, el derivado de multiplicar por 100 el cociente resultante de dividir la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable general. El tipo medio de gravamen general autonómico se expresará con dos decimales.

> <small>Se modifica el apartado 1, con efectos desde 1 de enero de 2011, por el art. 62.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2010 por el art. 68.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

> <small>Se modifica por la disposición final 2.9 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2009 por el art. 67.2 de la Ley 2/2008, de 23 de diciembre. [Ref. BOE-A-2008-20744](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-20744)</small>

> <small>Se modifica el apartado 1, con vigencia exclusiva para el ejercicio 2008 por el art. 67.2 de la Ley 51/2007, de 28 de diciembre. [Ref. BOE-A-2007-22295](https://www.boe.es/buscar/doc.php?id=BOE-A-2007-22295)</small>

```

### Artículo 75 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2656-2667`

```text
###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

> <small>Se modifica, con efectos de 3 de abril de 2025, por la disposición final 14.3 de la Ley Orgánica 1/2025, de 2 de enero. [Ref. BOE-A-2025-76#df-14](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-76)</small>

> <small>Se modifica por el art. 1.50 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica por la disposición final 2.10 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

```

### Artículo 76 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2703`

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

> <small>Se modifica, con efectos desde el 1 de enero de 2025, por la disposicion final 7.2 de la Ley 7/2024, de 20 de diciembre. [Ref. BOE-A-2024-26694#df-7](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-26694)</small>

> <small>Se modifica por el art. 63.2 de la Ley 31/2022, de 23 de diciembre. [Ref. BOE-A-2022-22128#a6-5](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-22128)</small>

> <small>Se modifica, con efectos desde 1 de enero de 2021, por el art. 59.2 de la Ley 11/2020, de 30 de diciembre. [Ref. BOE-A-2020-17339#a5-11](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-17339)</small>

> <small>Se modifica por el art. 1.51 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica, con efectos desde 1 de enero de 2010, por el art. 63.2 de la Ley 39/2010, de 22 de diciembre. [Ref. BOE-A-2010-19703](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-19703).</small>

> <small>Se modifica, con efectos desde el 1 de enero de 2010 por el art. 69.2 de la Ley 26/2009, de 23 de diciembre. [Ref. BOE-A-2009-20765](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20765)</small>

> <small>Redactado conforme a la corrección de errores pubicada en BOE núm. 96, de 21 de abril de 2010. [Ref. BOE-A-2010-6285](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-6285)</small>

> <small>Se modifica por la disposición final 2.11 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

#### Sección 2.ª Determinación de la cuota líquida autonómica

```

### Artículo 56.2 y 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2100-2115`

```text
###### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.

> <small>Se modifica el apartado 3 por la disposición final 2.3 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>

```

## 2. Coherencia de la columna «Cuota íntegra» y transcripción de las dos tablas

Escala del art. 18 bis, comprobada fila a fila desde las columnas «Resto base liquidable» y «Tipo
aplicable»: 13.748,00 × 9,00 % = **1.237,32**; 5.674,00 × 11,50 % = 652,51 y 1.237,32 + 652,51 =
**1.889,83**; 16.502,00 × 14,00 % = 2.310,28 y 1.889,83 + 2.310,28 = **4.200,11**; 21.642,00 ×
18,50 % = 4.003,77 y 4.200,11 + 4.003,77 = **8.203,88**; 35.702,00 × 23,50 % = 8.389,97 y 8.203,88 +
8.389,97 = **16.593,85**; 30.477,00 × 25,00 % = 7.619,25 y 16.593,85 + 7.619,25 = **24.213,10**. Las
amplitudes encadenan con el límite del tramo siguiente: 0 + 13.748,00 = 13.748,00; 13.748,00 +
5.674,00 = 19.422,00; 19.422,00 + 16.502,00 = 35.924,00; 35.924,00 + 21.642,00 = 57.566,00; 57.566,00 +
35.702,00 = 93.268,00; 93.268,00 + 30.477,00 = 123.745,00.

El texto fijado imprime **«24.213,1»** en la columna «Cuota íntegra» del tramo 7. Es un defecto de la
tabla consolidada y no una cifra distinta: la columna es la suma acumulada de los productos de los
tramos anteriores, que da 24.213,10, y con un solo decimal la séptima fila no cerraría con las seis
primeras. El tramo entra con `$24,213.10` y su tipo con 26,00 %.

Escala del art. 76.1.º LIRPF: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620 y 570 + 4.620 = 5.190;
150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440; 100.000 × 13,5 % = 13.500 y 22.440 + 13.500 =
35.940; las amplitudes encadenan 0 + 6.000 = 6.000, 6.000 + 44.000 = 50.000, 50.000 + 150.000 =
200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso.

```catala
#[test]
declaration scope Test_Canarias_Scale_Table_Transcription_General:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Table_Transcription_General:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $13,748.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $13,748.00 -- bracket_width: Present content $5,674.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $19,422.00 -- bracket_width: Present content $16,502.00 -- applicable_rate: 14% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,924.00 -- bracket_width: Present content $21,642.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $57,566.00 -- bracket_width: Present content $35,702.00 -- applicable_rate: 23.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $93,268.00 -- bracket_width: Present content $30,477.00 -- applicable_rate: 25% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $123,745.00 -- bracket_width: Absent -- applicable_rate: 26% }
  ]

#[test]
declaration scope Test_Canarias_Scale_Table_Transcription_Savings:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Table_Transcription_Savings:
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

## 3. `CanariasMinimumAllocation` — art. 56.2 LIRPF: reparto del mínimo entre las dos bases

El precepto no dice qué base es superior cuando las dos cifras coinciden, pero las dos ramas dan el
mismo reparto cuando la base general iguala al mínimo (5.550,00 y 0,00), así que la frontera no queda
abierta. Con base general superior, el mínimo entero es parte de la base general; con base inferior,
la parte que cabe en la general es la base entera y el resto pasa a la del ahorro; sin base general,
pasa íntegro a la del ahorro. El resto se acota al importe de la base del ahorro y la parte de una
base negativa es cero.

```catala
#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_General_Base_Above_Minimum:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_General_Base_Above_Minimum:
  # 30.000,00 > 5.550,00: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_General_Base_Below_Minimum:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_General_Base_Below_Minimum:
  # 2.000,00 < 5.550,00: 2.000,00 en la general y 5.550,00 - 2.000,00 = 3.550,00 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_Without_General_Base:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_General_Base_Equals_Minimum:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los párrafos primero y segundo dan el mismo reparto, 5.550,00 y 0,00.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # 5.549,99 = 5.550,00 - 0,01: el resto del mínimo es 0,01 y la frontera se mide en el céntimo.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  # 5.550,01 = 5.550,00 + 0,01: con base general superior al mínimo no queda resto para el ahorro; el 5.550,00 - 5.550,01 sería negativo y el suelo es $0.00.
  definition result.general_taxable_base equals $5,550.01
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_Without_Minimum:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_Without_Minimum:
  # Sin mínimo personal y familiar no hay nada que repartir.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_Without_Any_Base:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_Without_Any_Base:
  # Sin ninguna base liquidable el mínimo no forma parte de ninguna de las dos.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.550,00 - 1.000,00 = 4.550,00 de resto, pero la base del ahorro solo tiene 2.000,00: el mínimo no puede formar parte de una base por más que su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_Negative_General_Base:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_Negative_General_Base:
  # Clase `negative_money`: base general -5.000,00 (arts. 48.a y 50.3 LIRPF), que obra como base general nula a efectos del art. 56.2, con el mínimo íntegro en la del ahorro.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Canarias_Scale_Minimum_Split_Negative_Both_Bases:
  output result scope Canarias_scale.CanariasMinimumAllocation

scope Test_Canarias_Scale_Minimum_Split_Negative_Both_Bases:
  # Base general -1.500,00 y del ahorro -800,00: el mínimo de 4.000,00 no cabe en ninguna de las dos, porque la parte de una base negativa que puede corresponder al mínimo es 0,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 4. `CanariasGeneralScale` — art. 18 bis y 74.1.1.º: fronteras de los seis límites y del tramo abierto

Con el mínimo a `$0.00` la cuota es la escala pura y coincide al céntimo con la columna «Cuota
íntegra» del BOE en cada límite, que es la prueba de que el límite pertenece al tramo inferior
(ADR 003 §1.2.2). Umbrales `$0.00`, `$13,748.00`, `$19,422.00`, `$35,924.00`, `$57,566.00`,
`$93,268.00` y `$123,745.00`; cada uno en `u - $0.01`, `u` y `u + $0.01`, más `$0.00` (`$0` se prueba
en `$0` y `$0.01`: el punto inferior sería un importe negativo, que no es una base liquidable) y el
tramo «en adelante» del 26,00 %.

```catala
#[test]
declaration scope Test_Canarias_Scale_General_Base_0_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_0_00:
  # Base cero: ningún tramo aporta.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_General_Base_0_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_0_01:
  # 0,01 × 9,00 % = 0,0009 euros → $0.00.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_General_Base_1000_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_1000_00:
  # 1.000,00 × 9,00 % = 90,00.
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $90.00

#[test]
declaration scope Test_Canarias_Scale_General_Base_13747_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_13747_99:
  # 13.747,99 × 9,00 % = 1.237,319100 → 1.237,32: el céntimo que falta no mueve la cuota.
  definition result.general_taxable_base equals $13,747.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.32

#[test]
declaration scope Test_Canarias_Scale_General_Base_13748_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_13748_00:
  # Límite del tramo 1: coincide con la columna «Cuota íntegra» del BOE.
  definition result.general_taxable_base equals $13,748.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.32

#[test]
declaration scope Test_Canarias_Scale_General_Base_13748_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_13748_01:
  # 1.237,32 + 0,01 × 11,50 % (0,00115) → $0.00 de exceso aportado.
  definition result.general_taxable_base equals $13,748.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,237.32

#[test]
declaration scope Test_Canarias_Scale_General_Base_19421_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_19421_99:
  # 1.237,32 + 5.673,99 × 11,50 % = 1.237,32 + 652,508850 → 652,51.
  definition result.general_taxable_base equals $19,421.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,889.83

#[test]
declaration scope Test_Canarias_Scale_General_Base_19422_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_19422_00:
  # Límite del tramo 2: columna del BOE.
  definition result.general_taxable_base equals $19,422.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,889.83

#[test]
declaration scope Test_Canarias_Scale_General_Base_19422_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_19422_01:
  # 1.889,83 + 0,01 × 14,00 % (0,0014) → $0.00.
  definition result.general_taxable_base equals $19,422.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,889.83

#[test]
declaration scope Test_Canarias_Scale_General_Base_35923_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_35923_99:
  # 1.889,83 + 16.501,99 × 14,00 % = 1.889,83 + 2.310,278600 → 2.310,28.
  definition result.general_taxable_base equals $35,923.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,200.11

#[test]
declaration scope Test_Canarias_Scale_General_Base_35924_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_35924_00:
  # Límite del tramo 3: columna del BOE.
  definition result.general_taxable_base equals $35,924.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,200.11

#[test]
declaration scope Test_Canarias_Scale_General_Base_35924_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_35924_01:
  # 4.200,11 + 0,01 × 18,50 % (0,00185) → $0.00.
  definition result.general_taxable_base equals $35,924.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,200.11

#[test]
declaration scope Test_Canarias_Scale_General_Base_57565_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_57565_99:
  # 4.200,11 + 21.641,99 × 18,50 % = 4.200,11 + 4.003,768150 → 4.003,77.
  definition result.general_taxable_base equals $57,565.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,203.88

#[test]
declaration scope Test_Canarias_Scale_General_Base_57566_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_57566_00:
  # Límite del tramo 4: columna del BOE.
  definition result.general_taxable_base equals $57,566.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,203.88

#[test]
declaration scope Test_Canarias_Scale_General_Base_57566_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_57566_01:
  # 8.203,88 + 0,01 × 23,50 % (0,00235) → $0.00.
  definition result.general_taxable_base equals $57,566.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,203.88

#[test]
declaration scope Test_Canarias_Scale_General_Base_93267_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_93267_99:
  # 8.203,88 + 35.701,99 × 23,50 % = 8.203,88 + 8.389,967650 → 8.389,97.
  definition result.general_taxable_base equals $93,267.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,593.85

#[test]
declaration scope Test_Canarias_Scale_General_Base_93268_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_93268_00:
  # Límite del tramo 5: columna del BOE.
  definition result.general_taxable_base equals $93,268.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,593.85

#[test]
declaration scope Test_Canarias_Scale_General_Base_93268_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_93268_01:
  # 16.593,85 + 0,01 × 25,00 % (0,0025) → $0.00.
  definition result.general_taxable_base equals $93,268.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,593.85

#[test]
declaration scope Test_Canarias_Scale_General_Base_123744_99:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_123744_99:
  # 16.593,85 + 30.476,99 × 25,00 % = 16.593,85 + 7.619,247500 → 7.619,25.
  definition result.general_taxable_base equals $123,744.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $24,213.10

#[test]
declaration scope Test_Canarias_Scale_General_Base_123745_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_123745_00:
  # Límite del tramo 6: columna del BOE (el texto fijado imprime 24.213,1).
  definition result.general_taxable_base equals $123,745.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $24,213.10

#[test]
declaration scope Test_Canarias_Scale_General_Base_123745_01:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_123745_01:
  # 24.213,10 + 0,01 × 26,00 % (0,0026) → $0.00.
  definition result.general_taxable_base equals $123,745.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $24,213.10

#[test]
declaration scope Test_Canarias_Scale_General_Base_200000_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Base_200000_00:
  # Tramo 7 al 26,00 % «en adelante»: 24.213,10 + 76.255,00 × 26,00 % = 24.213,10 + 19.826,30.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $44,039.40
```

## 5. `CanariasGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: tipo medio

La minoración del número 2.º es la escala del art. 18 bis aplicada «a la parte de la base liquidable
general correspondiente al mínimo personal y familiar», que es el `input`
`regional_minimum_in_general_base` y no el mínimo total. Con el mínimo del art. 57.1 en esa base,
`escala($5,550.00)` = 5.550,00 × 9,00 % = **$499.50** (importe exacto).

```catala
#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Base_13748_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Base_13748_00:
  # 1.237,32 - 499,50.
  definition result.general_taxable_base equals $13,748.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $737.82

#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Base_19422_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Base_19422_00:
  # 1.889,83 - 499,50.
  definition result.general_taxable_base equals $19,422.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,390.33

#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Base_35924_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Base_35924_00:
  # 4.200,11 - 499,50.
  definition result.general_taxable_base equals $35,924.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,700.61

#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Base_57566_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Base_57566_00:
  # 8.203,88 - 499,50.
  definition result.general_taxable_base equals $57,566.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,704.38

#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Base_93268_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Base_93268_00:
  # 16.593,85 - 499,50.
  definition result.general_taxable_base equals $93,268.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $16,094.35

#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Base_123745_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Base_123745_00:
  # 24.213,10 - 499,50.
  definition result.general_taxable_base equals $123,745.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,713.60

#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Base_200000_00:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Base_200000_00:
  # 44.039,40 - 499,50.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $43,539.90

#[test]
declaration scope Test_Canarias_Scale_General_Minimum_Subtrahend_Is_The_Part_Of_The_Minimum:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_General_Minimum_Subtrahend_Is_The_Part_Of_The_Minimum:
  # El art. 74.1.2.º minora en la escala de la *parte* del mínimo en la base general, no en la del mínimo total: con base 40.000,00 y 2.000,00 en la base general la minoración es escala(2.000,00) = 180,00 y la cuota 4.954,17 - 180,00.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,774.17
```

El tipo medio del art. 74.2 es «el derivado de multiplicar por 100 el cociente resultante de dividir
la cuota obtenida por la aplicación de lo previsto en el apartado anterior por la base liquidable
general», «expresado con dos decimales»: una fracción en `[0, 1]` redondeada a cuatro decimales de
fracción (ADR 003 §3.e.2).

```catala
#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_40_000:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_40_000:
  # Tipo medio: 4.454,67 ÷ 40.000,00 = 0,111366750 → 0,1114.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1114

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_30_000:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_30_000:
  # Tipo medio: 3.370,75 ÷ 30.000,00 = 0,112358333 → 0,1124.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1124

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_19_422:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_19_422:
  # Tipo medio: 1.390,33 ÷ 19.422,00 = 0,071585315 → 0,0716.
  definition result.general_taxable_base equals $19,422.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0716

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_10_000:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_10_000:
  # Tipo medio: 400,50 ÷ 10.000,00 = 0,04005 exacto: el quinto decimal decide y se redondea a 0,0401 (truncado sería 0,0400, ADR 003 §3.e.2).
  definition result.general_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0401

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_200_000:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_200_000:
  # Tipo medio: 44.039,40 ÷ 200.000,00 = 0,2201970 → 0,2202.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2202

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_123_745:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_123_745:
  # Tipo medio: 23.713,60 ÷ 123.745,00 = 0,191632793 → 0,1916.
  definition result.general_taxable_base equals $123,745.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1916

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_13_748:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_13_748:
  # Tipo medio: 737,82 ÷ 13.748,00 = 0,053667442 → 0,0537.
  definition result.general_taxable_base equals $13,748.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0537

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Base_57_566:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Base_57_566:
  # Tipo medio: 7.704,38 ÷ 57.566,00 = 0,133835597 → 0,1338.
  definition result.general_taxable_base equals $57,566.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1338

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_Without_General_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_Without_General_Base:
  # Clase `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4); la cuota sí está definida y es $0.00.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Average_Rate_One_Cent_Of_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Average_Rate_One_Cent_Of_Base:
  # Con base 0,01 la escala y su minoración valen las dos 0,00: cuota 0,00 y tipo medio 0,0000, que es un cociente definido y no un denominador nulo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0000
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Negative_General_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Negative_General_Base:
  # Clase `negative_money`: con base general -5.000,00 (arts. 48.a y 50.3 LIRPF) ningún tramo aporta y la cuota es $0.00. El tipo medio no se afirma: el texto no lo regula para una base negativa y este fichero no inventa el valor.
  definition result.general_taxable_base equals -$5,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 6. `CanariasGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: los contribuyentes que satisfagan las anualidades del art. 7.k) —«sin derecho a la
aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58»— «cuando el
importe de aquellas sea inferior a la base liquidable general», aplican la escala «separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general»; la cuantía total
se minora en la escala aplicada al mínimo «incrementado en 1.980 euros anuales», «sin que pueda
resultar negativa como consecuencia de tal minoración».

La cadena de excepciones se prueba en sus tres escalones, que es el orden del precepto: sin
anualidades satisfechas no hay especialidad (no hay nada que «satisfagan» ni que gravar por
separado); con hijos que tienen derecho al mínimo del art. 58, tampoco; y con anualidades iguales o
superiores a la base general, tampoco. En los tres casos rige el art. 74.1, con base `$40,000.00`,
mínimo `$5,550.00`: escala(40.000,00) = 4.200,11 + 4.076,00 × 18,50 % (754,06) = 4.954,17, menos
499,50 = **4.454,67**.

Cuando la especialidad procede, la cuantía es `escala(anualidades) + escala(resto) - escala(parte de
la base correspondiente al mínimo incrementado en 1.980,00)`. El incremento del precepto se suma al
**mínimo personal y familiar**, no a la parte que de él ya está en la base general, y la parte que se
toma es la de ese mínimo incrementado que cabe en la base general, porque una parte no puede exceder
su todo (art. 56.2). Así lo aplica el Manual práctico de Renta 2025 de la AEAT, «Ejemplo: Anualidades
por alimentos en favor de los hijos», paso 4: «Dado que el importe de la base liquidable general
(63.000) es superior al del mínimo personal y familiar incrementado en 1.980 euros (5.550 + 1.980 =
7.530), este forma parte en su integridad de la base liquidable general».

En el dominio del contrato —la parte del mínimo es la que reparte el art. 56.2— las dos lecturas
posibles del incremento coinciden al céntimo: cuando la base general es mayor o igual que el mínimo,
la cuota es la misma; cuando es menor que el mínimo incrementado, el primer tramo del art. 18 bis
(13.748,00 de amplitud) es más ancho que 7.530,00, de modo que toda la base se grava al 9 % plano y
`escala(anualidades) + escala(resto) = escala(base)`, con lo que la cuota es `$0.00` por los dos
caminos. Por eso este fichero no tiene un caso que separe las dos lecturas y sí los tiene de cada
una de las tres condiciones de la cadena.

```catala
#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Applies:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Applies:
  # Art. 75: escala(10.000,00) = 900,00 y escala(30.000,00) = 1.889,83 + 10.578,00 × 14,00 % (1.480,92) = 3.370,75; suma 4.270,75; minoración escala(5.550,00 + 1.980,00 = 7.530,00) = 677,70; cuota 3.593,05.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,593.05

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Applicable_One_Cent_Of_Annuities:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Applicable_One_Cent_Of_Annuities:
  # Con 0,01 de anualidades la separación sí procede: escala(0,01) = 0,00 y escala(39.999,99) = 4.954,17; cuota 4.954,17 - 677,70.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.01
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,276.47

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo del art. 58; con derecho, rige el art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,454.67

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades han de ser «inferiores» a la base (ADR 003 §1.1); con igualdad no hay especialidad.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,454.67

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  # Con anualidades por encima de la base tampoco procede.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,454.67

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_Without_Annuities:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Not_Applicable_Without_Annuities:
  # Sin anualidades satisfechas no hay nada que gravar separadamente: con 0,00 la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,454.67

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  # 39.999,99 es inferior a la base: escala(39.999,99) = 4.200,11 + 4.075,99 × 18,50 % (754,058150 → 754,06) = 4.954,17 y escala(0,01) = 0,00; cuota 4.954,17 - 677,70.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,276.47

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Quota_Never_Negative:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Quota_Never_Negative:
  # Base 1.000,00 y mínimo 1.000,00: el mínimo incrementado (1.000,00 + 1.980,00 = 2.980,00) excede la base, la parte que cabe en ella es la base entera y escala(1.000,00) = 90,00; cuota 45,00 + 45,00 - 90,00 = $0.00, «sin que pueda resultar negativa como consecuencia de tal minoración».
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo la minoración aísla el incremento del precepto: escala(1.980,00) = 178,20 y la cuota 4.270,75 - 178,20.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,092.55

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_At_First_Threshold:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_At_First_Threshold:
  # Con 11.768,00 en la base general la base de la minoración es 11.768,00 + 1.980,00 = 13.748,00, el límite del tramo 1: escala = 1.237,32 y la cuota 4.270,75 - 1.237,32.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $11,768.00
  definition result.regional_minimum_in_general_base equals $11,768.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,033.43

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_One_Cent_Below_First_Threshold:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_One_Cent_Below_First_Threshold:
  # 11.767,99 + 1.980,00 = 13.747,99: escala = 1.237,319100 → 1.237,32, la misma cuota que en el límite.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $11,767.99
  definition result.regional_minimum_in_general_base equals $11,767.99
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,033.43

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_One_Cent_Above_First_Threshold:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_One_Cent_Above_First_Threshold:
  # 11.768,01 + 1.980,00 = 13.748,01: 1.237,32 + 0,01 × 11,50 % (0,00115) → $0.00, la misma cuota.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $11,768.01
  definition result.regional_minimum_in_general_base equals $11,768.01
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,033.43

#[test]
declaration scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_Capped_At_General_Base:
  output result scope Canarias_scale.CanariasGeneralScale

scope Test_Canarias_Scale_Food_Annuities_Subtraction_Base_Capped_At_General_Base:
  # El mínimo incrementado (5.550,00 + 1.980,00 = 7.530,00) excede la base general de 6.500,00, de
  # modo que la parte de la base que le corresponde es la base entera: escala(6.500,00) = 585,00.
  # Cuota: escala(6.000,00) = 540,00 + escala(500,00) = 45,00 → 585,00 - 585,00 = $0.00.
  definition result.general_taxable_base equals $6,500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $6,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 7. `CanariasSavingsScale` — art. 76 LIRPF: la escala del ahorro y su mínimo

La escala del ahorro no es competencia autonómica: es la del art. 76.1.º del texto estatal fijado.
Se aplica a la base liquidable del ahorro y la cuantía «se minorará en el importe derivado de aplicar
a la parte de la base liquidable del ahorro correspondiente al mínimo personal y familiar … la
escala». Con el mínimo del art. 57.1 en esta base, `escala($5,550.00)` = 5.550,00 × 9,5 % =
**$527.25** (importe exacto).

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`,
más `$0.00`, `$0.01` y el tramo «en adelante» del 15 %.

```catala
#[test]
declaration scope Test_Canarias_Scale_Savings_Base_0_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_0_00:
  # Base cero: ningún tramo aporta.
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_0_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 euros → $0.00 en las dos escalas.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_1000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_1000_00:
  # 1.000,00 × 9,5 % = 95,00.
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $95.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_5999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_5999_99:
  # 5.999,99 × 9,5 % = 569,999050 → 570,00.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_6000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_6000_00:
  # Límite del tramo 1: columna del BOE.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_6000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_6000_01:
  # 570,00 + 0,01 × 10,5 % (0,00105) → $0.00.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_49999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_49999_99:
  # 570,00 + 43.999,99 × 10,5 % = 570,00 + 4.619,998950 → 4.620,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_50000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_50000_00:
  # Límite del tramo 2: columna del BOE.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_50000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_50000_01:
  # 5.190,00 + 0,01 × 11,5 % (0,00115) → $0.00.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_199999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_199999_99:
  # 5.190,00 + 149.999,99 × 11,5 % = 5.190,00 + 17.249,998850 → 17.250,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_200000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_200000_00:
  # Límite del tramo 3: columna del BOE.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_200000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_200000_01:
  # 22.440,00 + 0,01 × 13,5 % (0,00135) → $0.00.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_299999_99:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_299999_99:
  # 22.440,00 + 99.999,99 × 13,5 % = 22.440,00 + 13.499,998650 → 13.500,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_300000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_300000_00:
  # Límite del tramo 4: columna del BOE.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_300000_01:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_300000_01:
  # 35.940,00 + 0,01 × 15 % (0,0015) → $0.00.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_400000_00:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_400000_00:
  # Tramo 5 «en adelante» al 15 %: 35.940,00 + 100.000,00 × 15 % = 50.940,00.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Minimum_Equals_Base:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Minimum_Equals_Base:
  # La minoración es la escala de la parte del mínimo en esta base: escala(5.550,00) - escala(5.550,00) = 527,25 - 527,25.
  definition result.savings_taxable_base equals $5,550.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Savings_One_Cent_Of_Base_And_Minimum:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_One_Cent_Of_Base_And_Minimum:
  # escala(0,01) = 0,00 en las dos: cuota $0.00.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_At_First_Threshold:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_At_First_Threshold:
  # 570,00 - 527,25.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_One_Cent_Below_First_Threshold:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_One_Cent_Below_First_Threshold:
  # 570,00 - 527,25: el céntimo no mueve ninguna escala.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_One_Cent_Above_First_Threshold:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_One_Cent_Above_First_Threshold:
  # 570,00 - 527,25.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_At_Second_Threshold:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_At_Second_Threshold:
  # 5.190,00 - 527,25.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_At_Third_Threshold:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_At_Third_Threshold:
  # 22.440,00 - 527,25.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_At_Fourth_Threshold:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_At_Fourth_Threshold:
  # 35.940,00 - 527,25.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Canarias_Scale_Savings_Base_In_Open_Bracket:
  output result scope Canarias_scale.CanariasSavingsScale

scope Test_Canarias_Scale_Savings_Base_In_Open_Bracket:
  # 50.940,00 - 527,25.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $50,412.75
```

## 8. `CanariasGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

«La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los
tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable
general y del ahorro, respectivamente». La suma es exacta: las dos cuotas son importes de `money` ya
redondeados al céntimo por las escalas, y el reparto del mínimo entre las dos bases es el del art.
56.2 que calcula `CanariasMinimumAllocation`.

```catala
#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_General_And_Savings_Base:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_General_And_Savings_Base:
  # El mínimo entero va a la general (art. 56.2): general 4.954,17 - 499,50 = 4.454,67; ahorro 570,00 + 4.000,00 × 10,5 % (420,00) = 990,00; suma 5.444,67.
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,454.67
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,444.67

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_General_Base_Below_Minimum:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_General_Base_Below_Minimum:
  # El mínimo se reparte 2.000,00 / 3.550,00: la cuota general es 180,00 - 180,00 = 0,00 y la del ahorro 990,00 - 3.550,00 × 9,5 % (337,25) = 652,75.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_Without_General_Base:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_Without_General_Base:
  # Sin base general el mínimo va íntegro al ahorro (art. 56.2, párrafo tercero): 990,00 - 527,25 = 462,75.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_With_Food_Annuities:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_With_Food_Annuities:
  # Art. 75 con base 30.000,00 y anualidades de 5.000,00: escala(5.000,00) + escala(25.000,00) = 450,00 + (1.889,83 + 5.578,00 × 14,00 % = 780,92) = 3.120,75, menos escala(7.530,00) = 677,70 → 2.443,05; ahorro 570,00 + 14.000,00 × 10,5 % (1.470,00) = 2.040,00; total 4.483,05.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,443.05
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,483.05

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_General_Base_And_Savings_At_Threshold:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_General_Base_And_Savings_At_Threshold:
  # General: 1.889,83 + 2.788,00 × 14,00 % (390,32) = 2.280,15 - 499,50 = 1.780,65; ahorro en 50.000,00 = 5.190,00; total 6.970,65.
  definition result.general_taxable_base equals $22,210.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,780.65
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $6,970.65

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_Savings_Base_Above_Minimum_Split:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_Savings_Base_Above_Minimum_Split:
  # General 2.000,00 con el mínimo repartido 2.000,00 / 3.550,00: cuota general 0,00; ahorro en 50.000,00, 5.190,00 - 337,25 = 4.852,75.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $4,852.75
  assertion result.regional_gross_tax = $4,852.75

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_Without_Any_Base:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_Without_Any_Base:
  # Sin bases no hay cuota íntegra autonómica.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_Negative_General_Base:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_Negative_General_Base:
  # Clase `negative_money`: base general -5.000,00; el mínimo pasa íntegro al ahorro y la cuota general es 0,00.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_Canarias_Scale_Gross_Tax_Negative_Savings_Base:
  output result scope Canarias_scale.CanariasGrossTax

scope Test_Canarias_Scale_Gross_Tax_Negative_Savings_Base:
  # Clase `negative_money`: base del ahorro -1.000,00, mínimo 4.000,00 (íntegro en la general por 30.000,00 > 4.000,00); la cuota del ahorro es 0,00 y la íntegra autonómica la sola cuota general: escala(30.000,00) = 3.370,75 - escala(4.000,00) = 360,00.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,010.75
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,010.75
```

## 9. Clases de entrada sobre la lista de tramos: vacía y de un solo elemento

`Fiscal_math.ProgressiveScale` es la aritmética a la que `CanariasGeneralScale` y
`CanariasSavingsScale` delegan la tabla (contrato en `src/core/fiscal_math.catala_en.md` §2–3). Una
lista vacía no aporta ningún tramo y una lista de un solo tramo con amplitud `Absent` es un tipo
único. Con el tramo único al 26,00 % (el tipo máximo del art. 18 bis) y base `$13,748.00`:
13.748,00 × 26,00 % = **3.574,48**.

```catala
#[test]
declaration scope Test_Canarias_Scale_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Canarias_Scale_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $13,748.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Canarias_Scale_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Canarias_Scale_ProgressiveScale_Single_Absent_Bracket:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 26% }
  ]
  definition scale.base_amount equals $13,748.00
  assertion scale.scale_gross_tax = $3,574.48
```
