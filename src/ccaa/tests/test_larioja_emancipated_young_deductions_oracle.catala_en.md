> Using LaRioja_emancipated_young_deductions

# Tests (Oracle) — W2-LR-09 Deducciones por acceso a Internet y por suministro de luz y gas de los jóvenes emancipados (art. 32.9 y 32.10)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket
(`docs/ticket_reports/W2-LR-09__oracle.json`).

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), artículos **32.9** (líneas 569-593) y **32.10**
(líneas 595-621). Interfaz: la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, huella
`4c4a295748efe5cf37149fb2f0f7e142c95197f030560abb89630e9545daf4a4`: dos *scopes*
(`LaRiojaInternetAccessDeduction` y `LaRiojaUtilitiesDeduction`), cada uno con siete `input`
(`annual_expenses` `money`, `taxpayer_birth_date` `date`, `accrual_date` `date`,
`single_parent_family_unit` `boolean`, `resident_in_small_municipality` `boolean`,
`taxpayers_sharing_deduction` `integer`, `income_limit_met` `boolean`), tres internos
(`young_taxpayer`, `applicable_rate`, `deduction_before_proration`) y un `output` `money`
(`internet_access_deduction` / `utilities_deduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Art. 32.9 — líneas 569-593

```text
9\. Deducción de gastos por acceso a Internet para los jóvenes emancipados.

Los jóvenes que suscriban durante el ejercicio un contrato de acceso a Internet para su vivienda habitual podrán practicar una deducción del 30 % del importe de los gastos anuales facturados y pagados a las empresas suministradoras.

La deducción se ampliará hasta el 40 % para aquellos contribuyentes jóvenes que constituyan unidades familiares monoparentales o tengan su residencia habitual en un municipio de los relacionados en el anexo I de la presente ley.

Además, se deberán cumplir los siguientes requisitos:

a) El contribuyente deberá disponer de la vivienda habitual en régimen de propiedad o arrendamiento.

b) El contrato deberá suscribirse con una antelación mínima de 6 meses a la fecha de devengo del impuesto y deberá mantenerse, al menos, hasta dicha fecha.

c) El contrato deberá constar a nombre del contribuyente con derecho a deducción.

En el caso de que convivan en la misma vivienda habitual más de un contribuyente con derecho a la deducción, la misma será prorrateada entre todos ellos.

A los efectos de la aplicación de la presente deducción, tendrá la consideración de joven aquel contribuyente que no haya cumplido los 36 años de edad a la finalización del periodo impositivo.

Asimismo, se considerará vivienda habitual la regulada en el artículo 68.1.3.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta, en su redacción vigente a 31 de diciembre de 2012; y en el artículo 54 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero, en su redacción vigente a 31 de diciembre de 2012, y en particular, en lo referente al concepto de vivienda habitual, plazo de ocupación y requisitos de permanencia en la misma, entre otros.

Esta deducción podrá aplicarse una única vez por vivienda y por contribuyente, independientemente del régimen de ocupación de la misma.

En ningún caso deberán estar vinculados a una actividad económica los titulares de los contratos y la vivienda mencionados en la presente deducción. Así, ninguno de los titulares del contrato de acceso a Internet podrá aplicar la deducción cuando uno de ellos realice en la vivienda una actividad económica, aunque también constituya su residencia habitual.

Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.
```

### Art. 32.10 — líneas 595-621

```text
10\. Deducción de gastos por suministro de luz y gas de uso doméstico para los jóvenes emancipados.

Los jóvenes que suscriban durante el ejercicio un contrato de suministro eléctrico o de gas para su vivienda habitual, podrán practicar una deducción del 15% del importe de los gastos anuales facturados y pagados a las empresas suministradoras.

La deducción se ampliará al 20% para aquellos contribuyentes jóvenes que tengan su residencia habitual en un municipio de los relacionados en el anexo I de la presente ley.

La deducción se ampliará al 25% para contribuyentes jóvenes que constituyan unidades familiares monoparentales.

Además, deberán cumplirse los siguientes requisitos:

a) El contribuyente deberá disponer de la vivienda habitual en régimen de propiedad o arrendamiento.

b) El o los contratos deberán suscribirse con una antelación mínima de 6 meses a la fecha de devengo del impuesto y deberán mantenerse, al menos, hasta dicha fecha.

c) El o los contratos deberán constar a nombre del contribuyente con derecho a deducción.

En el caso de que convivan en la misma vivienda habitual más de un contribuyente con derecho a la deducción, la misma será prorrateada entre todos ellos.

A los efectos de la aplicación de la presente deducción, tendrá la consideración de joven aquel contribuyente que no haya cumplido los 36 años de edad a la finalización del periodo impositivo.

Asimismo, se considerará vivienda habitual la regulada en el artículo 68.1.3.º de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta, en su redacción vigente a 31 de diciembre de 2012; y en el artículo 54 del Real Decreto 439/2007, de 30 de marzo, por el que se aprueba el Reglamento del Impuesto sobre la Renta de las Personas Físicas y se modifica el Reglamento de Planes y Fondos de Pensiones, aprobado por Real Decreto 304/2004, de 20 de febrero, en su redacción vigente a 31 de diciembre de 2012, y en particular, en lo referente al concepto de vivienda habitual, plazo de ocupación y requisitos de permanencia en la misma, entre otros.

