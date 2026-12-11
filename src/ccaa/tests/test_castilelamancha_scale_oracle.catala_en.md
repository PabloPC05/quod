> Using CastileLaMancha_scale
> Using Fiscal_math

# Tests (Oracle) — W2-CM-01 Escala autonómica del IRPF: cuota íntegra de la base general y del ahorro

Oracle ciego del ticket `W2-CM-01` (art. 13 bis de la Ley 8/2013 de Castilla-La Mancha y arts. 56.2,
73, 74, 75 y 76 LIRPF). Los valores esperados de este fichero están deducidos a mano del texto
fijado, con la aritmética escrita junto a cada caso, y **no** proceden de ninguna ejecución del
módulo (`AGENTS.md` §5.2).

Texto fijado: `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (BOE-A-2014-1368, commit
`48d5294f256160c6c3bca73b014a17696f623da0`) para el art. 13 bis, y
`sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764) para los arts. 56.2, 57.1, 73,
74, 75 y 76 LIRPF. La interfaz que se prueba es la `catala-metadata` congelada en
`docs/wave2_backlog/castilla_la_mancha.json`, con huella
`9ed89ade18893c0fb0f7f47452ff949a5900b968e2bf36f5aa0f74f0684ca65b`.

Convenciones que fijan los valores esperados:

- **Redondeo por operación de `money`** (`src/core/fiscal_math.catala_en.md` §4 y ADR 003 §3.d): cada
  producto y cada suma redondean al céntimo alejándose de cero. La cuota de una escala es la suma de
  importes ya redondeados y no el redondeo de la suma exacta; por eso un exceso de `$0.01` en el
  tramo al 9,5 % aporta 0,00095 € → `$0.00` y la cuota no se mueve entre `u - $0.01`, `u` y
  `u + $0.01`.
- **El límite de cada tramo pertenece al tramo inferior** (ADR 003 §1.2): en `u` la cuota es
  exactamente la de la columna «Cuota íntegra – Euros» del BOE.
- **La cuota es la resta de dos importes de escala** (ADR 003 §3.c.2): `escala(base) −
  escala(parte de la base correspondiente al mínimo)`; los dos son ya importes legales redondeados al
  céntimo por `Fiscal_math.ProgressiveScale` y la resta es exacta.
- **Tipo medio como fracción en `[0, 1]`**, redondeado una sola vez a cuatro decimales de fracción
  (ADR 003 §3.e.2), y **`Absent` cuando la base liquidable general es cero** (ADR 003 §3.e.4).
- **Mínimo de referencia `$5,550.00`**: Castilla-La Mancha **no** aprueba importes propios del art.
  56.3 LIRPF (la Ley 8/2013 solo regula deducciones en sus arts. 1 a 12 nonies y la escala en el art.
  13 bis), así que el mínimo personal y familiar autonómico es el estatal. El mínimo del
  contribuyente del art. 57.1 LIRPF es «5.550 euros anuales» y es el valor que los casos aportan como
  `regional_personal_and_family_allowance`, junto con la parte que le corresponde en cada base según
  el art. 56.2. Por eso `escala($5,550.00) = 5.550 × 9,5 % = $527.25` es la minoración de referencia
  de la escala general y de la del ahorro.
- **Art. 74.1.2.º minora por la *parte* del mínimo en la base general**, no por el mínimo total
  (véase el apartado 4). El `input` del mínimo total no interviene en ninguna operación de la escala.
- **Art. 75** solo entra cuando concurren a la vez sus tres condiciones; en cualquier otro caso
  prevalece la regla general del art. 74.1 (véase el apartado 5 y la duda D-CM-01-04).

## 1. Las tablas del texto fijado

Artículo 13 bis de la Ley 8/2013, copiado literalmente de
`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md` (líneas 705-712):

|  |  |  |  |
| --- | --- | --- | --- |
| Base liquidable – Hasta euros | Cuota íntegra – Euros | Resto base liquidable – Hasta euros | Tipo aplicable – Porcentaje |
| 0 | 0 | 12.450,00 | 9,50 |
| 12.450,00 | 1.182,75 | 7.750,00 | 12,00 |
| 20.200,00 | 2.112,75 | 15.000,00 | 15,00 |
| 35.200,00 | 4.362,75 | 24.800,00 | 18,50 |
| 60.000,00 | 8.950,75 | En adelante | 22,50 |

