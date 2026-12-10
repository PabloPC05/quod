> Using Galicia_scale
> Using Fiscal_math

# Tests (Oracle) — W2-GA-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-GA-01` (art. 4 del Decreto Legislativo 1/2011 de Galicia y arts. 73, 74,
75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto fijado, con la
aritmética que se escribe junto a cada caso, y **no** proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2).

Texto fijado: `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (BOE-A-2011-18161) para los arts. 4 y
4 bis del Decreto Legislativo 1/2011, y `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
(BOE-A-2006-20764) para los arts. 56.2, 73, 74, 75 y 76 LIRPF. La interfaz que se prueba es la
`catala-metadata` congelada en `docs/wave2_backlog/galicia.json`, con huella
`9f41e399385d0990344dadc3953d8733ec9444528081170a8961003ddb867bec`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta; por eso un exceso de `$0.01` en un tramo
  al 9 % aporta 0,0009 € → `$0.00` y la cuota no se mueve entre `u - $0.01`, `u` y `u + $0.01`.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra – Euros» del BOE.
- **Tipo medio como fracción en `[0, 1]`**, redondeado una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2 / divergencia D-4), y **`Absent` cuando la base liquidable general es cero**
  (ADR 003 §3.e.4 / divergencia D-5).
- **Mínimo autonómico de referencia `$5,789.00`**: el mínimo del contribuyente del art. 4 bis.1.a) del
  Decreto Legislativo 1/2011 («Con carácter general, 5.789 euros anuales»). Es un `input` del llamador,
  de modo que los casos lo aportan junto con la parte que le corresponde en la base general, tal como
  la reparte el art. 56.2 y calcula `GaliciaMinimumAllocation`.

## 1. Las tablas del texto fijado

Artículo 4 del Decreto Legislativo 1/2011, copiado literalmente de
`sources/ccaa/2026/galicia/BOE-A-2011-18161.md`:

| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0,00 | 0,00 | 12.985,35 | 9,00 % |
| 12.985,35 | 1.168,68 | 8.083,25 | 11,65 % |
| 21.068,60 | 2.110,38 | 14.131,40 | 14,90 % |
| 35.200,00 | 4.215,96 | 24.800,00 | 18,40 % |
| 60.000,00 | 8.779,16 | En adelante | 22,50 % |

Artículo 76.1.º LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`:

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de las dos columnas «Cuota íntegra» (es la prueba aritmética de que el límite pertenece al
tramo inferior, ADR 003 §1.2.2). Art. 4: 12.985,35 × 9 % = 1.168,6815 → 1.168,68; 8.083,25 × 11,65 %
= 941,6986 → 941,70 y 1.168,68 + 941,70 = 2.110,38; 14.131,40 × 14,90 % = 2.105,5786 → 2.105,58 y
2.110,38 + 2.105,58 = 4.215,96; 24.800,00 × 18,40 % = 4.563,20 y 4.215,96 + 4.563,20 = 8.779,16. Las
amplitudes encadenan: 12.985,35 + 8.083,25 = 21.068,60; 21.068,60 + 14.131,40 = 35.200,00;
35.200,00 + 24.800,00 = 60.000,00. Art. 76.1.º: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620 y
570 + 4.620 = 5.190; 150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440; 100.000 × 13,5 % = 13.500 y
22.440 + 13.500 = 35.940; las amplitudes encadenan 0 + 6.000 = 6.000, 6.000 + 44.000 = 50.000,
50.000 + 150.000 = 200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso.

```catala
#[test]
declaration scope Test_Galicia_Art_4_Table_Transcription:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Art_4_Table_Transcription:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,985.35 -- applicable_rate: 9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,985.35 -- bracket_width: Present content $8,083.25 -- applicable_rate: 11.65% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $21,068.60 -- bracket_width: Present content $14,131.40 -- applicable_rate: 14.9% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.4% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]

