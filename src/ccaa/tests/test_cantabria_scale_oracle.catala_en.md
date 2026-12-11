> Using Cantabria_scale
> Using Fiscal_math

# Tests (Oracle) — W2-CB-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-CB-01` (art. 1 del Decreto Legislativo 62/2008 de Cantabria y arts. 56.2,
56.3, 73, 74, 75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto
fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se escala con el
cierre JSON, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
b0a707d5bcda0b0fbd8c44276ecee5cce047b603) para el art. 1 y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2 y 56.3, 57.1, 73,
74, 75 y 76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/cantabria.json`, con huella
`ac7e7e0e10690e68a2369305aa53a37c6eb322044a2457d3b92d4a0e02510bf9`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta. En el art. 1 se ve en la primera fila:
  13.000,00 × 8,50 % = 1.105,00 exactos, que es la columna «Cuota íntegra» del BOE.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2): en `u` la cuota de escala es
  exactamente la de la columna «Cuota íntegra – Euros» del BOE, comprobada fila a fila en §2. Como todas
  las amplitudes del art. 1 y del art. 76 son euros enteros y todos los tipos producen céntimos exactos en
  esas amplitudes, la columna del BOE cierra al céntimo y un exceso de `$0.01` sobre un límite aporta
  0,00085 a 0,00245 euros, que redondea a `$0.00`: la cuota no se mueve entre `u - $0.01`, `u` y
  `u + $0.01`.
- **La cuota de la base general es la resta de dos importes de escala** (art. 74.1.2.º):
  `escala(base general) − escala(parte de la base general correspondiente al mínimo)`. Los dos son
  importes legales ya redondeados al céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Mínimo personal y familiar de referencia `$5,550.00`**: Cantabria no aprueba importes propios de
  mínimo (el Decreto Legislativo 62/2008 regula en sus arts. 1 y 2 la escala y las deducciones y no
  contiene precepto de mínimos), así que el mínimo que modula las dos escalas es el del art. 56.3 LIRPF,
  cuyo mínimo del contribuyente con carácter general es el del art. 57.1 LIRPF («será, con carácter
  general, de 5.550 euros anuales»). Es un `input` del llamador: los casos lo aportan junto con la parte
  que le corresponde en cada base, tal como la reparte el art. 56.2 LIRPF.
  `escala_general($5,550.00) = 5.550,00 × 8,50 % =` **`$471.75`** exactos, que es la minoración del
  art. 74.1.2.º de todos los casos de la base general, y `escala_ahorro($5,550.00) = 5.550,00 × 9,5 % =`
  **`$527.25`** exactos, la del art. 76.2.º.
- **Tipo medio como fracción en `[0, 1]`**, redondeada una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2: «se expresará con dos decimales» significa dos decimales del porcentaje), y
  **`Absent` cuando la base liquidable general es cero**, porque el cociente del art. 74.2 no existe
  (ADR 003 §3.e.4).
- **Suelo en `$0.00`** en cada cuota y en cada sumando (ADR 003 §4.1): ninguna cuota de este fichero es
  negativa, ni con anualidades del art. 75 ni con bases negativas.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 1 del Decreto Legislativo 62/2008 — `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:95-118`

```text
###### Artículo 1. Escala autonómica del Impuesto sobre la Renta de las Personas Físicas.

De acuerdo con lo previsto en el artículo 46.1.b) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se aprueba la siguiente escala autonómica del Impuesto sobre la Renta de las Personas Físicas:

| Base liquidable hasta – Euros | Cuota íntegra – Euros | Resto base liquidable – Euros | Tipo de gravamen – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 13.000,00 | 8,50 |
| 13.000,00 | 1.105,00 | 8.000,00 | 11,00 |
| 21.000,00 | 1.985,00 | 14.200,00 | 14,50 |
| 35.200,00 | 4.044,00 | 24.800,00 | 18,00 |
| 60.000,00 | 8.508,00 | 30.000,00 | 22,50 |
| 90.000,00 | 15.258,00 | En adelante | 24,50 |

