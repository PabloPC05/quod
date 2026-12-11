> Using Catalonia_scale
> Using Fiscal_math

# Tests (Oracle) — W2-CT-01 Escala autonómica de Cataluña: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-CT-01` (art. 611-1 del Decreto Legislativo 1/2024 de Cataluña y arts. 73,
74, 75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto fijado, con
la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2).

Texto fijado: `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (BOE-A-2024-6951, commit
`af00db0c3136bc6b6758ca2cd20807994b70f6c2`) para los arts. 611-1 y 611-2, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 73, 74, 75 y
76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/cataluna.json`, con huella
`f27531386dee71dbc3bf6d611a5a7a9634dce17b0b147a6fdae6095ff5b1154e`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta; por eso un exceso de `$0.01` en un tramo
  aporta como mucho 0,00255 € → `$0.00` y la cuota no se mueve entre `u - $0.01`, `u` y `u + $0.01`.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra (Euros)» del BOE. §3 lo comprueba límite a límite y §4
  aplica a ese límite la minoración del art. 74.1.2.º.
- **La cuota es la resta de dos importes de escala** (ADR 003 §3.c.2): `escala(base) −
  escala(parte de la base correspondiente al mínimo)`; los dos son ya importes legales redondeados al
  céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Tipo medio como fracción en `[0, 1]`**, redondeado una sola vez a cuatro decimales (ADR 003
  §3.e.2 y divergencia D-4), y **`Absent` cuando la base liquidable general es cero** (ADR 003 §3.e.4,
  divergencia D-5): es la clase de entrada `zero_divisor` del ticket.
- **Mínimo autonómico de referencia `$5,550.00`**: el art. 611-2 fija el mínimo del contribuyente «con
  carácter general, en 5.550 euros anuales», y la `regional_personal_and_family_allowance` que
  reciben los *scopes* es la del ticket `W2-CT-02`, que parte de esa cuantía. Se aporta como `input`
  del llamador, junto con la parte que le corresponde en cada base, tal como la reparte el art. 56.2.
- **Reparto del art. 56.2 con base general negativa** (ADR 003 §4.1): una base liquidable general
  negativa (arts. 48.a y 50.3) es el supuesto del párrafo tercero «cuando no exista base liquidable
  general», de modo que el mínimo pasa íntegro a la base del ahorro; ninguna parte del mínimo se
  computa por un importe negativo.

## 1. Las tablas del texto fijado

Artículo 611-1 del Decreto Legislativo 1/2024, copiado literalmente de
`sources/ccaa/2026/cataluna/BOE-A-2024-6951.md:229`:

| Base liquidable Hasta (euros) | Cuota íntegra (Euros) | Resto base liquidable Hasta (euros) | Tipo aplicable porcentaje (%) |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.500,00 | 9,50 |
| 12.500,00 | 1.187,50 | 9.500,00 | 12,50 |
| 22.000,00 | 2.375,00 | 11.000,00 | 16,00 |
| 33.000,00 | 4.135,00 | 20.000,00 | 19,00 |
| 53.000,00 | 7.935,00 | 37.000,00 | 21,50 |
| 90.000,00 | 15.890,00 | 30.000,00 | 23,50 |
| 120.000,00 | 22.940,00 | 55.000,00 | 24,50 |
| 175.000,00 | 36.415,00 | En adelante | 25,50 |

