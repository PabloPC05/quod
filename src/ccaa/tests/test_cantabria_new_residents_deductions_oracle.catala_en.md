> Using Cantabria_new_residents_deductions

# Tests (Oracle) — W2-CB-16 Deducción por inversiones de nuevos contribuyentes procedentes del extranjero y deducción por gastos de desplazamiento de nuevos residentes (arts. 2.15 y 2.16)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), artículo **2.15** (líneas 368-402) y artículo **2.16**
(líneas 404-431). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cantabria.json`, con huella
`7dd29a1d6e09319f3fb325339242b5f0e682eccfbf741c7e492ad391843f585d`: dos scopes
(`CantabriaForeignNewTaxpayerInvestmentDeduction` y `CantabriaNewResidentRelocationDeduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Artículo 2.15 — Deducción por inversiones de nuevos contribuyentes procedentes del extranjero (líneas 368-402)

```text
15\. Deducción por inversiones de nuevos contribuyentes procedentes del extranjero.

1\. Las personas físicas no residentes en España que se conviertan en contribuyentes del Impuesto sobre la Renta de las Personas Físicas en Cantabria, podrán aplicar una deducción del 20 % del valor de adquisición, incluyendo los gastos y tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el adquirente, en los siguientes elementos patrimoniales:

a) Bienes inmuebles que no estén destinados a vivienda o vivienda turística y no estén afectos a una actividad económica.

b) Valores representativos de la cesión a terceros de capitales propios, negociados o no, en mercados organizados.

c) Valores representativos de la participación en fondos propios de cualquier tipo de entidad, negociados o no, en mercados organizados.

2\. Para la aplicación de la presente deducción será necesario que se cumplan los siguientes requisitos:

a) En el caso de inversión en inmuebles, estos deberán estar situados en Cantabria.

b) En el caso de los valores representativos definidos en las letras b) y c) del apartado anterior la entidad deberá tener su domicilio social y fiscal en Cantabria y desarrollar una actividad económica. No se considerará que se desarrolla una actividad económica cuando se tenga por actividad principal la gestión de un patrimonio mobiliario o inmobiliario, de acuerdo con lo establecido en el artículo 4. Ocho dos. A) de la Ley 19/1991, de 6 de junio, del Impuesto sobre el Patrimonio.

La participación directa o indirecta del contribuyente, junto con la que posean en la misma entidad su cónyuge o cualquier persona unida al contribuyente por parentesco, en línea recta o colateral, por consanguinidad o afinidad, hasta el segundo grado incluido, no puede ser, durante ningún día de los años naturales de mantenimiento de la participación, superior al 40 por ciento del capital social de la entidad o de sus derechos de voto, no pudiendo el contribuyente en ningún caso llevar a cabo funciones ejecutivas ni de dirección ni mantener una relación laboral en la entidad objeto de la inversión.

c) La inversión debe ser realizada en el propio ejercicio de la adquisición de la residencia fiscal en Cantabria, conforme a la normativa del Impuesto sobre la Renta de las Personas Físicas, o en el ejercicio siguiente. En el caso de inversión en valores representativos de la cesión a terceros de capitales propios emitidos por entidades españolas y de valores representativos de la participación en fondos propios de entidades españolas, la inversión también podrá realizarse en el ejercicio anterior al de la adquisición de la citada residencia.

El contribuyente deberá mantener la inversión adquirida durante un plazo de seis años, siendo válidas las transmisiones onerosas de los elementos patrimoniales adquiridos con reinversión total del importe obtenido con la trasmisión, en el plazo de un mes desde las mismas.

d) Que el contribuyente no haya sido residente en España durante los cinco años anteriores al cambio de residencia al territorio de Cantabria.

3\. La deducción podrá ser aplicada en el ejercicio en el que se produzca la inversión y en los cinco ejercicios siguientes inmediatos y sucesivos en caso de insuficiencia de cuota íntegra.

En el caso de que la inversión se haya realizado en el ejercicio anterior al de la adquisición de la condición de contribuyente del Impuesto sobre la Renta de las Personas Físicas en Cantabria, para los bienes respecto de los cuales se prevé esta posibilidad en el apartado 2.c), la deducción podrá ser aplicada en el ejercicio en el que se adquiera la citada residencia fiscal o en los cinco ejercicios siguientes inmediatos y sucesivos, en caso de insuficiencia de cuota íntegra.

4\. Esta deducción podrá ser de aplicación a todas aquellas personas que se conviertan en contribuyentes del Impuesto sobre la Renta de las Personas Físicas en Cantabria a partir del 1 de enero de 2025 aun cuando las inversiones se hayan realizado durante el ejercicio anterior, en los supuestos recogidos en el apartado 2.c).

Además, deberá mantener la condición de contribuyente del Impuesto sobre la Renta de las Personas Físicas en Cantabria hasta el último ejercicio del periodo de mantenimiento de la inversión.

La pérdida de la residencia en Cantabria en el período de obligación de mantenimiento de la inversión o el incumplimiento de la obligación de mantenimiento de la inversión realizada, incluyendo el supuesto de transmisión sin reinversión total, originarán la pérdida de la deducción aplicada.

5\. Esta deducción resultará incompatible, para las mismas inversiones, con la deducción por inversión en la adquisición de acciones y participaciones sociales de nuevas entidades o de reciente creación establecida en apartado 6 de este artículo.
```

