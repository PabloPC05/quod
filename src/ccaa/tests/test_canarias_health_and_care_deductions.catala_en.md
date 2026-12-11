> Using Canarias_health_and_care_deductions
> Using Fiscal_types

# Tests (Coder) — W2-CA-17 Deducciones por gasto de enfermedad, por familiares dependientes con
# discapacidad y por cuotas de empleados del hogar

Los trece umbrales del ticket, cada uno en `u - 0,01`, `u` y `u + 0,01`:

- **500,00 euros** del art. 16 ter.1 en tributación individual: 499,99 (base 4.166,58 × 12 %),
  500,00 (4.167,00 × 12 % = 500,04, que el tope recorta) y 500,01 (4.166,75 × 12 %, que el tope deja
  en 500,00). El producto de 500,01 se ve además sin recortar en la tributación conjunta, cuyo tope es
  700,00 euros.
- **700,00 euros** del art. 16 ter.1 en tributación conjunta: 699,99 (5.833,25 × 12 %), 700,00
  (5.833,33 × 12 %) y 700,01 (5.833,42 × 12 %, que el tope deja en 700,00).
- **600,00 euros**, el tope individual incrementado del art. 16 ter.1, párrafo cuarto: 599,99
  (4.999,92 × 12 %), 600,00 (5.000,00 × 12 %) y 600,01 (5.000,08 × 12 %, que el tope deja en 600,00).
- **150,00 euros** del art. 16 ter.4: 149,99 (1.249,92 × 12 %), 150,00 (1.250,00 × 12 %) y 150,01
  (1.250,08 × 12 %, que el tope deja en 150,00).
- **100,00 euros**, el incremento del art. 16 ter.1: el umbral se prueba de dos maneras. En la propia
  deducción, 99,99 (833,25 × 12 %), 100,00 (833,33 × 12 %) y 100,01 (833,42 × 12 %). Y en el salto del
  tope, que es lo que la ley mide: la misma base de 5.000,00 euros da 500,00 euros con 64 años, 600,00
  con 65 años y 600,00 con 40 años y una discapacidad igual o superior al 65 %, que es exactamente el
  incremento de 100,00 euros sobre el tope de 500,00.
- **46.455,00 euros** del art. 16 ter.4 y del art. 16 quater.2 en tributación individual: 46.454,99,
  46.455,00 y 46.455,01 euros de renta, con las dos bases repartidas en un caso para fijar que el
  art. 17 suma la base general y la del ahorro.
- **61.770,00 euros** de los mismos preceptos en tributación conjunta: 61.769,99, 61.770,00 y
  61.770,01 euros.
- **12 %** del art. 16 ter.1: una base de 100,00 euros da 12,00 y una de 100,01 euros da también 12,00
  —el céntimo de base todavía no mueve el céntimo de deducción—, mientras que 100,05 euros dan 12,01:
  el producto se redondea al céntimo, no se trunca.
- **20 %** de los arts. 16 quater.4 y 16 quinquies.1: la misma frontera en las dos deducciones, con
  100,00 euros de cuota por 20,00 y 100,05 por 20,01.
- **65 años** del art. 16 ter.1, párrafo cuarto, y del art. 16 quinquies.2.c): 64, 65 y 66 años
  cumplidos. «Mayor de 65 años» es `completed_age >= 65` (ADR 002 y ADR 003 §1.3), así que quien los
  cumple el mismo 31 de diciembre ya suma el incremento del art. 16 ter y ya accede a la letra c) del
  art. 16 quinquies.
- **75 años** del art. 16 quinquies.2.b): 74, 75 y 76 años. «Igual o superior a 75 años» es `>= 75`.
- **65 %** de los arts. 16 ter.1 y 16 quater.1: el grado se prueba en los tres niveles de
  `Fiscal_types.DisabilityLevel` —`None`, `Between33And65` y `AtLeast65`—, porque el umbral del 65 %
  separa el segundo del tercero y solo el tercero da derecho en los dos preceptos.
- **33 %** del art. 16 quinquies.2.c): el nivel `Between33And65` accede a la deducción cuando el
  contribuyente es mayor de 65 años, y `None` no accede.