> <small>Se modifica por el art. 3.1 de la Ley 3/2023, de 26 de diciembre de 2023. [Ref. BOE-A-2024-1373](https://www.boe.es/buscar/doc.php?id=BOE-A-2024-1373)</small>

> <small>Se modifica por el art. 9.6 de la Ley 6/2015, de 28 de diciembre. [Ref. BOE-A-2016-478](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-478).</small>

> <small>Se modifica por el art. 11.1 de la Ley 7/2014, de 26 de diciembre. [Ref. BOE-A-2015-685](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-685).</small>

> <small>Se modifica por el art. 10.1 de la Ley 10/2013, de 27 de diciembre. [Ref. BOE-A-2014-510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-510).</small>

> <small>Se modifica por el art. 11.1 de la Ley 11/2010, de 23 de diciembre. [Ref. BOE-A-2011-1651](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-1651).</small>

> <small>Se modifica el apartado 2 por el art. 10.12 de la Ley 6/2009, de 28 de diciembre. [Ref. BOE-A-2010-931](https://www.boe.es/buscar/doc.php?id=BOE-A-2010-931).</small>
```

### Artículo 73 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2630-2632`

```text
###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.
```

### Artículo 74 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2634-2654`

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

### Artículo 75 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2656-2666`

```text
###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

> <small>Se modifica, con efectos de 3 de abril de 2025, por la disposición final 14.3 de la Ley Orgánica 1/2025, de 2 de enero. [Ref. BOE-A-2025-76#df-14](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-76)</small>

> <small>Se modifica por el art. 1.50 de la Ley 26/2014, de 27 de noviembre. [Ref. BOE-A-2014-12327](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-12327).</small>

> <small>Se modifica por la disposición final 2.10 de la Ley 22/2009, de 18 de diciembre. [Ref. BOE-A-2009-20375](https://www.boe.es/buscar/doc.php?id=BOE-A-2009-20375)</small>

> <small>Esta modificación entra en vigor y surte efectos desde el 1 de enero de 2010, según establece la disposición final 5.</small>
```

### Artículo 76 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2702`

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

### Artículos 56.2 y 56.3 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2100-2110`

```text
###### Artículo 56. Mínimo personal y familiar.

1\. El mínimo personal y familiar constituye la parte de la base liquidable que, por destinarse a satisfacer las necesidades básicas personales y familiares del contribuyente, no se somete a tributación por este Impuesto.

2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.

3\. El mínimo personal y familiar será el resultado de sumar el mínimo del contribuyente y los mínimos por descendientes, ascendientes y discapacidad a que se refieren los artículos 57, 58, 59 y 60 de esta Ley, incrementados o disminuidos a efectos de cálculo del gravamen autonómico en los importes que, de acuerdo con lo establecido en la Ley 22/2009, por el que se regula el sistema de financiación de las Comunidades Autónomas de régimen común y Ciudades con Estatuto de Autonomía, hayan sido aprobados por la Comunidad Autónoma.
```

## 2. Coherencia de las columnas «Cuota íntegra» y transcripción de las dos tablas

Escala del art. 1, comprobada fila a fila desde las columnas «Resto base liquidable» y «Tipo de
gravamen». La cuota acumulada en cada límite es la suma de los productos de todos los tramos anteriores
y coincide al céntimo con la columna «Cuota íntegra – Euros» del BOE: 13.000,00 × 8,50 % = **1.105,00**;
8.000,00 × 11,00 % = 880,00 y 1.105,00 + 880,00 = **1.985,00**; 14.200,00 × 14,50 % = 2.059,00 y
1.985,00 + 2.059,00 = **4.044,00**; 24.800,00 × 18,00 % = 4.464,00 y 4.044,00 + 4.464,00 = **8.508,00**;
30.000,00 × 22,50 % = 6.750,00 y 8.508,00 + 6.750,00 = **15.258,00**. Las amplitudes encadenan con el
límite del tramo siguiente: 0 + 13.000,00 = 13.000,00; 13.000,00 + 8.000,00 = 21.000,00;
21.000,00 + 14.200,00 = 35.200,00; 35.200,00 + 24.800,00 = 60.000,00; 60.000,00 + 30.000,00 = 90.000,00,
y el último tramo deja la amplitud en «En adelante».

Escala del ahorro del art. 76.1.º: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620 y 570 + 4.620 = 5.190;
150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440; 100.000 × 13,5 % = 13.500 y 22.440 + 13.500 =
35.940; las amplitudes encadenan 0 + 6.000 = 6.000, 6.000 + 44.000 = 50.000, 50.000 + 150.000 = 200.000 y
200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso. La segunda tabla es la del texto
estatal fijado, porque el art. 76 LIRPF no es competencia autonómica.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Table_Transcription_General:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Table_Transcription_General:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $13,000.00 -- applicable_rate: 8.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $13,000.00 -- bracket_width: Present content $8,000.00 -- applicable_rate: 11% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $21,000.00 -- bracket_width: Present content $14,200.00 -- applicable_rate: 14.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 22.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Absent -- applicable_rate: 24.5% }
  ]

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Table_Transcription_Savings:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Table_Transcription_Savings:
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

