> Using CastileAndLeon_scale
> Using Fiscal_math

# Tests (Oracle) — W2-CL-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-CL-01` (art. 1 del Decreto Legislativo 1/2013 de Castilla y León y arts.
73, 74, 75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto
fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del
módulo (`AGENTS.md` §5.2). Si un caso falla, el hallazgo es que el módulo o la spec están mal: se
escala con el cierre JSON, no se ajusta el caso.

Texto fijado: `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md` (BOCL-h-2013-90254, commit
fc8b325b6bc25f43f1be19f97fd7af0dec512274) para el art. 1 y el art. 1 bis, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 57.1, 73,
74, 75 y 76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/castilla_y_leon.json`, con huella
`aab1fe661c58cca8966b863de6f9c46cf3ab92ccb140d164b4e73d6d4679d03f`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d.2):
  cada producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la
  suma de importes ya redondeados y no el redondeo de la suma exacta. En el art. 1 se ve en la cuarta
  fila: 18.207,20 × 18,5 % = 3.368,332, que redondeado es 3.368,33, y 4.150,50 + 3.368,33 = 7.518,83,
  justo la columna «Cuota íntegra» del BOE. El caso `$53,407.50` del §4 discrimina los dos criterios
  (7.518,89 por tramos frente a 7.518,90 redondeando la suma exacta).
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra – Euros» del BOE, comprobada fila a fila en §2.
- **La cuota de la base general es la resta de dos importes de escala** (ADR 003 §3.c.2, nota de la
  spec congelada): `escala(base) − escala(parte de la base correspondiente al mínimo)`. Los dos son
  importes legales ya redondeados al céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Tipo medio como fracción en `[0, 1]`**, redondeada una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2) y **`Absent` cuando la base liquidable general es cero** (ADR 003 §3.e.4).
- **Mínimo personal y familiar de referencia `$5,550.00`**: el art. 1 bis.1.a) del Decreto Legislativo
  1/2013 fija para el mínimo del contribuyente, con carácter general, 5.550 euros anuales —la misma
  cifra que el art. 57.1 LIRPF—, así que los casos usan `$5,550.00` salvo donde se aísla otra cifra.
  Es un `input` del llamador: los casos lo aportan junto con la parte que le corresponde en cada base,
  tal como la reparte el art. 56.2 LIRPF.
- **Escala del ahorro sin competencia autonómica**: el art. 76 LIRPF no se modifica por la comunidad,
  así que su tabla es la del texto estatal fijado y se transcribe sin cambios.

## 1. Texto fijado, copiado literalmente de `sources/`

### Artículo 1 del Decreto Legislativo 1/2013 (escala autonómica) — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:110-126`

```text
###### Artículo 1. Escala autonómica.

La base liquidable general será gravada a los tipos de la siguiente escala autonómica:

| Base liquidable Hasta euros | Cuota íntegra Euros | Resto base liquidable Hasta euros | Tipo aplicable Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 9,0 |
| 12.450,00 | 1.120,5 | 7.750,00 | 12,0 |
| 20.200,00 | 2.050,5 | 15.000,00 | 14,0 |
| 35.200,00 | 4.150,5 | 18.207,20 | 18,5 |
| 53.407,20 | 7.518,83 | En adelante | 21,5» |

> <small>Se modifica, con efectos desde el 1 de enero de 2022, por el art. 1.1 de la Ley 2/2022, de 1 de diciembre. [Ref. BOE-A-2022-21578](https://www.boe.es/buscar/doc.php?id=BOE-A-2022-21578)</small>

> <small>Se modifica por el art. 1.1 de la Ley 7/2015, de 30 de diciembre. [Ref. BOE-A-2016-1884](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-1884).</small>

> <small>Se modifica por el art. 1.1 de la Ley 10/2014, de 22 de diciembre. [Ref. BOE-A-2015-1117](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-1117).</small>
```

### Artículos 73, 74 y 75 LIRPF — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2620-2660`

El bloque fijado arranca en el párrafo c) del apartado 3 del art. 72 (residencia habitual) porque así
lo declara el `source_lines` del ticket; se reproduce entero para que el texto sea el fijado y no una
selección.