#[test]
declaration scope Test_Galicia_Art_76_Table_Transcription:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Art_76_Table_Transcription:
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

## 2. `GaliciaMinimumAllocation` — art. 56.2 LIRPF

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base.

```catala
#[test]
declaration scope Test_Galicia_Minimum_Split_General_Base_Above_Minimum:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.789: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $5,789.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Galicia_Minimum_Split_General_Base_Below_Minimum:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.789: 2.000 en la general y 5.789 - 2.000 = 3.789 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,789.00

#[test]
declaration scope Test_Galicia_Minimum_Split_Without_General_Base:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,789.00

#[test]
declaration scope Test_Galicia_Minimum_Split_General_Base_Equals_Minimum:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos párrafos dan el mismo reparto, 5.789 y 0.
  definition result.general_taxable_base equals $5,789.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $5,789.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Galicia_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,789.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,788.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $5,788.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_Galicia_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.789 - 1.000 = 4.789 de resto, pero la base del ahorro solo tiene 2.000: el mínimo
  # no puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_Galicia_Minimum_Split_Without_Any_Base:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_Galicia_Minimum_Split_Without_Minimum:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_Without_Minimum:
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
declaration scope Test_Galicia_Minimum_Split_Negative_General_Base:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,789.00
```

## 3. `GaliciaGeneralScale` — art. 4 y 74.1.1.º: fronteras de los cuatro límites

Escala del art. 4 aplicada a la base liquidable general, con el mínimo de `$5,789.00`, cuya parte en
la base general es la propia base cuando esta no lo alcanza. La minoración del número 2.º es
`escala($5,789.00) = 5.789 × 9 % = $521.01`.

Umbrales `$0.00`, `$12,985.35`, `$21,068.60`, `$35,200.00` y `$60,000.00`; cada uno en `u - $0.01`, `u`
y `u + $0.01`, más la base `$0.00` y `$0.01`. Cálculo a mano:

- `u = $12,985.35`: escala = 12.985,35 × 9 % = 1.168,6815 → 1.168,68; cuota = 1.168,68 - 521,01 =
  647,67. En 12.985,34 el producto es 1.168,6806 → 1.168,68; en 12.985,36 el exceso del segundo tramo
  es 0,01 × 11,65 % = 0,001165 € → 0,00. La cuota es la misma en los tres puntos.
- `u = $21,068.60`: escala = 2.110,38 (columna del BOE); cuota = 2.110,38 - 521,01 = 1.589,37. En
  21.068,59: 8.083,24 × 11,65 % = 941,697 → 941,70 y 1.168,68 + 941,70 = 2.110,38. En 21.068,61:
  2.110,38 + 0,00 = 2.110,38.
- `u = $35,200.00`: escala = 4.215,96; cuota = 4.215,96 - 521,01 = 3.694,95. En 35.199,99:
  14.131,39 × 14,90 % = 2.105,577 → 2.105,58 y la suma es 4.215,96. En 35.200,01:
  4.215,96 + 0,00184 € → 4.215,96.
- `u = $60,000.00`: escala = 8.779,16; cuota = 8.779,16 - 521,01 = 8.258,15. En 59.999,99:
  24.799,99 × 18,40 % = 4.563,198 → 4.563,20 y la suma es 8.779,16. En 60.000,01:
  8.779,16 + 0,00225 € → 8.779,16.
- Último tramo «En adelante»: base 100.000 → 8.779,16 + 40.000 × 22,50 % = 8.779,16 + 9.000,00 =
  17.779,16; cuota = 17.779,16 - 521,01 = 17.258,15.