Artículo 76.1.º LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md:2679`:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de la columna «Cuota íntegra» de las dos tablas, que es la prueba aritmética de ADR 003
§1.2.2. Art. 611-1: 12.500,00 × 9,50 % = 1.187,50; 9.500,00 × 12,50 % = 1.187,50 y
1.187,50 + 1.187,50 = 2.375,00; 11.000,00 × 16,00 % = 1.760,00 y 2.375,00 + 1.760,00 = 4.135,00;
20.000,00 × 19,00 % = 3.800,00 y 4.135,00 + 3.800,00 = 7.935,00; 37.000,00 × 21,50 % = 7.955,00 y
7.935,00 + 7.955,00 = 15.890,00; 30.000,00 × 23,50 % = 7.050,00 y 15.890,00 + 7.050,00 = 22.940,00;
55.000,00 × 24,50 % = 13.475,00 y 22.940,00 + 13.475,00 = 36.415,00. Las amplitudes encadenan:
0 + 12.500,00 = 12.500,00; 12.500,00 + 9.500,00 = 22.000,00; 22.000,00 + 11.000,00 = 33.000,00;
33.000,00 + 20.000,00 = 53.000,00; 53.000,00 + 37.000,00 = 90.000,00; 90.000,00 + 30.000,00 =
120.000,00; 120.000,00 + 55.000,00 = 175.000,00. Art. 76.1.º: 6.000 × 9,5 % = 570; 44.000 × 10,5 % =
4.620 y 570 + 4.620 = 5.190; 150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440; 100.000 × 13,5 % =
13.500 y 22.440 + 13.500 = 35.940; las amplitudes encadenan 6.000 + 44.000 = 50.000,
50.000 + 150.000 = 200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso.

```catala
#[test]
declaration scope Test_Catalonia_Art_611_1_Table_Transcription:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Art_611_1_Table_Transcription:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,500.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,500.00 -- bracket_width: Present content $9,500.00 -- applicable_rate: 12.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $22,000.00 -- bracket_width: Present content $11,000.00 -- applicable_rate: 16% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $33,000.00 -- bracket_width: Present content $20,000.00 -- applicable_rate: 19% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $53,000.00 -- bracket_width: Present content $37,000.00 -- applicable_rate: 21.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $90,000.00 -- bracket_width: Present content $30,000.00 -- applicable_rate: 23.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $120,000.00 -- bracket_width: Present content $55,000.00 -- applicable_rate: 24.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $175,000.00 -- bracket_width: Absent -- applicable_rate: 25.5% }
  ]

#[test]
declaration scope Test_Catalonia_Art_76_Table_Transcription:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Art_76_Table_Transcription:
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

## 2. `CataloniaMinimumAllocation` — art. 56.2 LIRPF

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro, porque el precepto dice que el mínimo «formará parte de» esa base (la
misma lectura que `StateGrossTax.minimum_in_savings_base`, Oleada 1).

```catala
#[test]
declaration scope Test_Catalonia_Minimum_Split_General_Base_Above_Minimum:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.550: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_General_Base_Below_Minimum:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_General_Base_Below_Minimum:
  # Párrafo segundo: la parte general es 2.000 y «de la base liquidable del ahorro por el resto»,
  # 5.550 − 2.000 = 3.550.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_Without_General_Base:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_Without_General_Base:
  # Párrafo tercero: sin base liquidable general el mínimo va íntegro al ahorro.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_General_Base_Equals_Minimum:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_General_Base_Equals_Minimum:
  # Base exactamente igual al mínimo: no es «inferior», así que rige el párrafo primero y el resto
  # que pasa al ahorro es 5.550 − 5.550 = 0.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # 5.549,99 < 5.550,00: el resto que pasa al ahorro es exactamente un céntimo.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Catalonia_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_General_Base_One_Cent_Above_Minimum:
  # 5.550,01 > 5.550,00: el mínimo entero cabe en la base general y no queda resto.
  definition result.general_taxable_base equals $5,550.01
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_Savings_Base_Below_Remainder:
  # El resto (5.550 − 2.000 = 3.550) excede la base del ahorro (1.000): la parte del mínimo en el
  # ahorro es toda esa base, porque el mínimo «formará parte de» ella.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $1,000.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_Without_Any_Base:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_Without_Minimum:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_Without_Minimum:
  # Sin mínimo autonómico no hay nada que repartir en ninguna de las dos bases.
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Catalonia_Minimum_Split_Negative_General_Base:
  output result scope Catalonia_scale.CataloniaMinimumAllocation

scope Test_Catalonia_Minimum_Split_Negative_General_Base:
  # Clase de entrada `negative_money`: base general negativa (arts. 48.a y 50.3 LIRPF), que el
  # ADR 003 §4.1 identifica con el párrafo tercero «cuando no exista base liquidable general».
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00
```