```text
c) Que en el año siguiente a aquel en el cual se produce la situación a que se refiere el párrafo a) anterior, o en el siguiente, vuelva a tener su residencia habitual en el territorio de la Comunidad Autónoma en la que residió con anterioridad al cambio.

4\. Las personas físicas residentes en territorio español, que no permanezcan en dicho territorio más de 183 días durante el año natural, se considerarán residentes en el territorio de la Comunidad Autónoma en que radique el núcleo principal o la base de sus actividades o de sus intereses económicos.

5\. Las personas físicas residentes en territorio español por aplicación de la presunción prevista en el último párrafo del apartado 1 del artículo 9 de esta ley, se considerarán residentes en el territorio de la Comunidad Autónoma en que residan habitualmente el cónyuge no separado legalmente y los hijos menores de edad que dependan de ellas.

### CAPÍTULO III. Cálculo del gravamen autonómico

#### Sección 1.ª Determinación de la cuota íntegra autonómica

###### Artículo 73. Cuota íntegra autonómica.

La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base liquidable general y del ahorro, respectivamente.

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

###### Artículo 75. Especialidades aplicables en los supuestos de anualidades por alimentos a favor de los hijos.

Los contribuyentes que satisfagan las anualidades por alimentos a sus hijos previstas en la letra k) del artículo 7 sin derecho a la aplicación por estos últimos del mínimo por descendientes previsto en el artículo 58, cuando el importe de aquellas sea inferior a la base liquidable general, aplicarán la escala prevista en el número 1.º del apartado 1 del artículo anterior separadamente al importe de las anualidades por alimentos y al resto de la base liquidable general. La cuantía total resultante se minorará en el importe derivado de aplicar la escala prevista en el número 1.º del apartado 1 del artículo 74 a la parte de la base liquidable general correspondiente al mínimo personal y familiar que resulte de los incrementos o disminuciones a que se refiere el artículo 56.3, incrementado en 1.980 euros anuales, sin que pueda resultar negativa como consecuencia de tal minoración.

> <small>Se modifica, con efectos de 3 de abril de 2025, por la disposición final 14.3 de la Ley Orgánica 1/2025, de 2 de enero. [Ref. BOE-A-2025-76#df-14](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-76)</small>
```

### Artículo 76 LIRPF (escala del ahorro) — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2668-2682`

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

### Artículo 56.2 LIRPF (reparto del mínimo entre las dos bases) — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2104-2108`

```text
2\. Cuando la base liquidable general sea superior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general.

Cuando la base liquidable general sea inferior al importe del mínimo personal y familiar, éste formará parte de la base liquidable general por el importe de esta última y de la base liquidable del ahorro por el resto.

Cuando no exista base liquidable general, el mínimo personal y familiar formará parte de la base liquidable del ahorro.
```

### Artículo 57.1 LIRPF (mínimo del contribuyente) — `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2118`

```text
1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.
```

### Artículo 1 bis.1.a) del Decreto Legislativo 1/2013 (mínimo autonómico del contribuyente) — `sources/ccaa/2026/castilla_y_leon/BOCL-h-2013-90254.md:132`

```text
a) El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.
```

## 2. Coherencia de las columnas «Cuota íntegra» y transcripción de las dos tablas

Escala del art. 1, comprobada fila a fila desde las columnas «Resto base liquidable» y «Tipo
aplicable». La cuota acumulada en cada límite es la suma de los productos de todos los tramos
anteriores y coincide al céntimo con la columna «Cuota íntegra» del BOE: 12.450,00 × 9,0 % =
**1.120,50**; 7.750,00 × 12,0 % = 930,00 y 1.120,50 + 930,00 = **2.050,50**; 15.000,00 × 14,0 % =
2.100,00 y 2.050,50 + 2.100,00 = **4.150,50**; 18.207,20 × 18,5 % = 3.368,332 → 3.368,33 y 4.150,50 +
3.368,33 = **7.518,83**. Las amplitudes encadenan con el límite del tramo siguiente: 0 + 12.450,00 =
12.450,00; 12.450,00 + 7.750,00 = 20.200,00; 20.200,00 + 15.000,00 = 35.200,00; 35.200,00 + 18.207,20
= 53.407,20. El BOE publica las tres primeras cuotas con un decimal («1.120,5», «2.050,5», «4.150,5»)
y el último tipo con una comilla de cierre añadida por la consolidación («21,5»»): son erratas de
composición, no magnitudes distintas, y los casos fijan 1.120,50, 2.050,50, 4.150,50 y 21,5 %.