```catala
#[test]
declaration scope Test_Galicia_General_Scale_Base_0_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_General_Scale_Base_0_01:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_0_01:
  # 0,01 × 9 % = 0,0009 € → las dos escalas dan $0.00: no hay cuota por debajo del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_General_Scale_Base_12985_35_minus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_12985_35_minus_001:
  definition result.general_taxable_base equals $12,985.34
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $647.67

#[test]
declaration scope Test_Galicia_General_Scale_Base_12985_35:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_12985_35:
  definition result.general_taxable_base equals $12,985.35
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $647.67

#[test]
declaration scope Test_Galicia_General_Scale_Base_12985_35_plus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_12985_35_plus_001:
  definition result.general_taxable_base equals $12,985.36
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $647.67

#[test]
declaration scope Test_Galicia_General_Scale_Base_21068_60_minus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_21068_60_minus_001:
  definition result.general_taxable_base equals $21,068.59
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,589.37

#[test]
declaration scope Test_Galicia_General_Scale_Base_21068_60:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_21068_60:
  definition result.general_taxable_base equals $21,068.60
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,589.37

#[test]
declaration scope Test_Galicia_General_Scale_Base_21068_60_plus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_21068_60_plus_001:
  definition result.general_taxable_base equals $21,068.61
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,589.37

#[test]
declaration scope Test_Galicia_General_Scale_Base_35200_00_minus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_35200_00_minus_001:
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,694.95

#[test]
declaration scope Test_Galicia_General_Scale_Base_35200_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,694.95

#[test]
declaration scope Test_Galicia_General_Scale_Base_35200_00_plus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_35200_00_plus_001:
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,694.95

#[test]
declaration scope Test_Galicia_General_Scale_Base_60000_00_minus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_60000_00_minus_001:
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,258.15

#[test]
declaration scope Test_Galicia_General_Scale_Base_60000_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,258.15

#[test]
declaration scope Test_Galicia_General_Scale_Base_60000_00_plus_001:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_60000_00_plus_001:
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,258.15

#[test]
declaration scope Test_Galicia_General_Scale_Base_100000_00_Open_Bracket:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_Base_100000_00_Open_Bracket:
  # Tramo «En adelante» al 22,50 %: 8.779,16 + 40.000 × 22,50 % = 17.779,16; - 521,01 = 17.258,15.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,258.15
```

## 4. `GaliciaGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; tomar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero.

```catala
#[test]
declaration scope Test_Galicia_General_Scale_General_Base_Equals_Minimum:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_General_Base_Equals_Minimum:
  # Escala(5.789) - escala(5.789) = 521,01 - 521,01 = 0,00; el tipo medio es 0,00 / 5.789.
  definition result.general_taxable_base equals $5,789.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_Galicia_General_Scale_General_Base_Below_Minimum:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_General_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.789: la parte del mínimo en la base general es 2.000 (art. 56.2),
  # y escala(2.000) - escala(2.000) = 180,00 - 180,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Average_Rate_Base_12985_35:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Average_Rate_Base_12985_35:
  # 647,67 / 12.985,35 = 0,0498768... → 0,0499 (cuatro decimales de fracción, ADR 003 §3.e.2).
  definition result.general_taxable_base equals $12,985.35
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0499

#[test]
declaration scope Test_Galicia_Average_Rate_Base_21068_60:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Average_Rate_Base_21068_60:
  # 1.589,37 / 21.068,60 = 0,0754371... → 0,0754.
  definition result.general_taxable_base equals $21,068.60
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0754

#[test]
declaration scope Test_Galicia_Average_Rate_Base_35200_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Average_Rate_Base_35200_00:
  # 3.694,95 / 35.200,00 = 0,1049701... → 0,1050.
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1050

#[test]
declaration scope Test_Galicia_Average_Rate_Base_60000_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Average_Rate_Base_60000_00:
  # 8.258,15 / 60.000,00 = 0,1376358... → 0,1376.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1376

#[test]
declaration scope Test_Galicia_Average_Rate_Base_100000_00:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Average_Rate_Base_100000_00:
  # 17.258,15 / 100.000,00 = 0,1725815 → 0,1726.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1726
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4).

```catala
#[test]
declaration scope Test_Galicia_Average_Rate_Without_General_Base:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