## 3. `CantabriaMinimumAllocation` — art. 56.2 LIRPF: reparto del mínimo entre las dos bases

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede exceder
la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base, y una parte no puede
exceder su todo. En Cantabria el mínimo es el estatal (art. 56.3 LIRPF), así que los casos usan
`$5,550.00` (art. 57.1 LIRPF) salvo donde se aísla otra cifra.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_Above_Minimum:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.550: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_Below_Minimum:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.550: 2.000 en la general y 5.550 − 2.000 = 3.550 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_Without_General_Base:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_Equals_Minimum:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos párrafos dan el mismo reparto, 5.550 y 0.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,550.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.550 − 1.000 = 4.550 de resto, pero la base del ahorro solo tiene 2.000: el mínimo no puede
  # formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_Without_Any_Base:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_Without_Minimum:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_Without_Minimum:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Clase de entrada `negative_money`: la base liquidable general puede ser negativa (arts. 48.a y 50.3
LIRPF) y obra como base general nula a efectos del art. 56.2, con el mínimo íntegro en la del ahorro; la
parte de una base negativa que puede corresponder al mínimo es cero.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_Negative_General_Base:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Minimum_Split_Negative_Both_Bases:
  output result scope Cantabria_scale.CantabriaMinimumAllocation

scope Test_Oracle_Cantabria_Scale_Minimum_Split_Negative_Both_Bases:
  # Base general −1.500 y base del ahorro −800: el mínimo de 4.000 pasa íntegro al ahorro y la parte
  # que cabe en una base negativa es 0,00; con solo el recorte superior el importe sería −800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 4. `CantabriaGeneralScale` — art. 1 y 74.1.1.º: fronteras de los cinco límites y del tramo abierto

Escala del art. 1 aplicada a la base liquidable general, con el mínimo de `$5,550.00`, cuya parte en la
base general es el propio mínimo cuando la base lo alcanza y la base cuando no. La minoración del número
2.º es `escala($5,550.00) = 5.550,00 × 8,50 % = $471.75`.

Umbrales `$0.00`, `$13,000.00`, `$21,000.00`, `$35,200.00`, `$60,000.00` y `$90,000.00`; cada uno en
`u - $0.01`, `u` y `u + $0.01`, más la base `$0.00`, `$0.01` y el tramo «en adelante» en `$200,000.00`.
Cálculo a mano (la cuota de escala en cada límite es la columna «Cuota íntegra» del BOE, §2; el exceso de
`$0.01` que abre el tramo siguiente aporta 0,01 × tipo = 0,00085 a 0,00245 euros, que redondea a
`$0.00`, así que la cuota no se mueve alrededor del límite):