## 3. `CataloniaGeneralScale` — art. 611-1: la columna «Cuota íntegra» límite a límite

Con el mínimo en cero la cuota es la escala pura y tiene que reproducir, al céntimo, la columna «Cuota
íntegra (Euros)» del cuadro del art. 611-1. Es la comprobación que el encargo pide sobre la coherencia
de esa columna y, a la vez, la prueba de que cada amplitud encadena con el límite siguiente.

```catala
#[test]
declaration scope Test_Catalonia_General_Scale_Boe_Quota_At_12500_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Boe_Quota_At_12500_00:
  # 12.500,00 × 9,50 % = 1.187,50, la cuota que publica la fila 12.500,00 del BOE.
  definition result.general_taxable_base equals $12,500.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,187.50

#[test]
declaration scope Test_Catalonia_General_Scale_Boe_Quota_At_22000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Boe_Quota_At_22000_00:
  # 1.187,50 + 9.500,00 × 12,50 % (1.187,50) = 2.375,00.
  definition result.general_taxable_base equals $22,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,375.00

#[test]
declaration scope Test_Catalonia_General_Scale_Boe_Quota_At_33000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Boe_Quota_At_33000_00:
  # 2.375,00 + 11.000,00 × 16,00 % (1.760,00) = 4.135,00.
  definition result.general_taxable_base equals $33,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,135.00

#[test]
declaration scope Test_Catalonia_General_Scale_Boe_Quota_At_53000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Boe_Quota_At_53000_00:
  # 4.135,00 + 20.000,00 × 19,00 % (3.800,00) = 7.935,00.
  definition result.general_taxable_base equals $53,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,935.00

#[test]
declaration scope Test_Catalonia_General_Scale_Boe_Quota_At_90000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Boe_Quota_At_90000_00:
  # 7.935,00 + 37.000,00 × 21,50 % (7.955,00) = 15.890,00.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,890.00

#[test]
declaration scope Test_Catalonia_General_Scale_Boe_Quota_At_120000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Boe_Quota_At_120000_00:
  # 15.890,00 + 30.000,00 × 23,50 % (7.050,00) = 22.940,00.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,940.00

#[test]
declaration scope Test_Catalonia_General_Scale_Boe_Quota_At_175000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Boe_Quota_At_175000_00:
  # 22.940,00 + 55.000,00 × 24,50 % (13.475,00) = 36.415,00, la última fila del cuadro.
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $36,415.00
```

## 4. `CataloniaGeneralScale` — art. 74.1: fronteras de los ocho límites de tramo

Con el mínimo de `$5,550.00` la minoración del art. 74.1.2.º es `escala($5,550.00) = 5.550 × 9,50 % =
$527.25`, de modo que la cuota es la columna del BOE menos 527,25. Para cada límite `u` se evalúan
`u - $0.01`, `u` y `u + $0.01`; el límite pertenece al tramo inferior y el exceso de un céntimo aporta
como mucho 0,00255 €, que redondeado es `$0.00`, así que la cuota no se mueve alrededor del límite (el
mismo comportamiento que documenta `src/core/fiscal_math.catala_en.md` §4.2).

