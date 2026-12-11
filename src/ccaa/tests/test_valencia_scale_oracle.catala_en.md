> Using Valencia_scale
> Using Fiscal_math

# Tests (Oracle) — W2-CV-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-CV-01` (art. 2 y 2 bis de la Ley 13/1997 de la Comunitat Valenciana y
arts. 56.2, 73, 74, 75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano
del texto fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna
ejecución del módulo (`AGENTS.md` §5.2).

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`) para el cuerpo del art. 2, el art. 2 bis y el art. 6, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 73, 74, 75 y
76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`38ab05e17613bf16f9a2cd59f55e7bbea60138c8c12605b81da2c27e8aeb9ffc`.

**La escala de 2026 es la del cuerpo del art. 2** (8,8 % a 29,35 %, redacción del art. 18 de la Ley
5/2026). La nota «Téngase en cuenta» que sigue al precepto transcribe la redacción de la disposición
transitoria 3.ª de la misma Ley, con efectos desde el 1 de enero de 2027 (8,7 % a 29,25 %), y **no**
se usa en ningún caso: transcribirla cambiaría la cuota de todos los tramos. El caso
`Test_Valencia_Oracle_Art_2_Table_Transcription` la detecta, porque fija los once tipos del cuerpo
del artículo uno a uno.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta; por eso un exceso de `$0.01` en un
  tramo al 11,7 % aporta 0,00117 € → `$0.00` y la cuota no se mueve entre `u - $0.01`, `u` y
  `u + $0.01`.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra – Euros» del BOE.
- **La cuota es la resta de dos importes de escala** (ADR 003 §3.c.2): `escala(base) −
  escala(parte de la base correspondiente al mínimo)`; los dos son ya importes legales redondeados al
  céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Tipo medio como fracción en `[0, 1]`**, redondeado una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2 / divergencia D-4), y **`Absent` cuando la base liquidable general es cero**
  (ADR 003 §3.e.4 / divergencia D-5).
- **Mínimo autonómico de referencia `$6,105.00`**: el mínimo del contribuyente del art. 2 bis.1.a)
  de la Ley 13/1997 («El mínimo del contribuyente será, con carácter general, de 6.105 euros
  anuales»). Es un `input` del llamador, de modo que los casos lo aportan junto con la parte que le
  corresponde en cada base, tal como la reparte el art. 56.2 y calcula `ValenciaMinimumAllocation`.
  Por eso `escala($6,105.00) = 6.105 × 8,8 % = $537.24` es la minoración de referencia de toda la
  escala general.
- **Art. 6**: la unidad familiar que opta por la tributación conjunta aplica «la establecida en el
  artículo Segundo de la presente Ley», es decir, esta misma tabla. No hay una segunda escala que
  transcribir ni un tramo distinto en conjunta, y por eso los casos de este fichero valen para las
  dos modalidades.

## 1. Las tablas del texto fijado

Artículo 2.1 de la Ley 13/1997, cuerpo del artículo, copiado literalmente de
`sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 12.000 | 8,8 |
| 12.000 | 1.056 | 10.000 | 11,7 |
| 22.000 | 2.226 | 10.000 | 14,6 |
| 32.000 | 3.686 | 10.000 | 17 |
| 42.000 | 5.386 | 10.000 | 19,4 |
| 52.000 | 7.326 | 10.000 | 21,9 |
| 62.000 | 9.516 | 10.000 | 24,4 |
| 72.000 | 11.956 | 28.000 | 26,1 |
| 100.000 | 19.264 | 50.000 | 27,35 |
| 150.000 | 32.939 | 50.000 | 28,35 |
| 200.000 | 47.114 | en adelante | 29,35 |