El `$0` se prueba en `$0.00` y en `$0.01` en cada magnitud de dinero: gastos y bases del art. 16 ter,
cuotas de los arts. 16 quater.4 y 16 quinquies.1 y renta de los arts. 16 ter.4 y 16 quater.2. Las tres
clases de entrada del ticket se cubren así: `negative_money`, con gastos médicos, cuotas y bases
negativas —las bases conservan su signo y cumplen el límite (ADR 003 §4.1), y los gastos y las cuotas
se acotan en `$0` porque una deducción en cuota nunca es negativa—; `zero_divisor`, con las cuotas y
la renta a cero en las tres deducciones y con el recuento de personas a cero —el módulo no divide por
ninguna entrada y el único recuento que multiplica se acota en 0—; y `boundary_dates`, con las edades
de 65 y 75 años calculadas con `Fiscal_types.CompletedAge` sobre fechas de fin de año y de fin de mes
(`|2025-12-31|`, `|2025-12-30|`, `|2026-01-31|`) y sobre el 29 de febrero (`|1960-02-29|`), que es
donde el aniversario se recorta (ADR 001).

Los importes esperados están calculados a mano desde los arts. 16 ter, 16 quater y 16 quinquies del
Decreto-Legislativo 1/2009, sin ejecutar el módulo.

## Artículo 16 ter — base de la deducción y tipo del 12 %

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Dos_Bloques_Al_12:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Dos_Bloques_Al_12:
  # Art. 16 ter.1: el 12 % de los gastos y honorarios (3.000,00) más el 12 % de los aparatos y
  # complementos (1.000,00) son 360,00 + 120,00 = 480,00 euros, por debajo del tope de 500,00. Las
  # bases suman 30.000,00 euros, muy por debajo del umbral de renta.
  definition result.medical_expenses equals $3,000.00
  definition result.medical_devices_expenses equals $1,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  assertion result.illness_expense_deduction = $480.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Gastos_Negativos:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Gastos_Negativos:
  # Clase `negative_money`: un gasto de -1.000,00 euros es una entrada fuera de dominio y se acota en
  # `$0` en cada sumando (ADR 003 §4.1), así que solo deducen los 1.000,00 euros de aparatos:
  # 12 % × 1.000,00 = 120,00 euros.
  definition result.medical_expenses equals -$1,000.00
  definition result.medical_devices_expenses equals $1,000.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $120.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Base_Cero:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Base_Cero:
  # `$0.00`: sin gastos que justifiquen la deducción no hay importe, con las bases imponibles también a
  # cero. Es además el límite inferior de la renta del art. 16 ter.4: 0,00 euros no superan nada.
  definition result.medical_expenses equals $0.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Base_Un_Centimo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Base_Un_Centimo:
  # `$0.01`: un céntimo de gasto al 12 % son 0,0012 euros, que redondean a 0,00 (ADR 003 §3.d).
  definition result.medical_expenses equals $0.01
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tipo_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tipo_Justo:
  # Art. 16 ter.1: 100,00 × 12 % = 12,00 euros exactos.
  definition result.medical_expenses equals $100.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $12.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tipo_Centimo_De_Mas:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tipo_Centimo_De_Mas:
  # Art. 16 ter.1: 100,01 × 12 % = 12,0012 y el céntimo de base todavía no mueve la deducción: 12,00.
  definition result.medical_expenses equals $100.01
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $12.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tipo_Redondeo_Al_Centimo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tipo_Redondeo_Al_Centimo:
  # Art. 16 ter.1: 100,05 × 12 % = 12,006, que redondea a 12,01 euros. La conversión de la cadena
  # `decimal` a `money` es única y el redondeo es al céntimo, no truncamiento (ADR 003 §3.d).
  definition result.medical_expenses equals $100.05
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $12.01
```

## Artículo 16 ter.1 — tope de 500 euros en tributación individual

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_500_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_500_Inferior:
  # Frontera `u - 0,01` del tope de 500 euros: 4.166,58 × 12 % = 499,9896, que redondea a 499,99 euros
  # y no llega al límite.
  definition result.medical_expenses equals $4,166.58
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 60
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_500_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_500_Justo:
  # Frontera `u` del tope: 4.167,00 × 12 % = 500,04 euros de producto, que el límite de 500,00 euros
  # recorta al importe exacto del tope.
  definition result.medical_expenses equals $4,167.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 60
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_500_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_500_Superior:
  # Frontera `u + 0,01` del tope: 4.166,75 × 12 % = 500,01 euros de producto ($500.01) frente a los
  # $500.00 que la deducción alcanza como máximo en tributación individual.
  definition result.medical_expenses equals $4,166.75
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 60
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_500_Producto_Sin_Recortar:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_500_Producto_Sin_Recortar:
  # El producto de 500,01 euros de la frontera anterior, sin recortar: en tributación conjunta el tope
  # es de 700,00 euros, así que 4.166,75 × 12 % llega íntegro y la deducción son 500,01 euros.
  definition result.medical_expenses equals $4,166.75
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.01
```