```catala
#[test]
declaration scope Test_Catalonia_General_Scale_Base_0_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_0_00:
  # Base cero y sin mínimo: ninguna base que gravar.
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_General_Scale_Base_0_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_0_01:
  # El límite $0.00 no admite `u - $0.01`: la base liquidable no es negativa (arts. 50.1 y 50.2
  # LIRPF). El primer céntimo de base aporta 0,01 × 9,50 % = 0,00095 € → 0,00.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_General_Scale_Base_12499_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_12499_99:
  # 12.499,99 × 9,50 % = 1.187,49905 → 1.187,50; − 527,25 = 660,25.
  definition result.general_taxable_base equals $12,499.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $660.25

#[test]
declaration scope Test_Catalonia_General_Scale_Base_12500_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_12500_00:
  # 12.500,00 × 9,50 % = 1.187,50; − 527,25 = 660,25.
  definition result.general_taxable_base equals $12,500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $660.25

#[test]
declaration scope Test_Catalonia_General_Scale_Base_12500_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_12500_01:
  # 1.187,50 + 0,01 × 12,50 % (0,00125 → 0,00) = 1.187,50; − 527,25 = 660,25.
  definition result.general_taxable_base equals $12,500.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $660.25

#[test]
declaration scope Test_Catalonia_General_Scale_Base_21999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_21999_99:
  # 1.187,50 + 9.499,99 × 12,50 % (= 1.187,498750 → 1.187,50) = 2.375,00; − 527,25 = 1.847,75.
  definition result.general_taxable_base equals $21,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,847.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_22000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_22000_00:
  # 2.375,00 − 527,25 = 1.847,75.
  definition result.general_taxable_base equals $22,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,847.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_22000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_22000_01:
  # 2.375,00 + 0,01 × 16,00 % (0,0016 → 0,00) = 2.375,00; − 527,25 = 1.847,75.
  definition result.general_taxable_base equals $22,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,847.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_32999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_32999_99:
  # 2.375,00 + 10.999,99 × 16,00 % (= 1.759,9984 → 1.760,00) = 4.135,00; − 527,25 = 3.607,75.
  definition result.general_taxable_base equals $32,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,607.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_33000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_33000_00:
  # 4.135,00 − 527,25 = 3.607,75.
  definition result.general_taxable_base equals $33,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,607.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_33000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_33000_01:
  # 4.135,00 + 0,01 × 19,00 % (0,0019 → 0,00) = 4.135,00; − 527,25 = 3.607,75.
  definition result.general_taxable_base equals $33,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,607.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_52999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_52999_99:
  # 4.135,00 + 19.999,99 × 19,00 % (= 3.799,9981 → 3.800,00) = 7.935,00; − 527,25 = 7.407,75.
  definition result.general_taxable_base equals $52,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,407.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_53000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_53000_00:
  # 7.935,00 − 527,25 = 7.407,75.
  definition result.general_taxable_base equals $53,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,407.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_53000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_53000_01:
  # 7.935,00 + 0,01 × 21,50 % (0,00215 → 0,00) = 7.935,00; − 527,25 = 7.407,75.
  definition result.general_taxable_base equals $53,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $7,407.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_89999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_89999_99:
  # 7.935,00 + 36.999,99 × 21,50 % (= 7.954,99785 → 7.955,00) = 15.890,00; − 527,25 = 15.362,75.
  definition result.general_taxable_base equals $89,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,362.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_90000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_90000_00:
  # 15.890,00 − 527,25 = 15.362,75.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,362.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_90000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_90000_01:
  # 15.890,00 + 0,01 × 23,50 % (0,00235 → 0,00) = 15.890,00; − 527,25 = 15.362,75.
  definition result.general_taxable_base equals $90,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $15,362.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_119999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_119999_99:
  # 15.890,00 + 29.999,99 × 23,50 % (= 7.049,99765 → 7.050,00) = 22.940,00; − 527,25 = 22.412,75.
  definition result.general_taxable_base equals $119,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,412.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_120000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_120000_00:
  # 22.940,00 − 527,25 = 22.412,75.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,412.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_120000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_120000_01:
  # 22.940,00 + 0,01 × 24,50 % (0,00245 → 0,00) = 22.940,00; − 527,25 = 22.412,75.
  definition result.general_taxable_base equals $120,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $22,412.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_174999_99:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_174999_99:
  # 22.940,00 + 54.999,99 × 24,50 % (= 13.474,99755 → 13.475,00) = 36.415,00; − 527,25 = 35.887,75.
  definition result.general_taxable_base equals $174,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $35,887.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_175000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_175000_00:
  # 36.415,00 − 527,25 = 35.887,75.
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $35,887.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_175000_01:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_175000_01:
  # 36.415,00 + 0,01 × 25,50 % (0,00255 → 0,00) = 36.415,00; − 527,25 = 35.887,75.
  definition result.general_taxable_base equals $175,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $35,887.75

#[test]
declaration scope Test_Catalonia_General_Scale_Base_250000_00_Open_Bracket:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_250000_00_Open_Bracket:
  # Tramo «En adelante» al 25,50 %: 36.415,00 + 75.000,00 × 25,50 % (19.125,00) = 55.540,00;
  # − 527,25 = 55.012,75.
  definition result.general_taxable_base equals $250,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $55,012.75
```