- `u = $13,000.00`: escala = 1.105,00; cuota = 1.105,00 − 471,75 = **633,25**.
- `u = $21,000.00`: escala = 1.985,00; cuota = 1.985,00 − 471,75 = **1,513.25**.
- `u = $35,200.00`: escala = 4.044,00; cuota = 4.044,00 − 471,75 = **3,572.25**.
- `u = $60,000.00`: escala = 8.508,00; cuota = 8.508,00 − 471,75 = **8,036.25**.
- `u = $90,000.00`: escala = 15.258,00; cuota = 15.258,00 − 471,75 = **14,786.25**.
- Tramo «en adelante» en `$200,000.00`: escala = 15.258,00 + 110.000,00 × 24,50 % (26.950,00) = 42.208,00;
  cuota = 42.208,00 − 471,75 = **41,736.25**.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_0_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_0_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_0_01:
  # 0,01 × 8,50 % = 0,00085 euros → las dos escalas dan $0.00: no hay cuota por debajo del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_13000_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_13000_00_minus_001:
  # 12.999,99 × 8,50 % = 1.104,99915 → 1.105,00; cuota = 1.105,00 − 471,75.
  definition result.general_taxable_base equals $12,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $633.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_13000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_13000_00:
  # 13.000,00 × 8,50 % = 1.105,00, la columna «Cuota íntegra» del BOE; cuota = 1.105,00 − 471,75.
  definition result.general_taxable_base equals $13,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $633.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_13000_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_13000_00_plus_001:
  # 0,01 × 11,00 % = 0,0011 euros → $0.00: la cuota no se mueve al abrir el segundo tramo.
  definition result.general_taxable_base equals $13,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $633.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_21000_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_21000_00_minus_001:
  # 1.105,00 + 7.999,99 × 11,00 % (879,99890 → 880,00) = 1.985,00; cuota = 1.985,00 − 471,75.
  definition result.general_taxable_base equals $20,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,513.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_21000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_21000_00:
  # 1.105,00 + 8.000,00 × 11,00 % (880,00) = 1.985,00 = columna del BOE; cuota = 1.985,00 − 471,75.
  definition result.general_taxable_base equals $21,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,513.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_21000_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_21000_00_plus_001:
  # 0,01 × 14,50 % = 0,00145 euros → $0.00.
  definition result.general_taxable_base equals $21,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,513.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_35200_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_35200_00_minus_001:
  # 1.985,00 + 14.199,99 × 14,50 % (2.058,99855 → 2.059,00) = 4.044,00; cuota = 4.044,00 − 471,75.
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,572.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_35200_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_35200_00:
  # 1.985,00 + 14.200,00 × 14,50 % (2.059,00) = 4.044,00 = columna del BOE; cuota 4.044,00 − 471,75.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,572.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_35200_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_35200_00_plus_001:
  # 0,01 × 18,00 % = 0,0018 euros → $0.00.
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,572.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_60000_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_60000_00_minus_001:
  # 4.044,00 + 24.799,99 × 18,00 % (4.463,99820 → 4.464,00) = 8.508,00; cuota 8.508,00 − 471,75.
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,036.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_60000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_60000_00:
  # 4.044,00 + 24.800,00 × 18,00 % (4.464,00) = 8.508,00 = columna del BOE; cuota 8.508,00 − 471,75.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,036.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_60000_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_60000_00_plus_001:
  # 0,01 × 22,50 % = 0,00225 euros → $0.00.
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,036.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_90000_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_90000_00_minus_001:
  # 8.508,00 + 29.999,99 × 22,50 % (6.749,99775 → 6.750,00) = 15.258,00; cuota 15.258,00 − 471,75.
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,786.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_90000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_90000_00:
  # 8.508,00 + 30.000,00 × 22,50 % (6.750,00) = 15.258,00 = columna del BOE; cuota − 471,75.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,786.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_90000_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_90000_00_plus_001:
  # 0,01 × 24,50 % = 0,00245 euros → $0.00.
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,786.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_200000_00_Open_Bracket:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_200000_00_Open_Bracket:
  # 15.258,00 + 110.000,00 × 24,50 % (26.950,00) = 42.208,00; cuota = 42.208,00 − 471,75.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $41,736.25
```

Clase de entrada `negative_money`: la base liquidable general negativa (arts. 48.a y 50.3 LIRPF) no
aporta cuota en ningún tramo y la parte del mínimo en esa base es cero, así que la cuota queda en
`$0.00`. El tipo medio no se afirma en este caso: el texto legal no lo regula para una base negativa y
este fichero no inventa el valor.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Negative_Base:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Negative_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 5. `CantabriaGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; restar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero.

Tipos medios, con la cuota del art. 74.1 y la base liquidable general (cuatro decimales de fracción,
ADR 003 §3.e.2): 38,25 ÷ 6.000,00 = 0,006375 → **0,0064**; 633,25 ÷ 13.000,00 = 0,048711… → **0,0487**;
1.513,25 ÷ 21.000,00 = 0,072059… → **0,0721**; 3.572,25 ÷ 35.200,00 = 0,101484… → **0,1015**;
8.036,25 ÷ 60.000,00 = 0,133937… → **0,1339**; 14.786,25 ÷ 90.000,00 = 0,164291… → **0,1643**;
41.736,25 ÷ 200.000,00 = 0,208681… → **0,2087**.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_Equals_Minimum:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_Equals_Minimum:
  # Escala(5.550) − escala(5.550) = 471,75 − 471,75 = 0,00; el tipo medio es 0,00 / 5.550.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_One_Cent_Below_Minimum:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_One_Cent_Below_Minimum:
  # 5.549,99 × 8,50 % = 471,74915 → 471,75: la cuota es 471,75 − 471,75 = 0,00.
  definition result.general_taxable_base equals $5,549.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,549.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Oracle_Cantabria_Scale_General_Base_Below_Minimum:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.550: la parte del mínimo en la base general es 2.000 (art. 56.2),
  # y escala(2.000) − escala(2.000) = 170,00 − 170,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_0_01:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_0_01:
  # La base no es cero, así que el cociente existe: 0,00 / 0,01 = 0,0000.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_6000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_6000_00:
  # 6.000,00 × 8,50 % = 510,00; cuota = 510,00 − 471,75 = 38,25; 38,25 / 6.000,00 = 0,006375.
  definition result.general_taxable_base equals $6,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $38.25
  assertion result.regional_general_average_tax_rate = Present content 0.0064

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_13000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_13000_00:
  definition result.general_taxable_base equals $13,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $633.25
  assertion result.regional_general_average_tax_rate = Present content 0.0487

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_21000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_21000_00:
  definition result.general_taxable_base equals $21,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0721

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_35200_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1015

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_60000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1339

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_90000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_90000_00:
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1643

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_200000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Base_200000_00:
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2087
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4): un tipo cero sería una afirmación sobre
el gravamen que la ley no hace. La cuota, en cambio, sí está definida y es `$0.00`.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Average_Rate_Without_General_Base:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