## Artículo 16 ter.1 — tope de 700 euros en tributación conjunta

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_700_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_700_Inferior:
  # Frontera `u - 0,01` del tope de la conjunta: 5.833,25 × 12 % = 699,99 euros.
  definition result.medical_expenses equals $5,833.25
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $699.99
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_700_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_700_Justo:
  # Frontera `u` del tope de la conjunta: 5.833,33 × 12 % = 699,9996, que redondea a 700,00 euros
  # exactos. Los 70 años del contribuyente no incrementan el tope de la conjunta (art. 16 ter.1,
  # párrafo cuarto: el incremento es solo «en tributación individual»).
  definition result.medical_expenses equals $5,833.33
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_700_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_700_Superior:
  # Frontera `u + 0,01` del tope de la conjunta: 5.833,42 × 12 % = 700,0104, que redondea a 700,01
  # euros de producto ($700.01) y el tope de 700,00 recorta.
  definition result.medical_expenses equals $5,833.42
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00
```

## Artículo 16 ter.1, párrafo cuarto — tope de 600 euros e incremento de 100

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_600_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_600_Inferior:
  # Frontera `u - 0,01` del tope incrementado: con 65 años cumplidos el tope es 600,00 euros y
  # 4.999,92 × 12 % = 599,9904 redondea a 599,99.
  definition result.medical_expenses equals $4,999.92
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $599.99
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_600_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_600_Justo:
  # Frontera `u` del tope incrementado: 5.000,00 × 12 % = 600,00 euros exactos, el tope entero.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Tope_600_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Tope_600_Superior:
  # Frontera `u + 0,01` del tope incrementado: 5.000,08 × 12 % = 600,0096, que redondea a 600,01 euros
  # de producto ($600.01) y el tope de 600,00 recorta.
  definition result.medical_expenses equals $5,000.08
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Incremento_100_Por_Discapacidad:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Incremento_100_Por_Discapacidad:
  # Art. 16 ter.1, párrafo cuarto: el incremento de 100 euros es disyuntivo y basta el grado. Con 40
  # años y una discapacidad igual o superior al 65 % el tope es 500,00 + 100,00 = 600,00 y
  # 5.000,00 × 12 % = 600,00 euros.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Sin_Incremento_Grado_33:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Sin_Incremento_Grado_33:
  # Art. 16 ter.1, párrafo cuarto: el incremento exige «un grado de discapacidad igual o superior al
  # 65%», así que el nivel `Between33And65` —el umbral del 33 % del art. 16 quinquies.2.c)— no lo
  # concede: el tope sigue en 500,00 euros y 5.000,00 × 12 % = 600,00 se recorta a 500,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals Between33And65
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Edad_65_Frontera_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Edad_65_Frontera_Inferior:
  # Frontera de 65 años por abajo: con 64 años no hay incremento, el tope es 500,00 euros y la misma
  # base de 5.000,00 euros se recorta a 500,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 64
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Edad_65_Frontera_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Edad_65_Frontera_Justo:
  # Frontera de 65 años exacta: «mayor de 65 años» es `>= 65`, así que con 65 años el tope ya es
  # 600,00 euros y la base de 5.000,00 euros llega íntegra al 12 %.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Edad_65_Frontera_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Edad_65_Frontera_Superior:
  # Frontera de 65 años por arriba: con 66 años el tope sigue en 600,00 euros.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_100_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_100_Inferior:
  # Frontera `u - 0,01` del importe de 100 euros: 833,25 × 12 % = 99,99 euros.
  definition result.medical_expenses equals $833.25
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_100_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_100_Justo:
  # Frontera `u` de los 100 euros: 833,33 × 12 % = 99,9996, que redondea a 100,00 euros.
  definition result.medical_expenses equals $833.33
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_100_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_100_Superior:
  # Frontera `u + 0,01` de los 100 euros: 833,42 × 12 % = 100,0104, que redondea a 100,01 euros.
  definition result.medical_expenses equals $833.42
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $100.01
```