Escala del art. 76.1.º LIRPF: 6.000 × 9,5 % = **570,00**; 44.000 × 10,5 % = 4.620,00 y 570,00 +
4.620,00 = **5.190,00**; 150.000 × 11,5 % = 17.250,00 y 5.190,00 + 17.250,00 = **22.440,00**;
100.000 × 13,5 % = 13.500,00 y 22.440,00 + 13.500,00 = **35.940,00**. Las amplitudes encadenan 0 +
6.000 = 6.000, 6.000 + 44.000 = 50.000, 50.000 + 150.000 = 200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan dos veces: como dato, contra la lista que publica cada *scope* (una
errata de transcripción en un límite, una amplitud o un tipo rompe el caso), y contra la aritmética
de `Fiscal_math.ProgressiveScale`, que es la que convierte la columna «Cuota íntegra» en una
comprobación y no en un dato guardado.

```catala
declaration scope Test_CastileAndLeon_Oracle_Art1_Table:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Test_CastileAndLeon_Oracle_Art1_Table:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 14% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $18,207.20 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $53,407.20 -- bracket_width: Absent -- applicable_rate: 21.5% }
  ]
```

```catala
declaration scope Test_CastileAndLeon_Oracle_Art76_Table:
  output brackets content list of Fiscal_math.ScaleBracket
```

```catala
scope Test_CastileAndLeon_Oracle_Art76_Table:
  definition brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $6,000.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $6,000.00 -- bracket_width: Present content $44,000.00 -- applicable_rate: 10.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $50,000.00 -- bracket_width: Present content $150,000.00 -- applicable_rate: 11.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Present content $100,000.00 -- applicable_rate: 13.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $300,000.00 -- bracket_width: Absent -- applicable_rate: 15% }
  ]
```

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Table_Transcription_General:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Table_Transcription_General:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 14% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $18,207.20 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $53,407.20 -- bracket_width: Absent -- applicable_rate: 21.5% }
  ]

#[test]
declaration scope Test_CastileAndLeon_Scale_Table_Transcription_Savings:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Table_Transcription_Savings:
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

Columna «Cuota íntegra» del art. 1, límite a límite, aplicando la tabla del BOE:

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_General_Column_At_12450_00:
  output holder scope Test_CastileAndLeon_Oracle_Art1_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_General_Column_At_12450_00:
  # 12.450,00 × 9,0 % = 1.120,50, la columna del BOE.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $12,450.00
  assertion scale.scale_gross_tax = $1,120.50

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Column_At_20200_00:
  output holder scope Test_CastileAndLeon_Oracle_Art1_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_General_Column_At_20200_00:
  # 1.120,50 + 7.750,00 × 12,0 % (930,00) = 2.050,50.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $20,200.00
  assertion scale.scale_gross_tax = $2,050.50

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Column_At_35200_00:
  output holder scope Test_CastileAndLeon_Oracle_Art1_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_General_Column_At_35200_00:
  # 2.050,50 + 15.000,00 × 14,0 % (2.100,00) = 4.150,50.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $4,150.50

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Column_At_53407_20:
  output holder scope Test_CastileAndLeon_Oracle_Art1_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_General_Column_At_53407_20:
  # 18.207,20 × 18,5 % = 3.368,332 → 3.368,33; 4.150,50 + 3.368,33 = 7.518,83.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $53,407.20
  assertion scale.scale_gross_tax = $7,518.83
```

Columna «Cuota íntegra» del art. 76.1.º, límite a límite:

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Column_At_6000_00:
  output holder scope Test_CastileAndLeon_Oracle_Art76_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_Savings_Column_At_6000_00:
  # 6.000,00 × 9,5 % = 570,00.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $6,000.00
  assertion scale.scale_gross_tax = $570.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Column_At_50000_00:
  output holder scope Test_CastileAndLeon_Oracle_Art76_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_Savings_Column_At_50000_00:
  # 570,00 + 44.000,00 × 10,5 % (4.620,00) = 5.190,00.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $50,000.00
  assertion scale.scale_gross_tax = $5,190.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Column_At_200000_00:
  output holder scope Test_CastileAndLeon_Oracle_Art76_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_Savings_Column_At_200000_00:
  # 5.190,00 + 150.000,00 × 11,5 % (17.250,00) = 22.440,00.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $200,000.00
  assertion scale.scale_gross_tax = $22,440.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Column_At_300000_00:
  output holder scope Test_CastileAndLeon_Oracle_Art76_Table
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_Savings_Column_At_300000_00:
  # 22.440,00 + 100.000,00 × 13,5 % (13.500,00) = 35.940,00.
  definition scale.scale_brackets equals holder.brackets
  definition scale.base_amount equals $300,000.00
  assertion scale.scale_gross_tax = $35,940.00
```