### Artículo 2.16 — Deducción para compensar los gastos de desplazamiento y permanencia de nuevos residentes en Cantabria (líneas 404-431)

```text
16\. Deducción para compensar los gastos de desplazamiento y permanencia de nuevos residentes en Cantabria.

1\. Los contribuyentes que trasladen su residencia habitual a Cantabria desde otra Comunidad Autónoma, para compensar los gastos de desplazamiento y permanencia que se generan por cambiar de vivienda habitual, podrán beneficiarse de una deducción en la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas siempre que se cumplan las siguientes condiciones:

a) Que el contribuyente no haya tenido su residencia habitual en Cantabria durante los cuatro años anteriores a la fecha del traslado.

b) Que el contribuyente mantenga su residencia habitual en Cantabria durante, al menos, los tres años inmediatamente posteriores al de la adquisición de la condición de residente.

2\. Esta deducción se aplicará en el período impositivo en el que se adquiera la condición de residente habitual en el territorio de Cantabria y durante los tres posteriores. En el supuesto de que se carezca de cuota íntegra autonómica suficiente para aplicar la totalidad de la deducción generada en cada periodo, el importe no deducido podrá compensarse exclusivamente en los cuatro ejercicios siguientes.

3\. Esta deducción, así como los importes que queden pendientes de compensación en ejercicios futuros, minorará la cuota íntegra autonómica en primer lugar.

4\. La cuantía de la deducción será:

a) Con carácter general, el 10 por 100 de los gastos que se generen para el contribuyente como consecuencia del traslado de su domicilio fiscal a Cantabria con un máximo anual de 1000 euros.

b) Cuando el traslado sea por motivos laborales, lo que se acreditará por cualquier medio de prueba admisible en derecho, el 25 por 100 % de los gastos que se generen para el contribuyente como consecuencia del traslado de su domicilio fiscal a Cantabria hasta un máximo de 1500 euros.

5\. A los efectos de la presente deducción, se considerarán gastos generados como consecuencia del traslado de domicilio los siguientes:

a) Gastos de viaje y mudanza necesarios para el establecimiento del contribuyente y los miembros de su unidad familiar en Cantabria.

b) Gastos derivados de la escolarización en Cantabria de los descendientes del contribuyente durante las etapas correspondientes a la enseñanza obligatoria y bachillerato.

c) Gastos por arrendamiento de vivienda habitual del contribuyente en Cantabria, así como los gastos originados por la contratación de servicios o suministros vinculados a la misma, no incluyéndose el coste del servicio o suministro.

6\. La pérdida de la residencia en Cantabria en el período de obligación de mantenimiento de la residencia originará la pérdida de la deducción aplicada.

```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 Art. 2.15 (`CantabriaForeignNewTaxpayerInvestmentDeduction`)

