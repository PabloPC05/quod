> Using Extremadura_scale
> Using Fiscal_math

# Tests (Oracle) — W2-EX-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-EX-01` (art. 1 del texto refundido de Extremadura y arts. 56.2, 73, 74,
75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto fijado, con la
aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2).

Texto fijado: `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (BOE-A-2018-8159, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`) para el art. 1, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 73, 74, 75 y
76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/extremadura.json`, con huella
`0bd1d903a9ad76f158e284f91cb2e296a9036a05342af43b902e93c7fe5111ae`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta.
- **La columna «Cuota íntegra» del BOE no se usa como dato** (ADR 007 §5): manda el cálculo por tramos
  de `Fiscal_math.ProgressiveScale`. En esta escala el primer tramo produce una fracción de céntimo
  (12.450,00 × 7,75 % = 964,875 → 964,88) y el segundo también (7.750,00 × 9,75 % = 755,625 →
  755,63), de modo que desde 20.200,00 la suma de tramos vale un céntimo más que la columna publicada
  (1.720,51 frente a 1.720,50). El detalle y la tabla de control están en el §8.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2): en `u` la base del tramo
  inferior se grava íntegra y el tramo siguiente empieza en `u`.
- **La cuota es la resta de dos importes de escala** (ADR 003 §3.c.2): `escala(base) −
  escala(parte de la base correspondiente al mínimo)`; las dos son importes legales ya redondeados al
  céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Tipo medio como fracción en `[0, 1]`**, redondeado una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2 / divergencia D-4, arts. 74.2 y 76.2 LIRPF), y **`Absent` cuando la base liquidable
  general es cero** (ADR 003 §3.e.4 / divergencia D-5).
- **Mínimo personal y familiar**: Extremadura no ha aprobado ningún mínimo autonómico, de modo que
  `regional_personal_and_family_allowance` es el mínimo estatal de `Minimo_personal` (W1-11). Es un
  `input` del llamador y los casos lo aportan junto con su parte en cada base según el art. 56.2.

## 1. Las tablas del texto fijado

Artículo 1 del texto refundido de Extremadura, en la redacción de la disposición final 2.1 de la Ley
2/2026, de 3 de agosto, con efectos desde el 1 de enero de 2026 (disposición final 7), copiado
literalmente de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md`:

| Base liquidable Hasta – Euros | Cuota íntegra – Euros | Resto base liquidable – Euros | Tipo de gravamen – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.450,00 | 7,75 |
| 12.450,00 | 964,88 | 7.750,00 | 9,75 |
| 20.200,00 | 1.720,50 | 4.000,00 | 16,00 |
| 24.200,00 | 2.360,50 | 11.000,00 | 17,50 |
| 35.200,00 | 4.285,50 | 24.800,00 | 21,00 |
| 60.000,00 | 9.493,50 | 20.200,00 | 23,50 |
| 80.200,00 | 14.240,50 | 19.000,00 | 24,00 |
| 99.200,00 | 18.800,50 | 21.000,00 | 24,50 |
| 120.200,00 | 23.945,50 | en adelante | 25,00 |

Artículo 76.1.º LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de la columna «Cuota íntegra» (prueba aritmética de que el límite pertenece al tramo
inferior, ADR 003 §1.2). Extremadura: 12.450,00 × 7,75 % = 964,875 → 964,88; 7.750,00 × 9,75 % =
755,625 y 964,875 + 755,625 = 1.720,50; 4.000,00 × 16,00 % = 640,00 y 1.720,50 + 640,00 = 2.360,50;
11.000,00 × 17,50 % = 1.925,00 y 2.360,50 + 1.925,00 = 4.285,50; 24.800,00 × 21,00 % = 5.208,00 y
4.285,50 + 5.208,00 = 9.493,50; 20.200,00 × 23,50 % = 4.747,00 y 9.493,50 + 4.747,00 = 14.240,50;
19.000,00 × 24,00 % = 4.560,00 y 14.240,50 + 4.560,00 = 18.800,50; 21.000,00 × 24,50 % = 5.145,00 y
18.800,50 + 5.145,00 = 23.945,50. Las amplitudes encadenan: 0 + 12.450,00 = 12.450,00; 12.450,00 +
7.750,00 = 20.200,00; 20.200,00 + 4.000,00 = 24.200,00; 24.200,00 + 11.000,00 = 35.200,00; 35.200,00
+ 24.800,00 = 60.000,00; 60.000,00 + 20.200,00 = 80.200,00; 80.200,00 + 19.000,00 = 99.200,00;
99.200,00 + 21.000,00 = 120.200,00. Ahorro: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620 y 570 +
4.620 = 5.190; 150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440; 100.000 × 13,5 % = 13.500 y
22.440 + 13.500 = 35.940; las amplitudes encadenan 0 + 6.000 = 6.000, 6.000 + 44.000 = 50.000,
50.000 + 150.000 = 200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso.