## 5. `CataloniaGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo, y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; tomar el mínimo total daría una cuota negativa, y el art. 74.1 solo grava «la
parte de la base liquidable general que exceda del importe del mínimo».

```catala
#[test]
declaration scope Test_Catalonia_General_Scale_General_Base_Equals_Minimum:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_General_Base_Equals_Minimum:
  # Escala(5.550) − escala(5.550) = 527,25 − 527,25 = 0,00; el tipo medio es 0,00 / 5.550,00.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Catalonia_General_Scale_General_Base_Below_Minimum:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.550: la parte del mínimo en la base general es 2.000 (art. 56.2), y
  # escala(2.000) − escala(2.000) = 190,00 − 190,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_General_Scale_Base_100000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_General_Scale_Base_100000_00:
  # 15.890,00 + 10.000,00 × 23,50 % (2.350,00) = 18.240,00; − 527,25 = 17.712,75.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,712.75
  # 17.712,75 / 100.000,00 = 0,1771275 → 0,1771.
  assertion result.regional_general_average_tax_rate = Present content 0.1771
```

Tipo medio del art. 74.2 en los límites de tramo: es el cociente de la cuota ya calculada entre la base
liquidable general, con cuatro decimales de fracción (dos decimales del porcentaje, ADR 003 §3.e.2).

```catala
#[test]
declaration scope Test_Catalonia_Average_Rate_Base_12500_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Base_12500_00:
  # 660,25 / 12.500,00 = 0,05282 → 0,0528.
  definition result.general_taxable_base equals $12,500.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0528

#[test]
declaration scope Test_Catalonia_Average_Rate_Base_22000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Base_22000_00:
  # 1.847,75 / 22.000,00 = 0,0839886... → 0,0840.
  definition result.general_taxable_base equals $22,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.084

#[test]
declaration scope Test_Catalonia_Average_Rate_Base_33000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Base_33000_00:
  # 3.607,75 / 33.000,00 = 0,1093257... → 0,1093.
  definition result.general_taxable_base equals $33,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1093

#[test]
declaration scope Test_Catalonia_Average_Rate_Base_53000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Base_53000_00:
  # 7.407,75 / 53.000,00 = 0,1397688... → 0,1398.
  definition result.general_taxable_base equals $53,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1398

#[test]
declaration scope Test_Catalonia_Average_Rate_Base_90000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Base_90000_00:
  # 15.362,75 / 90.000,00 = 0,1706972... → 0,1707.
  definition result.general_taxable_base equals $90,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1707

#[test]
declaration scope Test_Catalonia_Average_Rate_Base_120000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Base_120000_00:
  # 22.412,75 / 120.000,00 = 0,1867729... → 0,1868.
  definition result.general_taxable_base equals $120,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1868

#[test]
declaration scope Test_Catalonia_Average_Rate_Base_175000_00:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Base_175000_00:
  # 35.887,75 / 175.000,00 = 0,2050728... → 0,2051.
  definition result.general_taxable_base equals $175,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.2051

#[test]
declaration scope Test_Catalonia_Average_Rate_Without_Regional_Minimum:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Without_Regional_Minimum:
  # Sin mínimo autonómico la cuota es la escala pura: 1.187,50 / 12.500,00 = 0,095.
  definition result.general_taxable_base equals $12,500.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.095
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo; la salida es `Absent` y no un `0.0` inventado (ADR 003 §3.e.4).

```catala
#[test]
declaration scope Test_Catalonia_Average_Rate_Zero_General_Base:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Average_Rate_Zero_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