## 3. `CastileAndLeonMinimumAllocation` — art. 56.2 LIRPF: reparto del mínimo entre las dos bases

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de
la general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base, y una parte
no puede exceder su todo. El mínimo de referencia es `$5,550.00` (art. 1 bis.1.a) del Decreto
Legislativo 1/2013 y art. 57.1 LIRPF).

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_Above_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.550: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_Below_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.550: 2.000 en la general y 5.550 - 2.000 = 3.550 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_Without_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_Equals_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos párrafos dan el mismo reparto, 5.550 y 0.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,550.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.550 - 1.000 = 4.550 de resto, pero la base del ahorro solo tiene 2.000: el mínimo
  # no puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_Savings_Base_Zero_With_Remainder:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_Savings_Base_Zero_With_Remainder:
  # Resto de 3.550 sin base del ahorro donde quepa: la parte del ahorro es 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_Without_Any_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_Without_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_Without_Minimum:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Clase de entrada `negative_money`: la base liquidable general puede ser negativa (arts. 48.a y 50.3
LIRPF) y obra como base general nula a efectos del art. 56.2, con el mínimo íntegro en la del ahorro;
la parte de una base negativa que puede corresponder al mínimo es cero (ADR 003 §4.1: la parte del
mínimo se limita a la parte positiva de la base).

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_Negative_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Minimum_Split_Negative_Both_Bases:
  output result scope CastileAndLeon_scale.CastileAndLeonMinimumAllocation

scope Test_CastileAndLeon_Scale_Minimum_Split_Negative_Both_Bases:
  # Base general -1.500 y base del ahorro -800: el mínimo de 4.000 pasa íntegro al ahorro y
  # la parte que cabe en una base negativa es 0,00; con solo el recorte superior el importe
  # sería -800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 4. `CastileAndLeonGeneralScale` — art. 1 y 74.1.1.º: fronteras de los cuatro límites y tramo abierto

Con `regional_minimum_in_general_base` igual a `$5,550.00`, la minoración del art. 74.1.2.º es
siempre `escala($5,550.00) = 5.550,00 × 9,0 % = $499.50` y la cuota es `escala(base) − 499,50`.
Fronteras `$12,450.00`, `$20,200.00`, `$35,200.00` y `$53,407.20` en `u - $0.01`, `u` y `u + $0.01`;
en `u = $0` no se evalúa `u - $0.01` porque la base liquidable no puede ser negativa (arts. 50.1 y
50.2 LIRPF). Cálculo a mano de cada límite: 1.120,50; 2.050,50; 4.150,50 y 7.518,83, menos 499,50 →
**621,00**, **1.551,00**, **3.651,00** y **7.019,33**. En los tres puntos de cada frontera la cuota no
se mueve: el exceso de un céntimo en el tramo siguiente aporta 0,0012 en el 12 %, 0,0014 en el 14 %,
0,00185 en el 18,5 % y 0,00215 en el 21,5 %, todos por debajo del céntimo, y en `u - $0.01` el tramo
que se cierra aporta su producto redondeado al céntimo (929,9988 → 930,00; 2.099,9986 → 2.100,00;
3.368,33015 → 3.368,33).

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_0_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_0_01:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_0_01:
  # 0,01 × 9,0 % = 0,0009 euros: por debajo del céntimo, la cuota es 0,00.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_12450_00_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_12450_00_minus_001:
  # 12.449,99 × 9,0 % = 1.120,4991 → 1.120,50; cuota = 1.120,50 - 499,50.
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $621.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_12450_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $621.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_12450_00_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_12450_00_plus_001:
  # 0,01 × 12,0 % = 0,0012 → 0,00: la cuota no se mueve.
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $621.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_20200_00_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_20200_00_minus_001:
  # 1.120,50 + 7.749,99 × 12,0 % = 929,9988 → 930,00; 2.050,50 - 499,50.
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,551.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_20200_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,551.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_20200_00_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_20200_00_plus_001:
  # 0,01 × 14,0 % = 0,0014 → 0,00.
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,551.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_35200_00_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_35200_00_minus_001:
  # 2.050,50 + 14.999,99 × 14,0 % = 2.099,9986 → 2.100,00; 4.150,50 - 499,50.
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,651.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_35200_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,651.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_35200_00_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_35200_00_plus_001:
  # 0,01 × 18,5 % = 0,00185 → 0,00.
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,651.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_53407_20_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_53407_20_minus_001:
  # 4.150,50 + 18.207,19 × 18,5 % = 3.368,33015 → 3.368,33; 7.518,83 - 499,50.
  definition result.general_taxable_base equals $53,407.19
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,019.33

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_53407_20:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_53407_20:
  definition result.general_taxable_base equals $53,407.20
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,019.33

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_53407_20_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_53407_20_plus_001:
  # 0,01 × 21,5 % = 0,00215 → 0,00.
  definition result.general_taxable_base equals $53,407.21
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,019.33

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_60000_00_Open_Bracket:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_60000_00_Open_Bracket:
  # 7.518,83 + 6.592,80 × 21,5 % = 1.417,452 → 1.417,45; 8.936,28 - 499,50.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,436.78

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_100000_00_Open_Bracket:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_100000_00_Open_Bracket:
  # 7.518,83 + 46.592,80 × 21,5 % = 10.017,452 → 10.017,45; 17.536,28 - 499,50.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,036.78