Esta deducción podrá aplicarse una única vez por vivienda y por contribuyente, independientemente del régimen de ocupación de la citada vivienda.

En ningún caso deberán estar vinculados a una actividad económica los titulares de los contratos y la vivienda mencionados en la presente deducción. Así, ninguno de los titulares de los contratos de suministro de luz y gas de uso doméstico podrá aplicar la deducción cuando uno de ellos realice en la vivienda una actividad económica, aunque también constituya su residencia habitual.

Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general sometida a tributación, definida en el artículo 50 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, no exceda de 18.030 euros en tributación individual o de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro sometida a tributación, definida en el artículo 50 antes mencionado, no supere los 1.800 euros.
```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 La fórmula

```
joven     = edad_cumplida(taxpayer_birth_date, accrual_date) < 36

internet (art. 32.9):
  tipo      = 40 % si single_parent_family_unit or resident_in_small_municipality; 30 % en otro caso
  deducción = max($0.00, tipo × annual_expenses ÷ taxpayers_sharing_deduction)
  deducción = $0.00 si not joven or not income_limit_met

luz y gas (art. 32.10):
  tipo      = 25 % si single_parent_family_unit; 20 % si solo resident_in_small_municipality; 15 % en otro caso
  deducción = max($0.00, tipo × annual_expenses ÷ taxpayers_sharing_deduction)
  deducción = $0.00 si not joven or not income_limit_met
