> Using Murcia_water_and_charging_deductions

# Tests (Oracle) — W2-MU-07 Deducciones por dispositivos domésticos de ahorro de agua y por instalación de infraestructuras de recarga de vehículos eléctricos

Oracle ciego del ticket `W2-MU-07` (arts. 1.Cuatro y 1.Veinte del texto refundido de las
disposiciones legales de la Comunidad Autónoma de la Región de Murcia en materia de tributos
cedidos). Los valores esperados de este fichero están deducidos **a mano** del texto fijado, con la
aritmética escrita junto a cada caso, y no proceden de ninguna ejecución del módulo
(`AGENTS.md` §5.2). Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(BOE-A-2011-10542, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`), líneas 229–240 (art.
1.Cuatro) y 613–626 (art. 1.Veinte), copiadas literales en la sección 1. La interfaz que se prueba
es la `catala-metadata` congelada en `docs/wave2_backlog/murcia.json`, con huella
`d10834109eaa2c3c65ea85d7cd759b08efc59cc508775939b3bdd4e19b442ede`.

## 1. El texto que fija las dos deducciones

Artículo 1.Cuatro, copiado literalmente del texto fijado:

###### Cuatro. Deducción autonómica por inversiones en dispositivos domésticos de ahorro de agua.

1\. De acuerdo con lo previsto en el artículo 46.1.c) de la Ley 22/2009, de 18 de diciembre, por la que se regula el sistema de financiación de las Comunidades autónomas de régimen común y Ciudades con Estatuto de Autonomía y se modifican determinadas normas tributarias, se establece para los contribuyentes del Impuesto sobre la Renta de las Personas Físicas con residencia habitual en la Región de Murcia una deducción en el tramo autonómico del citado Impuesto del 20% de las inversiones realizadas en dispositivos domésticos de ahorro de agua, de acuerdo con lo establecido en el artículo 4 de la Ley 6/2006, de 21 de julio, de ahorro de agua, sobre incremento de las medidas de ahorro y conservación en el consumo de agua en la Comunidad Autónoma de la Región de Murcia.

2\. La base de esta deducción estará constituida por las cantidades satisfechas para la adquisición e instalación de los dispositivos domésticos de ahorro de agua que hayan corrido a cargo del contribuyente.

3\. Para poder aplicar esta deducción, será requisito indispensable que las cantidades satisfechas en el ejercicio lo sean para la adquisición e instalación de los dispositivos domésticos de ahorro de agua en viviendas que constituyan la vivienda habitual del contribuyente, conforme a la definición que de la misma se realiza en el artículo 1, Uno, 5, de este Texto Refundido.

4\. La base máxima anual de esta deducción se establece en la cantidad de 300 euros, sin que, en todo caso, el importe de la citada deducción pueda superar los 60 euros anuales.

5\. La deducción establecida en este apartado Cuatro requerirá el reconocimiento previo de la Administración regional sobre su procedencia en la forma que reglamentariamente se determine, consistiendo en todo caso en un procedimiento de un solo y simple acto que dé la máxima facilidad al contribuyente.

Artículo 1.Veinte, copiado literalmente del texto fijado:

###### Veinte. Deducción por gastos en la instalación de infraestructuras de recarga de vehículos eléctricos.

1\. Los contribuyentes podrán aplicar una deducción por la instalación, en finca de su propiedad o en garaje comunitario, de una infraestructura de recarga de vehículos eléctricos de su titularidad destinados a su uso particular.

2\. La base de la deducción vendrá determinada por las cantidades satisfechas para la instalación de la citada infraestructura, incluidos los gastos y tributos inherentes a la misma, minorada con las subvenciones o ayudas públicas percibidas, con un límite máximo de 4.000 euros.

Se podrán deducir los costes que resulten subvencionables según el “Programa de incentivos 2” del Real Decreto 266/2021, de 13 de abril, por el que se aprueba la concesión directa de ayudas a las comunidades autónomas y a las ciudades de Ceuta y Melilla para la ejecución de programas de incentivos ligados a la movilidad eléctrica (MOVES III) en el marco del Plan de Recuperación, Transformación y Resiliencia Europeo.

El contribuyente deberá justificar la inversión mediante la aportación de la correspondiente factura.

3\. Para la aplicación de la deducción deberá mantenerse la titularidad y el funcionamiento de la instalación durante al menos dos años a partir de su puesta en marcha.

4\. En el caso de que el importe de la deducción no pueda aplicarse en su totalidad en el periodo impositivo de la realización de la inversión, por insuficiencia de la cuota íntegra autonómica, la cantidad restante podrá ser aplicada, como máximo, en los tres periodos impositivos posteriores.

## 2. Las dos reglas que se prueban

**Ahorro de agua (art. 1.Cuatro).** Con `B` = `water_saving_device_investment` (cantidades
satisfechas por el contribuyente, art. 1.Cuatro.2):

```
base      = min(B, 300,00)                 # art. 1.Cuatro.4, base máxima anual
producto  = 20 % × base                    # art. 1.Cuatro.1
deducción = max(0, min(producto, 60,00))   # art. 1.Cuatro.4 y ADR 003 §4.1
```

**Infraestructuras de recarga (art. 1.Veinte).** Con `C` = `charging_point_installation_cost`,
`S` = `public_subsidies_amount` y `N` = `taxpayers_sharing_deduction`:

```
base      = min(max(0, C − S), 4.000,00)   # art. 1.Veinte.2 y ADR 003 §4.1
deducción = 100 % × base ÷ max(N, 1)       # Manual 2025 (duda D-6) y prorrateo del Manual
```

Convenciones con las que están calculados todos los esperados:

- **Un solo redondeo, al céntimo y alejándose de cero** (`ADR 003` §3 y §3.c.1; `money` redondea
  cada operación hacia fuera y la cadena de una sola magnitud se arrastra en `decimal` hasta la
  conversión final). En el 20 % el producto de una base de dos decimales lleva milésimas
  (cada céntimo de base aporta 0,002 de producto) y nunca cae en un medio céntimo exacto, porque
  `0,2 × c` céntimos solo vale medio céntimo si `2c ≡ 5 (mod 10)`, que no tiene solución entera.
  El prorrateo por `N` sí puede caer en el medio céntimo exacto y eso se fija en los casos C18 y
  C19. Mientras se escribe este fichero hay dos orillas del redondeo: `0,004 → 0,00` y
  `0,006 → 0,01`; un truncamiento daría `$0.00` en W4 y `$0.00` en C19, y este fichero espera
  `$0.01` en los dos.
- **Suelo en `$0`** de toda deducción (`ADR 003` §4.1): un importe satisfecho negativo no puede
  producir una deducción negativa, ni siquiera del céntimo (W16).
- **El tope se aplica después del producto y sobre el resultado**, no sobre la base
  (`ADR 003` §3.b), salvo el límite de base que la propia norma nombra (300 y 4.000).
- **El límite de 60 euros del art. 1.Cuatro.4 nunca muerde solo.** Con el 20 % y la base máxima de
  300,00 el producto máximo es exactamente 60,00, y `0,2 × 299,98 = 59,996` ya se redondea a 60,00.
  Se prueba igualmente porque el texto lo impone por separado (W15): sin el tope, `0,2 × 300,04 =
  60,008` daría `$60.01`.

## 3. Ahorro de agua (art. 1.Cuatro): 20 %, base máxima 300 y tope de 60

| # | `B` | base = min(B, 300) | 20 % × base exacto | Esperado | Artículo |
| :-- | ---: | ---: | ---: | ---: | :--- |
| W1 | 0,00 | 0,00 | 0,000 | 0,00 | 1.Cuatro.4 y ADR 003 §4.1 |
| W2 | 0,01 | 0,01 | 0,002 | 0,00 | 1.Cuatro.1 |
| W3 | 0,02 | 0,02 | 0,004 | 0,00 | 1.Cuatro.1 |
| W4 | 0,03 | 0,03 | 0,006 | 0,01 | 1.Cuatro.1 y ADR 003 §3.d.1 |
| W5 | 0,04 | 0,04 | 0,008 | 0,01 | 1.Cuatro.1 |
| W6 | 1,00 | 1,00 | 0,200 | 0,20 | 1.Cuatro.1 (fija el 20 %) |
| W7 | 100,00 | 100,00 | 20,000 | 20,00 | 1.Cuatro.1 |
| W8 | 299,95 | 299,95 | 59,990 | 59,99 | 1.Cuatro.1 |
| W9 | 299,97 | 299,97 | 59,994 | 59,99 | 1.Cuatro.1 |
| W10 | 299,98 | 299,98 | 59,996 | 60,00 | 1.Cuatro.1 y ADR 003 §3.d.1 |
| W11 | 299,99 | 299,99 | 59,998 | 60,00 | 1.Cuatro.1 |
| W12 | 300,00 | 300,00 | 60,000 | 60,00 | 1.Cuatro.4 (base máxima) |
| W13 | 300,01 | 300,00 | 60,000 | 60,00 | 1.Cuatro.4 (base máxima) |
| W14 | 300,04 | 300,00 | 60,000 | 60,00 | 1.Cuatro.4 (tope de 60) |
| W15 | 1.000,00 | 300,00 | 60,000 | 60,00 | 1.Cuatro.4 |
| W16 | −0,01 | −0,01 | −0,002 | 0,00 | ADR 003 §4.1 |
| W17 | −300,00 | −300,00 | −60,000 | 0,00 | ADR 003 §4.1 |
| W18 | −5.000,00 | −5.000,00 | −1.000,000 | 0,00 | ADR 003 §4.1 |

Fronteras del umbral `u = 300,00`: W11 (`u − 0,01`), W12 (`u`), W13 (`u + 0,01`), y del umbral
`u = 60,00`: W8 da 59,99, W10 ya da 60,00 y el 60,01 no existe porque la base máxima lo hace
inalcanzable; W14 es el caso que, sin tope, daría 60,01 y lo deja en 60,00.

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Zero_Investment_Zero_Deduction:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Zero_Investment_Zero_Deduction:
  # Frontera inferior del importe satisfecho: 20 % × 0,00 = 0,000 → $0.00 (ADR 003 §4.1).
  definition result.water_saving_device_investment equals $0.00
  assertion result.water_saving_device_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_One_Cent_Two_Mills_Zero_Deduction:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_One_Cent_Two_Mills_Zero_Deduction:
  # Primer céntimo de base: 20 % × 0,01 = 0,002 → $0.00. El primer céntimo de inversión
  # todavía no produce deducción.
  definition result.water_saving_device_investment equals $0.01
  assertion result.water_saving_device_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Two_Cents_Four_Mills_Zero_Deduction:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Two_Cents_Four_Mills_Zero_Deduction:
  # 20 % × 0,02 = 0,004 → $0.00 (el redondeo baja). La orilla de abajo del medio céntimo.
  definition result.water_saving_device_investment equals $0.02
  assertion result.water_saving_device_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Three_Cents_Six_Mills_First_Cent:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Three_Cents_Six_Mills_First_Cent:
  # 20 % × 0,03 = 0,006 → $0.01. Orilla de arriba: es la primera inversión que da deducción y
  # discrimina el redondeo del truncamiento, que daría $0.00.
  definition result.water_saving_device_investment equals $0.03
  assertion result.water_saving_device_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Four_Cents_Eight_Mills_One_Cent:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Four_Cents_Eight_Mills_One_Cent:
  # 20 % × 0,04 = 0,008 → $0.01.
  definition result.water_saving_device_investment equals $0.04
  assertion result.water_saving_device_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Twenty_Percent_Exact_One_Euro:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Twenty_Percent_Exact_One_Euro:
  # Art. 1.Cuatro.1, «del 20% de las inversiones»: 20 % × 1,00 = 0,200 → $0.20. Fija el tipo
  # exacto: un 19 % daría $0.19 y un 21 %, $0.21, que son el ±0,01 del umbral del 20 %.
  definition result.water_saving_device_investment equals $1.00
  assertion result.water_saving_device_deduction = $0.20
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_One_Hundred_Euros_Twenty:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_One_Hundred_Euros_Twenty:
  # 20 % × 100,00 = 20,000 → $20.00. Importe de en medio, muy por debajo de los dos topes.
  definition result.water_saving_device_investment equals $100.00
  assertion result.water_saving_device_deduction = $20.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Lower_Boundary_299_95:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Lower_Boundary_299_95:
  # u − 0,05 de la base máxima (300,00): 20 % × 299,95 = 59,990 → $59.99. Es el mayor importe
  # con dos decimales cuya deducción es 59,99; con 299,96 sería 59,992 → 59,99 también, y con
  # 299,975 —inexistente en céntimos— se alcanza el medio céntimo.
  definition result.water_saving_device_investment equals $299.95
  assertion result.water_saving_device_deduction = $59.99
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_299_97_Still_59_99:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_299_97_Still_59_99:
  # 20 % × 299,97 = 59,994 → $59.99. Último céntimo de base que redondea a 59,99.
  definition result.water_saving_device_investment equals $299.97
  assertion result.water_saving_device_deduction = $59.99
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_299_98_Reaches_60:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_299_98_Reaches_60:
  # 20 % × 299,98 = 59,996 → $60.00. Primer céntimo de base que llega a la deducción máxima
  # aun estando por debajo de la base máxima del art. 1.Cuatro.4.
  definition result.water_saving_device_investment equals $299.98
  assertion result.water_saving_device_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Lower_Boundary_299_99:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Lower_Boundary_299_99:
  # u − 0,01 de la base máxima: 20 % × 299,99 = 59,998 → $60.00.
  definition result.water_saving_device_investment equals $299.99
  assertion result.water_saving_device_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Exact_300:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Exact_300:
  # u de la base máxima, art. 1.Cuatro.4: 20 % × 300,00 = 60,000 → $60.00. El límite pertenece
  # a la base (se acota antes del producto): 300,00 es todavía base admitida.
  definition result.water_saving_device_investment equals $300.00
  assertion result.water_saving_device_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Upper_Boundary_300_01:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Upper_Boundary_300_01:
  # u + 0,01 de la base máxima: la base se acota en 300,00 y la deducción sigue en $60.00. Sin
  # el límite, 20 % × 300,01 = 60,002 → 60,00, así que este caso por sí solo no discrimina el
  # límite de base; W14 sí.
  definition result.water_saving_device_investment equals $300.01
  assertion result.water_saving_device_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Deduction_Cap_60_Bites_At_300_04:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Deduction_Cap_60_Bites_At_300_04:
  # Art. 1.Cuatro.4, segundo tope, «sin que, en todo caso, el importe de la citada deducción
  # pueda superar los 60 euros anuales»: 20 % × 300,00 = 60,000 → $60.00. Sin el límite de base
  # el producto sería 20 % × 300,04 = 60,008 → $60.01, y es el tope (o el límite de base) el que
  # lo deja en $60.00; el 60,01 es inalcanzable por construcción.
  definition result.water_saving_device_investment equals $300.04
  assertion result.water_saving_device_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Far_Above:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Base_Cap_Far_Above:
  # Una inversión de 1.000,00 —más de tres veces la base máxima— deja la deducción en el tope:
  # base 300,00, 20 % = 60,000 → $60.00. Confirma que el límite se aplica a la base y no al
  # resultado del producto (20 % × 1.000,00 = 200,00 se acotaría igual, pero por otro camino).
  definition result.water_saving_device_investment equals $1,000.00
  assertion result.water_saving_device_deduction = $60.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Negative_One_Cent_Floored:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Negative_One_Cent_Floored:
  # Clase de entrada `negative_money`: 20 % × (−0,01) = −0,002 → la deducción es una minoración
  # y nunca negativa, suelo en $0.00 (ADR 003 §4.1). Sin el suelo la salida sería −$0.00.
  definition result.water_saving_device_investment equals -$0.01
  assertion result.water_saving_device_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Negative_Three_Hundred_Floored:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Negative_Three_Hundred_Floored:
  # Importe negativo literal del tamaño del límite de base: 20 % × (−300,00) = −60,000 → $0.00
  # por el suelo (ADR 003 §4.1), no por ninguno de los dos topes.
  definition result.water_saving_device_investment equals -$300.00
  assertion result.water_saving_device_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Water_Negative_Five_Thousand_Floored:
  output result scope Murcia_water_and_charging_deductions.MurciaWaterSavingDeviceDeduction
scope Test_Oracle_Murcia_W2MU07_Water_Negative_Five_Thousand_Floored:
  # 20 % × (−5.000,00) = −1.000,000 → $0.00. Con `Money.max of $0.00, …` el signo se recorta
  # antes de comparar con el tope de 60,00, de modo que el resultado no depende del orden.
  definition result.water_saving_device_investment equals -$5,000.00
  assertion result.water_saving_device_deduction = $0.00
```

## 4. Infraestructuras de recarga (art. 1.Veinte): base con subvenciones, límite de 4.000 y prorrateo

| # | `C` | `S` | `N` | base = min(max(0, C−S), 4.000) | × 100 % ÷ max(N,1) exacto | Esperado | Artículo |
| :-- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| C1 | 0,00 | 0,00 | 1 | 0,00 | 0,000000 | 0,00 | 1.Veinte.2 y ADR 003 §4.1 |
| C2 | 0,01 | 0,00 | 1 | 0,01 | 0,010000 | 0,01 | 1.Veinte.2 |
| C3 | 3.999,99 | 0,00 | 1 | 3.999,99 | 3.999,990000 | 3.999,99 | 1.Veinte.2 |
| C4 | 4.000,00 | 0,00 | 1 | 4.000,00 | 4.000,000000 | 4.000,00 | 1.Veinte.2 (límite) |
| C5 | 4.000,01 | 0,00 | 1 | 4.000,00 | 4.000,000000 | 4.000,00 | 1.Veinte.2 (límite) |
| C6 | 5.000,00 | 1.000,00 | 1 | 4.000,00 | 4.000,000000 | 4.000,00 | 1.Veinte.2 |
| C7 | 4.000,02 | 0,03 | 1 | 3.999,99 | 3.999,990000 | 3.999,99 | 1.Veinte.2 |
| C8 | 10.000,00 | 0,00 | 1 | 4.000,00 | 4.000,000000 | 4.000,00 | 1.Veinte.2 |
| C9 | 1.000,00 | 1.500,00 | 1 | 0,00 | 0,000000 | 0,00 | 1.Veinte.2 y ADR 003 §4.1 |
| C10 | 1.000,00 | 999,99 | 1 | 0,01 | 0,010000 | 0,01 | 1.Veinte.2 |
| C11 | −1.000,00 | 0,00 | 1 | 0,00 | 0,000000 | 0,00 | ADR 003 §4.1 |
| C12 | 1.000,00 | −500,00 | 1 | 1.500,00 | 1.500,000000 | 1.500,00 | 1.Veinte.2 |
| C13 | 4.000,01 | 1,00 | 1 | 3.999,01 | 3.999,010000 | 3.999,01 | 1.Veinte.2 |
| C14 | 3.000,00 | 0,00 | 2 | 3.000,00 | 1.500,000000 | 1.500,00 | Manual 2025 (prorrateo) |
| C15 | 1.000,00 | 0,00 | 3 | 1.000,00 | 333,333333… | 333,33 | Manual 2025 (prorrateo) |
| C16 | 1.000,01 | 0,00 | 3 | 1.000,01 | 333,336666… | 333,34 | Manual 2025 (prorrateo) |
| C17 | 1.000,00 | 0,00 | 7 | 1.000,00 | 142,857142… | 142,86 | Manual 2025 (prorrateo) |
| C18 | 1.000,01 | 0,00 | 2 | 1.000,01 | 500,005000 | 500,01 | ADR 003 §3 (medio céntimo) |
| C19 | 0,01 | 0,00 | 2 | 0,01 | 0,005000 | 0,01 | ADR 003 §3 (medio céntimo) |
| C20 | 1.000,00 | 0,00 | 0 | 1.000,00 | 1.000,000000 | 1.000,00 | ADR 003 §3.e (divisor) |
| C21 | 1.000,00 | 0,00 | 1 | 1.000,00 | 1.000,000000 | 1.000,00 | Manual 2025 (100 %) |
| C22 | 1.000,00 | 0,00 | −2 | 1.000,00 | 1.000,000000 | 1.000,00 | ADR 003 §3.e (divisor) |

Fronteras del umbral `u = 4.000,00`: C3 (`u − 0,01`), C4 (`u`), C5 (`u + 0,01`); C7 es la
`u − 0,01` alcanzada por la minoración con subvenciones en lugar de por el importe, y C13 muestra
que la minoración se aplica antes del límite. El 100 % se fija con C3 y C21: la deducción **es** la
base; un 90 % daría 3.599,99 en C3.

Los casos con `N > 1` usan bases por debajo del límite de 4.000,00 a propósito: así el resultado no
depende de si el prorrateo se aplica antes o después del límite (duda abierta de la sección 6).

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Zero_Cost_Zero_Deduction:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Zero_Cost_Zero_Deduction:
  # Frontera inferior: coste 0,00 y sin subvenciones → base 0,00 → $0.00.
  definition result.charging_point_installation_cost equals $0.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_One_Cent_Cost_One_Cent_Deduction:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_One_Cent_Cost_One_Cent_Deduction:
  # El 100 % de la base: coste 0,01 → base 0,01 → $0.01. Un tipo inferior al 100 % daría $0.00,
  # así que el primer céntimo ya fija el porcentaje.
  definition result.charging_point_installation_cost equals $0.01
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Base_Cap_Lower_Boundary_3999_99:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Base_Cap_Lower_Boundary_3999_99:
  # u − 0,01 del límite del art. 1.Veinte.2: base 3.999,99, 100 % → $3,999.99. Sin límite y con
  # un tipo menor, la salida sería otra: el caso fija que la deducción es la base.
  definition result.charging_point_installation_cost equals $3,999.99
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $3,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Base_Cap_Exact_4000:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Base_Cap_Exact_4000:
  # u del límite, «con un límite máximo de 4.000 euros»: base 4.000,00 → $4,000.00. El límite
  # pertenece al tramo admitido: 4.000,00 es base válida.
  definition result.charging_point_installation_cost equals $4,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Base_Cap_Upper_Boundary_4000_01:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Base_Cap_Upper_Boundary_4000_01:
  # u + 0,01 del límite: la base se acota en 4.000,00 y la deducción se queda en $4,000.00, no
  # en 4.000,01.
  definition result.charging_point_installation_cost equals $4,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Then_Cap_Five_Thousand:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Then_Cap_Five_Thousand:
  # «minorada con las subvenciones o ayudas públicas percibidas, con un límite máximo de 4.000
  # euros»: 5.000,00 − 1.000,00 = 4.000,00 → $4,000.00. La minoración y el límite dan el mismo
  # importe por caminos distintos, que es justo lo que el texto describe.
  definition result.charging_point_installation_cost equals $5,000.00
  definition result.public_subsidies_amount equals $1,000.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Leave_Just_Below_Cap:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Leave_Just_Below_Cap:
  # 4.000,02 − 0,03 = 3.999,99 → $3,999.99. Mismo importe que C3 pero alcanzado por la
  # minoración: fija que el límite se aplica a la base ya minorada.
  definition result.charging_point_installation_cost equals $4,000.02
  definition result.public_subsidies_amount equals $0.03
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $3,999.99
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Far_Above_Cap_Ten_Thousand:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Far_Above_Cap_Ten_Thousand:
  # Instalación de 10.000,00 sin subvenciones: base acotada 4.000,00 → $4,000.00. Es el caso que
  # separa el límite de base del porcentaje (un 40 % de 10.000,00 daría lo mismo, pero solo si el
  # límite se aplicara a la base, que es lo que dice el texto).
  definition result.charging_point_installation_cost equals $10,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $4,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Exceed_Cost_Zero:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Exceed_Cost_Zero:
  # Subvención mayor que el coste: 1.000,00 − 1.500,00 = −500,00 → la base se acota en $0.00 y
  # la deducción es $0.00 (ADR 003 §4.1). Una base negativa no puede dar deducción negativa.
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $1,500.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_One_Cent_Below_Cost:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_One_Cent_Below_Cost:
  # El otro lado de la frontera del suelo: 1.000,00 − 999,99 = 0,01 → $0.01. El céntimo que
  # sobrevive a la subvención se deduce entero, porque el tipo es el 100 %.
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $999.99
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Negative_Cost_Floored:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Negative_Cost_Floored:
  # Clase de entrada `negative_money`: un coste literal negativo deja la base en $0.00 y la
  # deducción en $0.00 (ADR 003 §4.1). Sin el suelo la base sería −1.000,00 y la salida,
  # −$1,000.00.
  definition result.charging_point_installation_cost equals -$1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Negative_Subsidies_Increases_Base:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Negative_Subsidies_Increases_Base:
  # Clase de entrada `negative_money` sobre las subvenciones: 1.000,00 − (−500,00) = 1.500,00 →
  # $1,500.00. El signo se conserva en la minoración; el suelo del art. 1.Veinte.2 solo actúa
  # cuando la base queda negativa.
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals -$500.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Keep_Base_Below_Cap:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Subsidies_Keep_Base_Below_Cap:
  # 4.000,01 − 1,00 = 3.999,01 → $3,999.01: un céntimo por encima del límite de gasto, con un
  # euro de subvención, deja la base por debajo de 4.000,00 y el límite no llega a morder.
  definition result.charging_point_installation_cost equals $4,000.01
  definition result.public_subsidies_amount equals $1.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $3,999.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Two_Taxpayers:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Two_Taxpayers:
  # Manual 2025, «procederá el prorrateo de la deducción, a partes iguales en el caso de
  # gananciales»: 100 % × 3.000,00 ÷ 2 = 1.500,000000 → $1,500.00.
  definition result.charging_point_installation_cost equals $3,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_charging_point_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Three_Taxpayers_Rounds_Down:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Three_Taxpayers_Rounds_Down:
  # 1.000,00 ÷ 3 = 333,333333… → $333.33. El redondeo del prorrateo es único, al final, sobre
  # la base ya acotada (ADR 003 §3.c.1).
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.electric_vehicle_charging_point_deduction = $333.33
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Three_Taxpayers_Rounds_Up:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Three_Taxpayers_Rounds_Up:
  # 1.000,01 ÷ 3 = 333,336666… → $333.34. Un céntimo más de coste sube el céntimo del reparto.
  definition result.charging_point_installation_cost equals $1,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.electric_vehicle_charging_point_deduction = $333.34
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Seven_Taxpayers:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Seven_Taxpayers:
  # 1.000,00 ÷ 7 = 142,857142… → $142.86. El tercer decimal (7) obliga a subir.
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.electric_vehicle_charging_point_deduction = $142.86
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Half_Cent_Rounds_Away:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Half_Cent_Rounds_Away:
  # 1.000,01 ÷ 2 = 500,005000, medio céntimo exacto: `money` redondea alejándose de cero
  # (ADR 003 §3), de modo que la salida es $500.01. Es el único medio céntimo alcanzable en este
  # módulo (en el 20 % el producto nunca cae en el medio céntimo).
  definition result.charging_point_installation_cost equals $1,000.01
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_charging_point_deduction = $500.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Half_Cent_One_Cent_Base:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Half_Cent_One_Cent_Base:
  # El medio céntimo en el extremo inferior: 0,01 ÷ 2 = 0,005000 → $0.01, no $0.00. Sin el
  # redondeo hacia fuera, el único contribuyente de un reparto al 50 % perdería la deducción.
  definition result.charging_point_installation_cost equals $0.01
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.electric_vehicle_charging_point_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Zero_Divisor:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Sharing_Zero_Divisor:
  # Clase de entrada `zero_divisor`: ningún contribuyente en el reparto es un dato fuera de
  # dominio, y el divisor se blinda con `Integer.max of (N, 1)` (ADR 003 §3.e), así que la
  # deducción es la base íntegra: 100 % × 1.000,00 ÷ 1 = $1,000.00. Sin el blindaje la división
  # no estaría definida.
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.electric_vehicle_charging_point_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Hundred_Percent_Exact:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Hundred_Percent_Exact:
  # Manual 2025, «El 100 por 100 de la base definida en el punto siguiente»: un solo
  # contribuyente con 1.000,00 de base deduce 1.000,00. Fija el tipo exacto del 100 %: el ±0,01
  # del umbral sería $999.99 (99 %) o $1,000.01 (101 %), ambos inalcanzables con base 1.000,00.
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.electric_vehicle_charging_point_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU07_Charging_Negative_Sharing_Divisor:
  output result scope Murcia_water_and_charging_deductions.MurciaElectricVehicleChargingPointDeduction
scope Test_Oracle_Murcia_W2MU07_Charging_Negative_Sharing_Divisor:
  # Un reparto entre un número negativo de contribuyentes cae al mismo blindaje:
  # `Integer.max of (-2, 1) = 1` → $1,000.00 (ADR 003 §3.e). Sin él la deducción sería negativa
  # y el suelo la dejaría en $0.00, que es un resultado distinto.
  definition result.charging_point_installation_cost equals $1,000.00
  definition result.public_subsidies_amount equals $0.00
  definition result.taxpayers_sharing_deduction equals -2
  assertion result.electric_vehicle_charging_point_deduction = $1,000.00
```

## 5. Clases de entrada obligatorias y su evidencia

- `negative_money`: W16 (`-$0.01`), W17 (`-$300.00`), W18 (`-$5,000.00`), C11
  (`-$1,000.00` sobre el coste) y C12 (`-$500.00` sobre las subvenciones). El suelo en `$0` y la
  conservación del signo en la minoración son las dos caras del mismo dato de entrada.
- `zero_divisor`: C20 (`taxpayers_sharing_deduction = 0`) y C22 (`= -2`), el divisor del
  prorrateo del Manual 2025. `zero_divisor_fields` no añade nada: `…sharing…` ya está en la lista
  por defecto de `scripts/check_boundaries.py`.
- Este ticket no declara `empty_and_singleton_list` ni `boundary_dates` y sus dos `scopes` no
  reciben listas ni fechas, así que no hay evidencia que aportar de esas dos clases.

## 6. Dudas abiertas que este fichero documenta (se escalan en el cierre JSON, no se ajustan aquí)

1. **El tipo del art. 1.Veinte no está en el texto fijado.** El art. 1.Veinte.2 fija la base y su
   límite, pero no el porcentaje; el 100 % procede del Manual 2025 («El 100 por 100 de la base
   definida en el punto siguiente»), que es la duda D-6 del Planner y una fuente autorizada por
   `AGENTS.md` §4.2. Los casos C2, C3 y C21 esperan la deducción igual a la base; si el tipo fuera
   otro, esos tres casos son los que lo delatan.
2. **Orden del prorrateo y del límite de 4.000.** El Manual dice «prorrateo de la deducción» y
   «un límite máximo de 4.000 euros por infraestructura de recarga y contribuyente». Se lee como
   límite sobre la base de cada contribuyente y prorrateo posterior de la deducción, que es lo que
   suponen los casos C14 a C19; todos usan bases por debajo de 4.000,00 para no depender del orden.
3. **El tope de 60 euros es redundante.** Con el 20 % y la base máxima de 300,00 el producto
   máximo es 60,00, y `0,2 × 299,98` ya redondea a 60,00. Se prueba igualmente (W14, W15) porque
   el texto lo impone como tope autónomo; no hay caso que distinga las dos lecturas.
4. **Hechos acreditados que el módulo no recibe.** El art. 1.Cuatro.3 (vivienda habitual),
   el art. 1.Cuatro.5 (reconocimiento previo de la Administración regional), el art. 1.Veinte.2
   (justificación con factura) y el art. 1.Veinte.3 (dos años de titularidad y funcionamiento) no
   tienen entrada en la `catala-metadata` congelada: el módulo deduce sobre cualquier importe
   positivo. Los casos de este fichero se calculan con esos requisitos cumplidos.
5. **Remanente del art. 1.Veinte.4.** La aplicación en los tres periodos posteriores por
   insuficiencia de cuota íntegra autonómica no se modela: `electric_vehicle_charging_point_deduction`
   es el importe generado en el ejercicio, no el aplicado en la cuota.