Artículo 76.1.º LIRPF, copiado literalmente de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`
(líneas 2674-2680):

| Base liquidable del ahorro – Hasta euros | Cuota íntegra – Euros | Resto base liquidable del ahorro – Hasta euros | Tipo aplicable – Porcentaje |
| --- | --- | --- | --- |
| 0 | 0 | 6.000 | 9,5 |
| 6.000,00 | 570 | 44.000 | 10,5 |
| 50.000,00 | 5.190 | 150.000 | 11,5 |
| 200.000,00 | 22.440 | 100.000 | 13,5 |
| 300.000,00 | 35.940 | En adelante | 15 |

Coherencia de las dos columnas «Cuota íntegra» (es la prueba aritmética de que el límite pertenece al
tramo inferior, ADR 003 §1.2). Art. 13 bis: 12.450,00 × 9,50 % = 1.182,75; 7.750,00 × 12,00 % = 930,00
y 1.182,75 + 930,00 = 2.112,75; 15.000,00 × 15,00 % = 2.250,00 y 2.112,75 + 2.250,00 = 4.362,75;
24.800,00 × 18,50 % = 4.588,00 y 4.362,75 + 4.588,00 = 8.950,75. Las amplitudes encadenan:
0 + 12.450,00 = 12.450,00; 12.450,00 + 7.750,00 = 20.200,00; 20.200,00 + 15.000,00 = 35.200,00;
35.200,00 + 24.800,00 = 60.000,00. Art. 76.1.º: 6.000 × 9,5 % = 570; 44.000 × 10,5 % = 4.620 y
570 + 4.620 = 5.190; 150.000 × 11,5 % = 17.250 y 5.190 + 17.250 = 22.440; 100.000 × 13,5 % = 13.500 y
22.440 + 13.500 = 35.940; las amplitudes encadenan 0 + 6.000 = 6.000, 6.000 + 44.000 = 50.000,
50.000 + 150.000 = 200.000 y 200.000 + 100.000 = 300.000.

Las dos tablas se contrastan como dato con la escala que publica cada *scope*: una errata de
transcripción en un límite, una amplitud o un tipo rompe el caso.

Los cinco primeros tramos del art. 13 bis coinciden al céntimo con los del art. 63.1 LIRPF del texto
estatal fijado, pero el art. 13 bis **acaba donde el estatal sigue**: su quinto tramo es «En
adelante» al 22,50 %, mientras que el art. 63.1 tiene un quinto tramo de 240.000,00 al 22,50 % (hasta
300.000,00, con cuota íntegra 62.950,75) y un sexto «En adelante» al 24,50 %. No es una errata
autonómica: es competencia de la Comunidad (art. 74.1.1.º LIRPF) y por eso los casos usan solo el art.
13 bis. La diferencia se ve en una base por encima de 300.000,00 y el caso
`Test_CastillaLaMancha_Oracle_General_Scale_Base_400000_00_Open_Bracket` la fija: con el art. 13 bis la
cuota es 84.923,50 y con la escala estatal sería 86.923,50.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Art_13_Bis_Table_Transcription:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Art_13_Bis_Table_Transcription:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_scale = [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $12,450.00 -- applicable_rate: 9.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $12,450.00 -- bracket_width: Present content $7,750.00 -- applicable_rate: 12% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $20,200.00 -- bracket_width: Present content $15,000.00 -- applicable_rate: 15% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $35,200.00 -- bracket_width: Present content $24,800.00 -- applicable_rate: 18.5% };
    Fiscal_math.ScaleBracket { -- bracket_floor: $60,000.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Art_76_Table_Transcription:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Art_76_Table_Transcription:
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

## 2. `CastileLaManchaMinimumAllocation` — art. 56.2 LIRPF

Art. 56.2, párrafo primero: con base liquidable general superior al mínimo, «éste formará parte de la
base liquidable general». Párrafo segundo: si la base general es inferior, el mínimo forma parte de la
general «por el importe de esta última y de la base liquidable del ahorro por el resto». Párrafo
tercero: sin base general, el mínimo forma parte íntegro de la base del ahorro. El resto no puede
exceder la base del ahorro: el precepto dice que el mínimo «formará parte de» esa base y una parte no
puede exceder su todo.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_Above_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_Above_Minimum:
  # 30.000 > 5.550: el mínimo entero es parte de la base general (párrafo primero).
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_Below_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_Below_Minimum:
  # 2.000 < 5.550: 2.000 en la general y 5.550 - 2.000 = 3.550 en la del ahorro.
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $2,000.00
  assertion result.regional_minimum_in_savings_base = $3,550.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_Without_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_Without_General_Base:
  # Sin base general, el mínimo va íntegro a la base del ahorro (párrafo tercero).
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_Equals_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_Equals_Minimum:
  # Base general igual al mínimo: los dos primeros párrafos dan el mismo reparto, 5.550 y 0.
  definition result.general_taxable_base equals $5,550.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,550.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_General_Base_One_Cent_Below_Minimum:
  # Frontera del párrafo segundo en u = $5,550.00, un céntimo por debajo: el resto es 0,01.
  definition result.general_taxable_base equals $5,549.99
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $5,549.99
  assertion result.regional_minimum_in_savings_base = $0.01

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_Savings_Base_Below_Remainder:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_Savings_Base_Below_Remainder:
  # 5.550 - 1.000 = 4.550 de resto, pero la base del ahorro solo tiene 2.000: el mínimo no
  # puede formar parte de una base por más de su importe.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $2,000.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_Savings_Base_Equals_Remainder:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_Savings_Base_Equals_Remainder:
  # 5.550 - 1.000 = 4.550 y la base del ahorro es exactamente 4.550: el resto cabe entero.
  definition result.general_taxable_base equals $1,000.00
  definition result.savings_taxable_base equals $4,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $1,000.00
  assertion result.regional_minimum_in_savings_base = $4,550.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_Without_Any_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_Without_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_Without_Minimum:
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
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_Negative_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_Negative_General_Base:
  definition result.general_taxable_base equals -$5,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $5,550.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Minimum_Split_Negative_Savings_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaMinimumAllocation

scope Test_CastillaLaMancha_Oracle_Minimum_Split_Negative_Savings_Base:
  # Base general -1.500,00 (párrafo tercero del art. 56.2) y base del ahorro -800,00: el mínimo
  # de 4.000,00 pasa íntegro al ahorro y la parte que cabe en una base negativa es 0,00; con solo
  # el recorte superior el importe sería -800,00.
  definition result.general_taxable_base equals -$1,500.00
  definition result.savings_taxable_base equals -$800.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  assertion result.regional_minimum_in_general_base = $0.00
  assertion result.regional_minimum_in_savings_base = $0.00
```