## 5. `GaliciaGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos
no tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total se
minora en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo
personal y familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como
consecuencia de tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus tres escalones: la regla
general del art. 74.1 es la que vale salvo que concurran a la vez todas las condiciones del art. 75
(anualidades positivas e inferiores a la base, e hijos sin derecho al mínimo por descendientes). Con el
mínimo de `$5.789,00` la minoración es `escala($7,769.00) = 7.769 × 9 % = $699.21`; con mínimo nulo es
`escala($1,980.00) = 1.980 × 9 % = $178.20`.

- Anualidades de `$10,000.00` sobre base `$40,000.00`: escala(10.000) = 10.000 × 9 % = 900,00;
  escala(30.000) = 1.168,68 + 8.083,25 × 11,65 % (941,70) + 8.931,40 × 14,90 % (1.330,78) = 3.441,16;
  la suma es 900,00 + 3.441,16 = 4.341,16 y la minoración 699,21, luego la cuota es **3.641,95**.
- Sin la especialidad (hijos con derecho al mínimo por descendientes, anualidades iguales o superiores
  a la base, o anualidades nulas) la cuota es la del art. 74.1: escala(40.000) = 1.168,68 + 941,70 +
  2.105,58 + 4.800 × 18,40 % (883,20) = 5.099,16; menos 521,01 → **4.578,15**.
- Anualidades de `$39,999.99`: escala(39.999,99) = 5.099,16 (el céntimo que falta aporta 0,00184 € →
  0,00) y escala(0,01) = 0,00; 5.099,16 - 699,21 → **4.399,95**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 45,00 + 45,00 = 90,00 y la minoración es escala(2.980) = 268,20, luego
  la cuota no puede ser negativa → **$0.00**.
- Umbral `$1,980.00` aislado: con mínimo nulo, la minoración es escala(1.980,00) = 178,20 y la cuota es
  900,00 + 3.441,16 - 178,20 → **4.162,96**.

```catala
#[test]
declaration scope Test_Galicia_Food_Annuities_Specialty_Applies:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,641.95

#[test]
declaration scope Test_Galicia_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo
  # del art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,578.15

#[test]
declaration scope Test_Galicia_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,578.15

#[test]
declaration scope Test_Galicia_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,578.15

#[test]
declaration scope Test_Galicia_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,399.95

#[test]
declaration scope Test_Galicia_Food_Annuities_Zero_Amount:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.regional_minimum_in_general_base equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,578.15

#[test]
declaration scope Test_Galicia_Food_Annuities_Quota_Never_Negative:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope Galicia_scale.GaliciaGeneralScale

scope Test_Galicia_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo autonómico la minoración del art. 75 es escala(1.980,00) = 178,20, el valor
  # exacto del incremento que el precepto añade a la parte del mínimo en la base general.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,162.96
```

## 6. `GaliciaSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con el mínimo del art. 4 bis en la base del ahorro, `escala($5,789.00)` =
5.789 × 9,5 % = 549,955 → **$549.96** (mitad de céntimo, alejándose de cero).

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`,
más `$0.00`, `$0.01` y el tramo «En adelante». Cálculo a mano, con la columna del BOE y la minoración
de 549,96: 570,00 - 549,96 = **20,04**; 5.190,00 - 549,96 = **4.640,04**; 22.440,00 - 549,96 =
**21.890,04**; 35.940,00 - 549,96 = **35.390,04**; en 400.000, 35.940,00 + 100.000 × 15 % = 50.940,00 -
549,96 = **50.390,04**. En `u - $0.01` el tramo que se abre aporta 0,01 × tipo = 0,00115 € /
0,00105 € / 0,00135 € → `$0.00`, y en `u + $0.01` el exceso aporta lo mismo, de modo que la cuota no
se mueve alrededor del límite.

```catala
#[test]
declaration scope Test_Galicia_Savings_Scale_Base_0_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_0_01:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 € → $0.00 en las dos escalas.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_6000_00_minus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_6000_00_minus_001:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $20.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_6000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $20.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_6000_00_plus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_6000_00_plus_001:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $20.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_50000_00_minus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_50000_00_minus_001:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $4,640.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_50000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $4,640.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_50000_00_plus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_50000_00_plus_001:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $4,640.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_200000_00_minus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_200000_00_minus_001:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $21,890.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_200000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $21,890.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_200000_00_plus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_200000_00_plus_001:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $21,890.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_300000_00_minus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_300000_00_minus_001:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $35,390.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_300000_00:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $35,390.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_300000_00_plus_001:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_300000_00_plus_001:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $35,390.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Base_400000_00_Open_Bracket:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Base_400000_00_Open_Bracket:
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,789.00
  assertion result.regional_savings_gross_tax = $50,390.04