## Artículo 16 ter.4 — umbrales de renta de 46.455 y 61.770 euros y tope de 150

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Renta_Individual_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Renta_Individual_Inferior:
  # Frontera `u - 0,01` del umbral individual: 46.454,99 euros de renta no superan los 46.455,00, así
  # que rige el tope de 500,00 euros —el contribuyente tiene 60 años— y no el de 150,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 60
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Renta_Individual_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Renta_Individual_Justo:
  # Frontera `u` del umbral individual: 46.455,00 euros exactos no son «superior a 46.455 euros», luego
  # el derecho y el tope de 500,00 euros se conservan (ADR 003 §1.1). Las dos bases van repartidas para
  # fijar que el art. 17 suma la general y la del ahorro.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 60
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  assertion result.illness_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Renta_Individual_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Renta_Individual_Superior:
  # Frontera `u + 0,01` del umbral individual: 46.455,01 euros de renta pasan al tope de 150,00 euros
  # del párrafo segundo, que sustituye al de 500,00 y no se le suma.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 60
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $46,455.01 - $46,455.00
  assertion result.illness_expense_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Renta_Conjunta_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Renta_Conjunta_Inferior:
  # Frontera `u - 0,01` del umbral de la conjunta: 61.769,99 euros conservan el tope de 700,00.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $700.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Renta_Conjunta_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Renta_Conjunta_Justo:
  # Frontera `u` del umbral de la conjunta: 61.770,00 euros exactos conservan el tope de 700,00.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  assertion result.illness_expense_deduction = $700.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Renta_Conjunta_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Renta_Conjunta_Superior:
  # Frontera `u + 0,01` del umbral de la conjunta: 61.770,01 euros pasan al tope de 150,00 euros.
  definition result.medical_expenses equals $6,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Joint
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $61,770.01 - $61,770.00
  assertion result.illness_expense_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_150_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_150_Inferior:
  # Frontera `u - 0,01` del tope de 150 euros: con 50.000,00 euros de renta, 1.249,92 × 12 % =
  # 149,9904 redondea a 149,99.
  definition result.medical_expenses equals $1,249.92
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $149.99
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_150_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_150_Justo:
  # Frontera `u` del tope de 150 euros: 1.250,00 × 12 % = 150,00 euros exactos.
  definition result.medical_expenses equals $1,250.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_150_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_150_Superior:
  # Frontera `u + 0,01` del tope de 150 euros: 1.250,08 × 12 % = 150,0096, que redondea a 150,01 euros
  # de producto ($150.01) y el tope de 150,00 recorta.
  definition result.medical_expenses equals $1,250.08
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16ter_Renta_Negativa:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Art16ter_Renta_Negativa:
  # Clase `negative_money` en las bases: una base imponible general de -5.000,00 euros es una pérdida y
  # se conserva con su signo (ADR 003 §4.1); -5.000,00 no supera ningún umbral, así que rige el tope
  # normal y 5.000,00 × 12 % = 600,00 se recorta a 500,00 euros.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals 60
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00
```

## Artículo 16 quater — 600 euros por persona y 20 % de las cuotas con tope de 500

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Una_Persona:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Una_Persona:
  # Art. 16 quater.1: «la cantidad de 600 euros por persona con discapacidad». Una persona con
  # discapacidad igual o superior al 65 %, sin cuotas de empleada del hogar y con 30.000,00 euros de
  # renta: 600,00 euros.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Tres_Personas:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Tres_Personas:
  # Art. 16 quater.1: la cuantía es por persona, no por familia: 600,00 × 3 = 1.800,00 euros. El tope de
  # 500 euros del apartado 4 no recorta este importe, que tiene su propia cuantía legal.
  definition result.disabled_dependants_count equals 3
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,800.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Sin_Personas:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Sin_Personas:
  # `$0.00`: sin personas con discapacidad igual o superior al 65 % y sin cuotas no hay deducción, con la
  # renta también a cero —el límite inferior del art. 16 quater.2 se cumple siempre por abajo—.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Un_Centimo_De_Cuota:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Un_Centimo_De_Cuota:
  # `$0.01` de cuotas con ayuda de terceras personas acreditada: el 20 % son 0,002 euros, que redondean
  # a 0,00 (ADR 003 §3.d).
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $0.01
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Cuotas_Negativas:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Cuotas_Negativas:
  # Clase `negative_money`: unas cuotas de -1.000,00 euros se acotan en `$0` (ADR 003 §4.1) y solo queda
  # la cuantía por persona: 600,00 euros.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals -$1,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Recuento_Negativo:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Recuento_Negativo:
  # Clase `zero_divisor` por el lado del recuento: un número negativo de personas es una entrada fuera de
  # dominio y se acota en 0, de modo que no resta nada a la deducción.
  definition result.disabled_dependants_count equals -2
  definition result.household_employee_contributions equals $0.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Sin_Ayuda_De_Terceras_Personas:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Sin_Ayuda_De_Terceras_Personas:
  # Art. 16 quater.4: el 20 % de las cuotas exige que las personas con discapacidad «necesitan ayuda de
  # terceras personas» y generen el mínimo por ese concepto. Sin la acreditación solo queda la cuantía
  # del apartado 1: 600,00 euros, aunque las cuotas sean de 3.000,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_ADR006_Caso_De_Control:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_ADR006_Caso_De_Control:
  # Caso de control del ADR 006 §3 para esta deducción: cuotas de 3.000,00 euros, una persona con
  # discapacidad que necesita ayuda de terceras personas y 30.000,00 euros de renta. El apartado 1 son
  # 600,00 euros y el apartado 4 el 20 % de 3.000,00 = 600,00 acotado en su tope propio de 500,00:
  # 600,00 + 500,00 = 1.100,00 euros. Con un tope de 500 compartido con el art. 16 quinquies.1 esta
  # deducción daría 600,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Tope_500_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Tope_500_Inferior:
  # Frontera `u - 0,01` del tope de 500 euros del apartado 4: 2.499,95 × 20 % = 499,99 euros, sin
  # personas con discapacidad que sumen la cuantía del apartado 1.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $2,499.95
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Tope_500_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Tope_500_Justo:
  # Frontera `u` del tope: 2.500,00 × 20 % = 500,00 euros exactos.
  definition result.disabled_dependants_count equals 0
  definition result.household_employee_contributions equals $2,500.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Tope_500_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Tope_500_Superior:
  # Frontera `u + 0,01` del tope: 2.500,05 × 20 % = 500,01 euros de producto ($500.01) frente a los
  # $500.00 del límite. Con una persona del apartado 1 la deducción son 600,00 + 500,00 = 1.100,00.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $2,500.05
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Renta_Individual_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Renta_Individual_Inferior:
  # Frontera `u - 0,01` del umbral individual: 46.454,99 euros conservan la deducción entera.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Renta_Individual_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Renta_Individual_Justo:
  # Art. 16 quater.2: 46.455,00 euros exactos no son «superior a 46.455 euros», luego la deducción entera
  # se conserva: 600,00 + 500,00 = 1.100,00. La renta se reparte entre las dos bases.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $6,455.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Renta_Individual_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Renta_Individual_Superior:
  # Frontera `u + 0,01` del umbral individual: 46.455,01 euros de renta retiran la deducción entera —las
  # dos cuantías del artículo—, sin tope reducido (nota 4 del módulo).
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $46,455.01 - $46,455.00
  definition result.filing_mode equals Individual
  assertion result.disabled_dependent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Renta_Conjunta_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Renta_Conjunta_Inferior:
  # Frontera `u - 0,01` del umbral de la conjunta: 61.769,99 euros conservan la deducción.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.disabled_dependent_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Renta_Conjunta_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Renta_Conjunta_Justo:
  # Art. 16 quater.2 en conjunta: 61.770,00 euros exactos conservan la deducción; el umbral es el de la
  # unidad familiar del párrafo segundo.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $11,770.00
  definition result.filing_mode equals Joint
  assertion result.disabled_dependent_deduction = $1,100.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quater_Renta_Conjunta_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
scope Test_W2CA17_Art16quater_Renta_Conjunta_Superior:
  # Frontera `u + 0,01` del umbral de la conjunta: 61.770,01 euros retiran la deducción.
  definition result.disabled_dependants_count equals 1
  definition result.household_employee_contributions equals $3,000.00
  definition result.disabled_dependant_requires_assistance equals true
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $61,770.01 - $61,770.00
  definition result.filing_mode equals Joint
  assertion result.disabled_dependent_deduction = $0.00
```