```

El tramo cuarto es el único con amplitud en céntimos (18.207,20) y por eso el único donde el
redondeo por operación se ve dentro del tramo: 0,02 × 18,5 % = 0,0037 → 0,00; 0,20 × 18,5 % = 0,037
→ 0,04; y en el tramo quinto 0,30 × 21,5 % = 0,0645 → 0,06, que sumado a 7.518,83 da **7.518,89**
frente a los 7.518,90 que daría redondear la suma exacta (7.518,832 + 0,0645 = 7.518,8965). El módulo
delega la tabla en `Fiscal_math.ProgressiveScale`, que suma importes ya redondeados (§4 de su
contrato); el caso fija esa convención.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_General_Subcent_35200_02:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Subcent_35200_02:
  # 0,02 × 18,5 % = 0,0037 → 0,00: 4.150,50 - 499,50.
  definition result.general_taxable_base equals $35,200.02
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,651.00

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Subcent_35200_20:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Subcent_35200_20:
  # 0,20 × 18,5 % = 0,037 → 0,04; escala 4.150,54 - 499,50.
  definition result.general_taxable_base equals $35,200.20
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,651.04

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Subcent_53407_50:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Subcent_53407_50:
  # 0,30 × 21,5 % = 0,0645 → 0,06; escala 7.518,83 + 0,06 = 7.518,89 - 499,50 = 7.019,39.
  # Redondear la suma exacta daría 7.518,90 y 7.019,40: el caso discrimina los dos criterios.
  definition result.general_taxable_base equals $53,407.50
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,019.39
```

## 5. `CastileAndLeonGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base
(art. 56.2) y la cuota queda en cero; restar el mínimo total daría una cuota negativa, que el art. 74
no permite porque «la parte de la base liquidable general que exceda del importe del mínimo» es cero.
Por eso la `catala-metadata` recibe la parte ya repartida (`regional_minimum_in_general_base`) y no
solo el mínimo.