#[test]
declaration scope Test_Galicia_Savings_Scale_Without_Regional_Minimum:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Without_Regional_Minimum:
  # Mínimo autonómico nulo: la cuota es la escala del art. 76.1.º sin minoración (5.190,00).
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_Galicia_Savings_Scale_Minimum_Equals_Base:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Scale_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(6.000) - escala(6.000) = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 7. `GaliciaGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y
del ahorro, respectivamente».

- Base general `$40,000.00` y base del ahorro `$10,000.00` con mínimo `$5,789.00`: el mínimo entero va
  a la general (art. 56.2), luego la cuota general es 5.099,16 - 521,01 = **4.578,15** y la del ahorro
  570,00 + 4.000 × 10,50 % (420,00) = **990,00**; total **5.568,15**.
- Base general `$2,000.00` y del ahorro `$10,000.00`: el mínimo se reparte 2.000 / 3.789, la cuota
  general es 180,00 - 180,00 = **0,00** y la del ahorro 990,00 - (3.789 × 9,5 % = 359,955 → 359,96) =
  **630,04**; total **630,04**.
- Sin base general y `$10,000.00` de ahorro, el mínimo va íntegro al ahorro (párrafo tercero):
  990,00 - 549,96 = **440,04**.
- Base general `$30,000.00` con anualidades de `$5,000.00` y base del ahorro `$20,000.00`: del art. 75,
  escala(5.000) + escala(25.000) = 450,00 + (1.168,68 + 941,70 + 585,78) = 450,00 + 2.696,16 = 3.146,16,
  menos escala(7.769) = 699,21 → **2.446,95**; el ahorro es 570,00 + 14.000 × 10,50 % = **2.040,00**;
  total **4.486,95**.

```catala
#[test]
declaration scope Test_Galicia_Gross_Tax_General_And_Savings_Base:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_Galicia_Gross_Tax_General_And_Savings_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,578.15
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,568.15

#[test]
declaration scope Test_Galicia_Gross_Tax_General_Base_Below_Minimum:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_Galicia_Gross_Tax_General_Base_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $630.04
  assertion result.regional_gross_tax = $630.04

#[test]
declaration scope Test_Galicia_Gross_Tax_Without_General_Base:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_Galicia_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $440.04
  assertion result.regional_gross_tax = $440.04

#[test]
declaration scope Test_Galicia_Gross_Tax_With_Food_Annuities:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_Galicia_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,446.95
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,486.95

#[test]
declaration scope Test_Galicia_Gross_Tax_Without_Any_Base:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_Galicia_Gross_Tax_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Gross_Tax_Negative_General_Base:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_Galicia_Gross_Tax_Negative_General_Base:
  # Clase de entrada `negative_money`: base general negativa (arts. 48.a y 50.3 LIRPF), mínimo
  # íntegro en la base del ahorro y cuota general cero.
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,789.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $440.04
  assertion result.regional_gross_tax = $440.04