## 6. `CantabriaGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos no
tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al importe
de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total se minora
en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo personal y
familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como consecuencia de
tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus tres escalones: la regla
general del art. 74.1 vale salvo que concurran a la vez todas las condiciones del art. 75 (anualidades
positivas e inferiores a la base, e hijos sin derecho al mínimo por descendientes). Con base
`$40,000.00` y mínimo `$5,550.00`:

- Regla general (art. 74.1): escala(40.000) = 4.044,00 + 4.800,00 × 18,00 % (864,00) = 4.908,00;
  4.908,00 − 471,75 = **4,436.25**.
- Art. 75 con anualidades de `$10,000.00`: escala(10.000) = 850,00; escala(30.000) = 1.985,00 +
  9.000,00 × 14,50 % (1.305,00) = 3.290,00; suma 4.140,00; minoración escala(5.550 + 1.980 = 7.530) =
  7.530,00 × 8,50 % = 640,05; cuota = 4.140,00 − 640,05 = **3,499.95**.
- Anualidades de `$39,999.99` (un céntimo por debajo de la base): escala(39.999,99) = 4.044,00 +
  4.799,99 × 18,00 % = 863,99820 → 864,00, luego 4.908,00; escala(0,01) = 0,00; cuota = 4.908,00 −
  640,05 = **4,267.95**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 42,50 + 42,50 = 85,00 y la minoración es escala(2.980) = 253,30, luego la
  cuota no puede ser negativa → **$0.00**.
- Mínimo nulo: la minoración es escala(1.980,00) = 168,30 y la cuota es 4.140,00 − 168,30 =
  **3,971.70**, que es el valor con el que se fija el incremento de 1.980 euros del precepto.
- Mínimo de `$11,020.00`: la base de la minoración es 11.020,00 + 1.980,00 = 13.000,00, el primer límite
  de la tabla, y escala(13.000,00) = 1.105,00; cuota = 4.140,00 − 1.105,00 = **3,035.00**.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Specialty_Applies:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,499.95

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo del
  # art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,436.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,436.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,436.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Zero_Amount:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,436.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,267.95

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Quota_Never_Negative:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo el incremento del precepto se aísla: escala(1.980,00) = 168,30.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,971.70

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Food_Annuities_Subtraction_Base_At_First_Threshold:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Food_Annuities_Subtraction_Base_At_First_Threshold:
  # 11.020,00 + 1.980,00 = 13.000,00, el límite del primer tramo: la minoración es 1.105,00.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $11,020.00
  definition result.regional_minimum_in_general_base equals $11,020.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,035.00