## 3. `CastileLaManchaGeneralScale` — art. 13 bis y 74.1.1.º: fronteras de los cuatro límites

Escala del art. 13 bis aplicada a la base liquidable general, con la minoración de referencia
`escala($5,550.00) = 5.550 × 9,5 % = $527.25`.

Umbrales `$0.00`, `$12,450.00`, `$20,200.00`, `$35,200.00` y `$60,000.00`; cada uno en `u - $0.01`,
`u` y `u + $0.01`, más la base `$0.00` y `$0.01`. Cálculo a mano:

- `u = $12,450.00`: escala = 12.450,00 × 9,5 % = 1.182,75 (columna del BOE); cuota = 1.182,75 −
  527,25 = **655,50**. En 12.449,99 el producto es 1.182,74905 → 1.182,75 y el segundo tramo no
  tiene exceso; en 12.450,01 el exceso es 0,01 × 12 % = 0,0012 € → 0,00. La cuota es la misma en los
  tres puntos.
- `u = $20,200.00`: escala = 2.112,75 (columna del BOE); cuota = 2.112,75 − 527,25 = **1.585,50**. En
  20.199,99: 7.749,99 × 12 % = 929,9988 → 930,00 y 1.182,75 + 930,00 = 2.112,75. En 20.200,01:
  2.112,75 + 0,01 × 15 % = 0,0015 € → 2.112,75.