Tipos medios, con la cuota del art. 74.1 y la base liquidable general (cuatro decimales de fracción,
ADR 003 §3.e.2): 621,00 ÷ 12.450,00 = 0,049879… → **0,0499**; 1.551,00 ÷ 20.200,00 = 0,076782… →
**0,0768**; 3.651,00 ÷ 35.200,00 = 0,103721… → **0,1037**; 7.019,33 ÷ 53.407,20 = 0,131430… →
**0,1314**; 8.436,78 ÷ 60.000,00 = 0,140613… → **0,1406**.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_Equals_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_Equals_Minimum:
  # Escala(5.550) - escala(5.550) = 499,50 - 499,50 = 0,00; tipo medio 0,00 / 5.550.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_One_Cent_Below_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_One_Cent_Below_Minimum:
  # 5.549,99 × 9,0 % = 499,4991 → 499,50; la cuota es 499,50 - 499,50 = 0,00.
  definition result.general_taxable_base equals $5,549.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,549.99
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CastileAndLeon_Scale_General_Base_Below_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.550: la parte del mínimo en la base general es 2.000 (art. 56.2),
  # y escala(2.000) - escala(2.000) = 180,00 - 180,00 = 0,00. Restar el mínimo total daría
  # 180,00 - 499,50 = -319,50, que el art. 74 no consiente.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CastileAndLeon_Scale_Average_Rate_Base_0_01:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Average_Rate_Base_0_01:
  # La base no es cero, así que el cociente existe: 0,00 / 0,01 = 0,0000.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CastileAndLeon_Scale_Average_Rate_Base_12450_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Average_Rate_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $621.00
  assertion result.regional_general_average_tax_rate = Present content 0.0499

#[test]
declaration scope Test_CastileAndLeon_Scale_Average_Rate_Base_20200_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Average_Rate_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,551.00
  assertion result.regional_general_average_tax_rate = Present content 0.0768

#[test]
declaration scope Test_CastileAndLeon_Scale_Average_Rate_Base_35200_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Average_Rate_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,651.00
  assertion result.regional_general_average_tax_rate = Present content 0.1037

#[test]
declaration scope Test_CastileAndLeon_Scale_Average_Rate_Base_53407_20:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Average_Rate_Base_53407_20:
  definition result.general_taxable_base equals $53,407.20
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,019.33
  assertion result.regional_general_average_tax_rate = Present content 0.1314

#[test]
declaration scope Test_CastileAndLeon_Scale_Average_Rate_Base_60000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Average_Rate_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,436.78
  assertion result.regional_general_average_tax_rate = Present content 0.1406
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4): un tipo cero sería una afirmación
sobre el gravamen que la ley no hace. La cuota, en cambio, sí está definida y es `$0.00`.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Average_Rate_Without_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

La base general negativa (arts. 48.a y 50.3 LIRPF) deja la cuota de escala en cero, porque ningún
tramo aporta con base negativa y la parte del mínimo en esa base es cero. El tipo medio no se afirma
en este caso: el texto legal no lo regula para una base negativa y este fichero no inventa el valor
(duda del cierre).

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Negative_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Negative_General_Base:
  # Clase de entrada `negative_money`: cuota 0,00 con base -5.000,00.
  definition result.general_taxable_base equals -$5,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
```

## 6. `CastileAndLeonGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos
no tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total
se minora en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo
personal y familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como
consecuencia de tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus tres escalones: la regla
general del art. 74.1 vale salvo que concurran a la vez todas las condiciones del art. 75 (anualidades
positivas e inferiores a la base, e hijos sin derecho al mínimo por descendientes). Con base
`$40,000.00` y mínimo `$5,550.00`:

- Regla general (art. 74.1): escala(40.000) = 4.150,50 + 4.800,00 × 18,5 % (888,00) = 5.038,50;
  5.038,50 − 499,50 = **4,539.00**.
- Art. 75 con anualidades de `$10,000.00`: escala(10.000) = 900,00; escala(30.000) = 2.050,50 +
  9.800,00 × 14,0 % (1.372,00) = 3.422,50; suma 4.322,50; minoración escala(5.550 + 1.980 = 7.530) =
  677,70; cuota = 4.322,50 − 677,70 = **3,644.80**.
- Anualidades de `$39,999.99` (un céntimo por debajo de la base): escala(39.999,99) = 4.150,50 +
  4.799,99 × 18,5 % = 887,99815 → 888,00, luego 5.038,50; escala(0,01) = 0,0009 → 0,00; cuota =
  5.038,50 − 677,70 = **4,360.80**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 45,00 + 45,00 = 90,00 y la minoración es escala(2.980) = 268,20, luego
  la cuota no puede ser negativa → **$0.00**.
- Mínimo nulo: la minoración es escala(1.980,00) = 178,20 y la cuota es 4.322,50 − 178,20 =
  **4,144.30**, que es el valor con el que se fija el incremento de 1.980 euros del precepto.