```

El tipo y el prorrateo se componen en `decimal` y se convierten a `money` **una sola vez**, en el
último paso (ADR 003 §3.d.1: la AEAT arrastra la cadena exacta y redondea al céntimo más próximo,
mitad al alza). El reparto por tramos del período impositivo lo hace el llamador: el párrafo «Cuando
las circunstancias exigidas en el punto anterior no se den durante todo el período impositivo…»
reparte el gasto y el *scope* aplica el tipo al importe que recibe (ADR 006 §10).

### 1.2 El umbral de los 36 años

«tendrá la consideración de joven aquel contribuyente que **no haya cumplido** los 36 años de edad
**a la finalización del periodo impositivo**» es `completed_age < 36` a la fecha de devengo (art.
61.3.ª LIRPF; ADR 002 y ADR 003 §1.3, fila «menor de N años»). De ahí, y de cómo se cuenta la edad
cumplida (aniversario recortado al último día del mes cuando no existe, ADR 003 §2.2):

- Quien cumple 36 años **el mismo día del devengo** queda fuera: a esa fecha ya los ha cumplido. Es
  el punto `u` y es el caso más discriminante de todo el fichero.
- Quien los cumple **al día siguiente del devengo** entra: punto `u − 0,01`, el último contribuyente
  joven posible con un devengo dado.
- La edad se mide **al final** del período, no al principio: quien cumple 36 dentro del año (por
  ejemplo el 15 de junio, con devengo 31 de diciembre) no es joven, aunque empezara el año con 35.

### 1.3 La concurrencia de las dos ampliaciones

- **Art. 32.9**: «para aquellos contribuyentes jóvenes que constituyan unidades familiares
  monoparentales **o** tengan su residencia habitual en un municipio de los relacionados en el anexo
  I». Es una disyunción y el tipo es único: 40 % con cualquiera de las dos y también con las dos. No
  hay 70 % ni 80 %.
- **Art. 32.10**: las ampliaciones al 20 % y al 25 % van en párrafos separados, sin cláusula de
  alternatividad. ADR 006 §10 resuelve que cada una **sustituye** al 15 % y que, cuando concurren las
  dos, se aplica **el 25 %** (el mayor): el Manual de la AEAT habla «del 20 o el 25 por 100» como un
  porcentaje único y no menciona el 45 %. Su caso de control (1.200,00 con las dos circunstancias →
  25 % × 1.200,00 = **300,00**) y su reparto por tramos (200,00 al 15 % = 30,00; 400,00 al 20 % =
  80,00; 600,00 al 25 % = 150,00; total 260,00) están en §8.

### 1.4 Las dos puertas que no son el tipo

- **No ser joven → $0.00.** El artículo no da una deducción a todos con un tipo reducido para los
  jóvenes: dice «**Los jóvenes** que suscriban durante el ejercicio un contrato… podrán practicar una
  deducción del 30 %» (art. 32.9) y lo mismo el art. 32.10. La condición de joven es el sujeto de la
  deducción, no un requisito de la ampliación.
- **No cumplir el límite de base liquidable → $0.00.** «**Solo** podrán aplicarse esta deducción los
  contribuyentes cuya base liquidable general… no exceda de 18.030 euros en tributación individual o
  de 30.050 euros en tributación conjunta, siempre que la base liquidable del ahorro… no supere los
  1.800 euros.» Esa comprobación es del *scope* `W2-LR-03`, que entrega `income_limit_met`; aquí se
  prueba que un `false` anula la deducción de los dos artículos.

### 1.5 Los umbrales que este fichero no puede probar por no ser entradas del *scope*

- **«antelación mínima de 6 meses a la fecha de devengo»** (letra b) de los dos artículos): la
  `catala-metadata` congelada no recibe la fecha de suscripción del contrato ni su mantenimiento; el
  ticket lo asigna al llamador. No hay entrada que represente el umbral, así que no hay caso que lo
  pruebe. Las fechas de fin de mes de §6 (`|2026-06-30|`, seis meses antes del devengo `|2026-12-31|`)
  documentan la fecha de referencia y que el *scope* solo usa la de devengo. Queda como duda en el
  cierre JSON.
- **18.030 / 30.050 / 1.800 euros** (párrafo penúltimo de los dos artículos): umbral del *scope*
  `W2-LR-03`, no de este; aquí llega resuelto como `income_limit_met`. Por eso este fichero no tiene
  ningún umbral en dinero que probar en `u − 0,01`, `u` y `u + 0,01`.
- **Vivienda habitual en propiedad o arrendamiento, contrato a nombre del contribuyente con derecho,
  alta del contrato (no cambio de titularidad), no vinculación a actividad económica y «una única vez
  por vivienda y por contribuyente»** (letras a) y c), y párrafos cuarto, sexto y séptimo de cada
  artículo): hechos del llamador según la spec congelada. Ningún caso de aquí los simula.
- **No hay escala autonómica ni columna «cuota íntegra»**: estos artículos son deducciones en cuota,
  no tramos de escala; la escala de La Rioja es otro ticket y ADR 003 §1.2 no tiene aquí nada que
  comprobar.
- **No hay `label` ni `exception`**: la `catala-metadata` congelada no declara ninguna y los dos
  artículos no encadenan supuestos que se hagan prevalecer unos sobre otros (la prelación entre el
  tipo general y las ampliaciones es cálculo del tipo, no una excepción legal sobre otra regla). No
  hay cadena de excepciones que probar.
- **No hay listas**: ningún *input* es una lista, así que la clase `empty_and_singleton_list` no
  aplica y el ticket no la declara.

## 2. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` | `u` | `u + 0,01` | Sección |
| :--- | :--- | :--- | :--- | :--- |
| 36 años (arts. 32.9 y 32.10) | nacido `\|1991-01-01\|`: 35 años y 364 días a 31-12-2026 → $360.00 | nacido `\|1990-12-31\|`: 36 años exactos el día del devengo → $0.00 | nacido `\|1990-12-30\|`: 36 años y un día → $0.00 | §4 y §5 |
| 36 años con aniversario el 29 de febrero | nacido `\|1988-02-29\|`, devengo `\|2024-02-28\|`: 35 años → $300.00 | nacido `\|1988-02-29\|`, devengo `\|2024-02-29\|`: 36 años → $0.00 | nacido `\|1988-03-01\|`, devengo `\|2024-02-29\|`: 35 años → $150.00 | §6 |
| 6 meses (letra b) | no ejercitable: el *scope* no recibe la fecha del contrato (§1.5) | no ejercitable | no ejercitable | §6 y cierre JSON |
| 30 % / 40 % (art. 32.9) | 30 % sin circunstancias → $360.00 | 40 % con una → $480.00 | 40 % con las dos (la suma de 70 % queda descartada) → $480.00 | §7 |
| 15 % / 20 % / 25 % (art. 32.10) | 15 % sin circunstancias → $180.00 | 20 % con municipio del anexo I → $240.00 | 25 % con monoparental y con las dos (el 45 % queda descartado) → $300.00 | §8 |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | importes negativos literales `-$0.01`, `-$1,234.56` y `-$20,000.00` en los dos *scope* (§11): el suelo `$0` de ADR 003 §4.1 los lleva a $0.00 |
| `zero_divisor` | `taxpayers_sharing_deduction` a `0` en los dos *scope* (§9): el divisor se blinda a 1 (`Integer.max of n, 1`) y la deducción es la íntegra |
| `boundary_dates` | fin de mes (`\|2026-12-31\|`, `\|2026-06-30\|`, `\|2024-02-29\|`, `\|1990-01-31\|`) y el 29 de febrero bisiesto de 1988, 2024 y 2028 (§6) |
| `empty_and_singleton_list` | no aplica: ningún *input* del ticket es una lista (§1.5) |

## 3. El céntimo: importes que caen justo en medio céntimo