- `u = $35,200.00`: escala = 4.362,75; cuota = 4.362,75 − 527,25 = **3.835,50**. En 35.199,99:
  14.999,99 × 15 % = 2.249,9985 → 2.250,00 y 2.112,75 + 2.250,00 = 4.362,75. En 35.200,01:
  4.362,75 + 0,01 × 18,5 % = 0,00185 € → 4.362,75.
- `u = $60,000.00`: escala = 8.950,75; cuota = 8.950,75 − 527,25 = **8.423,50**. En 59.999,99:
  24.799,99 × 18,5 % = 4.587,99815 → 4.588,00 y 4.362,75 + 4.588,00 = 8.950,75. En 60.000,01:
  8.950,75 + 0,01 × 22,5 % = 0,00225 € → 8.950,75.
- Último tramo «En adelante»: base 100.000 → 8.950,75 + 40.000 × 22,5 % = 8.950,75 + 9.000,00 =
  17.950,75; cuota = 17.950,75 − 527,25 = **17.423,50**.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_0_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_0_00:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_0_01:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 € → las dos escalas dan $0.00: no hay cuota por debajo del céntimo.
  definition result.general_taxable_base equals $0.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.01
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_12450_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_12450_00_minus_001:
  definition result.general_taxable_base equals $12,449.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $655.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_12450_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_12450_00:
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $655.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_12450_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_12450_00_plus_001:
  definition result.general_taxable_base equals $12,450.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $655.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_20200_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_20200_00_minus_001:
  definition result.general_taxable_base equals $20,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,585.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_20200_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_20200_00:
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,585.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_20200_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_20200_00_plus_001:
  definition result.general_taxable_base equals $20,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $1,585.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_35200_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_35200_00_minus_001:
  definition result.general_taxable_base equals $35,199.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,835.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_35200_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_35200_00:
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,835.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_35200_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_35200_00_plus_001:
  definition result.general_taxable_base equals $35,200.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,835.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_60000_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_60000_00_minus_001:
  definition result.general_taxable_base equals $59,999.99
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,423.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_60000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_60000_00:
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,423.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_60000_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_60000_00_plus_001:
  definition result.general_taxable_base equals $60,000.01
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $8,423.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_100000_00_Open_Bracket:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_100000_00_Open_Bracket:
  # Tramo «En adelante» al 22,50 %: 8.950,75 + 40.000 × 22,50 % = 17.950,75; - 527,25 = 17.423,50.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $17,423.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_Base_400000_00_Open_Bracket:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_Base_400000_00_Open_Bracket:
  # El quinto tramo del art. 13 bis es «En adelante» al 22,50 %: 8.950,75 + 340.000 × 22,50 % =
  # 8.950,75 + 76.500,00 = 85.450,75; - 527,25 = 84.923,50. Con la escala estatal del art. 63.1
  # (62.950,75 hasta 300.000,00 y 24,50 % por encima) la cuota sería 86.923,50: el caso distingue
  # las dos tablas y confirma que Castilla-La Mancha no tiene el tramo del 24,50 %.
  definition result.general_taxable_base equals $400,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $84,923.50