```catala
#[test]
declaration scope Test_Extremadura_Art_1_Table_Transcription:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Art_1_Table_Transcription:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 7.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 9.75% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $4,000.00 -- applicable_rate: 16% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $24,200.00 -- bracket_width: Present content $11,000.00 -- applicable_rate: 17.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 21% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Present content $20,200.00 -- applicable_rate: 23.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $80,200.00 -- bracket_width: Present content $19,000.00 -- applicable_rate: 24% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $99,200.00 -- bracket_width: Present content $21,000.00 -- applicable_rate: 24.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,200.00 -- bracket_width: Absent -- applicable_rate: 25% }
  ]

#[test]
declaration scope Test_Extremadura_Art_76_Table_Transcription:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Art_76_Table_Transcription:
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

## 2. `ExtremaduraMinimumAllocation` — art. 56.2 LIRPF

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base.

```catala
#[test]
declaration scope Test_Extremadura_Minimum_Split_General_Base_Above_Minimum:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.790: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $5,790.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Extremadura_Minimum_Split_General_Base_Below_Minimum:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.790: 2.000 en la general y 5.790 - 2.000 = 3.790 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,790.00

#[test]
declaration scope Test_Extremadura_Minimum_Split_Without_General_Base:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,790.00

#[test]
declaration scope Test_Extremadura_Minimum_Split_General_Base_Equals_Minimum:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos párrafos dan el mismo reparto, 5.790 y 0.
  definition result.general_taxable_base equals $5,790.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $5,790.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Extremadura_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,790.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,789.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $5,789.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Extremadura_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.790 - 1.000 = 4.790 de resto, pero la base del ahorro solo tiene 2.000: el mínimo
  # no puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Extremadura_Minimum_Split_Without_Any_Base:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Extremadura_Minimum_Split_Without_Minimum:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_Without_Minimum:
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
declaration scope Test_Extremadura_Minimum_Split_Negative_General_Base:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,790.00

#[test]
declaration scope Test_Extremadura_Minimum_Split_Negative_Savings_Base:
  output result scope Extremadura_scale.ExtremaduraMinimumAllocation

scope Test_Extremadura_Minimum_Split_Negative_Savings_Base:
  # Base general -1.500,00 (párrafo tercero del art. 56.2) y base del ahorro -800,00: el
  # mínimo de 4.000,00 pasa íntegro al ahorro y la parte que cabe en una base negativa es
  # 0,00; con solo el recorte superior el importe sería -800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 3. `ExtremaduraGeneralScale` — art. 1 y 74.1: fronteras de los ocho límites

Escala del art. 1 aplicada a la base liquidable general, con mínimo nulo para aislar la escala (la
minoración del art. 74.1.2.º es `escala(0) = $0.00`). Los nueve umbrales son `$0.00`, `$12,450.00`,
`$20,200.00`, `$24,200.00`, `$35,200.00`, `$60,000.00`, `$80,200.00`, `$99,200.00` y `$120,200.00`;
cada uno en `u - $0.01`, `u` y `u + $0.01`, más la base `$0.00` y `$0.01`.

Cálculo a mano, tramo a tramo con el redondeo por producto de `Fiscal_math.ProgressiveScale`:

- `u = $12,450.00`: 12.450,00 × 7,75 % = 964,875 → **964,88**. En 12.449,99 el producto es
  964,874225 → **964,87**; en 12.450,01 el exceso del segundo tramo es 0,01 × 9,75 % = 0,000975 € →
  0,00, luego **964,88**.
- `u = $20,200.00`: 964,88 + 7.750,00 × 9,75 % (755,625 → 755,63) = **1.720,51**. En 20.199,99:
  7.749,99 × 9,75 % = 755,624025 → 755,62, suma **1.720,50**. En 20.200,01: 1.720,51 + 0,01 × 16 % =
  0,0016 € → **1.720,51**.
- `u = $24,200.00`: 1.720,51 + 4.000,00 × 16 % = 1.720,51 + 640,00 = **2.360,51**. En 24.199,99:
  3.999,99 × 16 % = 639,9984 → 640,00, suma **2.360,51**. En 24.200,01: 2.360,51 + 0,01 × 17,5 % =
  0,00175 € → **2.360,51**.
- `u = $35,200.00`: 2.360,51 + 11.000,00 × 17,5 % = 2.360,51 + 1.925,00 = **4.285,51**. En 35.199,99:
  10.999,99 × 17,5 % = 1.924,99825 → 1.925,00, suma **4.285,51**. En 35.200,01: 4.285,51 + 0,01 ×
  21 % = 0,0021 € → **4.285,51**.
- `u = $60,000.00`: 4.285,51 + 24.800,00 × 21 % = 4.285,51 + 5.208,00 = **9.493,51**. En 59.999,99:
  24.799,99 × 21 % = 5.207,9979 → 5.208,00, suma **9.493,51**. En 60.000,01: 9.493,51 + 0,01 ×
  23,5 % = 0,00235 € → **9.493,51**.
- `u = $80,200.00`: 9.493,51 + 20.200,00 × 23,5 % = 9.493,51 + 4.747,00 = **14.240,51**. En
  80.199,99: 20.199,99 × 23,5 % = 4.746,99765 → 4.747,00, suma **14.240,51**. En 80.200,01:
  14.240,51 + 0,01 × 24 % = 0,0024 € → **14.240,51**.
- `u = $99,200.00`: 14.240,51 + 19.000,00 × 24 % = 14.240,51 + 4.560,00 = **18.800,51**. En
  99.199,99: 18.999,99 × 24 % = 4.559,9976 → 4.560,00, suma **18.800,51**. En 99.200,01:
  18.800,51 + 0,01 × 24,5 % = 0,00245 € → **18.800,51**.
- `u = $120,200.00`: 18.800,51 + 21.000,00 × 24,5 % = 18.800,51 + 5.145,00 = **23.945,51**. En
  120.199,99: 20.999,99 × 24,5 % = 5.144,99755 → 5.145,00, suma **23.945,51**. En 120.200,01:
  23.945,51 + 0,01 × 25 % = 0,0025 € → **23.945,51**.
- Tramo «en adelante»: base 200.000 → 23.945,51 + 79.800 × 25 % = 23.945,51 + 19.950,00 =
  **43.895,51**.