## Artículo 16 quinquies — requisitos del apartado 2

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Letra_A_Cumplida:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Letra_A_Cumplida:
  # Art. 16 quinquies.2.a): derecho al mínimo por descendientes y rendimientos del trabajo o de
  # actividades económicas. Con 3.000,00 euros de cuotas el 20 % son 600,00, que el tope recorta a
  # 500,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Letra_A_Sin_Rendimientos:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Letra_A_Sin_Rendimientos:
  # Art. 16 quinquies.2.a): el requisito es doble y se acumula con `and`. Con derecho al mínimo por
  # descendientes pero sin rendimientos del trabajo ni de actividades económicas, y con 40 años, ni la
  # letra b) ni la c) concurren: 0,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Letra_A_Sin_Minimo:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Letra_A_Sin_Minimo:
  # Art. 16 quinquies.2.a): con rendimientos pero sin derecho al mínimo por descendientes tampoco hay
  # acceso por la letra a), y con 40 años no hay letra b) ni letra c).
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_75_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_75_Inferior:
  # Frontera de 75 años por abajo: con 74 años, sin mínimo por descendientes y sin discapacidad no hay
  # derecho por ninguna letra: 0,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 74
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_75_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_75_Justo:
  # Frontera de 75 años: «edad igual o superior a 75 años» es `>= 75`, así que 75 años bastan y la letra
  # b) da acceso: 20 % de 3.000,00 = 600,00, acotado en 500,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 75
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_75_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_75_Superior:
  # Frontera de 75 años por arriba: con 76 años la letra b) sigue dando acceso.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 76
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_65_Inferior_Con_Grado_65:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_65_Inferior_Con_Grado_65:
  # Frontera de 65 años por abajo en la letra c): «los contribuyentes mayores de 65 años» es `>= 65`, de
  # modo que 64 años con un grado igual o superior al 65 % todavía no dan acceso: 0,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 64
  definition result.taxpayer_disability_level equals AtLeast65
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_65_Justo_Con_Grado_65:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_65_Justo_Con_Grado_65:
  # Frontera de 65 años en la letra c): 65 años con un grado igual o superior al 65 % —la discapacidad
  # «física, orgánica o sensorial» del primer inciso— dan acceso: 20 % de 3.000,00 acotado en 500,00.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals AtLeast65
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_65_Superior_Con_Grado_65:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_65_Superior_Con_Grado_65:
  # Frontera de 65 años por arriba: 66 años con el mismo grado siguen dando acceso por la letra c).
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 66
  definition result.taxpayer_disability_level equals AtLeast65
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Grado_33:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Grado_33:
  # Umbral del 33 % de la letra c): el segundo inciso admite la discapacidad «cognitiva, psicosocial,
  # intelectual o del desarrollo con un grado igual o superior al 33 %», que es el nivel
  # `Between33And65`: con 70 años da acceso y la deducción son 500,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 70
  definition result.taxpayer_disability_level equals Between33And65
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Grado_None:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Grado_None:
  # Sin grado de discapacidad reconocido (`None`) la letra c) no concurre aunque el contribuyente tenga
  # 66 años, y sin mínimo por descendientes ni 75 años no hay derecho: 0,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 66
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