```

## 8. Clases de entrada sobre la lista de tramos: vacía y de un solo tramo

`Fiscal_math.ProgressiveScale` es la aritmética a la que `GaliciaGeneralScale` y
`GaliciaSavingsScale` delegan la tabla (su contrato está en `src/core/fiscal_math.catala_en.md` §2–3).
Una lista vacía no aporta ningún tramo y una lista de un solo tramo con amplitud `Absent` es un tipo
único, que es la forma que tendría una escala autonómica de un solo tramo.

```catala
#[test]
declaration scope Test_Galicia_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Galicia_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_Galicia_ProgressiveScale_Single_Absent_Bracket:
  # Un solo tramo desde $0.00 sin techo: la cuota es 22,50 % de la base = 7.920,00.
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $7,920.00
```

## 9. Saneamiento de la tanda 2B — el mínimo del ahorro nunca es negativo

El art. 56.2 reparte el mínimo entre las dos bases y el art. 76.1.2.º resta la cuota de la escala
sobre la parte del ahorro. Esa parte se acota por arriba con la base del ahorro —es, por definición,
una parte de la base— y por abajo con `$0`, porque el importe que se resta en el art. 76 no puede
convertirse en una suma cuando el dato del llamador llega fuera de dominio. Los arts. 50.1 y 50.2
LIRPF describen la base del ahorro como un saldo positivo, de modo que una base del ahorro negativa es
la clase de entrada `negative_money` y no un supuesto regulado.

Cálculo a mano con el mínimo de `$4,000.00` y base general de `$30,000.00`: el mínimo forma parte de
la base general por sus `$4,000.00` y el resto (`$0.00`) es la parte del ahorro. La tabla del art. 4
da escala(30.000,00) = 1.168,68 + 941,70 + (30.000,00 − 21.068,60) × 14,9 % = 3.441,16, y
escala(4.000,00) = 4.000,00 × 9 % = 360,00, luego la cuota general es 3.081,16.

```catala
#[test]
declaration scope Test_Galicia_Minimum_Split_Negative_Savings_Base:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_Negative_Savings_Base:
  # Base general −1.500,00 (párrafo tercero del art. 56.2) y base del ahorro −800,00: el
  # mínimo de 4.000,00 pasa íntegro al ahorro y la parte que cabe en una base negativa es
  # 0,00; con solo el recorte superior el importe sería −800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

Una base del ahorro negativa con base general positiva deja la cuota del ahorro en cero y la íntegra
autonómica en la sola cuota general: 3.441,16 (escala de 30.000,00) − 360,00 (escala del mínimo de
4.000,00) = 3.081,16.

```catala
#[test]
declaration scope Test_Galicia_Gross_Tax_Negative_Savings_Base:
  output result scope Galicia_scale.GaliciaGrossTax

scope Test_Galicia_Gross_Tax_Negative_Savings_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,081.16
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,081.16
```

Un mínimo que supera la base del ahorro positiva: 4.000,00 de mínimo con base general 0,00 y base
del ahorro 2.500,00 deja la parte del mínimo en toda la base (2.500,00) y las dos aplicaciones de la
escala del art. 76 dan el mismo importe, 2.500,00 × 9,5 % = 237,50, luego la cuota es 0,00.

```catala
#[test]
declaration scope Test_Galicia_Savings_Minimum_Above_Savings_Base:
  output result scope Galicia_scale.GaliciaSavingsScale

scope Test_Galicia_Savings_Minimum_Above_Savings_Base:
  definition result.savings_taxable_base equals $2,500.00
  definition result.regional_minimum_in_savings_base equals $2,500.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_Galicia_Minimum_Split_Exceeding_Savings_Base:
  output result scope Galicia_scale.GaliciaMinimumAllocation

scope Test_Galicia_Minimum_Split_Exceeding_Savings_Base:
  # El resto del mínimo (4.000,00) supera la base del ahorro (2.500,00): la parte del
  # ahorro es toda la base y no el resto.
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $2,500.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $2,500.00
```