```catala
#[test]
declaration scope Test_Extremadura_General_Scale_Base_0_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_General_Scale_Base_0_01:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_0_01:
  # 0,01 × 7,75 % = 0,000775 € → $0.00: no hay cuota por debajo del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_General_Scale_Base_12450_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_12450_00_minus_001:
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $964.87

#[test]
declaration scope Test_Extremadura_General_Scale_Base_12450_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $964.88

#[test]
declaration scope Test_Extremadura_General_Scale_Base_12450_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_12450_00_plus_001:
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $964.88

#[test]
declaration scope Test_Extremadura_General_Scale_Base_20200_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_20200_00_minus_001:
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,720.50

#[test]
declaration scope Test_Extremadura_General_Scale_Base_20200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,720.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_20200_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_20200_00_plus_001:
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,720.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_24200_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_24200_00_minus_001:
  definition result.general_taxable_base equals $24,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,360.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_24200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_24200_00:
  definition result.general_taxable_base equals $24,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,360.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_24200_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_24200_00_plus_001:
  definition result.general_taxable_base equals $24,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,360.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_35200_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_35200_00_minus_001:
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,285.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_35200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,285.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_35200_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_35200_00_plus_001:
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,285.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_60000_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_60000_00_minus_001:
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,493.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_60000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,493.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_60000_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_60000_00_plus_001:
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $9,493.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_80200_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_80200_00_minus_001:
  definition result.general_taxable_base equals $80,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,240.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_80200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_80200_00:
  definition result.general_taxable_base equals $80,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,240.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_80200_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_80200_00_plus_001:
  definition result.general_taxable_base equals $80,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $14,240.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_99200_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_99200_00_minus_001:
  definition result.general_taxable_base equals $99,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,800.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_99200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_99200_00:
  definition result.general_taxable_base equals $99,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,800.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_99200_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_99200_00_plus_001:
  definition result.general_taxable_base equals $99,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $18,800.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_120200_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_120200_00_minus_001:
  definition result.general_taxable_base equals $120,199.99
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,945.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_120200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_120200_00:
  definition result.general_taxable_base equals $120,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,945.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_120200_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_120200_00_plus_001:
  definition result.general_taxable_base equals $120,200.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $23,945.51

#[test]
declaration scope Test_Extremadura_General_Scale_Base_200000_00_Open_Bracket:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_Base_200000_00_Open_Bracket:
  # Tramo «en adelante» al 25 %: 23.945,51 + 79.800 × 25 % = 23.945,51 + 19.950,00 = 43.895,51.
  definition result.general_taxable_base equals $200,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $43,895.51
```

## 4. `ExtremaduraGeneralScale` — arts. 74.1.2.º y 74.2: minoración por el mínimo y tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; tomar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero.

- Base `$40,000.00` con mínimo en la base general `$5,790.00`: escala(40.000) = 964,88 + 755,63 + 640,00
  + 1.925,00 + 4.800 × 21 % (1.008,00) = **5.293,51**; escala(5.790) = 5.790 × 7,75 % = 448,725 →
  **448,73**; cuota = 5.293,51 − 448,73 = **4.844,78**.
- Base `$30,000.00` con el mismo mínimo: escala(30.000) = 2.360,51 + 5.800 × 17,5 % (1.015,00) =
  **3.375,51**; cuota = 3.375,51 − 448,73 = **2.926,78**.
- Tipo medio del art. 74.2: 4.844,78 ÷ 40.000 = 0,1211195 → **0,1211**; 1.018,51 ÷ 13.000 =
  0,0783469 → **0,0783**; 9.493,51 ÷ 60.000 = 0,1582252 → **0,1582**; 23.945,51 ÷ 120.200 =
  0,1992138 → **0,1992**.