- Mínimo de `$11,092.50`: la base de la minoración es 11.092,50 + 1.980,00 = 13.072,50, y
  escala(13.072,50) = 12.450,00 × 9,0 % (1.120,50) + 622,50 × 12,0 % (74,70) = 1.195,20; cuota =
  4.322,50 − 1.195,20 = **3,127.30**.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Specialty_Applies:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,644.80

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo
  # del art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,539.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,539.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,539.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Zero_Amount:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: el supuesto exige contribuyentes que
  # «satisfagan las anualidades»; la cuota es la del art. 74.1. La lectura contraria (aplicar el
  # art. 75 con 0,00 y sumar los 1.980 a la base de la minoración) daría 4.360,80.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,539.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,360.80

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Quota_Never_Negative:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo el incremento del precepto se aísla: escala(1.980,00) = 178,20.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,144.30

#[test]
declaration scope Test_CastileAndLeon_Scale_Food_Annuities_Subtraction_Base_At_Second_Threshold:
  output result scope CastileAndLeon_scale.CastileAndLeonGeneralScale

scope Test_CastileAndLeon_Scale_Food_Annuities_Subtraction_Base_At_Second_Threshold:
  # 11.092,50 + 1.980,00 = 13.072,50, dentro del tramo del 12 %: la minoración es 1.195,20.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $11,092.50
  definition result.regional_minimum_in_general_base equals $11,092.50
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,127.30
```

## 7. `CastileAndLeonSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con el mínimo del art. 57.1 y del art. 1 bis.1.a) en la base del ahorro,
`escala($5,550.00)` = 5.550,00 × 9,5 % = **$527.25** (importe exacto) y `escala($3,550.00)` =
3.550,00 × 9,5 % = **$337.25**.

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`,
más `$0.00`, `$0.01`, la base igual al mínimo y el tramo «en adelante». Cálculo a mano, con la columna
del BOE: 570,00; 5.190,00; 22.440,00; 35.940,00; en 400.000, 35.940,00 + 100.000,00 × 15 % = 50.940,00.
En `u - $0.01` el tramo que se cierra aporta su producto redondeado (569,99905 → 570,00; 4.619,99895 →
4.620,00; 17.249,99885 → 17.250,00; 13.499,99865 → 13.500,00) y en `u + $0.01` el exceso de un céntimo
aporta 0,00105, 0,00115, 0,00135 y 0,0015 euros, todos `$0.00`.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_0_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_0_01:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 euros: por debajo del céntimo, la cuota es 0,00.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Minimum_Equals_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Minimum_Equals_Base:
  definition result.savings_taxable_base equals $5,550.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_6000_00_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_6000_00_minus_001:
  # 5.999,99 × 9,5 % = 569,99905 → 570,00; cuota = 570,00 - 527,25.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_6000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_6000_00_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_6000_00_plus_001:
  # 0,01 × 10,5 % = 0,00105 → 0,00: la cuota no se mueve.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_50000_00_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_50000_00_minus_001:
  # 570,00 + 43.999,99 × 10,5 % = 4.619,99895 → 4.620,00; 5.190,00.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_50000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_50000_00_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_50000_00_plus_001:
  # 0,01 × 11,5 % = 0,00115 → 0,00.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_200000_00_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_200000_00_minus_001:
  # 5.190,00 + 149.999,99 × 11,5 % = 17.249,99885 → 17.250,00; 22.440,00.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_200000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_200000_00_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_200000_00_plus_001:
  # 0,01 × 13,5 % = 0,00135 → 0,00.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_300000_00_minus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_300000_00_minus_001:
  # 22.440,00 + 99.999,99 × 13,5 % = 13.499,99865 → 13.500,00; 35.940,00.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_300000_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_300000_00_plus_001:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_300000_00_plus_001:
  # 0,01 × 15 % = 0,0015 → 0,00.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_Base_400000_00_Open_Bracket:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_Base_400000_00_Open_Bracket:
  # 35.940,00 + 100.000,00 × 15 % (15.000,00) = 50.940,00.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Savings_With_Minimum_3550_00:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Savings_With_Minimum_3550_00:
  # Resto del mínimo en la base del ahorro (art. 56.2): escala(3.550) = 337,25;
  # 570,00 - 337,25 = 232,75.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $3,550.00
  assertion result.regional_savings_gross_tax = $232.75
```