| Gasto | Tipo | Producto exacto | Redondeo | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 0,01 | 30 % | 0,0030 | por debajo de medio céntimo | $0.00 |
| 0,05 | 30 % | 0,0150 | mitad exacta, al alza | $0.02 |
| 0,05 | 40 % | 0,0200 | exacto | $0.02 |
| 0,01 | 40 % | 0,0040 | por debajo de medio céntimo | $0.00 |
| 0,03 | 15 % | 0,0045 | por debajo de medio céntimo | $0.00 |
| 0,10 | 15 % | 0,0150 | mitad exacta, al alza | $0.02 |
| 0,02 | 20 % | 0,0040 | por debajo de medio céntimo | $0.00 |
| 0,03 | 20 % | 0,0060 | por encima de medio céntimo | $0.01 |
| 0,01 | 25 % | 0,0025 | por debajo de medio céntimo | $0.00 |
| 0,02 | 25 % | 0,0050 | mitad exacta, al alza | $0.01 |

## 4. Edad: la frontera de los 36 años en el acceso a Internet (art. 32.9)

Gastos 1.200,00, un solo contribuyente con derecho, límite de base liquidable cumplido y ninguna de
las dos circunstancias del 40 %: el tipo es el 30 % general, así que el joven obtiene
30 % × 1.200,00 = **360,00** y el que ya no es joven **0,00**.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Age_35_Years_364_Days_Young:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Age_35_Years_364_Days_Young:
  # u - 0,01 de los 36 años: nacido el 1 de enero de 1991, cumple 35 el 1 de enero de 2026 y 36 el
  # 1 de enero de 2027, ya fuera del período: 35 años y 364 días, «no ha cumplido los 36».
  # 30 % x 1.200,00 = 360,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $360.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Age_36_Exact_On_Accrual_Date:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Age_36_Exact_On_Accrual_Date:
  # u de los 36 años: nacido el 31 de diciembre de 1990, cumple 36 años exactamente el 31 de
  # diciembre de 2026, el día del devengo. «no haya cumplido los 36 años... a la finalización del
  # periodo impositivo»: a esa fecha ya los ha cumplido -> no es joven -> $0.00, no $360.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Age_36_Plus_One_Day:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Age_36_Plus_One_Day:
  # u + 0,01 de los 36 años: nacido el 30 de diciembre de 1990, cumple 36 el 30 de diciembre de
  # 2026, un día antes del devengo -> 36 años y un día a la finalización -> $0.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-12-30|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Age_Turns_36_During_Year:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Age_Turns_36_During_Year:
  # La edad se mide al final del período, no al principio: nacido el 15 de junio de 1990, empieza
  # 2026 con 35 años y cumple 36 el 15 de junio de 2026. A la finalización tiene 36 -> $0.00. Un
  # módulo que calculara la edad al inicio del ejercicio devolvería $360.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Age_Turns_35_During_Year:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Age_Turns_35_During_Year:
  # El otro lado del cómputo: nacido el 20 de noviembre de 1991, cumple 35 el 20 de noviembre de
  # 2026 y 36 en 2027 -> joven -> 30 % x 1.200,00 = 360,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1991-11-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $360.00
```

## 5. La misma frontera en luz y gas (art. 32.10)

Con las dos circunstancias en falso y gastos de 1.200,00: el joven obtiene 15 % × 1.200,00 =
**180,00**.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Age_35_Years_364_Days_Young:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Age_35_Years_364_Days_Young:
  # u - 0,01 de los 36 años del art. 32.10: nacido el 1 de enero de 1991, 35 años y 364 días a
  # 31-12-2026 -> joven -> 15 % x 1.200,00 = 180,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Age_36_Exact_On_Accrual_Date:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Age_36_Exact_On_Accrual_Date:
  # u de los 36 años del art. 32.10: nacido el 31 de diciembre de 1990 -> 36 años el 31-12-2026 ->
  # $0.00, ni siquiera el 15 % general: el artículo solo ampara a «los jóvenes» que suscriban.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

## 6. Fechas de frontera: fin de mes y 29 de febrero bisiesto (clase `boundary_dates`)

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Leap_Birth_36_On_Leap_Accrual:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Leap_Birth_36_On_Leap_Accrual:
  # Nacido el 29 de febrero de 1988 (bisiesto) y devengo el 29 de febrero de 2024 (bisiesto): el
  # trigésimo sexto aniversario existe (2024-02-29) y cae en el devengo -> 36 años -> $0.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Leap_Birth_Day_Before_Accrual:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Leap_Birth_Day_Before_Accrual:
  # El mismo nacido el 29 de febrero de 1988 con devengo el 28 de febrero de 2024 (fin de mes): el
  # aniversario de los 36 es el 29 y aún no ha llegado -> 35 años -> 30 % x 1.000,00 = 300,00. Un
  # módulo que contara la edad por diferencia de años devolvería $0.00.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-02-29|
  definition result.accrual_date equals |2024-02-28|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_March_Birth_Leap_Accrual:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_March_Birth_Leap_Accrual:
  # Nacido el 1 de marzo de 1988 con devengo el 29 de febrero de 2024: cumple 36 el 1 de marzo de
  # 2024, un día después -> 35 años -> joven -> 15 % x 1.000,00 = 150,00.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1988-03-01|
  definition result.accrual_date equals |2024-02-29|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Month_End_Birth_36:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Month_End_Birth_36:
  # Nacido el 31 de enero de 1990 (fin de mes) con devengo el 31 de diciembre de 2026: cumple 36 el
  # 31 de enero de 2026, dentro del período -> 36 años -> $0.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-01-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Six_Months_Before_Accrual_Date:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Six_Months_Before_Accrual_Date:
  # Fin de mes que es exactamente el límite de la letra b): seis meses antes del devengo 31-12-2026
  # es el 30-06-2026. Esa fecha la resuelve el llamador (§1.5); el *scope* recibe solo el devengo y
  # aplica la edad a ella. Nacido el 1 de julio de 1990: cumple 36 el 1 de julio de 2026, después
  # del 30 de junio -> 35 años, joven, y con unidad monoparental 40 % x 800,00 = 320,00.
  definition result.annual_expenses equals $800.00
  definition result.taxpayer_birth_date equals |1990-07-01|
  definition result.accrual_date equals |2026-06-30|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $320.00
```