Artículo 76.1.º LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de las dos columnas «Cuota íntegra» (es la prueba aritmética de que el límite pertenece al
tramo inferior, ADR 003 §1.2.2). Art. 2: 12.000 × 8,8 % = 1.056,00; 10.000 × 11,7 % = 1.170,00 y
1.056,00 + 1.170,00 = 2.226,00; 10.000 × 14,6 % = 1.460,00 y 2.226,00 + 1.460,00 = 3.686,00;
10.000 × 17 % = 1.700,00 y 3.686,00 + 1.700,00 = 5.386,00; 10.000 × 19,4 % = 1.940,00 y
5.386,00 + 1.940,00 = 7.326,00; 10.000 × 21,9 % = 2.190,00 y 7.326,00 + 2.190,00 = 9.516,00;
10.000 × 24,4 % = 2.440,00 y 9.516,00 + 2.440,00 = 11.956,00; 28.000 × 26,1 % = 7.308,00 y
11.956,00 + 7.308,00 = 19.264,00; 50.000 × 27,35 % = 13.675,00 y 19.264,00 + 13.675,00 = 32.939,00;
50.000 × 28,35 % = 14.175,00 y 32.939,00 + 14.175,00 = 47.114,00. Las amplitudes encadenan:
0 + 12.000 = 12.000; 12.000 + 10.000 = 22.000; 22.000 + 10.000 = 32.000; 32.000 + 10.000 = 42.000;
42.000 + 10.000 = 52.000; 52.000 + 10.000 = 62.000; 62.000 + 10.000 = 72.000; 72.000 + 28.000 =
100.000; 100.000 + 50.000 = 150.000; 150.000 + 50.000 = 200.000. Art. 76.1.º: 6.000 × 9,5 % = 570;
44.000 × 10,5 % = 4.620 y 570 + 4.620 = 5.190; 150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440;
100.000 × 13,5 % = 13.500 y 22.440 + 13.500 = 35.940; las amplitudes encadenan 0 + 6.000 = 6.000,
6.000 + 44.000 = 50.000, 50.000 + 150.000 = 200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso. En particular, el 8,7 % / 29,25 %
de la nota de 2027 no aparece en ninguna fila.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Art_2_Table_Transcription:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Art_2_Table_Transcription:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 8.8% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 11.7% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $22,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 14.6% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $32,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 17% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $42,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 19.4% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $52,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 21.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $62,000.00 -- bracket_width: Present content $10,000.00 -- applicable_rate: 24.4% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $72,000.00 -- bracket_width: Present content $28,000.00 -- applicable_rate: 26.1% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $100,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 27.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $150,000.00 -- bracket_width: Present content $50,000.00 -- applicable_rate: 28.35% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $200,000.00 -- bracket_width: Absent -- applicable_rate: 29.35% }
  ]

#[test]
declaration scope Test_Valencia_Oracle_Art_76_Table_Transcription:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Art_76_Table_Transcription:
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

## 2. `ValenciaMinimumAllocation` — art. 56.2 LIRPF

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_General_Base_Above_Minimum:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_General_Base_Above_Minimum:
  # 30.000,00 > 6.105,00: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_General_Base_Below_Minimum:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_General_Base_Below_Minimum:
  # 2.000,00 < 6.105,00: 2.000,00 en la general y 6.105,00 - 2.000,00 = 4.105,00 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $4,105.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_Remainder_Fits_In_Savings_Base:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_Remainder_Fits_In_Savings_Base:
  # 3.000,00 en la general y 6.105,00 - 3.000,00 = 3.105,00 de resto, que cabe en 20.000,00 de ahorro.
  definition result.general_taxable_base equals $3,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $3,000.00
  assertion result.regional_minimum_in_savings_base = $3,105.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_Without_General_Base:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_General_Base_Equals_Minimum:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos primeros párrafos dan el mismo reparto, 6.105,00 y 0,00.
  definition result.general_taxable_base equals $6,105.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $6,105.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $6,104.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,104.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  # Frontera del párrafo primero: en 6.105,01 el mínimo ya cabe entero en la general y el resto
  # del párrafo segundo sería negativo (-0,01), luego no hay parte en la base del ahorro.
  definition result.general_taxable_base equals $6,105.01
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $6,105.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_Savings_Base_Below_Remainder:
  # 6.105,00 - 1.000,00 = 5.105,00 de resto, pero la base del ahorro solo tiene 2.000,00: el
  # mínimo no puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_Without_Any_Base:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_Without_Minimum:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_Without_Minimum:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Clase de entrada `negative_money`: la base liquidable general puede ser negativa (arts. 48.a y 50.3
LIRPF) y en el mínimo autonómico obra como base general nula, con el mínimo íntegro en la del ahorro.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_Negative_General_Base:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $6,105.00

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Split_Negative_Savings_Base:
  output result scope Valencia_scale.ValenciaMinimumAllocation

scope Test_Valencia_Oracle_Minimum_Split_Negative_Savings_Base:
  # Base general -1.500,00 (párrafo tercero del art. 56.2) y base del ahorro -800,00: el mínimo
  # de 4.000,00 pasa íntegro al ahorro y la parte que cabe en una base negativa es 0,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 3. `ValenciaGeneralScale` — art. 2.1 y 74.1.1.º: fronteras de los diez límites

Escala del art. 2.1 aplicada a la base liquidable general, con el mínimo de `$6,105.00`, cuya parte en
la base general es la propia base cuando esta no lo alcanza. La minoración del número 2.º es
`escala($6,105.00) = 6.105 × 8,8 % = $537.24`.