```

## 7. `CantabriaSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se minora
en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo personal y
familiar». Con el mínimo del art. 57.1 en la base del ahorro, `escala($5,550.00)` = 5.550,00 × 9,5 % =
**$527.25** (importe exacto).

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`, más
`$0.00`, `$0.01`, la base igual al mínimo y el tramo «en adelante». Cálculo a mano, con la columna del
BOE y la minoración de 527,25: 570,00 − 527,25 = **42,75**; 5.190,00 − 527,25 = **4,662.75**;
22.440,00 − 527,25 = **21,912.75**; 35.940,00 − 527,25 = **35,412.75**; en 400.000, 35.940,00 +
100.000,00 × 15 % = 50.940,00 − 527,25 = **50,412.75**. En `u - $0.01` el tramo que se cierra aporta
0,01 × tipo = 0,00095 / 0,00105 / 0,00135 / 0,0015 euros → `$0.00` y en `u + $0.01` el exceso aporta lo
mismo, de modo que la cuota no se mueve alrededor del límite.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_0_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_0_01:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 euros → $0.00 en las dos escalas.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Minimum_Equals_Base:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(6.000) − escala(6.000) = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_6000_00_minus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_6000_00_minus_001:
  # 5.999,99 × 9,5 % = 569,99905 → 570,00; cuota = 570,00 − 527,25.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_6000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_6000_00_plus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_6000_00_plus_001:
  # 0,01 × 10,5 % = 0,00105 euros → $0.00.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_50000_00_minus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_50000_00_minus_001:
  # 43.999,99 × 10,5 % = 4.619,99895 → 4.620,00 y 570,00 + 4.620,00 = 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_50000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_50000_00_plus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_50000_00_plus_001:
  # 0,01 × 11,5 % = 0,00115 euros → $0.00.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_200000_00_minus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_200000_00_minus_001:
  # 149.999,99 × 11,5 % = 17.249,99885 → 17.250,00 y 5.190,00 + 17.250,00 = 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_200000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_200000_00_plus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_200000_00_plus_001:
  # 0,01 × 13,5 % = 0,00135 euros → $0.00.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_300000_00_minus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_300000_00_minus_001:
  # 99.999,99 × 13,5 % = 13.499,99865 → 13.500,00 y 22.440,00 + 13.500,00 = 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_300000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_300000_00_plus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_300000_00_plus_001:
  # 0,01 × 15 % = 0,0015 euros → $0.00.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Base_400000_00_Open_Bracket:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Base_400000_00_Open_Bracket:
  # 35.940,00 + 100.000,00 × 15 % (15.000,00) = 50.940,00; cuota = 50.940,00 − 527,25.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $50,412.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Without_Minimum:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Without_Minimum:
  # Parte del mínimo en la base del ahorro nula: la cuota es la escala del art. 76.1.º sin minorar.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

Clase de entrada `negative_money` en la base del ahorro: el art. 76 grava «la parte de base liquidable
del ahorro que exceda» del mínimo y una base negativa no aporta cuota; la parte del mínimo que cabe en
ella es cero.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Savings_Negative_Base:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Savings_Negative_Base:
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 8. `CantabriaGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y del
ahorro, respectivamente». La suma es exacta: las dos cuotas son importes de `money` ya redondeados al
céntimo por las escalas.

- Base general `$40,000.00` y base del ahorro `$10,000.00` con mínimo `$5,550.00`: el mínimo entero va a
  la general (art. 56.2), luego la cuota general es 4.908,00 − 471,75 = **4,436.25** y la del ahorro
  570,00 + 4.000,00 × 10,5 % (420,00) = **990,00**; total **5,426.25**.
- Base general `$2,000.00` y del ahorro `$10,000.00`: el mínimo se reparte 2.000 / 3.550, la cuota
  general es 170,00 − 170,00 = **0,00** y la del ahorro 990,00 − 3.550,00 × 9,5 % (337,25) = **652,75**;
  total **652,75**.
- Sin base general y `$10,000.00` de ahorro, el mínimo va íntegro al ahorro (párrafo tercero):
  990,00 − 527,25 = **462,75**.
- Base general `$30,000.00` con anualidades de `$5,000.00` y base del ahorro `$20,000.00`: del art. 75,
  escala(5.000) + escala(25.000) = 425,00 + (1.985,00 + 4.000,00 × 14,5 % = 2.565,00) = 2.990,00, menos
  escala(7.530) = 640,05 → **2,349.95**; el ahorro es 570,00 + 14.000,00 × 10,5 % (1.470,00) =
  **2,040.00**; total **4,389.95**.
- Base general `$22,000.00` y del ahorro `$50,000.00`: cuota general = 1.985,00 + 1.000,00 × 14,5 %
  (145,00) = 2.130,00 − 471,75 = **1,658.25**; el mínimo va íntegro a la general, así que la cuota del
  ahorro es la de la columna del BOE sin minorar, **5,190.00**; total **6,848.25**.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_General_And_Savings_Base:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_General_And_Savings_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,436.25
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,426.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_General_Base_Below_Minimum:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_General_Base_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_Without_General_Base:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_With_Food_Annuities:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,349.95
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,389.95

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_General_And_Full_Savings_Bracket:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_General_And_Full_Savings_Bracket:
  definition result.general_taxable_base equals $22,000.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,658.25
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $6,848.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_Without_Any_Base:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00
```

Clase de entrada `negative_money`. Con base general negativa (arts. 48.a y 50.3 LIRPF) el mínimo va
íntegro a la base del ahorro y la cuota general es cero. Con base del ahorro negativa, base general
`$30,000.00` y mínimo `$4,000.00`, la cuota del ahorro es cero y la íntegra autonómica es la sola cuota
general: escala(30.000) = 1.985,00 + 9.000,00 × 14,5 % (1.305,00) = 3.290,00, menos
escala(4.000,00) = 340,00 → **2,950.00**.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_Negative_General_Base:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Gross_Tax_Negative_Savings_Base:
  output result scope Cantabria_scale.CantabriaGrossTax

scope Test_Oracle_Cantabria_Scale_Gross_Tax_Negative_Savings_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,950.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $2,950.00
```