El apartado 1 concede «una deducción del 20 % del valor de adquisición, incluyendo los gastos y
tributos inherentes a la adquisición, excluidos los intereses, que hubieran sido satisfechos por el
adquirente». El 20 % se aplica sobre una única magnitud, el valor de adquisición ya agregado con sus
gastos y tributos inherentes y sin intereses: el contribuyente no suma nada más y no hay tope de
importe en ningún apartado del artículo. El apartado 2 y el 4 son requisitos, no cuantías: inmueble
situado en Cantabria o entidad con domicilio social y fiscal en Cantabria con actividad económica real
(2.a y 2.b), participación propia más la del cónyuge y parientes hasta el segundo grado que no
«pueda ser, durante ningún día de los años naturales de mantenimiento de la participación, superior al
40 por ciento del capital social de la entidad o de sus derechos de voto», sin funciones ejecutivas ni
de dirección ni relación laboral (2.b, párrafo segundo), inversión en el ejercicio de la residencia o
el siguiente —el anterior también para valores españoles— y mantenimiento durante seis años con
reinversión total en el mes siguiente a una transmisión onerosa (2.c), no residente en España en los
cinco años anteriores (2.d) y contribuyente en Cantabria desde el 1 de enero de 2025 hasta el último
ejercicio de mantenimiento (apartado 4).

Fórmula deducida, con `requirements_met` como el booleano del llamador que acredita **todos** esos
requisitos:

`deducción = max($0, redondeo_al_céntimo(0,20 × valor de adquisición))` si `requirements_met`;
`$0` si no.

El suelo `$0` es el de ADR 003 §4.1: una deducción en cuota es una minoración y su importe nunca es
negativo. La cadena se arrastra en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d).

Observación aritmética que fija los casos de redondeo: el 20 % de un importe con dos decimales **nunca
cae en medio céntimo**. Con el valor en céntimos `n`, el 20 % son `n/500` céntimos, y un empate exigiría
`n/500 = k/100 + 0,005`, es decir `n = 5k + 2,5`, que no es entero. Por eso este scope se prueba con un
tercer decimal por debajo de cinco y otro por encima (§3), y no con un empate.

### 1.2 Art. 2.16 (`CantabriaNewResidentRelocationDeduction`)

El apartado 4 fija dos cuantías alternativas sobre «los gastos que se generen para el contribuyente
como consecuencia del traslado de su domicilio fiscal a Cantabria»:

- letra a), «con carácter general, el 10 por 100 de los gastos [...] con un máximo anual de 1000
  euros»;
- letra b), «cuando el traslado sea por motivos laborales [...] el 25 por 100 % de los gastos [...]
  hasta un máximo de 1500 euros».

La letra b) no se acumula a la a): sustituye el porcentaje **y** el tope cuando concurre el motivo
laboral acreditado, de modo que el llamador entrega un solo booleano y el scope devuelve una sola
cuantía. Como 25 % > 10 % y 1.500 > 1.000, la rama laboral nunca es inferior a la general: no hay
conflicto que resolver con `label`.

Fórmula deducida:

`porcentaje = 25 % si relocation_for_employment_reasons, 10 % si no`
`tope = $1,500.00 si relocation_for_employment_reasons, $1,000.00 si no`
`deducción = max($0, min(tope, redondeo_al_céntimo(porcentaje × gastos)))` si `requirements_met`;
`$0` si no.

El apartado 1 pone las condiciones del contribuyente: traslado a Cantabria «desde otra Comunidad
Autónoma», sin residencia habitual en Cantabria «durante los cuatro años anteriores a la fecha del
traslado» (1.a) y mantenimiento de la residencia «durante, al menos, los tres años inmediatamente
posteriores al de la adquisición de la condición de residente» (1.b). El apartado 2 (aplicación en el
ejercicio y en los tres posteriores, con compensación del sobrante en los cuatro siguientes), el 3
(minoración «en primer lugar» de la cuota íntegra autonómica) y el 6 (pérdida de la deducción si se
pierde la residencia) son efectos en la liquidación del llamador, no cuantías de este scope.

### 1.3 Lo que la interfaz congelada deja probar y lo que no

Los dos scopes exponen **un solo output** (`foreign_new_taxpayer_investment_deduction` y
`new_resident_relocation_deduction`). Los `internal` de la metadata congelada
(`deduction_amount`, `applicable_percentage`, `applicable_cap`, `deduction_before_cap`) no son
outputs y un `assertion` sobre ellos no compila («is not a declared output of scope»). Por eso todos
los casos de este fichero aseveran el output y eligen las entradas de modo que el importe devuelto
identifique sin ambigüedad qué rama legal se ha aplicado: los porcentajes se distinguen por el
importe (§2, §5 y §6) y los topes por el recorte (§5 y §6).