## 6. `CataloniaGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando se satisfacen las anualidades del art. 7.k), los hijos no tienen derecho al mínimo por
descendientes del art. 58 y «el importe de aquellas sea inferior a la base liquidable general», se
aplica la escala «separadamente al importe de las anualidades por alimentos y al resto de la base
liquidable general» y la cuantía total se minora en la escala aplicada a «la parte de la base
liquidable general correspondiente al mínimo personal y familiar …, incrementado en 1.980 euros
anuales», «sin que pueda resultar negativa como consecuencia de tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus tres escalones: el art. 74.1
es la regla general y el art. 75 su excepción, que solo se activa con anualidades positivas, inferiores
a la base y con hijos sin derecho al mínimo por descendientes. Cálculos, con el mínimo de `$5,550.00`
y `escala($5,550.00 + $1,980.00) = escala($7,530.00) = 7.530 × 9,50 % = $715.35`:

- Base `$40,000.00` y anualidades `$10,000.00`: escala(10.000) = 950,00; escala(30.000) =
  2.375,00 + 8.000 × 16,00 % (1.280,00) = 3.655,00; la suma es 4.605,00 y la minoración 715,35 →
  **3.889,65**.
- Sin la especialidad la cuota es la del art. 74.1: escala(40.000) = 4.135,00 + 7.000 × 19,00 %
  (1.330,00) = 5.465,00; menos 527,25 → **4.937,75**.
- Anualidades de `$39,999.99`: escala(39.999,99) = 4.135,00 + 6.999,99 × 19,00 % (= 1.329,9981 →
  1.330,00) = 5.465,00; escala(0,01) = 0,00095 → 0,00; 5.465,00 − 715,35 → **4.749,65**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 47,50 + 47,50 = 95,00 y la minoración es escala(2.980) = 283,10, luego la
  cuota no puede ser negativa → **$0.00**.
- Umbral `$1,980.00` aislado: con mínimo nulo, la minoración es escala(1.980,00) = 188,10 y la cuota es
  4.605,00 − 188,10 → **4.416,90**.

```catala
#[test]
declaration scope Test_Catalonia_Food_Annuities_Specialty_Applies:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,889.65

#[test]
declaration scope Test_Catalonia_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo del
  # art. 58; si lo tienen, la regla general del art. 74.1 prevalece.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,937.75

#[test]
declaration scope Test_Catalonia_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,937.75

#[test]
declaration scope Test_Catalonia_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,937.75

#[test]
declaration scope Test_Catalonia_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,749.65

#[test]
declaration scope Test_Catalonia_Food_Annuities_Zero_Amount:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Zero_Amount:
  # Sin anualidades satisfechas no hay especialidad que aplicar: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,937.75

#[test]
declaration scope Test_Catalonia_Food_Annuities_Quota_Never_Negative:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Quota_Never_Negative:
  # «Sin que pueda resultar negativa como consecuencia de tal minoración»: 95,00 − 283,10 < 0.
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope Catalonia_scale.CataloniaGeneralScale

scope Test_Catalonia_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo autonómico la minoración del art. 75 es escala(1.980,00) = 188,10, el valor exacto
  # del incremento que el precepto añade a la parte del mínimo en la base general.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,416.90
```