## 9. Clases de entrada sobre la lista de tramos: vacía y de un solo elemento

`Fiscal_math.ProgressiveScale` es la aritmética a la que `CantabriaGeneralScale` y
`CantabriaSavingsScale` delegan la tabla (su contrato está en `src/core/fiscal_math.catala_en.md` §2–3).
Una lista vacía no aporta ningún tramo y una lista de un solo tramo con amplitud `Absent` es un tipo
único, que es la forma que tendría una escala autonómica de un solo tramo. Con el tramo único al 24,50 %
(el tipo máximo del art. 1) y base `$13,000.00`: 13.000,00 × 24,50 % = **3,185.00**; al 8,50 % (el tipo
mínimo) la misma base da **1,105.00**, que es el valor de la primera columna «Cuota íntegra» del BOE.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Oracle_Cantabria_Scale_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $13,000.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_ProgressiveScale_Single_Absent_Bracket_Max_Rate:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Oracle_Cantabria_Scale_ProgressiveScale_Single_Absent_Bracket_Max_Rate:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 24.5% }
  ]
  definition scale.base_amount equals $13,000.00
  assertion scale.scale_gross_tax = $3,185.00

#[test]
declaration scope Test_Oracle_Cantabria_Scale_ProgressiveScale_Single_Absent_Bracket_Min_Rate:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Oracle_Cantabria_Scale_ProgressiveScale_Single_Absent_Bracket_Min_Rate:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 8.5% }
  ]
  definition scale.base_amount equals $13,000.00
  assertion scale.scale_gross_tax = $1,105.00
```

## 10. Fronteras de las amplitudes de las dos tablas del backlog

El fragmento del backlog declara en `boundary_thresholds`, junto a los límites de base liquidable, las
amplitudes de las dos tablas: `$8,000.00`, `$14,200.00`, `$24,800.00` y `$30,000.00` son la columna
«Resto base liquidable – Euros» del art. 1, y `$44,000.00`, `$150,000.00` y `$100,000.00` la del
art. 76. No son límites de la base: la cuota no cambia en su entorno, y así se prueba aquí. Los casos
usan el mínimo de `$5,550.00` de los §§4 y 7, cuya parte en cada base es el propio mínimo, de modo que
las minoraciones son las ya fijadas allí: `escala($5,550.00) = $471.75` en la base general y
`escala_ahorro($5,550.00) = $527.25` en la del ahorro. La frontera de `AGENTS.md` §3 se
pide para cada umbral que declare el backlog y la cuota de la escala está definida en todo su dominio,
de modo que los tres puntos se afirman aunque el número sea una amplitud y no un límite.

### Art. 1 — amplitudes 8.000,00 / 14.200,00 / 24.800,00 / 30.000,00

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_8000_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_8000_00_minus_001:
  # 7.999,99 × 8,50 % = 679,99915 → escala 680,00; cuota = 680,00 − 471,75.
  definition result.general_taxable_base equals $7,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $208.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_8000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_8000_00:
  # 8.000,00 × 8,50 % = 680,00 exactos; cuota = 680,00 − 471,75.
  definition result.general_taxable_base equals $8,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $208.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_8000_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_8000_00_plus_001:
  # 8.000,01 × 8,50 % = 680,00085 → $680.00: la cuota no se mueve.
  definition result.general_taxable_base equals $8,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $208.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_14200_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_14200_00_minus_001:
  # 1.105,00 + 1.199,99 × 11,00 % (131,99890 → 132,00) = 1.237,00; cuota = 1.237,00 − 471,75.
  definition result.general_taxable_base equals $14,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $765.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_14200_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_14200_00:
  # 1.105,00 + 1.200,00 × 11,00 % (132,00) = 1.237,00; cuota = 1.237,00 − 471,75.
  definition result.general_taxable_base equals $14,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $765.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_14200_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_14200_00_plus_001:
  # 1.105,00 + 1.200,01 × 11,00 % (132,0011 → 132,00) = 1.237,00; cuota 1.237,00 − 471,75.
  definition result.general_taxable_base equals $14,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $765.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_24800_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_24800_00_minus_001:
  # 1.105,00 + 880,00 + 3.799,99 × 14,50 % (550,99855 → 551,00) = 2.536,00; cuota 2.536,00 − 471,75.
  definition result.general_taxable_base equals $24,799.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,064.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_24800_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_24800_00:
  # 1.105,00 + 880,00 + 3.800,00 × 14,50 % (551,00) = 2.536,00; cuota 2.536,00 − 471,75.
  definition result.general_taxable_base equals $24,800.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,064.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_24800_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_24800_00_plus_001:
  # 1.105,00 + 880,00 + 3.800,01 × 14,50 % (551,00145 → 551,00) = 2.536,00; cuota 2.064,25.
  definition result.general_taxable_base equals $24,800.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,064.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_30000_00_minus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_30000_00_minus_001:
  # 1.985,00 + 8.999,99 × 14,50 % (1.304,99855 → 1.305,00) = 3.290,00; cuota 3.290,00 − 471,75.
  definition result.general_taxable_base equals $29,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_30000_00:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_30000_00:
  # 1.985,00 + 9.000,00 × 14,50 % (1.305,00) = 3.290,00; cuota 3.290,00 − 471,75.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_30000_00_plus_001:
  output result scope Cantabria_scale.CantabriaGeneralScale

scope Test_Oracle_Cantabria_Scale_Amplitud_30000_00_plus_001:
  # 1.985,00 + 9.000,01 × 14,50 % (1.305,00145 → 1.305,00) = 3.290,00; cuota 2.818,25.
  definition result.general_taxable_base equals $30,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,818.25
```