Umbrales `$12,000.00`, `$22,000.00`, `$32,000.00`, `$42,000.00`, `$52,000.00`, `$62,000.00`,
`$72,000.00`, `$100,000.00`, `$150,000.00` y `$200,000.00`; cada uno en `u - $0.01`, `u` y
`u + $0.01`, más las bases `$0.00` y `$0.01` y cuatro bases interiores. Cálculo a mano:

- `u = $12,000.00`: escala = 12.000,00 × 8,8 % = 1.056,00 (columna del BOE); cuota = 1.056,00 −
  537,24 = **518,76**. En 11.999,99 el producto es 1.055,99912 → 1.056,00; en 12.000,01 el exceso del
  segundo tramo es 0,01 × 11,7 % = 0,00117 € → 0,00. La cuota es la misma en los tres puntos.
- `u = $22,000.00`: escala = 2.226,00 (columna del BOE); cuota = 2.226,00 − 537,24 = **1.688,76**.
  En 21.999,99: 9.999,99 × 11,7 % = 1.169,99883 → 1.170,00 y 1.056,00 + 1.170,00 = 2.226,00. En
  22.000,01: 2.226,00 + 0,01 × 14,6 % = 0,00146 € → 2.226,00.
- `u = $32,000.00`: escala = 3.686,00; cuota = 3.686,00 − 537,24 = **3.148,76**. En 31.999,99:
  9.999,99 × 14,6 % = 1.459,99854 → 1.460,00 y la suma es 3.686,00. En 32.000,01:
  3.686,00 + 0,01 × 17 % = 0,0017 € → 3.686,00.
- `u = $42,000.00`: escala = 5.386,00; cuota = 5.386,00 − 537,24 = **4.848,76**. En 41.999,99:
  9.999,99 × 17 % = 1.699,9983 → 1.700,00 y la suma es 5.386,00. En 42.000,01:
  5.386,00 + 0,01 × 19,4 % = 0,00194 € → 5.386,00.
- `u = $52,000.00`: escala = 7.326,00; cuota = 7.326,00 − 537,24 = **6.788,76**. En 51.999,99:
  9.999,99 × 19,4 % = 1.939,99806 → 1.940,00 y la suma es 7.326,00. En 52.000,01:
  7.326,00 + 0,01 × 21,9 % = 0,00219 € → 7.326,00.
- `u = $62,000.00`: escala = 9.516,00; cuota = 9.516,00 − 537,24 = **8.978,76**. En 61.999,99:
  9.999,99 × 21,9 % = 2.189,99781 → 2.190,00 y la suma es 9.516,00. En 62.000,01:
  9.516,00 + 0,01 × 24,4 % = 0,00244 € → 9.516,00.
- `u = $72,000.00`: escala = 11.956,00; cuota = 11.956,00 − 537,24 = **11.418,76**. En 71.999,99:
  9.999,99 × 24,4 % = 2.439,99756 → 2.440,00 y la suma es 11.956,00. En 72.000,01:
  11.956,00 + 0,01 × 26,1 % = 0,00261 € → 11.956,00.
- `u = $100,000.00`: escala = 19.264,00; cuota = 19.264,00 − 537,24 = **18.726,76**. En 99.999,99:
  27.999,99 × 26,1 % = 7.307,99739 → 7.308,00 y la suma es 19.264,00. En 100.000,01:
  19.264,00 + 0,01 × 27,35 % = 0,002735 € → 19.264,00.
- `u = $150,000.00`: escala = 32.939,00; cuota = 32.939,00 − 537,24 = **32.401,76**. En 149.999,99:
  49.999,99 × 27,35 % = 13.674,997265 → 13.675,00 y la suma es 32.939,00. En 150.000,01:
  32.939,00 + 0,01 × 28,35 % = 0,002835 € → 32.939,00.
- `u = $200,000.00`: escala = 47.114,00; cuota = 47.114,00 − 537,24 = **46.576,76**. En 199.999,99:
  49.999,99 × 28,35 % = 14.174,997165 → 14.175,00 y la suma es 47.114,00. En 200.000,01:
  47.114,00 + 0,01 × 29,35 % = 0,002935 € → 47.114,00.