Los umbrales en **años** y el umbral del **40 %** del backlog no tienen forma de frontera
`u − 0,01 / u / u + 0,01` en esta interfaz: viven dentro del booleano `requirements_met`, que el
llamador acredita con el expediente (participación del 40 % día a día, seis años de mantenimiento de
la inversión, cinco años sin residencia en España, cuatro años sin residencia en Cantabria y tres
años de mantenimiento de la residencia). Se prueban, por tanto, en la única frontera que la metadata
declara —`true` frente a `false`, con el mismo importe— y se deja constancia en el cierre JSON de que
su valor exacto no es verificable desde el scope (duda abierta, no discrepancia con el BOE).

## 2. Art. 2.15 — el 20 % y la identificación de la rama

El porcentaje es del **20 %**, no del 10 % ni del 25 % del art. 2.16, y el artículo **no tiene tope**:
los tres primeros casos fijan el 20 % con importes en los que los otros dos porcentajes darían cifras
distintas y el tercero lo hace con un millón de euros.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Value_50_000:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Value_50_000:
  # 20 % × 50.000,00 = 10.000,00 → $10,000.00. Con el 10 % serían 5.000,00 y con
  # el 25 % del art. 2.16, 12.500,00: el caso fija el tipo del art. 2.15.1.
  definition result.acquired_assets_value equals $50,000.00
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $10,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Value_1_000:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Value_1_000:
  # 20 % × 1.000,00 = 200,00 exactos → $200.00 (no $100.00 ni $250.00).
  definition result.acquired_assets_value equals $1,000.00
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_No_Cap_One_Million:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_No_Cap_One_Million:
  # 20 % × 1.000.000,00 = 200.000,00 → $200,000.00. El art. 2.15 no pone ningún
  # tope de importe; si el módulo aplicara un máximo (1.000 o 1.500 del art. 2.16)
  # este caso lo delata.
  definition result.acquired_assets_value equals $1,000,000.00
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $200,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Value_1_00:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Value_1_00:
  # 20 % × 1,00 = 0,20 → $0.20.
  definition result.acquired_assets_value equals $1.00
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $0.20
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Value_0_05_Cent_Visible:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Value_0_05_Cent_Visible:
  # 20 % × 0,05 = 0,010 → el céntimo es visible → $0.01 (y no $0.00).
  definition result.acquired_assets_value equals $0.05
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $0.01
```

## 3. Art. 2.15 — un solo redondeo al céntimo

Con el 20 % de un importe con dos decimales, el resultado tiene como mucho tres decimales. El tercer
decimal decide: por debajo de cinco baja y a partir de cinco sube (ADR 003 §3.d, «mitad al alza» en
valor absoluto). No hay empate posible (§1.1), así que se prueban los dos lados del corte.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Round_Third_Decimal_4:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Round_Third_Decimal_4:
  # 20 % × 123,42 = 24,684 → tercer decimal 4 → baja → $24.68.
  definition result.acquired_assets_value equals $123.42
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $24.68
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Round_Third_Decimal_6:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Round_Third_Decimal_6:
  # 20 % × 123,43 = 24,686 → tercer decimal 6 → sube → $24.69.
  definition result.acquired_assets_value equals $123.43
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $24.69
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Round_Above_Half:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Round_Above_Half:
  # 20 % × 1.234.53 = 246,906 → tercer decimal 6 → sube → $246.91 (no $246.90).
  definition result.acquired_assets_value equals $1,234.53
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Round_Truncation_Detector:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Round_Truncation_Detector:
  # 20 % × 1.234,56 = 246,912 → $246.91. Un truncamiento daría $246.91 también,
  # así que este caso acompaña al anterior, que sí distingue truncar de redondear.
  definition result.acquired_assets_value equals $1,234.56
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $246.91
```

## 4. Art. 2.15 — `$0`, importe negativo y `requirements_met`