```catala
#[test]
declaration scope Test_Extremadura_General_Scale_With_Minimum_40000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_With_Minimum_40000_00:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,844.78

#[test]
declaration scope Test_Extremadura_General_Scale_With_Minimum_30000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_With_Minimum_30000_00:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,926.78

#[test]
declaration scope Test_Extremadura_General_Scale_General_Base_Equals_Minimum:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_General_Base_Equals_Minimum:
  # Escala(5.790) - escala(5.790) = 448,73 - 448,73 = 0,00; el tipo medio es 0,00 / 5.790.
  definition result.general_taxable_base equals $5,790.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_General_Scale_General_Base_Below_Minimum:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_General_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.790: la parte del mínimo en la base general es 2.000 (art. 56.2),
  # y escala(2.000) - escala(2.000) = 155,00 - 155,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_Average_Rate_Base_13000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Average_Rate_Base_13000_00:
  # Escala(13.000) = 964,88 + 550 × 9,75 % (53,625 → 53,63) = 1.018,51; / 13.000 = 0,0783.
  definition result.general_taxable_base equals $13,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0783

#[test]
declaration scope Test_Extremadura_Average_Rate_Base_40000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Average_Rate_Base_40000_00:
  # 4.844,78 / 40.000,00 = 0,1211195 → 0,1211 (cuatro decimales de fracción, ADR 003 §3.e.2).
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1211

#[test]
declaration scope Test_Extremadura_Average_Rate_Base_60000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Average_Rate_Base_60000_00:
  # 9.493,51 / 60.000,00 = 0,1582252 → 0,1582.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1582

#[test]
declaration scope Test_Extremadura_Average_Rate_Base_120200_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Average_Rate_Base_120200_00:
  # 23.945,51 / 120.200,00 = 0,1992138 → 0,1992.
  definition result.general_taxable_base equals $120,200.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1992

#[test]
declaration scope Test_Extremadura_Average_Rate_Base_Below_Minimum:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Average_Rate_Base_Below_Minimum:
  # Cuota 0,00 con base 2.000,00: el tipo medio es 0,00 / 2.000 = 0,0000.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Extremadura_Average_Rate_With_Food_Annuities_30000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Average_Rate_With_Food_Annuities_30000_00:
  # La cuota del art. 75 es 2.285,83 y el tipo medio se calcula sobre ella: 2.285,83 / 30.000 =
  # 0,0761943 → 0,0762.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0762
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4).

```catala
#[test]
declaration scope Test_Extremadura_Average_Rate_Without_General_Base:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

## 5. `ExtremaduraGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos
no tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total se
minora en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo
personal y familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como
consecuencia de tal minoración».

La cadena de excepciones es la del precepto: la regla general del art. 74.1 es la que vale salvo que
concurran a la vez todas las condiciones del art. 75 (anualidades positivas e inferiores a la base, e
hijos sin derecho al mínimo por descendientes). Con el mínimo de `$5,790.00` la minoración es
`escala($7,770.00) = 7.770 × 7,75 % = 602,175 → $602.18`; con mínimo nulo es `escala($1,980.00) =
1.980 × 7,75 % = $153.45`.

- Base `$30,000.00`, mínimo `$5,790.00`, anualidades `$5,000.00`: escala(5.000) = 387,50;
  escala(25.000) = 964,88 + 755,63 + 640,00 + 800 × 17,5 % (140,00) = 2.500,51; suma 2.888,01; menos
  602,18 → **2.285,83**.
- Base `$40,000.00`, mínimo `$5,790.00`, anualidades `$10,000.00`: escala(10.000) = 775,00;
  escala(30.000) = 3.375,51; suma 4.150,51; menos 602,18 → **3.548,33**.
- Base `$40,000.00`, mínimo `$5,790.00`, anualidades `$39,999.99`: escala(39.999,99) = 4.285,51 +
  4.799,99 × 21 % (1.007,9979 → 1.008,00) = 5.293,51; escala(0,01) = 0,00; suma 5.293,51; menos
  602,18 → **4.691,33**.
- Sin mínimo autonomómico (`$0.00`), base `$40,000.00` y anualidades `$10,000.00`: escala(10.000) =
  775,00; escala(30.000) = 3.375,51; suma 4.150,51; menos escala(1.980) = 153,45 → **3.997,06**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 38,75 + 38,75 = 77,50 y la minoración es escala(1.000) = 77,50, luego la
  cuota no puede ser negativa → **$0.00**.
- Sin la especialidad (hijos con derecho al mínimo por descendientes, anualidades iguales o superiores
  a la base, o anualidades nulas) la cuota es la del art. 74.1: escala(30.000) − escala(5.790) =
  3.375,51 − 448,73 = **2.926,78**.

```catala
#[test]
declaration scope Test_Extremadura_Food_Annuities_Specialty_Applies:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,285.83

#[test]
declaration scope Test_Extremadura_Food_Annuities_Specialty_40000_00:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Specialty_40000_00:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,548.33

#[test]
declaration scope Test_Extremadura_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo
  # del art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $2,926.78

#[test]
declaration scope Test_Extremadura_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $30,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,926.78

#[test]
declaration scope Test_Extremadura_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,926.78

#[test]
declaration scope Test_Extremadura_Food_Annuities_Zero_Amount:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $30,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,926.78

#[test]
declaration scope Test_Extremadura_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.regional_minimum_in_general_base equals $5,790.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,691.33

#[test]
declaration scope Test_Extremadura_Food_Annuities_Quota_Never_Negative:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope Extremadura_scale.ExtremaduraGeneralScale

scope Test_Extremadura_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo autonómico la minoración del art. 75 es escala(1.980,00) = 153,45, el valor
  # exacto del incremento que el precepto añade a la parte del mínimo en la base general.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,997.06
```