Bases interiores: 15.000,00 → 1.056,00 + 3.000 × 11,7 % (351,00) = 1.407,00 y cuota 1.407,00 −
537,24 = **869,76**; 77.777,77 → 11.956,00 + 5.777,77 × 26,1 % = 1.507,99797 → 1.508,00, escala
13.464,00 y cuota **12.926,76**; 123.456,78 → 19.264,00 + 23.456,78 × 27,35 % = 6.415,42933 →
6.415,43, escala 25.679,43 y cuota **25.142,19**; 500.000,00 → 47.114,00 + 300.000 × 29,35 % =
88.050,00, escala 135.164,00 y cuota **134.626,76**.

```catala
#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_0_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_0_00:
  # Sin base general las dos escalas dan 0,00: la cuota es 0,00 - 0,00.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_0_01:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_0_01:
  # 0,01 × 8,8 % = 0,00088 € → las dos escalas dan $0.00: no hay cuota por debajo del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_12000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_12000_00_minus_001:
  definition result.general_taxable_base equals $11,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $518.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_12000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_12000_00:
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $518.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_12000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_12000_00_plus_001:
  definition result.general_taxable_base equals $12,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $518.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_22000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_22000_00_minus_001:
  definition result.general_taxable_base equals $21,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,688.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_22000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_22000_00:
  definition result.general_taxable_base equals $22,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,688.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_22000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_22000_00_plus_001:
  definition result.general_taxable_base equals $22,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,688.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_32000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_32000_00_minus_001:
  definition result.general_taxable_base equals $31,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,148.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_32000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_32000_00:
  definition result.general_taxable_base equals $32,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,148.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_32000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_32000_00_plus_001:
  definition result.general_taxable_base equals $32,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,148.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_42000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_42000_00_minus_001:
  definition result.general_taxable_base equals $41,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,848.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_42000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_42000_00:
  definition result.general_taxable_base equals $42,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,848.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_42000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_42000_00_plus_001:
  definition result.general_taxable_base equals $42,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,848.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_52000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_52000_00_minus_001:
  definition result.general_taxable_base equals $51,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,788.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_52000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_52000_00:
  definition result.general_taxable_base equals $52,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,788.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_52000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_52000_00_plus_001:
  definition result.general_taxable_base equals $52,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $6,788.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_62000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_62000_00_minus_001:
  definition result.general_taxable_base equals $61,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,978.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_62000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_62000_00:
  definition result.general_taxable_base equals $62,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,978.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_62000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_62000_00_plus_001:
  definition result.general_taxable_base equals $62,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,978.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_72000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_72000_00_minus_001:
  definition result.general_taxable_base equals $71,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,418.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_72000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_72000_00:
  definition result.general_taxable_base equals $72,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,418.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_72000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_72000_00_plus_001:
  definition result.general_taxable_base equals $72,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $11,418.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_100000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_100000_00_minus_001:
  definition result.general_taxable_base equals $99,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,726.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_100000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_100000_00:
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,726.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_100000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_100000_00_plus_001:
  definition result.general_taxable_base equals $100,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,726.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_150000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_150000_00_minus_001:
  definition result.general_taxable_base equals $149,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $32,401.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_150000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_150000_00:
  definition result.general_taxable_base equals $150,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $32,401.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_150000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_150000_00_plus_001:
  definition result.general_taxable_base equals $150,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $32,401.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_200000_00_minus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_200000_00_minus_001:
  definition result.general_taxable_base equals $199,999.99
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $46,576.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_200000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_200000_00:
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $46,576.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_200000_00_plus_001:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_200000_00_plus_001:
  definition result.general_taxable_base equals $200,000.01
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $46,576.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_15000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_15000_00:
  # 1.056,00 + 3.000 × 11,7 % (351,00) = 1.407,00; 1.407,00 - 537,24 = 869,76.
  definition result.general_taxable_base equals $15,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $869.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_77777_77:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_77777_77:
  # 11.956,00 + 5.777,77 × 26,1 % = 1.507,99797 → 1.508,00; 13.464,00 - 537,24 = 12.926,76.
  definition result.general_taxable_base equals $77,777.77
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $12,926.76

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_123456_78:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_123456_78:
  # 19.264,00 + 23.456,78 × 27,35 % = 6.415,42933 → 6.415,43; 25.679,43 - 537,24 = 25.142,19.
  definition result.general_taxable_base equals $123,456.78
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $25,142.19

#[test]
declaration scope Test_Valencia_Oracle_General_Scale_Base_500000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_General_Scale_Base_500000_00:
  # Tramo «en adelante»: 47.114,00 + 300.000 × 29,35 % (88.050,00) = 135.164,00; 135.164,00 - 537,24 = 134.626,76.
  definition result.general_taxable_base equals $500,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $134,626.76
```