```

## 4. `CastileLaManchaGeneralScale` — art. 74.1.2.º: la minoración es la *parte* del mínimo y art. 74.2: tipo medio

La minoración se aplica «a la parte de la base liquidable general correspondiente al mínimo personal y
familiar», no al mínimo total. Cuando la base general no alcanza el mínimo, esa parte es la base y la
cuota queda en cero; tomar el mínimo total daría una cuota negativa, que el art. 74 no permite porque
«la parte de la base liquidable general que exceda del importe del mínimo» es cero.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_General_Base_Equals_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_General_Base_Equals_Minimum:
  # Escala(5.550) - escala(5.550) = 527,25 - 527,25 = 0,00; el tipo medio es 0,00 / 5.550.
  definition result.general_taxable_base equals $5,550.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_general_average_tax_rate = Present content 0.0

#[test]
declaration scope Test_CastillaLaMancha_Oracle_General_Scale_General_Base_Below_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_General_Scale_General_Base_Below_Minimum:
  # Base 2.000 con mínimo de 5.550: la parte del mínimo en la base general es 2.000 (art. 56.2)
  # y escala(2.000) - escala(2.000) = 190,00 - 190,00 = 0,00.
  definition result.general_taxable_base equals $2,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $2,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_12450_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_12450_00:
  # 655,50 / 12.450,00 = 0,0526506... → 0,0527 (cuatro decimales de fracción, ADR 003 §3.e.2).
  definition result.general_taxable_base equals $12,450.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0527

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_20200_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_20200_00:
  # 1.585,50 / 20.200,00 = 0,0784901... → 0,0785.
  definition result.general_taxable_base equals $20,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.0785

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_35200_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_35200_00:
  # 3.835,50 / 35.200,00 = 0,1089630... → 0,109 (que es 0,1090 con los cuatro decimales).
  definition result.general_taxable_base equals $35,200.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.109

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_60000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_60000_00:
  # 8.423,50 / 60.000,00 = 0,1403916... → 0,1404.
  definition result.general_taxable_base equals $60,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1404

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_100000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Average_Rate_Base_100000_00:
  # 17.423,50 / 100.000,00 = 0,174235 → 0,1742.
  definition result.general_taxable_base equals $100,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Present content 0.1742
```

Clase de entrada `zero_divisor`: con base liquidable general cero el cociente del art. 74.2 tiene
denominador nulo y el tipo medio es `Absent` (ADR 003 §3.e.4). La base `$0.00` es además el extremo
inferior del umbral `$0` del ticket.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Average_Rate_Without_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Average_Rate_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_average_tax_rate = Absent
  assertion result.regional_general_gross_tax = $0.00