## 6. `ExtremaduraSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con mínimo nulo la cuota es la escala pura: 570,00; 5.190,00; 22.440,00;
35.940,00. En 400.000 → 35.940,00 + 100.000 × 15 % = **50.940,00**.

Los umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` se prueban en `u - $0.01`, `u` y
`u + $0.01`, más `$0.00`, `$0.01` y el tramo «En adelante». En `u - $0.01` el tramo que se abre aporta
0,01 × tipo = 0,00095 € / 0,00105 € / 0,00115 € / 0,00135 € → `$0.00`, y en `u + $0.01` el exceso
aporta lo mismo, de modo que la cuota no se mueve alrededor del límite.

```catala
#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_0_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_0_01:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 € → $0.00.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_6000_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_6000_00_minus_001:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_6000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_6000_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_6000_00_plus_001:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $570.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_50000_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_50000_00_minus_001:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_50000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_50000_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_50000_00_plus_001:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_200000_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_200000_00_minus_001:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_200000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_200000_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_200000_00_plus_001:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $22,440.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_300000_00_minus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_300000_00_minus_001:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_300000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_300000_00_plus_001:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_300000_00_plus_001:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $35,940.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Base_400000_00_Open_Bracket:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Base_400000_00_Open_Bracket:
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $50,940.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_With_Minimum_10000_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_With_Minimum_10000_00:
  # Escala(10.000) = 570,00 + 4.000 × 10,5 % (420,00) = 990,00; escala(5.790) = 550,05;
  # cuota = 990,00 - 550,05 = 439,95.
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_minimum_in_savings_base equals $5,790.00
  assertion result.regional_savings_gross_tax = $439.95

#[test]
declaration scope Test_Extremadura_Savings_Scale_With_Minimum_3790_00:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_With_Minimum_3790_00:
  # Escala(10.000) = 990,00; escala(3.790) = 3.790 × 9,5 % = 360,05; cuota = 629,95.
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_minimum_in_savings_base equals $3,790.00
  assertion result.regional_savings_gross_tax = $629.95

#[test]
declaration scope Test_Extremadura_Savings_Scale_Minimum_Equals_Base:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(6.000) - escala(6.000) = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_Savings_Scale_Without_Regional_Minimum:
  output result scope Extremadura_scale.ExtremaduraSavingsScale

scope Test_Extremadura_Savings_Scale_Without_Regional_Minimum:
  # Sin mínimo en esta base la cuota es la escala del art. 76.1.º sin minoración (5.190,00).
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00
```

## 7. `ExtremaduraGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y
del ahorro, respectivamente».

- Base general `$40,000.00` y base del ahorro `$10,000.00` con mínimo `$5,790.00`: el mínimo entero va
  a la general (art. 56.2), luego la cuota general es 5.293,51 − 448,73 = **4.844,78** y la del ahorro
  990,00 − 0,00 = **990,00**; total **5.834,78**.
- Base general `$2,000.00` y del ahorro `$10,000.00`: el mínimo se reparte 2.000 / 3.790, la cuota
  general es 155,00 − 155,00 = **0,00** y la del ahorro 990,00 − (3.790 × 9,5 % = 360,05) =
  **629,95**; total **629,95**.
- Sin base general y `$10,000.00` de ahorro, el mínimo va íntegro al ahorro (párrafo tercero):
  990,00 − 550,05 = **439,95**.
- Base general `$30,000.00` con anualidades de `$5,000.00` y base del ahorro `$20,000.00`: del art. 75,
  escala(5.000) + escala(25.000) − escala(7.770) = 387,50 + 2.500,51 − 602,18 = **2.285,83**; el ahorro
  es 570,00 + 14.000 × 10,5 % = **2.040,00**; total **4.325,83**.