## Artículo 16 quinquies.1 — tipo del 20 % y tope de 500 euros

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Tipo_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Tipo_Justo:
  # Art. 16 quinquies.1: 100,00 × 20 % = 20,00 euros exactos, con 75 años para cumplir la letra b).
  definition result.household_employee_contributions equals $100.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 75
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Tipo_Centimo_De_Mas:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Tipo_Centimo_De_Mas:
  # Art. 16 quinquies.1: 100,01 × 20 % = 20,002 y el céntimo de cuota todavía no mueve el céntimo de
  # deducción: 20,00. Con 100,05 serían 20,01, el mismo redondeo al céntimo del art. 16 ter.
  definition result.household_employee_contributions equals $100.01
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals 75
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $20.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Cuota_Cero:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Cuota_Cero:
  # `$0.00` de cuotas con los requisitos cumplidos: no hay cuota que deducir y la salida es 0,00, no un
  # importe negativo ni un error.
  definition result.household_employee_contributions equals $0.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Cuota_Un_Centimo:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Cuota_Un_Centimo:
  # `$0.01` de cuotas: el 20 % son 0,002 euros, que redondean a 0,00.
  definition result.household_employee_contributions equals $0.01
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Cuota_Pequena:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Cuota_Pequena:
  # 2,50 euros de cuotas al 20 % son 0,50 euros: el tope de 500,00 no interviene en los importes pequeños.
  definition result.household_employee_contributions equals $2.50
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.50
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Cuotas_Negativas:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Cuotas_Negativas:
  # Clase `negative_money`: unas cuotas de -500,00 euros se acotan en `$0` y la deducción es 0,00 en
  # lugar de un importe negativo (ADR 003 §4.1).
  definition result.household_employee_contributions equals -$500.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Tope_500_Inferior:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Tope_500_Inferior:
  # Frontera `u - 0,01` del tope: 2.499,95 × 20 % = 499,99 euros.
  definition result.household_employee_contributions equals $2,499.95
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $499.99
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Tope_500_Justo:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Tope_500_Justo:
  # Frontera `u` del tope: 2.500,00 × 20 % = 500,00 euros exactos.
  definition result.household_employee_contributions equals $2,500.00
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Art16quinquies_Tope_500_Superior:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Art16quinquies_Tope_500_Superior:
  # Frontera `u + 0,01` del tope: 2.500,05 × 20 % = 500,01 euros de producto ($500.01) y «con
  # independencia del número de personas contratadas» el máximo es $500.00: varias personas contratadas
  # no multiplican el tope.
  definition result.household_employee_contributions equals $2,500.05
  definition result.entitled_to_descendants_allowance equals true
  definition result.receives_employment_or_business_income equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00