```

## 5. `CastileLaManchaGeneralScale` — art. 75 LIRPF: anualidades por alimentos a favor de los hijos

Art. 75: cuando las anualidades del art. 7.k) son inferiores a la base liquidable general y los hijos
no tienen derecho al mínimo por descendientes del art. 58, «aplicarán la escala … separadamente al
importe de las anualidades por alimentos y al resto de la base liquidable general», la cuantía total se
minora en la escala aplicada a «la parte de la base liquidable general correspondiente al mínimo
personal y familiar …, incrementado en 1.980 euros anuales», «sin que pueda resultar negativa como
consecuencia de tal minoración».

La cadena de excepciones es la del precepto y este fichero la prueba en sus tres escalones: la regla
general del art. 74.1 es la que vale salvo que concurran a la vez todas las condiciones del art. 75
(anualidades positivas e inferiores a la base, e hijos sin derecho al mínimo por descendientes). Con el
mínimo de `$5,550.00` la minoración es `escala($7,530.00) = 7.530 × 9,5 % = $715.35`; con mínimo nulo
es `escala($1,980.00) = 1.980 × 9,5 % = $188.10`.

- Anualidades de `$10,000.00` sobre base `$40,000.00`: escala(10.000) = 10.000 × 9,5 % = 950,00;
  escala(30.000) = 1.182,75 + 7.750 × 12 % (930,00) + 9.800 × 15 % (1.470,00) = 3.582,75; la suma es
  950,00 + 3.582,75 = 4.532,75 y la minoración 715,35, luego la cuota es **3.817,40**.
- Sin la especialidad (hijos con derecho al mínimo por descendientes, anualidades iguales o superiores
  a la base, o anualidades nulas) la cuota es la del art. 74.1: escala(40.000) = 4.362,75 + 4.800 ×
  18,5 % (888,00) = 5.250,75; menos 527,25 → **4.723,50**.
- Anualidades de `$39,999.99`: escala(39.999,99) = 4.362,75 + 4.799,99 × 18,5 % = 887,99815 → 888,00,
  luego 5.250,75; escala(0,01) = 0,00; 5.250,75 − 715,35 → **4.535,40**.
- Suelo en cero: base `$1,000.00`, mínimo en la base general `$1,000.00` y anualidades `$500.00`;
  escala(500) + escala(500) = 47,50 + 47,50 = 95,00 y la minoración es escala(2.980) = 283,10, luego
  la cuota no puede ser negativa → **$0.00**.
- Umbral `$1,980.00` aislado: con mínimo nulo, la minoración es escala(1.980,00) = 188,10 y la cuota
  es 4.532,75 − 188,10 → **4.344,65**.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Specialty_Applies:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Specialty_Applies:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,817.40

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Not_Applicable_With_Descendants_Allowance:
  # Primer prevalente de la cadena: el art. 75 exige que los hijos no tengan derecho al mínimo del
  # art. 58; si lo tienen, la regla general del art. 74.1 prevalece y la especialidad no entra.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals true
  assertion result.regional_general_gross_tax = $4,723.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Not_Applicable_Equals_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Not_Applicable_Equals_General_Base:
  # Segundo prevalente: las anualidades deben ser «inferiores» a la base; con igualdad no aplica.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $40,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,723.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Not_Applicable_Above_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Not_Applicable_Above_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $50,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,723.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Applicable_One_Cent_Below_General_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $39,999.99
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,535.40

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Zero_Amount:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Zero_Amount:
  # Sin anualidades que gravar aparte no hay especialidad: la cuota es la del art. 74.1.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.regional_minimum_in_general_base equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,723.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Quota_Never_Negative:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Quota_Never_Negative:
  definition result.general_taxable_base equals $1,000.00
  definition result.regional_personal_and_family_allowance equals $1,000.00
  definition result.regional_minimum_in_general_base equals $1,000.00
  definition result.food_annuities_to_children equals $500.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Food_Annuities_Subtraction_Base_Includes_1980:
  output result scope CastileLaMancha_scale.CastileLaManchaGeneralScale

scope Test_CastillaLaMancha_Oracle_Food_Annuities_Subtraction_Base_Includes_1980:
  # Sin mínimo autonómico la minoración del art. 75 es escala(1.980,00) = 188,10, el valor
  # exacto del incremento que el precepto añade a la parte del mínimo en la base general.
  definition result.general_taxable_base equals $40,000.00
  definition result.regional_personal_and_family_allowance equals $0.00
  definition result.regional_minimum_in_general_base equals $0.00
  definition result.food_annuities_to_children equals $10,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,344.65
```

## 6. `CastileLaManchaSavingsScale` — art. 76 LIRPF: escala del ahorro y su mínimo

Art. 76.1.º y 2.º: la escala del ahorro se aplica a la base liquidable del ahorro y la cuantía se
minora en la escala aplicada «a la parte de la base liquidable del ahorro correspondiente al mínimo
personal y familiar». Con el mínimo estatal en la base del ahorro, `escala($5,550.00)` =
5.550 × 9,5 % = **$527.25** (importe exacto: 5.550 × 0,095 = 527,25).

Castilla-La Mancha no ha aprobado una escala del ahorro propia (la Ley 8/2013 no contiene ninguna),
así que la tabla es la del art. 76 LIRPF del texto estatal fijado, que es competencia estatal y no
autonómica.