El suelo es `$0` (ADR 003 §4.1): un valor de adquisición negativo no puede devolver una deducción
negativa. La frontera `$0` se prueba en `$0` y en `$0,01` y con los dos negativos literales.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Value_Zero:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Value_Zero:
  # $0 en $0: sin valor de adquisición no hay base → $0.00.
  definition result.acquired_assets_value equals $0.00
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Value_One_Cent:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Value_One_Cent:
  # $0,01 en $0,01: 20 % × 0,01 = 0,002 → no llega a medio céntimo → $0.00.
  definition result.acquired_assets_value equals $0.01
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Negative_Value_Floor:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Negative_Value_Floor:
  # Importe negativo literal: 20 % × (−1.000,00) = −200,00 → suelo de ADR 003
  # §4.1 → $0.00, nunca un importe negativo.
  definition result.acquired_assets_value equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Negative_One_Cent_Floor:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Negative_One_Cent_Floor:
  # Importe negativo literal más pequeño: 20 % × (−0,01) = −0,002 → $0.00.
  definition result.acquired_assets_value equals -$0.01
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Requirements_Not_Met:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Requirements_Not_Met:
  # Mismo valor que Test_..._Requirements_Met (100.000,00) con los requisitos
  # incumplidos: la deducción es $0.00. Es la frontera del 40 % del capital, de los
  # seis años de mantenimiento, de los cinco años sin residencia en España y del
  # alta como contribuyente desde 1-1-2025, que el llamador resume en el booleano.
  definition result.acquired_assets_value equals $100,000.00
  definition result.requirements_met equals false
  assertion result.foreign_new_taxpayer_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art215_Requirements_Met:
  output result scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
scope Test_Oracle_Cantabria_CB16_Art215_Requirements_Met:
  # Los requisitos acreditados con el mismo valor: 20 % × 100.000,00 = 20.000,00
  # → $20,000.00. El par de casos aísla el efecto del booleano.
  definition result.acquired_assets_value equals $100,000.00
  definition result.requirements_met equals true
  assertion result.foreign_new_taxpayer_investment_deduction = $20,000.00
```

## 5. Art. 2.16.4.a) — el 10 % general y el tope de 1.000 euros

El tope muerde exactamente cuando 10 % × gastos supera 1.000,00, esto es, cuando los gastos superan
10.000,00. Frontera: `u − 0,01` en 9.999,90 (→ 999,99, todavía por debajo), `u` en 10.000,00
(→ 1.000,00 exactos, «un máximo anual de 1000 euros» admite el valor exacto) y `u + 0,01` en
10.000,10 (→ 1.000,01 recortado a 1.000,00).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_General_Under_9_999_90:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_General_Under_9_999_90:
  # u − 0,01 del tope general: 10 % × 9.999,90 = 999,990 → $999.99, por debajo
  # de los 1.000 euros de la letra a).
  definition result.relocation_expenses_paid equals $9,999.90
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_General_At_10_000_00:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_General_At_10_000_00:
  # u del tope general: 10 % × 10.000,00 = 1.000,00 exactos → $1,000.00 («con un
  # máximo anual de 1000 euros» admite el valor exacto, ADR 003 §1.1).
  definition result.relocation_expenses_paid equals $10,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_General_Over_10_000_10:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_General_Over_10_000_10:
  # u + 0,01 del tope general: 10 % × 10.000,10 = 1.000,01 → el tope lo recorta a
  # $1,000.00 (el céntimo de más no se deduce) y no a $1,500.00.
  definition result.relocation_expenses_paid equals $10,000.10
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_General_20_000_00:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_General_20_000_00:
  # 10 % × 20.000,00 = 2.000,00, muy por encima del tope general: $1,000.00 y no
  # $1,500.00 (el tope de 1.500 es solo de la letra b)).
  definition result.relocation_expenses_paid equals $20,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,000.00
```

## 6. Art. 2.16.4.b) — el 25 % por motivos laborales y el tope de 1.500 euros