### Art. 76 — amplitudes 44.000,00 / 150.000,00 / 100.000,00

```catala
#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_44000_00_minus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_44000_00_minus_001:
  # 570,00 + 37.999,99 × 10,5 % (3.989,99895 → 3.990,00) = 4.560,00; cuota 4.560,00 − 527,25.
  definition result.savings_taxable_base equals $43,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,032.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_44000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_44000_00:
  # 570,00 + 38.000,00 × 10,5 % (3.990,00) = 4.560,00; cuota 4.560,00 − 527,25.
  definition result.savings_taxable_base equals $44,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,032.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_44000_00_plus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_44000_00_plus_001:
  # 570,00 + 38.000,01 × 10,5 % (3.990,00105 → 3.990,00) = 4.560,00; cuota 4.032,75.
  definition result.savings_taxable_base equals $44,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,032.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_150000_00_minus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_150000_00_minus_001:
  # 5.190,00 + 99.999,99 × 11,5 % (11.499,99885 → 11.500,00) = 16.690,00; cuota − 527,25.
  definition result.savings_taxable_base equals $149,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $16,162.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_150000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_150000_00:
  # 5.190,00 + 100.000,00 × 11,5 % (11.500,00) = 16.690,00; cuota 16.690,00 − 527,25.
  definition result.savings_taxable_base equals $150,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $16,162.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_150000_00_plus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_150000_00_plus_001:
  # 5.190,00 + 100.000,01 × 11,5 % (11.500,00115 → 11.500,00) = 16.690,00; cuota 16.162,75.
  definition result.savings_taxable_base equals $150,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $16,162.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_100000_00_minus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_100000_00_minus_001:
  # 5.190,00 + 49.999,99 × 11,5 % (5.749,99885 → 5.750,00) = 10.940,00; cuota − 527,25.
  definition result.savings_taxable_base equals $99,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $10,412.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_100000_00:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_100000_00:
  # 5.190,00 + 50.000,00 × 11,5 % (5.750,00) = 10.940,00; cuota 10.940,00 − 527,25.
  definition result.savings_taxable_base equals $100,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $10,412.75

#[test]
declaration scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_100000_00_plus_001:
  output result scope Cantabria_scale.CantabriaSavingsScale

scope Test_Oracle_Cantabria_Scale_Amplitud_Savings_100000_00_plus_001:
  # 5.190,00 + 50.000,01 × 11,5 % (5.750,00115 → 5.750,00) = 10.940,00; cuota 10.412,75.
  definition result.savings_taxable_base equals $100,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $10,412.75
```