## 7. Tipos del acceso a Internet: 30 % y 40 % (art. 32.9)

Gastos 1.200,00, contribuyente joven, un solo titular con derecho y límite cumplido.

| Circunstancias | Tipo | Cálculo | Esperado |
| :--- | ---: | :--- | ---: |
| ninguna | 30 % | 0,30 × 1.200,00 = 360,00 | $360.00 |
| solo monoparental | 40 % | 0,40 × 1.200,00 = 480,00 | $480.00 |
| solo municipio del anexo I | 40 % | 0,40 × 1.200,00 = 480,00 | $480.00 |
| las dos | 40 % | 0,40 × 1.200,00 = 480,00 (ni 70 % = 840,00 ni 80 % = 960,00) | $480.00 |
| las dos, no joven | — | la ampliación exige «contribuyentes jóvenes» y la regla general, «los jóvenes» | $0.00 |
| las dos, límite incumplido | — | «Solo podrán aplicarse esta deducción…» | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Thirty_Percent_No_Circumstance:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Thirty_Percent_No_Circumstance:
  # Tipo general del art. 32.9: «una deducción del 30 % del importe de los gastos anuales».
  # 0,30 x 1.200,00 = 360,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $360.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Single_Parent_Only:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Single_Parent_Only:
  # Ampliación por unidad familiar monoparental: 0,40 x 1.200,00 = 480,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Small_Municipality_Only:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Small_Municipality_Only:
  # Ampliación por residencia en un municipio del anexo I: 0,40 x 1.200,00 = 480,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Both_Circumstances:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Both_Circumstances:
  # «...unidades familiares monoparentales O tengan su residencia habitual en un municipio de los
  # relacionados en el anexo I»: disyunción, un solo tipo. Con las dos circunstancias el tipo sigue
  # siendo el 40 %: 0,40 x 1.200,00 = 480,00 (un 70 % daría 840,00 y un 80 %, 960,00).
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Both_Not_Young:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Both_Not_Young:
  # Las dos ampliaciones dicen «para aquellos contribuyentes jóvenes» y la regla general dice «Los
  # jóvenes que suscriban...»: con 36 años cumplidos al devengo no hay deducción: $0.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Income_Limit_Not_Met:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Income_Limit_Not_Met:
  # «Solo podrán aplicarse esta deducción los contribuyentes cuya base liquidable general... no
  # exceda de 18.030 euros...»: el llamador entrega el booleano ya resuelto (W2-LR-03) y un false
  # anula la deducción, aquí con las dos circunstancias del 40 % activas: $0.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.internet_access_deduction = $0.00