El tope de la letra b) muerde cuando 25 % × gastos supera 1.500,00, esto es, cuando los gastos
superan 6.000,00. Frontera: `u − 0,01` en 5.999,96 (→ 1.499,99), `u` en 6.000,00 (→ 1.500,00) y
`u + 0,01` en 6.000,10 (→ 1.500,025, que el tope recorta a 1.500,00).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_Under_5_999_96:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_Under_5_999_96:
  # u − 0,01 del tope laboral: 25 % × 5.999,96 = 1.499,99 exactos → $1,499.99.
  definition result.relocation_expenses_paid equals $5,999.96
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,499.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_At_6_000_00:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_At_6_000_00:
  # u del tope laboral: 25 % × 6.000,00 = 1.500,00 exactos → $1,500.00 («hasta un
  # máximo de 1500 euros» admite el valor exacto).
  definition result.relocation_expenses_paid equals $6,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_Over_6_000_10:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_Over_6_000_10:
  # u + 0,01 del tope laboral: 25 % × 6.000,10 = 1.500,025 → un solo redondeo
  # daría 1.500,03 y el tope de la letra b) lo deja en $1,500.00.
  definition result.relocation_expenses_paid equals $6,000.10
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_20_000_00:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_20_000_00:
  # 25 % × 20.000,00 = 5.000,00 → tope laboral → $1,500.00.
  definition result.relocation_expenses_paid equals $20,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,500.00
```

## 7. Art. 2.16 — la letra b) sustituye a la a), no se acumula

Los cuatro pares siguientes usan los mismos gastos con los dos valores del booleano: el importe
devuelto identifica cuál de las dos letras del apartado 4 se ha aplicado, y descarta que se sumen ni
que se apliquen los dos topes a la vez.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Branch_1_000_General:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Branch_1_000_General:
  # 1.000,00 de gastos sin motivo laboral: 10 % × 1.000,00 = 100,00 → $100.00.
  definition result.relocation_expenses_paid equals $1,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Branch_1_000_Employment:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Branch_1_000_Employment:
  # Los mismos 1.000,00 con motivo laboral: 25 % × 1.000,00 = 250,00 → $250.00.
  definition result.relocation_expenses_paid equals $1,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Branch_8_000_General:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Branch_8_000_General:
  # 8.000,00 de gastos sin motivo laboral: 10 % × 8.000,00 = 800,00 → $800.00,
  # todavía por debajo del tope de 1.000.
  definition result.relocation_expenses_paid equals $8,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Branch_8_000_Employment:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Branch_8_000_Employment:
  # Los mismos 8.000,00 con motivo laboral: 25 % × 8.000,00 = 2.000,00 → tope de
  # la letra b) → $1,500.00 (ni 2.000,00, ni 1.000,00, ni 800,00).
  definition result.relocation_expenses_paid equals $8,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_Cap_Is_1_500_Not_1_000:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_Cap_Is_1_500_Not_1_000:
  # 12.000,00 de gastos laborales: 25 % × 12.000,00 = 3.000,00, recortado por el
  # tope de la letra b) → $1,500.00. Si el módulo aplicara el tope general de
  # 1.000 euros daría $1,000.00 y el caso fallaría.
  definition result.relocation_expenses_paid equals $12,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,500.00
```

## 8. Art. 2.16 — redondeo al céntimo en las dos ramas