## 7. `CataloniaSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con el mínimo del art. 611-2 en la base del ahorro,
`escala($5,550.00) = 5.550 × 9,5 % = $527.25`. Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y
`$300,000.00` en `u - $0.01`, `u` y `u + $0.01`, más `$0.00`, `$0.01` y el tramo «En adelante».
Cálculo a mano, con la columna del BOE y la minoración de 527,25: 570,00 − 527,25 = **42,75**;
5.190,00 − 527,25 = **4.662,75**; 22.440,00 − 527,25 = **21.912,75**; 35.940,00 − 527,25 =
**35.412,75**; en 400.000, 35.940,00 + 100.000 × 15 % = 50.940,00 − 527,25 = **50.412,75**.

```catala
#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_0_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_0_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 € → 0,00.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_5999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_5999_99:
  # 5.999,99 × 9,5 % = 569,99905 → 570,00; − 527,25 = 42,75.
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_6000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_6000_00:
  # 6.000,00 × 9,5 % = 570,00; − 527,25 = 42,75.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_6000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_6000_01:
  # 570,00 + 0,01 × 10,5 % (0,00105 → 0,00) = 570,00; − 527,25 = 42,75.
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_49999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_49999_99:
  # 570,00 + 43.999,99 × 10,5 % (= 4.619,99895 → 4.620,00) = 5.190,00; − 527,25 = 4.662,75.
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_50000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_50000_00:
  # 5.190,00 − 527,25 = 4.662,75.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_50000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_50000_01:
  # 5.190,00 + 0,01 × 11,5 % (0,00115 → 0,00) = 5.190,00; − 527,25 = 4.662,75.
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_199999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_199999_99:
  # 5.190,00 + 149.999,99 × 11,5 % (= 17.249,99885 → 17.250,00) = 22.440,00; − 527,25 = 21.912,75.
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_200000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_200000_00:
  # 22.440,00 − 527,25 = 21.912,75.
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_200000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_200000_01:
  # 22.440,00 + 0,01 × 13,5 % (0,00135 → 0,00) = 22.440,00; − 527,25 = 21.912,75.
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_299999_99:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_299999_99:
  # 22.440,00 + 99.999,99 × 13,5 % (= 13.499,99865 → 13.500,00) = 35.940,00; − 527,25 = 35.412,75.
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_300000_00:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_300000_00:
  # 35.940,00 − 527,25 = 35.412,75.
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_300000_01:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_300000_01:
  # 35.940,00 + 0,01 × 15 % (0,0015 → 0,00) = 35.940,00; − 527,25 = 35.412,75.
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Base_400000_00_Open_Bracket:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Base_400000_00_Open_Bracket:
  # Tramo «En adelante» al 15 %: 35.940,00 + 100.000,00 × 15 % (15.000,00) = 50.940,00;
  # − 527,25 = 50.412,75.
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $50,412.75

#[test]
declaration scope Test_Catalonia_Savings_Scale_Without_Regional_Minimum:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Without_Regional_Minimum:
  # Mínimo autonómico nulo: la cuota es la escala del art. 76.1.º sin minoración.
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Catalonia_Savings_Scale_Minimum_Equals_Base:
  output result scope Catalonia_scale.CataloniaSavingsScale

scope Test_Catalonia_Savings_Scale_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(6.000) − escala(6.000) = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 8. `CataloniaGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y del
ahorro, respectivamente».

- Base general `$40,000.00` y base del ahorro `$10,000.00` con mínimo `$5,550.00`: el mínimo entero va a
  la general (art. 56.2), luego la cuota general es 5.465,00 − 527,25 = **4.937,75** y la del ahorro
  570,00 + 4.000 × 10,5 % (420,00) = **990,00**; total **5.927,75**.