## 4. `ValenciaGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: el tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; tomar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero. La cuota general
no se acota en `$0` por ninguna cláusula (esa cláusula solo aparece en el art. 75), de modo que el
resultado es la resta exacta de dos importes de escala.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Minimum_Scale_General_Base_Equals_Minimum:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Minimum_Scale_General_Base_Equals_Minimum:
  # Escala(6.105,00) - escala(6.105,00) = 537,24 - 537,24 = 0,00; el tipo medio es 0,00 / 6.105,00.
  definition result.general_taxable_base equals $6,105.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Valencia_Oracle_Minimum_Scale_General_Base_Below_Minimum:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Minimum_Scale_General_Base_Below_Minimum:
  # Base 2.000,00 con mínimo de 6.105,00: la parte del mínimo en la base general es 2.000,00
  # (art. 56.2) y escala(2.000,00) - escala(2.000,00) = 176,00 - 176,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4). Con base negativa el cociente existe
aritméticamente pero no es un tipo de gravamen, y el módulo estatal del mismo esquema
(`State_gross_tax.StateGeneralScale.general_average_tax_rate`, art. 63.2 LIRPF) devuelve `Absent`
también ahí; la nota de la spec congelada dice que este *scope* es «el mismo esquema de
`State_gross_tax`».

```catala
#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Without_General_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Negative_General_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Negative_General_Base:
  # Clase de entrada `negative_money`: base general negativa (arts. 48.a y 50.3 LIRPF), ninguna
  # escala aporta importe y la cuota es 0,00; el tipo medio no existe.
  definition result.general_taxable_base equals -$5,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

Tipo medio del art. 74.2 —«el derivado de multiplicar por 100 el cociente resultante de dividir la
cuota […] por la base liquidable general», expresado con dos decimales—, devuelto como fracción en
`[0, 1]` con cuatro decimales (ADR 003 §3.e.2): 518,76 / 12.000,00 = 0,043230 → **0,0432**;
1.688,76 / 22.000,00 = 0,0767618 → **0,0768**; 3.148,76 / 32.000,00 = 0,09839875 → **0,0984**;
4.848,76 / 42.000,00 = 0,1154466 → **0,1154**; 6.788,76 / 52.000,00 = 0,1305531 → **0,1306**;
8.978,76 / 62.000,00 = 0,1448187 → **0,1448**; 11.418,76 / 72.000,00 = 0,1585938 → **0,1586**;
18.726,76 / 100.000,00 = 0,1872676 → **0,1873**; 32.401,76 / 150.000,00 = 0,2160117 → **0,2160**;
46.576,76 / 200.000,00 = 0,2328838 → **0,2329**; 869,76 / 15.000,00 = 0,057984 → **0,0580**;
12.926,76 / 77.777,77 = 0,1662012 → **0,1662**; 25.142,19 / 123.456,78 = 0,2036502 → **0,2037**;
134.626,76 / 500.000,00 = 0,2692535 → **0,2693**.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_12000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_12000_00:
  definition result.general_taxable_base equals $12,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0432

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_22000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_22000_00:
  definition result.general_taxable_base equals $22,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0768

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_32000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_32000_00:
  definition result.general_taxable_base equals $32,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0984

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_42000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_42000_00:
  definition result.general_taxable_base equals $42,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1154

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_52000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_52000_00:
  definition result.general_taxable_base equals $52,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1306

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_62000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_62000_00:
  definition result.general_taxable_base equals $62,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1448

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_72000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_72000_00:
  definition result.general_taxable_base equals $72,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1586

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_100000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_100000_00:
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1873

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_150000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_150000_00:
  definition result.general_taxable_base equals $150,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2160

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_200000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_200000_00:
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2329

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_500000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_500000_00:
  definition result.general_taxable_base equals $500,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2693

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_15000_00:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_15000_00:
  definition result.general_taxable_base equals $15,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0580

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_77777_77:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_77777_77:
  definition result.general_taxable_base equals $77,777.77
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1662

#[test]
declaration scope Test_Valencia_Oracle_Average_Rate_Base_123456_78:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Average_Rate_Base_123456_78:
  definition result.general_taxable_base equals $123,456.78
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2037
```

## 5. `ValenciaGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos
no tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total se
minora en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo
personal y familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como
consecuencia de tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus tres escalones: la regla
general del art. 74.1 es la que vale salvo que concurran a la vez las tres condiciones del art. 75
(anualidades positivas, anualidades inferiores a la base e hijos sin derecho al mínimo por
descendientes). Con el mínimo de `$6,105.00` la minoración es `escala(6.105 + 1.980 = 8.085,00) =
8.085 × 8,8 % = $711.48`; con mínimo nulo es `escala($1,980.00) = 1.980 × 8,8 % = $174.24`. El
incremento de 1.980 euros no es un dato del llamador: es la cifra del propio art. 75.