Con el 10 % el resultado puede tener tres decimales y con el 25 %, cuatro. En los dos casos se
arrastra en `decimal` y se redondea una sola vez al céntimo, mitad al alza en valor absoluto (ADR 003
§3.d).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_General_Below_Half_123_454:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_General_Below_Half_123_454:
  # 10 % × 1.234,54 = 123,454 → tercer decimal 4 → baja → $123.45.
  definition result.relocation_expenses_paid equals $1,234.54
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $123.45
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_General_Tie_123_455:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_General_Tie_123_455:
  # Empate exacto al medio céntimo: 10 % × 1.234,55 = 123,455 → mitad al alza →
  # $123.46 (no $123.45).
  definition result.relocation_expenses_paid equals $1,234.55
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_141_9725:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_141_9725:
  # 25 % × 567,89 = 141,9725 → tercer decimal 2 → baja → $141.97.
  definition result.relocation_expenses_paid equals $567.89
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $141.97
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_Tie_2_505:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_Tie_2_505:
  # Empate exacto al medio céntimo en la rama laboral: 25 % × 10,02 = 2,505 →
  # mitad al alza → $2.51 (no $2.50).
  definition result.relocation_expenses_paid equals $10.02
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $2.51
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Employment_Tie_At_Cent_0_005:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Employment_Tie_At_Cent_0_005:
  # Empate en el primer céntimo: 25 % × 0,02 = 0,005 → mitad al alza → $0.01.
  definition result.relocation_expenses_paid equals $0.02
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_General_Cent_Visible_0_10:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_General_Cent_Visible_0_10:
  # 10 % × 0,10 = 0,010 → el céntimo es visible → $0.01.
  definition result.relocation_expenses_paid equals $0.10
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.01
```

## 9. Art. 2.16 — `$0`, importe negativo y `requirements_met`

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Zero_General:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Zero_General:
  # $0 en $0 (rama general): sin gastos no hay deducción, y no el tope de $1,000.00.
  definition result.relocation_expenses_paid equals $0.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Zero_Employment:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Zero_Employment:
  # $0 en $0 (rama laboral): $0.00 y no el tope de $1,500.00.
  definition result.relocation_expenses_paid equals $0.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_One_Cent_General:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_One_Cent_General:
  # $0,01 en $0,01 (rama general): 10 % × 0,01 = 0,001 → $0.00.
  definition result.relocation_expenses_paid equals $0.01
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_One_Cent_Employment:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_One_Cent_Employment:
  # $0,01 en $0,01 (rama laboral): 25 % × 0,01 = 0,0025 → no llega a medio
  # céntimo → $0.00.
  definition result.relocation_expenses_paid equals $0.01
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Negative_General_Floor:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Negative_General_Floor:
  # Importe negativo literal (rama general): 10 % × (−1.000,00) = −100,00 → suelo
  # de ADR 003 §4.1 → $0.00, nunca un importe negativo.
  definition result.relocation_expenses_paid equals -$1,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Negative_Employment_Floor:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Negative_Employment_Floor:
  # Importe negativo literal (rama laboral): 25 % × (−1.000,00) = −250,00 → suelo
  # → $0.00. También falla la variante del módulo que aplicara el tope con
  # Money.min sin suelo, que devolvería −250,00.
  definition result.relocation_expenses_paid equals -$1,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Negative_One_Cent_Floor:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Negative_One_Cent_Floor:
  # Importe negativo literal más pequeño: 10 % × (−0,01) = −0,001 → $0.00.
  definition result.relocation_expenses_paid equals -$0.01
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Requirements_Not_Met_General:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Requirements_Not_Met_General:
  # Gastos de 12.000,00 con las condiciones del art. 2.16.1 incumplidas (los
  # cuatro años sin residencia en Cantabria del 1.a) o los tres años de
  # mantenimiento del 1.b)): $0.00, no $1,000.00.
  definition result.relocation_expenses_paid equals $12,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals false
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Requirements_Not_Met_Employment:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Requirements_Not_Met_Employment:
  # El mismo incumplimiento en la rama laboral: $0.00, no $1,500.00.
  definition result.relocation_expenses_paid equals $12,000.00
  definition result.relocation_for_employment_reasons equals true
  definition result.requirements_met equals false
  assertion result.new_resident_relocation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Art216_Requirements_Met_General:
  output result scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Art216_Requirements_Met_General:
  # Los requisitos acreditados con los mismos 12.000,00: 10 % × 12.000,00 =
  # 1.200,00 → tope general → $1,000.00. El par aísla el efecto del booleano.
  definition result.relocation_expenses_paid equals $12,000.00
  definition result.relocation_for_employment_reasons equals false
  definition result.requirements_met equals true
  assertion result.new_resident_relocation_deduction = $1,000.00
```

## 10. Independencia de los dos scopes

El art. 2.15.5 declara incompatible la deducción por inversión de nuevos contribuyentes con la del
apartado 6 del mismo artículo —otra deducción, de otro ticket—, no con la del art. 2.16: las dos
deducciones de este ticket son compatibles entre sí y se calculan por separado. El caso siguiente
comprueba que ninguna contamina a la otra con las mismas entradas de un contribuyente que cumple los
dos preceptos.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB16_Both_Scopes_Independent:
  output inversion scope Cantabria_new_residents_deductions.CantabriaForeignNewTaxpayerInvestmentDeduction
  output desplazamiento scope Cantabria_new_residents_deductions.CantabriaNewResidentRelocationDeduction