Umbrales `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` en `u - $0.01`, `u` y `u + $0.01`,
más `$0.00`, `$0.01` y el tramo «En adelante». Cálculo a mano, con la columna del BOE y la minoración
de 527,25: 570,00 − 527,25 = **42,75**; 5.190,00 − 527,25 = **4.662,75**; 22.440,00 − 527,25 =
**21.912,75**; 35.940,00 − 527,25 = **35.412,75**; en 400.000, 35.940,00 + 100.000 × 15 % = 50.940,00 −
527,25 = **50.412,75**. En `u - $0.01` el tramo que se abre aporta 0,01 × tipo = 0,00115 € /
0,00105 € / 0,00135 € → `$0.00`, y en `u + $0.01` el exceso aporta lo mismo, de modo que la cuota no
se mueve alrededor del límite.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_0_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_0_00:
  definition result.savings_taxable_base equals $0.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_0_01:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_0_01:
  # 0,01 × 9,5 % = 0,00095 € → 0,00 en las dos escalas: la cuota no llega al céntimo.
  definition result.savings_taxable_base equals $0.01
  definition result.regional_minimum_in_savings_base equals $0.01
  assertion result.regional_savings_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_6000_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_6000_00_minus_001:
  definition result.savings_taxable_base equals $5,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_6000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_6000_00:
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_6000_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_6000_00_plus_001:
  definition result.savings_taxable_base equals $6,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $42.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_50000_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_50000_00_minus_001:
  definition result.savings_taxable_base equals $49,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_50000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_50000_00:
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_50000_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_50000_00_plus_001:
  definition result.savings_taxable_base equals $50,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $4,662.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_200000_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_200000_00_minus_001:
  definition result.savings_taxable_base equals $199,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_200000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_200000_00:
  definition result.savings_taxable_base equals $200,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_200000_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_200000_00_plus_001:
  definition result.savings_taxable_base equals $200,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $21,912.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_300000_00_minus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_300000_00_minus_001:
  definition result.savings_taxable_base equals $299,999.99
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_300000_00:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_300000_00:
  definition result.savings_taxable_base equals $300,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_300000_00_plus_001:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_300000_00_plus_001:
  definition result.savings_taxable_base equals $300,000.01
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $35,412.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_400000_00_Open_Bracket:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Base_400000_00_Open_Bracket:
  definition result.savings_taxable_base equals $400,000.00
  definition result.regional_minimum_in_savings_base equals $5,550.00
  assertion result.regional_savings_gross_tax = $50,412.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Without_Regional_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Without_Regional_Minimum:
  # Mínimo autonómico nulo: la cuota es la escala del art. 76.1.º sin minoración (5.190,00).
  definition result.savings_taxable_base equals $50,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $5,190.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Minimum_Equals_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Minimum_Equals_Base:
  # La minoración se aplica a la parte del mínimo en esta base: escala(6.000) - escala(6.000) = 0.
  definition result.savings_taxable_base equals $6,000.00
  definition result.regional_minimum_in_savings_base equals $6,000.00
  assertion result.regional_savings_gross_tax = $0.00
```

Clase de entrada `negative_money` en la escala del ahorro: art. 76.1.º no fija un suelo en cero para
la cuota, pero `ProgressiveScale` recorta cada tramo en `$0` y una base negativa no aporta cuota; con
la parte del mínimo también en cero, la cuota del ahorro es `$0.00`.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Savings_Scale_Negative_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaSavingsScale

scope Test_CastillaLaMancha_Oracle_Savings_Scale_Negative_Base:
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_minimum_in_savings_base equals $0.00
  assertion result.regional_savings_gross_tax = $0.00
```

## 7. `CastileLaManchaGrossTax` — art. 73 LIRPF: suma de las dos cuotas íntegras

Art. 73: «La cuota íntegra autonómica del Impuesto será la suma de las cuantías resultantes de aplicar
los tipos de gravamen, a los que se refieren los artículos 74 y 76 …, a la base liquidable general y
del ahorro, respectivamente».

- Base general `$40,000.00` y base del ahorro `$10,000.00` con mínimo `$5,550.00`: el mínimo entero va
  a la general (art. 56.2), luego la cuota general es 5.250,75 − 527,25 = **4.723,50** y la del ahorro
  570,00 + 4.000 × 10,50 % (420,00) = **990,00**; total **5.713,50**.
- Base general `$2,000.00` y del ahorro `$10,000.00`: el mínimo se reparte 2.000 / 3.550, la cuota
  general es 190,00 − 190,00 = **0,00** y la del ahorro 990,00 − (3.550 × 9,5 % = 337,25) =
  **652,75**; total **652,75**.
- Sin base general y `$10,000.00` de ahorro, el mínimo va íntegro al ahorro (párrafo tercero):
  990,00 − 527,25 = **462,75**.