- Anualidades de `$10,000.00` sobre base `$40,000.00`: escala(10.000) = 10.000 × 8,8 % = 880,00;
  escala(30.000) = 1.056,00 + 10.000 × 11,7 % (1.170,00) + 8.000 × 14,6 % (1.168,00) = 3.394,00; la
  suma es 880,00 + 3.394,00 = 4.274,00 y la minoración 711,48, luego la cuota es **3.562,52**. El
  tipo medio es 3.562,52 / 40.000,00 = 0,089063 → **0,0891**.
- Sin la especialidad (hijos con derecho al mínimo por descendientes, anualidades iguales o superiores
  a la base, o anualidades no positivas) la cuota es la del art. 74.1: escala(40.000,00) = 3.686,00 +
  8.000 × 17 % (1.360,00) = 5.046,00; menos 537,24 → **4.508,76**, con tipo medio 0,112719 →
  **0,1127**.
- Anualidades de `$39,999.99`: escala(39.999,99) = 3.686,00 + 7.999,99 × 17 % = 1.359,9983 →
  1.360,00, luego 5.046,00; escala(0,01) = 0,00; 5.046,00 − 711,48 → **4.334,52**, tipo medio
  0,108363 → **0,1084**.
- Tope en la base: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 44,00 + 44,00 = 88,00 y la minoración es escala(1.000,00) = 88,00 (la
  parte del mínimo incrementado no puede exceder de la propia base), luego **$0.00**.
- Suelo en cero: base `$40,000.00` con mínimo de `$39,000.00` y anualidades `$10,000.00`; la minoración
  es escala(min(41.000, 40.000) = 40.000,00) = 5.046,00 y la cuota 4.274,00 − 5.046,00 = −772,00, que
  el precepto prohíbe: **$0.00**, con tipo medio 0,0.
- Umbral `$1,980.00` aislado: con mínimo nulo la minoración es escala(1.980,00) = 174,24 y la cuota
  4.274,00 − 174,24 → **4.099,76**, tipo medio 0,102494 → **0,1025**.
- Base `$150,000.00` con mínimo de `$30,000.00` y anualidades de `$50,000.00`: escala(50.000) =
  5.386,00 + 8.000 × 19,4 % (1.552,00) = 6.938,00; escala(100.000) = 19.264,00; suma 26.202,00; la
  minoración es escala(31.980,00) = 1.056,00 + 1.170,00 + 9.980 × 14,6 % (1.457,08) = 3.683,08; cuota
  **22.518,92**, tipo medio 0,150126 → **0,1501**.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Specialty_Applies:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,562.52

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Average_Rate:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Average_Rate:
  # El art. 74.2 divide «la cuota obtenida por la aplicación de lo previsto en el apartado
  # anterior», es decir, la cuota ya con la especialidad del art. 75: 3.562,52 / 40.000,00.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0891

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo
  # del art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,508.76

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,508.76

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,508.76

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,334.52

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Zero_Amount:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,508.76

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Negative_Amount:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Negative_Amount:
  # Clase de entrada `negative_money`: un importe negativo no es una anualidad del art. 7.k), así
  # que el art. 75 no entra y vale la regla general del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $6,105.00
  definition result.regional_minimum_in_general_base equals $6,105.00
  definition result.food_annuities_to_children equals -$1,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,508.76

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Minimum_Increment_Capped_At_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Minimum_Increment_Capped_At_Base:
  # La parte del mínimo incrementado en 1.980,00 no puede exceder de la base: 88,00 - 88,00 = 0,00.
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Quota_Never_Negative:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Quota_Never_Negative:
  # «sin que pueda resultar negativa como consecuencia de tal minoración»: 4.274,00 - 5.046,00.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $39,000.00
  definition result.regional_minimum_in_general_base equals $39,000.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo autonómico la minoración del art. 75 es escala(1.980,00) = 174,24, el valor
  # exacto del incremento que el precepto añade a la parte del mínimo en la base general.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,099.76
  assertion result.regional_general_average_tax_rate = Present content 0.1025

#[test]
declaration scope Test_Valencia_Oracle_Food_Annuities_Large_Base:
  output result scope Valencia_scale.ValenciaGeneralScale