scope Test_Oracle_Cantabria_CB16_Both_Scopes_Independent:
  # Inversión de 20.000,00: 20 % × 20.000,00 = 4.000,00 → $4,000.00.
  # Gastos de traslado de 3.000,00 sin motivo laboral: 10 % × 3.000,00 = 300,00
  # → $300.00. Ni se suman en un solo scope ni comparten tope: la suma 4.300,00
  # es la única lectura coherente con los dos apartados.
  definition inversion.acquired_assets_value equals $20,000.00
  definition inversion.requirements_met equals true
  definition desplazamiento.relocation_expenses_paid equals $3,000.00
  definition desplazamiento.relocation_for_employment_reasons equals false
  definition desplazamiento.requirements_met equals true
  assertion inversion.foreign_new_taxpayer_investment_deduction = $4,000.00
  assertion desplazamiento.new_resident_relocation_deduction = $300.00
```

## 11. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Dónde se prueba |
| --- | --- |
| 20 % (art. 2.15.1) | §2: 1.000,00 → 200,00; 50.000,00 → 10.000,00; 1.000.000,00 → 200.000,00 (sin tope); 1,00 → 0,20; 0,05 → 0,01 |
| 10 % (art. 2.16.4.a) | §5 y §7: 9.999,90 → 999,99; 10.000,00 → 1.000,00; 10.000,10 → 1.000,00; 1.000,00 → 100,00; 8.000,00 → 800,00 |
| 25 % (art. 2.16.4.b) | §6 y §7: 5.999,96 → 1.499,99; 6.000,00 → 1.500,00; 6.000,10 → 1.500,00; 1.000,00 → 250,00; 8.000,00 → 1.500,00 |
| Tope 1.000 euros (art. 2.16.4.a) | §5: frontera en gastos de 10.000,00 (999,99 / 1.000,00 / 1.000,00) y §7 con 12.000,00 → 1.000,00 |
| Tope 1.500 euros (art. 2.16.4.b) | §6: frontera en gastos de 6.000,00 (1.499,99 / 1.500,00 / 1.500,00) y §7 con 12.000,00 → 1.500,00 |
| 40 % del capital o de los derechos de voto (art. 2.15.2.b) | §4: solo en la frontera `requirements_met` (`false` → $0,00 con 100.000,00 de valor, `true` → 20.000,00). El porcentaje no es una entrada del scope (ver §1.3 y la duda abierta del cierre). |
| Cuatro años sin residencia en Cantabria (art. 2.16.1.a) | §9: `requirements_met = false` → $0,00 con 12.000,00 de gastos, en las dos ramas |
| Tres años de mantenimiento (art. 2.16.1.b) | §9: el mismo par de casos |
| Seis años de mantenimiento de la inversión (art. 2.15.2.c) | §4: `requirements_met = false` → $0,00 con 100.000,00 de valor |
| `$0` | §4 y §9: `$0.00` → `$0.00` y `$0.01` → `$0.00` en los dos scopes y en las dos ramas del art. 2.16 |

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | §4: `-$1,000.00` y `-$0.01` en el art. 2.15 (suelo `$0.00`); §9: `-$1,000.00` en las dos ramas del art. 2.16 y `-$0.01` en la general (suelo `$0.00`) |

Las otras tres clases de `scripts/check_boundaries.py` no aplican a este ticket y el backlog no las
declara (`edge_classes: ["negative_money"]`, `edge_classes_strict: true`, `zero_divisor_fields: []`):
la metadata congelada **no tiene ninguna entrada de tipo lista** (los dos scopes reciben dos y tres
entradas escalares, ninguna lista: no hay lista vacía ni de un solo elemento que probar), **no hay
ningún divisor** que pueda valer cero (los dos scopes solo multiplican por un porcentaje constante y
comparan con un tope; no hay prorrateos, ni cotitulares, ni meses, ni proporciones) y **no hay ninguna
fecha** entre sus entradas (los plazos de cuatro, tres y seis años del texto legal entran resueltos en
`requirements_met` por el llamador, de modo que un 29 de febrero o un fin de mes no llega al scope).

Tampoco hay escala autonómica en este ticket ni cadena de `label` / `exception`: los dos scopes
calculan una cuantía única sin supuestos alternativos ni incompatibilidades internas —la del art.
2.15.5 es con una deducción de otro ticket y la decide el llamador—, así que los tramos de escala y la
prelación de excepciones del protocolo pertenecen a los tickets de `Cantabria_scale` y de las
deducciones con incompatibilidad expresa, no a este.