- Base general `$30,000.00` con anualidades de `$5,000.00` y base del ahorro `$20,000.00`: del art. 75,
  escala(5.000) + escala(25.000) = 475,00 + (1.182,75 + 930,00 + 720,00) = 475,00 + 2.832,75 =
  3.307,75, menos escala(7.530) = 715,35 → **2.592,40**; el ahorro es 570,00 + 14.000 × 10,50 % =
  **2.040,00**; total **4.632,40**.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Gross_Tax_General_And_Savings_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CastillaLaMancha_Oracle_Gross_Tax_General_And_Savings_Base:
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $4,723.50
  assertion result.regional_savings_gross_tax = $990.00
  assertion result.regional_gross_tax = $5,713.50

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Gross_Tax_General_Base_Below_Minimum:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CastillaLaMancha_Oracle_Gross_Tax_General_Base_Below_Minimum:
  definition result.general_taxable_base equals $2,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $652.75
  assertion result.regional_gross_tax = $652.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Gross_Tax_Without_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CastillaLaMancha_Oracle_Gross_Tax_Without_General_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $462.75
  assertion result.regional_gross_tax = $462.75

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Gross_Tax_With_Food_Annuities:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CastillaLaMancha_Oracle_Gross_Tax_With_Food_Annuities:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals $20,000.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $5,000.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $2,592.40
  assertion result.regional_savings_gross_tax = $2,040.00
  assertion result.regional_gross_tax = $4,632.40

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Gross_Tax_Without_Any_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CastillaLaMancha_Oracle_Gross_Tax_Without_Any_Base:
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.regional_personal_and_family_allowance equals $5,550.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $0.00
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_Gross_Tax_Negative_General_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CastillaLaMancha_Oracle_Gross_Tax_Negative_General_Base:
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
autonómica en la sola cuota general: 3.582,75 (escala de 30.000,00) − 380,00 (escala del mínimo de
4.000,00) = 3.202,75.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_Gross_Tax_Negative_Savings_Base:
  output result scope CastileLaMancha_scale.CastileLaManchaGrossTax

scope Test_CastillaLaMancha_Oracle_Gross_Tax_Negative_Savings_Base:
  definition result.general_taxable_base equals $30,000.00
  definition result.savings_taxable_base equals -$1,000.00
  definition result.regional_personal_and_family_allowance equals $4,000.00
  definition result.food_annuities_to_children equals $0.00
  definition result.children_entitled_to_descendants_allowance equals false
  assertion result.regional_general_gross_tax = $3,202.75
  assertion result.regional_savings_gross_tax = $0.00
  assertion result.regional_gross_tax = $3,202.75
```

## 8. Clase de entrada sobre la lista de tramos: vacía y de un solo tramo

`Fiscal_math.ProgressiveScale` es la aritmética a la que `CastileLaManchaGeneralScale` y
`CastileLaManchaSavingsScale` delegan la tabla (su contrato está en `src/core/fiscal_math.catala_en.md`
§2–3). Una lista vacía no aporta ningún tramo y una lista de un solo tramo con amplitud `Absent` es un
tipo único, que es la forma que tendría una escala autonómica de un solo tramo. Las dos listas de este
módulo son de cinco tramos, así que los dos extremos del recorrido se prueban sobre el scope genérico.

```catala
#[test]
declaration scope Test_CastillaLaMancha_Oracle_ProgressiveScale_Empty_List:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastillaLaMancha_Oracle_ProgressiveScale_Empty_List:
  definition scale.scale_brackets equals []
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $0.00

#[test]
declaration scope Test_CastillaLaMancha_Oracle_ProgressiveScale_Single_Absent_Bracket:
  output scale scope Fiscal_math.ProgressiveScale

scope Test_CastillaLaMancha_Oracle_ProgressiveScale_Single_Absent_Bracket:
  # Un solo tramo desde $0.00 sin techo: la cuota es 22,5 % de la base = 7.920,00.
  definition scale.scale_brackets equals [
    Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 22.5% }
  ]
  definition scale.base_amount equals $35,200.00
  assertion scale.scale_gross_tax = $7,920.00
```