scope Test_Valencia_Oracle_Food_Annuities_Large_Base:
  # 6.938,00 + 19.264,00 = 26.202,00; minoración escala(31.980,00) = 3.683,08; cuota 22.518,92.
  definition result.general_taxable_base equals $150,000.00
  definition result.regional_personal_and_family_allowance equals $30,000.00
  definition result.regional_minimum_in_general_base equals $30,000.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,518.92
  assertion result.regional_general_average_tax_rate = Present content 0.1501
```

## 6. `ValenciaSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

La Ley 13/1997 no aprueba escala autonómica para la base liquidable del ahorro: el art. 76.1.º LIRPF
manda aplicar la escala estatal y el número 2.º minora la cuantía en la escala aplicada «a la parte de
la base liquidable del ahorro correspondiente al mínimo personal y familiar».

Los casos de esta sección aportan un mínimo en la base del ahorro de `$5,500.00`, que es un reparto
válido del mínimo total del art. 2 bis (`$6,105.00`) por el art. 56.2: el mínimo es un dato del
llamador y cualquier importe no negativo que no exceda del mínimo total está en su dominio. Con ese
mínimo la minoración es `escala($5,500.00) = 5.500 × 9,5 % = $522.50`, que no depende de la base y deja
ver el movimiento de la cuota en los umbrales.

Umbrales `$6,000.00` (con `$5,999.99` como `u - $0.01`), `$50,000.00`, `$200,000.00` y `$300,000.00` en
`u - $0.01`, `u` y `u + $0.01`, más `$0.00`, `$0.01` y el tramo «En adelante». Cálculo a mano con la
columna del BOE: 570,00 − 522,50 = **47,50**; 5.190,00 − 522,50 = **4.667,50**; 22.440,00 − 522,50 =
**21.917,50**; 35.940,00 − 522,50 = **35.417,50**. En 400.000,00: 35.940,00 + 100.000 × 15 % =
50.940,00 − 522,50 = **50.417,50**. En `u - $0.01` el último tramo abierto aporta 0,01 × tipo = 0,00105
€ / 0,00115 € / 0,00135 € / 0,0015 € → `$0.00`, y en `u + $0.01` el exceso del tramo siguiente aporta
0,00105 € / 0,00115 € / 0,00135 € → `$0.00`, de modo que la cuota no se mueve alrededor del límite.
Base `$8,000.00`: 570,00 + 2.000 × 10,5 % (210,00) = 780,00 − 522,50 = **257,50**.