```catala
#[test]
declaration scope Test_Extremadura_Gross_Tax_General_And_Savings_Base:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_Extremadura_Gross_Tax_General_And_Savings_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,844.78
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,834.78

#[test]
declaration scope Test_Extremadura_Gross_Tax_General_Base_Below_Minimum:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_Extremadura_Gross_Tax_General_Base_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $629.95
  assertion result.regional_gross_tax = $629.95

#[test]
declaration scope Test_Extremadura_Gross_Tax_Without_General_Base:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_Extremadura_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $439.95
  assertion result.regional_gross_tax = $439.95

#[test]
declaration scope Test_Extremadura_Gross_Tax_With_Food_Annuities:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_Extremadura_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,285.83
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,325.83

#[test]
declaration scope Test_Extremadura_Gross_Tax_Without_Any_Base:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_Extremadura_Gross_Tax_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Extremadura_Gross_Tax_Negative_General_Base:
  output result scope Extremadura_scale.ExtremaduraGrossTax

scope Test_Extremadura_Gross_Tax_Negative_General_Base:
  # Clase de entrada `negative_money`: base general negativa (arts. 48.a y 50.3 LIRPF), mínimo
  # íntegro en la base del ahorro y cuota general cero.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,790.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $439.95
  assertion result.regional_gross_tax = $439.95
```

## 8. Control numérico del redondeo por tramos (ADR 007 §5)

La columna «Cuota íntegra» del BOE no es un dato del modelo: `ScaleBracket` no la guarda
(`src/core/fiscal_math.catala_en.md` §2) y la cuota es la suma de los productos ya redondeados. En esta
escala, el tramo 1 acaba en 964,875 → 964,88 y el tramo 2 en 755,625 → 755,63, de modo que la suma por
tramos vale un céntimo más que la cuota acumulada exacta del BOE desde `$20,200.00`. El caso ya está
fijado arriba (`Test_Extremadura_General_Scale_Base_20200_00` espera **1.720,51**), y la tabla de
control completa queda así:

| Base | Tramo 1 | Tramo 2 | Resto | Suma por tramos | Columna del BOE |
| --- | ---: | ---: | ---: | ---: | ---: |
| 12.450,00 | 964,88 | — | — | 964,88 | 964,88 |
| 20.200,00 | 964,88 | 755,63 | — | 1.720,51 | 1.720,50 |
| 24.200,00 | 964,88 | 755,63 | 640,00 | 2.360,51 | 2.360,50 |
| 35.200,00 | 964,88 | 755,63 | 2.565,00 | 4.285,51 | 4.285,50 |
| 60.000,00 | 964,88 | 755,63 | 7.773,00 | 9.493,51 | 9.493,50 |
| 80.200,00 | 964,88 | 755,63 | 12.520,00 | 14.240,51 | 14.240,50 |
| 99.200,00 | 964,88 | 755,63 | 17.080,00 | 18.800,51 | 18.800,50 |
| 120.200,00 | 964,88 | 755,63 | 22.225,00 | 23.945,51 | 23.945,50 |

Comprobación de los restos: 4.000 × 16 % = 640,00; 11.000 × 17,5 % = 1.925,00, y 640,00 + 1.925,00 =
2.565,00; 24.800 × 21 % = 5.208,00, y 2.565,00 + 5.208,00 = 7.773,00; 20.200 × 23,5 % = 4.747,00, y
7.773,00 + 4.747,00 = 12.520,00; 19.000 × 24 % = 4.560,00, y 12.520,00 + 4.560,00 = 17.080,00; 21.000 ×
24,5 % = 5.145,00, y 17.080,00 + 5.145,00 = 22.225,00. La diferencia de un céntimo es el artefacto de
redondeo que documenta `src/core/fiscal_math.catala_en.md` §4.3 y que el ADR 007 §5 resuelve a favor
del cálculo por tramos, no un error de la implementación.