- Base general `$2,000.00` y del ahorro `$10,000.00`: el mínimo se reparte 2.000 / 3.550, la cuota
  general es 190,00 − 190,00 = **0,00** y la del ahorro 990,00 − (3.550 × 9,5 % = 337,25) = **652,75**;
  total **652,75**.
- Sin base general y `$10,000.00` de ahorro, el mínimo va íntegro al ahorro (párrafo tercero):
  990,00 − 527,25 = **462,75**.
- Base general `$30,000.00` con anualidades de `$5,000.00` y base del ahorro `$20,000.00`: del art. 75,
  escala(5.000) + escala(25.000) = 475,00 + (2.375,00 + 3.000 × 16,00 % = 480,00) = 475,00 + 2.855,00 =
  3.330,00, menos escala(7.530) = 715,35 → **2.614,65**; el ahorro es 570,00 + 14.000 × 10,5 %
  (1.470,00) = **2.040,00**; total **4.654,65**.

```catala
#[test]
declaration scope Test_Catalonia_Gross_Tax_General_And_Savings_Base:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_Catalonia_Gross_Tax_General_And_Savings_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,937.75
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,927.75

#[test]
declaration scope Test_Catalonia_Gross_Tax_General_Base_Below_Minimum:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_Catalonia_Gross_Tax_General_Base_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_Catalonia_Gross_Tax_Without_General_Base:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_Catalonia_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_Catalonia_Gross_Tax_With_Food_Annuities:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_Catalonia_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,614.65
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,654.65

#[test]
declaration scope Test_Catalonia_Gross_Tax_Without_Any_Base:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_Catalonia_Gross_Tax_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_Gross_Tax_Negative_General_Base:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_Catalonia_Gross_Tax_Negative_General_Base:
  # Clase de entrada `negative_money`: base general negativa (arts. 48.a y 50.3 LIRPF), mínimo
  # íntegro en la base del ahorro y cuota general cero.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75
```

Una base del ahorro negativa con base general positiva deja la cuota del ahorro en cero y la íntegra
autonómica en la sola cuota general: 3.655,00 (escala de 30.000,00) − 527,25 = **3.127,75**.

```catala
#[test]
declaration scope Test_Catalonia_Gross_Tax_Negative_Savings_Base:
  output result scope Catalonia_scale.CataloniaGrossTax

scope Test_Catalonia_Gross_Tax_Negative_Savings_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,127.75
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,127.75
```

## 9. Clases de entrada sobre la lista de tramos: vacía, de un solo tramo y base negativa

`Fiscal_math.ProgressiveScale` es la aritmética a la que `CataloniaGeneralScale` y
`CataloniaSavingsScale` delegan sus tablas (su contrato está en `src/core/fiscal_math.catala_en.md`
§2–3). Una lista vacía no aporta ningún tramo; una lista de un solo tramo con amplitud `Absent` es un
tipo único, que es la forma que tendría una escala autonómica de un solo tramo; y una base negativa no
aporta exceso en ningún tramo, de modo que la cuota es cero (clase `negative_money`).

```catala
#[test]
declaration scope Test_Catalonia_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Catalonia_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $175,000.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Catalonia_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Catalonia_ProgressiveScale_Single_Absent_Bracket:
  # Un solo tramo desde $0.00 sin techo: la cuota es 25,5 % de la base; 175.000 × 0,255 = 44.625,00.
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 25.5% }
  ]
  definition scale.base_amount equals $175,000.00
  assertion scale.scale_gross_tax = $44,625.00

#[test]
declaration scope Test_Catalonia_ProgressiveScale_Negative_Base:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Catalonia_ProgressiveScale_Negative_Base:
  # El exceso de cada tramo se recorta a $0, así que una base negativa no aporta cuota.
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,500.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,500.00 -- bracket_width: Absent -- applicable_rate: 12.5% }
  ]
  definition scale.base_amount equals -$1,000.00
  assertion scale.scale_gross_tax = $0.00
```