El caso `Test_Valencia_Oracle_Savings_Scale_Half_Cent_Rounds_Away_From_Zero` fija el redondeo de
`money` con la base `$6,105.00`: el segundo tramo aporta 105 × 10,5 % = 11,025 €, que redondea a
`$11.03` (alejándose de cero, `src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d), de modo que la
escala es 570,00 + 11,03 = 581,03 y la cuota 581,03 − 522,50 = **58,53**. Truncado daría 58,52.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_0_00:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_0_01:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 € → $0.00 en las dos escalas.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_6000_00_minus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_6000_00_minus_001:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $47.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_6000_00:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $47.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_6000_00_plus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_6000_00_plus_001:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $47.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_50000_00_minus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_50000_00_minus_001:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $4,667.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_50000_00:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $4,667.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_50000_00_plus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_50000_00_plus_001:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $4,667.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_200000_00_minus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_200000_00_minus_001:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $21,917.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_200000_00:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $21,917.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_200000_00_plus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_200000_00_plus_001:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $21,917.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_300000_00_minus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_300000_00_minus_001:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $35,417.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_300000_00:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $35,417.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_300000_00_plus_001:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_300000_00_plus_001:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $35,417.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_8000_00:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_8000_00:
  # 570,00 + 2.000 × 10,5 % (210,00) = 780,00; 780,00 - 522,50 = 257,50.
  definition result.savings_taxable_base equals $8,000.00
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $257.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Base_400000_00:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Base_400000_00:
  # Tramo «En adelante»: 35.940,00 + 100.000 × 15 % (15.000,00) = 50.940,00 - 522,50 = 50.417,50.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $50,417.50

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Half_Cent_Rounds_Away_From_Zero:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Half_Cent_Rounds_Away_From_Zero:
  # 105 × 10,5 % = 11,025 € → 11,03 (redondeo alejándose de cero); escala 581,03 - 522,50 = 58,53.
  definition result.savings_taxable_base equals $6,105.00
  definition result.regional_minimum_in_savings_base equals $5,500.00
  assertion result.regional_savings_gross_tax = $58.53

#[test]
declaration scope Test_Valencia_Oracle_Savings_Scale_Negative_Base:
  output result scope Valencia_scale.ValenciaSavingsScale

scope Test_Valencia_Oracle_Savings_Scale_Negative_Base:
  # Clase de entrada `negative_money`: base del ahorro negativa (arts. 48.a y 50.3 LIRPF),
  # ninguna escala aporta importe y la cuota es 0,00 - 0,00.
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 7. `ValenciaGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de
aplicar los tipos de gravamen, a los que se refieren los artículos 74 y 76 de esta Ley, a la base
liquidable general y del ahorro, respectivamente». El *scope* recibe las dos cuotas ya calculadas y
las devuelve junto con su suma; el precepto no autoriza ninguna minoración ni ningún recorte de signo
en este paso.

```catala
#[test]
declaration scope Test_Valencia_Oracle_Gross_Tax_General_And_Savings:
  output result scope Valencia_scale.ValenciaGrossTax

scope Test_Valencia_Oracle_Gross_Tax_General_And_Savings:
  # 4.848,76 (cuota general de 42.000,00) + 47,50 (cuota del ahorro de 6.000,00) = 4.896,26.
  definition result.general_base_regional_gross_tax equals $4,848.76
  definition result.savings_base_regional_gross_tax equals $47.50
  assertion result.regional_general_gross_tax = $4,848.76
  assertion result.regional_savings_gross_tax = $47.50
  assertion result.regional_gross_tax = $4,896.26

#[test]
declaration scope Test_Valencia_Oracle_Gross_Tax_Without_Any_Quota:
  output result scope Valencia_scale.ValenciaGrossTax

scope Test_Valencia_Oracle_Gross_Tax_Without_Any_Quota:
  definition result.general_base_regional_gross_tax equals $0.00
  definition result.savings_base_regional_gross_tax equals $0.00
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Valencia_Oracle_Gross_Tax_Large_Amounts:
  output result scope Valencia_scale.ValenciaGrossTax

scope Test_Valencia_Oracle_Gross_Tax_Large_Amounts:
  # 134.626,76 (cuota general de 500.000,00) + 50.417,50 (cuota del ahorro de 400.000,00).
  definition result.general_base_regional_gross_tax equals $134,626.76
  definition result.savings_base_regional_gross_tax equals $50,417.50
  assertion result.regional_general_gross_tax = $134,626.76
  assertion result.regional_savings_gross_tax = $50,417.50
  assertion result.regional_gross_tax = $185,044.26

#[test]
declaration scope Test_Valencia_Oracle_Gross_Tax_Negative_General_Quota:
  output result scope Valencia_scale.ValenciaGrossTax

scope Test_Valencia_Oracle_Gross_Tax_Negative_General_Quota:
  # Clase de entrada `negative_money`: el art. 73 es una suma y no acota en $0; un importe
  # negativo de entrada se conserva en el resultado (-100,00 + 95,00 = -5,00).
  definition result.general_base_regional_gross_tax equals -$100.00
  definition result.savings_base_regional_gross_tax equals $95.00
  assertion result.regional_general_gross_tax = -$100.00
  assertion result.regional_savings_gross_tax = $95.00
  assertion result.regional_gross_tax = -$5.00
```

## 8. La aritmética delegada: `Fiscal_math.ProgressiveScale`

Las dos escalas de este módulo delegan la tabla en `Fiscal_math.ProgressiveScale` (su contrato está en
`src/core/fiscal_math.catala_en.md` §2–3). Una lista vacía no aporta ningún tramo, una lista de un solo
tramo con amplitud `Absent` es un tipo único —la forma que tendría una escala autonómica de un solo
tramo— y la de un solo tramo con amplitud `Present` se recorta a su amplitud.

```catala
#[test]
declaration scope Test_Valencia_Oracle_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Valencia_Oracle_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $32,000.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Valencia_Oracle_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Valencia_Oracle_ProgressiveScale_Single_Absent_Bracket:
  # Un solo tramo desde $0.00 sin techo: 29,35 % de 32.000,00 = 9.392,00.
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 29.35% }
  ]
  definition scale.base_amount equals $32,000.00
  assertion scale.scale_gross_tax = $9,392.00

#[test]
declaration scope Test_Valencia_Oracle_ProgressiveScale_Single_Bounded_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Valencia_Oracle_ProgressiveScale_Single_Bounded_Bracket:
  # Un solo tramo de 12.000,00 al 8,8 % sobre una base de 32.000,00: 12.000 × 8,8 % = 1.056,00.
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,000.00 -- applicable_rate: 8.8% }
  ]
  definition scale.base_amount equals $32,000.00
  assertion scale.scale_gross_tax = $1,056.00
```