Clase de entrada `negative_money`: con base del ahorro negativa (arts. 48.b y 50.3 LIRPF) ningún
tramo aporta y la cuota es cero; la parte del mínimo en esa base es cero.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Negative_Savings_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonSavingsScale

scope Test_CastileAndLeon_Scale_Negative_Savings_Base:
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 8. `CastileAndLeonGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y
del ahorro, respectivamente». La suma es exacta: las dos cuotas son importes de `money` ya redondeados
al céntimo por las escalas.

- Base general `$40,000.00` y base del ahorro `$10,000.00` con mínimo `$5,550.00`: el mínimo entero va
  a la general (art. 56.2), luego la cuota general es 5.038,50 − 499,50 = **4,539.00** y la del ahorro
  570,00 + 4.000,00 × 10,5 % (420,00) = **990.00**; total **5,529.00**.
- Base general `$2,000.00` y del ahorro `$10,000.00`: el mínimo se reparte 2.000 / 3.550, la cuota
  general es 180,00 − 180,00 = **0,00** y la del ahorro 990,00 − 3.550,00 × 9,5 % (337,25) =
  **652.75**; total **652.75**.
- Sin base general y `$10,000.00` de ahorro, el mínimo va íntegro al ahorro (párrafo tercero):
  990,00 − 527,25 = **462.75**.
- Base general `$30,000.00` con anualidades de `$5,000.00` y base del ahorro `$20,000.00`: del art. 75,
  escala(5.000) + escala(25.000) = 450,00 + (2.050,50 + 4.800,00 × 14,0 % = 672,00 → 2.722,50) =
  3.172,50, menos escala(7.530) = 677,70 → **2,494.80**; el ahorro es 570,00 + 14.000,00 × 10,5 %
  (1.470,00) = **2,040.00**; total **4,534.80**.
- Base general `$22,210.00` y del ahorro `$50,000.00`: cuota general = 2.050,50 + 2.010,00 × 14,0 %
  (281,40) = 2.331,90 − 499,50 = **1,832.40**; la cuota del ahorro es la del límite de 50.000,00,
  **5,190.00**; total **7,022.40**.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_General_And_Savings_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_General_And_Savings_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,539.00
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,529.00

#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_General_Base_Below_Minimum:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_General_Base_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_Without_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_With_Food_Annuities:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,494.80
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,534.80

#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_Savings_Base_At_Threshold:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_Savings_Base_At_Threshold:
  definition result.general_taxable_base equals $22,210.00
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,832.40
  assertion result.regional_savings_gross_tax = $5,190.00
  assertion result.regional_gross_tax = $7,022.40

#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_Without_Any_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_Without_Any_Base:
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
general: escala(30.000) = 2.050,50 + 9.800,00 × 14,0 % (1.372,00) = 3.422,50, menos escala(4.000,00) =
360,00 → **3,062.50**.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_Negative_General_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_CastileAndLeon_Scale_Gross_Tax_Negative_Savings_Base:
  output result scope CastileAndLeon_scale.CastileAndLeonGrossTax

scope Test_CastileAndLeon_Scale_Gross_Tax_Negative_Savings_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,062.50
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,062.50
```

## 9. Clases de entrada sobre la lista de tramos: vacía y de un solo elemento

`Fiscal_math.ProgressiveScale` es la aritmética a la que `CastileAndLeonGeneralScale` y
`CastileAndLeonSavingsScale` delegan la tabla (su contrato está en `src/core/fiscal_math.catala_en.md`
§2–3). Una lista vacía no aporta ningún tramo y una lista de un solo tramo con amplitud `Absent` es un
tipo único, que es la forma que tendría una escala autonómica de un solo tramo. Con el tramo único al
21,5 % (el tipo máximo del art. 1) y base `$12,450.00`: 12.450,00 × 21,5 % = **2,676.75** exactos.

```catala
#[test]
declaration scope Test_CastileAndLeon_Scale_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $12,450.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_CastileAndLeon_Scale_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastileAndLeon_Scale_ProgressiveScale_Single_Absent_Bracket:
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 21.5% }
  ]
  definition scale.base_amount equals $12,450.00
  assertion scale.scale_gross_tax = $2,676.75
```