```

## 8. Tipos de luz y gas: 15 %, 20 % y 25 % (art. 32.10)

| Circunstancias | Tipo | Cálculo | Esperado |
| :--- | ---: | :--- | ---: |
| ninguna | 15 % | 0,15 × 1.200,00 = 180,00 | $180.00 |
| solo municipio del anexo I | 20 % | 0,20 × 1.200,00 = 240,00 | $240.00 |
| solo monoparental | 25 % | 0,25 × 1.200,00 = 300,00 | $300.00 |
| las dos | 25 % | 0,25 × 1.200,00 = 300,00 (el 45 % = 540,00 y el 20 % = 240,00 quedan descartados) | $300.00 |
| las dos, no joven | — | la deducción es de «los jóvenes» | $0.00 |
| las dos, límite incumplido | — | «Solo podrán aplicarse esta deducción…» | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Fifteen_Percent_No_Circumstance:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Fifteen_Percent_No_Circumstance:
  # Tipo general del art. 32.10: «una deducción del 15% del importe de los gastos anuales».
  # 0,15 x 1.200,00 = 180,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Twenty_Percent_Small_Municipality_Only:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Twenty_Percent_Small_Municipality_Only:
  # «La deducción se ampliará al 20% para aquellos contribuyentes jóvenes que tengan su residencia
  # habitual en un municipio de los relacionados en el anexo I»: 0,20 x 1.200,00 = 240,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $240.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Twentyfive_Percent_Single_Parent_Only:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Twentyfive_Percent_Single_Parent_Only:
  # «La deducción se ampliará al 25% para contribuyentes jóvenes que constituyan unidades
  # familiares monoparentales»: 0,25 x 1.200,00 = 300,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Both:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Both:
  # Caso de control de ADR 006 §10: 1.200,00 con las dos circunstancias, joven, un titular y límite
  # cumplido. Cálculo a mano: 25 % x 1.200,00 = 300,00 (con el 45 % serían 540,00 y con el 20 %,
  # 240,00). Las ampliaciones sustituyen al 15 %, no se acumulan y prevalece la mayor.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Bracket_Fifteen:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Bracket_Fifteen:
  # Primer tramo del reparto de ADR 006 §10: 200,00 en la parte del período en que solo era joven
  # -> 15 % x 200,00 = 30,00. El reparto del gasto lo hace el llamador; el *scope* aplica el tipo.
  definition result.annual_expenses equals $200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Bracket_Twenty:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Bracket_Twenty:
  # Segundo tramo del reparto: 400,00 en la parte del período en que además residía en el anexo I
  # -> 20 % x 400,00 = 80,00.
  definition result.annual_expenses equals $400.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $80.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Bracket_Twentyfive:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Control_ADR006_Section10_Bracket_Twentyfive:
  # Tercer tramo del reparto: 600,00 en la parte del período en que además era monoparental ->
  # 25 % x 600,00 = 150,00. Los tres tramos suman 30,00 + 80,00 + 150,00 = 260,00, el total del
  # ADR; aquí se asevera solo la parte de este *scope*.
  definition result.annual_expenses equals $600.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Both_Not_Young:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Both_Not_Young:
  # Con las dos circunstancias y 36 años cumplidos al devengo: «Los jóvenes que suscriban... podrán
  # practicar una deducción» -> $0.00, ni el 25 % ni el 15 %.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Income_Limit_Not_Met:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Income_Limit_Not_Met:
  # El mismo límite de base liquidable del párrafo penúltimo del art. 32.10 (18.030 / 30.050 /
  # 1.800 euros, resuelto por W2-LR-03): con income_limit_met en falso -> $0.00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals false
  assertion result.utilities_deduction = $0.00
```

## 9. Prorrateo entre convivientes con derecho (`taxpayers_sharing_deduction`)

«En el caso de que convivan en la misma vivienda habitual más de un contribuyente con derecho a la
deducción, la misma será prorrateada entre todos ellos.» El reparto se hace en `decimal` y se redondea
una sola vez (ADR 003 §3.d.1). El divisor se blinda con `Integer.max of n, 1` (el 0 está fuera de
dominio: «más de un contribuyente» exige `n >= 1`).