```

## Compatibilidad de las dos deducciones del 20 % (ADR 006 §3)

```catala
#[test]
declaration scope Test_W2CA17_ADR006_Compatibilidad_Sobre_Las_Mismas_Cuotas:
  output quater scope Canarias_health_and_care_deductions.CanariasDisabledDependentDeduction
  output quinquies scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_ADR006_Compatibilidad_Sobre_Las_Mismas_Cuotas:
  # Caso de control del ADR 006 §3: las mismas cuotas de 3.000,00 euros, una persona con discapacidad
  # que necesita ayuda de terceras personas y 30.000,00 euros de renta. El art. 16 quater.4 da
  # 20 % × 3.000,00 = 600,00 acotado en su tope de 500,00, más los 600,00 de la persona del apartado 1:
  # 1.100,00; el art. 16 quinquies.1 da los mismos 600,00 acotados en otro tope de 500,00. Las dos
  # deducciones se aplican y suman 1.600,00 euros de minoración de la cuota íntegra autonómica, que es lo
  # único que el art. 18.1 limita para el conjunto del capítulo. Con un tope de 500 compartido por las
  # dos, la del art. 16 quinquies.1 habría quedado en 0,00.
  definition quater.disabled_dependants_count equals 1
  definition quater.household_employee_contributions equals $3,000.00
  definition quater.disabled_dependant_requires_assistance equals true
  definition quater.general_tax_base equals $30,000.00
  definition quater.savings_tax_base equals $0.00
  definition quater.filing_mode equals Individual
  definition quinquies.household_employee_contributions equals $3,000.00
  definition quinquies.entitled_to_descendants_allowance equals false
  definition quinquies.receives_employment_or_business_income equals false
  definition quinquies.taxpayer_completed_age equals 75
  definition quinquies.taxpayer_disability_level equals None
  assertion quater.disabled_dependent_deduction = $1,100.00
  assertion quinquies.household_employee_contributions_deduction = $500.00