| Caso | Gasto | Tipo | n | División | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| §9.1 | 1.200,00 | 40 % | 1 | 480,00 | $480.00 |
| §9.2 | 1.200,00 | 40 % | 2 | 240,00 | $240.00 |
| §9.3 | 1.200,00 | 40 % | 3 | 160,00 | $160.00 |
| §9.4 | 1.000,00 | 30 % | 7 | 300 ÷ 7 = 42,857142… → 42,86 | $42.86 |
| §9.5 | 1.200,00 | 40 % | 0 | divisor a 1 → 480,00 | $480.00 |
| §9.6 | 1.000,00 | 15 % | 4 | 150 ÷ 4 = 37,50 | $37.50 |
| §9.7 | 1.000,00 | 25 % | 3 | 250 ÷ 3 = 83,3333… → 83,33 | $83.33 |
| §9.8 | 1.000,00 | 30 % | 1.000 | 300 ÷ 1.000 = 0,30 | $0.30 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_One_Taxpayer:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_One_Taxpayer:
  # Un solo contribuyente con derecho: no hay reparto. 0,40 x 1.200,00 / 1 = 480,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Two_Taxpayers:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Two_Taxpayers:
  # Dos convivientes con derecho: 0,40 x 1.200,00 = 480,00 / 2 = 240,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 2
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $240.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Three_Taxpayers:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Three_Taxpayers:
  # Tres convivientes con derecho: 0,40 x 1.200,00 = 480,00 / 3 = 160,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 3
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $160.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Seven_Taxpayers_Rounding:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Seven_Taxpayers_Rounding:
  # Siete convivientes con derecho y tipo general: 0,30 x 1.000,00 = 300,00 / 7 = 42,857142857...
  # La cadena exacta se redondea una sola vez al céntimo -> $42.86 (truncar daría 42,85).
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 7
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $42.86
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Zero_Divisor:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Zero_Divisor:
  # Clase zero_divisor: el 0 está fuera de dominio y el divisor se blinda a 1 (Integer.max of n, 1),
  # así que la deducción es la íntegra: 0,40 x 1.200,00 / 1 = 480,00. Dividir por cero rompería aquí.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Proration_Four_Taxpayers:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Proration_Four_Taxpayers:
  # Cuatro convivientes con derecho y tipo general: 0,15 x 1.000,00 = 150,00 / 4 = 37,50.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 4
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $37.50
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Proration_Three_Taxpayers_Rounding:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Proration_Three_Taxpayers_Rounding:
  # Tres convivientes con derecho y tipo del 25 %: 0,25 x 1.000,00 = 250,00 / 3 = 83,3333... ->
  # $83.33 (el tercer decimal es 3: se pierde).
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 3
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $83.33
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Zero_Divisor:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Zero_Divisor:
  # Clase zero_divisor en luz y gas: divisor 0 blindado a 1 -> 0,15 x 1.200,00 / 1 = 180,00.
  definition result.annual_expenses equals $1,200.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 0
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $180.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Thousand_Taxpayers:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Proration_Thousand_Taxpayers:
  # Divisor grande: 0,30 x 1.000,00 = 300,00 / 1.000 = 0,30, exacto al céntimo. Prueba que el
  # prorrateo no se trunca a cero.
  definition result.annual_expenses equals $1,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1000
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.30
```

## 10. Redondeo: una sola conversión a `money`, mitad al alza (ADR 003 §3.d.1)

Todo producto de un tipo por un gasto se calcula en `decimal` y se convierte a `money` una única vez,
al céntimo más próximo y con la mitad al alza. §10.1 a §10.4 fijan la mitad exacta; §10.5 a §10.7, la
cadena con prorrateo; §10.8 a §10.14, los mismos regímenes con los otros tres tipos.

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Half_Cent_Up_Thirty_Percent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Half_Cent_Up_Thirty_Percent:
  # 0,30 x 0,05 = 0,0150 exactos: la mitad de un céntimo se va al alza -> $0.02 (truncar daría 0,01).
  definition result.annual_expenses equals $0.05
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Below_Half_Cent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Below_Half_Cent:
  # 0,30 x 0,01 = 0,0030, por debajo de medio céntimo -> $0.00.
  definition result.annual_expenses equals $0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_One_Cent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_One_Cent:
  # 0,40 x 0,01 = 0,0040, por debajo de medio céntimo -> $0.00 (0,0030 y 0,0040 caen del mismo lado).
  definition result.annual_expenses equals $0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Five_Cents:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Forty_Percent_Five_Cents:
  # 0,40 x 0,05 = 0,0200 exactos -> $0.02.
  definition result.annual_expenses equals $0.05
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Rounds_Down_Thirty_Percent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Rounds_Down_Thirty_Percent:
  # 0,30 x 1.234,57 = 370,371 -> $370.37 (el tercer decimal es 1: se pierde).
  definition result.annual_expenses equals $1,234.57
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $370.37
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Rounds_Up_Forty_Percent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Rounds_Up_Forty_Percent:
  # 0,40 x 1.234,57 = 493,828 -> $493.83 (el tercer decimal es 8: sube).
  definition result.annual_expenses equals $1,234.57
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $493.83
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Prorated_No_Truncation:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Prorated_No_Truncation:
  # 0,40 x 1.234,57 = 493,828 dividido por 3 = 164,609333... -> $164.61. Truncar el cociente daría
  # 164,60 y fallaría; aquí se ve la conversión única al final sobre la cadena exacta.
  definition result.annual_expenses equals $1,234.57
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 3
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $164.61
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Half_Cent_After_Proration:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Half_Cent_After_Proration:
  # 0,30 x 0,15 = 0,045 dividido por 3 = 0,015 exactos -> mitad de céntimo al alza -> $0.02. Un
  # módulo que truncara el producto antes de dividir daría 0,014 -> 0,01 y fallaría.
  definition result.annual_expenses equals $0.15
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 3
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Below_Half_Cent_Fifteen_Percent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Below_Half_Cent_Fifteen_Percent:
  # 0,15 x 0,03 = 0,0045, por debajo de medio céntimo -> $0.00.
  definition result.annual_expenses equals $0.03
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Half_Cent_Up_Fifteen_Percent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Half_Cent_Up_Fifteen_Percent:
  # 0,15 x 0,10 = 0,0150 exactos: mitad al alza -> $0.02.
  definition result.annual_expenses equals $0.10
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Rounds_Up_Fifteen_Percent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Rounds_Up_Fifteen_Percent:
  # 0,15 x 1.234,57 = 185,1855 -> $185.19 (el tercer decimal es 5: sube).
  definition result.annual_expenses equals $1,234.57
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $185.19
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Twenty_Percent_Two_Cents:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Twenty_Percent_Two_Cents:
  # 0,20 x 0,02 = 0,0040, por debajo de medio céntimo -> $0.00.
  definition result.annual_expenses equals $0.02
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Twenty_Percent_Three_Cents:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Twenty_Percent_Three_Cents:
  # 0,20 x 0,03 = 0,0060, por encima de medio céntimo -> $0.01.
  definition result.annual_expenses equals $0.03
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Twentyfive_Percent_Two_Cents_Half:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Twentyfive_Percent_Two_Cents_Half:
  # 0,25 x 0,02 = 0,0050 exactos: mitad de céntimo al alza -> $0.01.
  definition result.annual_expenses equals $0.02
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Twentyfive_Percent_One_Cent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Twentyfive_Percent_One_Cent:
  # 0,25 x 0,01 = 0,0025, por debajo de medio céntimo -> $0.00.
  definition result.annual_expenses equals $0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

## 11. Importes negativos: el suelo `$0` (clase `negative_money`, ADR 003 §4.1)

`annual_expenses` es un `money` que llega del llamador y puede llegar negativo por correcciones o
facturaciones rectificadas. Toda deducción en cuota es una minoración y su importe nunca es negativo:
el resultado se acota en `$0` (ADR 003 §4.1, regla de las deducciones de la Oleada 2).

| Gasto | Tipo | Producto | Esperado |
| ---: | ---: | ---: | ---: |
| −0,01 | 40 % | −0,004 | $0.00 |
| −1.234,56 | 40 % | −493,824 | $0.00 |
| −20.000,00 | 40 % | −8.000,00 | $0.00 |
| −0,01 | 15 % | −0,0015 | $0.00 |
| −1.234,56 | 25 % | −308,64 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Negative_One_Cent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Negative_One_Cent:
  # Importe negativo literal mínimo: 0,40 x (-0,01) = -0,004 -> el suelo de ADR 003 §4.1 da $0.00.
  definition result.annual_expenses equals -$0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Negative_Regular_Amount:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Negative_Regular_Amount:
  # Importe negativo literal: 0,40 x (-1.234,56) = -493,824 -> $0.00, no -$493.82.
  definition result.annual_expenses equals -$1,234.56
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Negative_Large_Amount:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Negative_Large_Amount:
  # Un gasto negativo grande: 0,40 x (-20.000,00) = -8.000,00 -> $0.00.
  definition result.annual_expenses equals -$20,000.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Negative_One_Cent:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Negative_One_Cent:
  # Importe negativo literal mínimo en luz y gas: 0,15 x (-0,01) = -0,0015 -> $0.00.
  definition result.annual_expenses equals -$0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Negative_Regular_Amount:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Negative_Regular_Amount:
  # Importe negativo literal con el tipo del 25 %: 0,25 x (-1.234,56) = -308,64 -> $0.00.
  definition result.annual_expenses equals -$1,234.56
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

## 12. Gasto cero y gasto de un céntimo

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Internet_Zero_Expenses:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaInternetAccessDeduction
scope Test_Oracle_LaRioja_W2LR09_Internet_Zero_Expenses:
  # Punto $0 del umbral del gasto: 0,40 x 0,00 = 0,00 -> $0.00.
  definition result.annual_expenses equals $0.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.internet_access_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_Zero_Expenses:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_Zero_Expenses:
  # Punto $0 del umbral del gasto: 0,25 x 0,00 = 0,00 -> $0.00.
  definition result.annual_expenses equals $0.00
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals true
  definition result.resident_in_small_municipality equals true
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_LaRioja_W2LR09_Utilities_One_Cent_Expenses:
  output result scope LaRioja_emancipated_young_deductions.LaRiojaUtilitiesDeduction
scope Test_Oracle_LaRioja_W2LR09_Utilities_One_Cent_Expenses:
  # Punto $0.01 del umbral del gasto con el tipo general del 15 %: 0,15 x 0,01 = 0,0015 -> $0.00.
  definition result.annual_expenses equals $0.01
  definition result.taxpayer_birth_date equals |1992-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.single_parent_family_unit equals false
  definition result.resident_in_small_municipality equals false
  definition result.taxpayers_sharing_deduction equals 1
  definition result.income_limit_met equals true
  assertion result.utilities_deduction = $0.00
```

## 13. Recuento de los escenarios de este fichero

| Bloque | Casos | Qué fija |
| :--- | ---: | :--- |
| §4 edad de 36 años (Internet) | 5 | `u - 0,01`, `u` y `u + 0,01` de la edad, con la edad medida al final del período |
| §5 edad de 36 años (luz y gas) | 2 | la misma frontera en el segundo *scope* |
| §6 fechas de frontera | 5 | fin de mes, 29 de febrero bisiesto y los seis meses de la letra b) como dato del llamador |
| §7 tipos del 30 % y el 40 % | 6 | tipo general, cada ampliación por separado, la concurrencia sin acumular y las dos puertas |
| §8 tipos del 15 %, el 20 % y el 25 % | 9 | tipo general, cada ampliación, el 25 % con las dos circunstancias y los tres tramos de ADR 006 §10 |
| §9 prorrateo | 9 | n = 1, 2, 3, 4, 7 y 1.000, y el divisor 0 blindado en los dos *scope* |
| §10 redondeo | 15 | mitad al alza, por debajo de medio céntimo, cadena con prorrateo y sin truncar |
| §11 importes negativos | 5 | el suelo `$0` en los dos *scope* |
| §12 gasto cero y un céntimo | 3 | los dos extremos inferiores del gasto |

Total: **59** escenarios `#[test]` independientes, uno por frontera o por composición declarada.
Cada escenario define las siete entradas del *scope* y asevera un único `output`.