```

## Clase `boundary_dates` — edades de 65 y 75 años sobre fechas frontera

```catala
#[test]
declaration scope Test_W2CA17_Fecha_Devengo_31_Diciembre_65_Anos:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Fecha_Devengo_31_Diciembre_65_Anos:
  # Clase `boundary_dates`: nacimiento el 31 de diciembre de 1960 y devengo el 31 de diciembre de 2025
  # —fin de año, el mismo día del aniversario—. La edad cumplida es 65, así que el tope es 600,00 euros y
  # 5.000,00 × 12 % = 600,00 llega íntegro. Con la referencia un día antes la edad sería 64 y el tope
  # 500,00: lo prueba el caso siguiente.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1960-12-31|
      -- reference_date: |2025-12-31|
    }).completed_age
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_W2CA17_Fecha_Devengo_30_Diciembre_64_Anos:
  output result scope Canarias_health_and_care_deductions.CanariasIllnessExpenseDeduction
scope Test_W2CA17_Fecha_Devengo_30_Diciembre_64_Anos:
  # El día anterior al aniversario: nacimiento el 31 de diciembre de 1960 y referencia el 30 de diciembre
  # de 2025 dan 64 años, el incremento de 100 euros no se aplica y la misma base de 5.000,00 euros se
  # recorta en el tope de 500,00.
  definition result.medical_expenses equals $5,000.00
  definition result.medical_devices_expenses equals $0.00
  definition result.taxpayer_completed_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1960-12-31|
      -- reference_date: |2025-12-30|
    }).completed_age
  definition result.taxpayer_disability_level equals None
  definition result.filing_mode equals Individual
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  assertion result.illness_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Fecha_75_Anos_Fin_De_Mes:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Fecha_75_Anos_Fin_De_Mes:
  # Clase `boundary_dates` en la frontera de 75 años: nacimiento el 31 de enero de 1951 y referencia el 31
  # de enero de 2026 —fin de mes y aniversario el mismo día— dan 75 años cumplidos, que es la letra b)
  # del art. 16 quinquies.2: 20 % de 3.000,00 = 600,00 acotado en 500,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1951-01-31|
      -- reference_date: |2026-01-31|
    }).completed_age
  definition result.taxpayer_disability_level equals None
  assertion result.household_employee_contributions_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2CA17_Fecha_29_Febrero_65_Anos:
  output result scope Canarias_health_and_care_deductions.CanariasHouseholdEmployeeContributionsDeduction
scope Test_W2CA17_Fecha_29_Febrero_65_Anos:
  # Clase `boundary_dates`: nacimiento el 29 de febrero de 1960 y referencia el 28 de febrero de 2026
  # —último día de febrero, donde el aniversario se recorta (ADR 001)—. La edad cumplida es 66, así que la
  # letra c) del art. 16 quinquies.2 da acceso con el grado reconocido y la deducción son 500,00 euros.
  definition result.household_employee_contributions equals $3,000.00
  definition result.entitled_to_descendants_allowance equals false
  definition result.receives_employment_or_business_income equals false
  definition result.taxpayer_completed_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: |1960-02-29|
      -- reference_date: |2026-02-28|
    }).completed_age
  definition result.taxpayer_disability_level equals AtLeast65
  assertion result.household_employee_contributions_deduction = $500.00
```
