> Using Murcia_education_and_health_expense_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-MU-16 Enseñanza de idiomas, cristales graduados y enfermedades raras (Murcia)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (`BOE-A-2011-10542`, commit
`902fb303105ff498f4a69fb57d09f814e1c0e1d5`), **art. 1.Diecisiete** (líneas 523-530), **art. 1.Veintiuno**
(líneas 627-630) y **art. 1.Veintitrés** (líneas 645-650). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/murcia.json`, con huella
`b15fb73e7bb3070b48df163974570caa5ebe0bc3c6ccced358452dc2d7fd7291`.

## 0. Texto de los artículos (cita literal)

**Diecisiete. Deducción por gastos de enseñanza de idiomas.**

1\. El contribuyente cuya suma de la base imponible general y del ahorro sea inferior a 25.000 euros en declaraciones individuales y 40.000 euros en conjuntas puede aplicar una deducción del 15 % de las cantidades pagadas por los gastos de aprendizaje extraescolar de idiomas extranjeros por los hijos que cursen los estudios correspondientes al segundo ciclo de educación infantil, educación primaria, educación secundaria obligatoria, bachillerato y ciclos formativos de formación profesional específica, con el límite de 300 euros por hijo siempre que este dé derecho a la deducción del mínimo por descendientes.

2\. Si los hijos conviven con ambos padres y estos optan por la tributación individual, la deducción se prorratea por partes iguales en la declaración de cada uno de ellos.

3\. El contribuyente deberá disponer de los justificantes acreditativos del pago de las enseñanzas objeto de deducción.

**Veintiuno. Deducción por cristales graduados, lentes de contacto y soluciones de limpieza.**

Los contribuyentes podrán aplicar una deducción del 30 % de las cantidades satisfechas en el período impositivo por la adquisición de cristales graduados, lentes de contacto y soluciones de limpieza para los menores de doce años por los que se apliquen el mínimo por descendientes. El importe máximo de la deducción será de 100 euros.

**Veintitrés. Deducción por gastos asociados a las Enfermedades Raras.**

Los contribuyentes podrán deducir las cantidades satisfechas en el periodo impositivo con destino al tratamiento y cuidado de las personas afectadas por las enfermedades denominadas «raras», con un límite de 300 euros.

Estos gastos podrán ir destinados al propio contribuyente, su cónyuge y aquellas personas que den derecho a la aplicación de los mínimos familiares por descendientes y ascendientes y se acreditarán mediante la correspondiente factura.

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «sea inferior a 25.000 euros en declaraciones individuales y 40.000 euros en conjuntas» (art. 1.Diecisiete.1) | el acceso exige `s < 25.000,00` en `Individual` y `s < 40.000,00` en `Joint`, con `s = general_tax_base + savings_tax_base`; el límite exacto **no** accede («inferior a», estricto) | literal del art. 1.Diecisiete.1 + nota de la spec congelada («el límite es estricto en las dos modalidades»); el «no supere» de otros artículos de la misma norma sí incluye el valor exacto, lo que confirma la lectura estricta aquí |
| «una deducción del 15 % de las cantidades pagadas» (art. 1.Diecisiete.1) | `0,15 × gasto_del_hijo`, compuesto en `decimal` | ADR 003 §3.d.1 |
| «con el límite de 300 euros por hijo» (art. 1.Diecisiete.1) | `min(0,15 × gasto_i, 300,00)` **por hijo**, no sobre el agregado | lectura literal («por hijo») + nota de la spec congelada |
| «la deducción se prorratea por partes iguales en la declaración de cada uno de ellos» (art. 1.Diecisiete.2) | `÷ k` con `k = taxpayers_sharing_deduction`, divisor blindado a 1 | ADR 003 §3.e.2 y §4.1; convención de la Oleada 2 (`zero_divisor_fields: []`, divisores por defecto de `scripts/check_boundaries.py`) |
| toda deducción en cuota | cada sumando se acota en `$0,00` y el total también | ADR 003 §4.1 |
| «una deducción del 30 %» y «El importe máximo de la deducción será de 100 euros» (art. 1.Veintiuno) | `min(0,30 × gasto, 100,00)`: el tope es de la **deducción**, no del gasto | literal del art. 1.Veintiuno + Manual 2025 («límite máximo de 100 euros por declaración») |
| «podrán deducir las cantidades satisfechas […] con un límite de 300 euros» (art. 1.Veintitrés) | `min(gasto, 300,00)`: el 100 % de las cantidades, con tope de 300,00 por declaración | literal del art. 1.Veintitrés + Manual 2025 («100 por 100 de las cantidades satisfechas»), lectura congelada por el Planner (duda D-5 del backlog) |
| redondeo de toda la cadena | la proporción se compone en `decimal` y se convierte a `money` una sola vez, mitad **alejándose de cero** | ADR 003 §3.d y §3.d.1; `src/core/fiscal_types.catala_en.md` §4 |

Tres precisiones que **no** llegan al scope y por eso no se prueban aquí (ADR 003 §4.2 y §4.4):

- **Art. 1.Diecisiete.1** (qué enseñanzas cuentan, que el hijo dé derecho al mínimo por descendientes) y
  **art. 1.Diecisiete.3** (justificantes) son calificaciones del gasto: el llamador entrega en
  `language_course_expense` la cantidad que ya da derecho a la deducción.
- **Art. 1.Veintiuno**: «para los menores de doce años por los que se apliquen el mínimo por
  descendientes» es una precondición del llamador, porque el scope no recibe la edad ni la fecha. El
  umbral de los 12 años **no se puede ejercitar por la interfaz congelada** (duda abierta en el cierre).
- **Art. 1.Veintitrés**: el destino del gasto (contribuyente, cónyuge o personas con derecho a mínimos
  familiares) y la acreditación con factura son hechos acreditados del llamador.

### 1.1 La fórmula que se prueba

```
Idiomas:   $0,00                                         si s no es estrictamente inferior al límite de su
                                                         modalidad (25.000,00 individual / 40.000,00 conjunta)
           Σ_i  max(0, min(0,15 × g_i, 300,00)) ÷ k       en otro caso, con k = max(k, 1),
                                                         redondeado una sola vez al convertir a money

Cristales: min( max(0, 0,30 × gasto) , 100,00 )

Raras:     min( max(0, gasto) , 300,00 )
```

### 1.2 La cadena de excepciones de estos artículos

Ninguno de los tres artículos contiene dos reglas que puedan concurrir sobre el mismo hecho, así que no
hay `label` que hacer prevalecer y este fichero no prueba ninguna cadena de `exception`. El apartado 2
del art. 1.Diecisiete («la deducción se prorratea») **no compite** con el apartado 1: reparte la misma
deducción en dos declaraciones y su consecuencia se prueba como cociente (`÷ k`), no como supuesto
excluyente; los apartados 1 y 2 se aplican juntos, de modo que el caso con `k = 2` se calcula con el 15 %
y el tope de 300,00 ya aplicados. Los tres scopes del ticket son independientes entre sí (tres deducciones
distintas, sin regla puente), de modo que no hay conflicto posible entre ellos. No se ha necesitado
ninguna `label` ni ninguna condición negativa artificial (`AGENTS.md` §1.2).

### 1.3 La escala autonómica y la columna «cuota íntegra»

Este ticket no contiene escala de gravamen ni cuadro de cuota íntegra: las tres deducciones se restan de
una cuota que calcula otro módulo (`Murcia_tax_liability`), y los únicos «tramos» de estos preceptos son
los escalones de **base imponible** del art. 1.Diecisiete.1, que sí se prueban en sus dos modalidades y en
sus tres puntos de frontera (§2.1). No hay, por tanto, columna «cuota íntegra» del BOE que contrastar en
este ticket, y la escala de Murcia se prueba en `test_murcia_scale_oracle.catala_en.md`, no aquí.

## 2. Las cuentas a mano

### 2.1 Fronteras de acceso del art. 1.Diecisiete.1

| Modalidad | Límite `u` | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | ---: | :--- | :--- | :--- | :--- |
| Individual | 25.000,00 | 24.999,99 → accede (150,00) | 25.000,00 → **no** accede (0,00) | 25.000,01 → **no** accede (0,00) | `Ind_Access_Below_25000_00_150_00`, `Ind_Access_At_25000_00_0_00`, `Ind_Access_Above_25000_01_0_00` (+ `…_Sum_Of_Bases_0_00`) |
| Conjunta | 40.000,00 | 39.999,99 → accede (150,00) | 40.000,00 → **no** accede (0,00) | 40.000,01 → **no** accede (0,00) | `Joint_Access_Below_40000_00_150_00`, `Joint_Access_At_40000_00_0_00`, `Joint_Access_Above_40000_01_0_00` (+ `…_Sum_Of_Bases_0_00`) |

El límite es estricto: «sea **inferior a**». Por eso el valor exacto ya está fuera y la deducción es
0,00. El punto `u + 0,01` se prueba dos veces por modalidad: con el céntimo entero en la base general
(el importe literal, 25.000,01 y 40.000,01) y con el céntimo en la base del ahorro sobre 25.000,00 /
40.000,00 de base general, que es la forma que fija cuál es la magnitud comparada: «la **suma** de la
base imponible general y del ahorro». Los cuatro casos cruzados (`Joint` con 25.000,00 exactos y
`Individual` con 39.999,99) aíslan que el límite se elige por `filing_mode` y no por el importe de la
base.

### 2.2 Fronteras del tope de 300,00 por hijo (art. 1.Diecisiete.1)

El tope recae sobre la **deducción** del hijo, así que el punto donde empieza a morder está en
`g = 300,00 ÷ 0,15 = 2.000,00` euros de gasto:

| Gasto del hijo | 15 % en `decimal` | Tope | Deducción |
| ---: | ---: | :--- | ---: |
| 1.999,99 | 299,9985 | no muerde | 300,00 (redondeo del 15 %) |
| 2.000,00 | 300,0000 | en el tope exacto | 300,00 |
| 2.000,01 | 300,0015 | muerde | 300,00 |

El tope es **por hijo**: dos hijos con 2.000,00 cada uno dan 300,00 + 300,00 = 600,00, no 300,00. Y el
punto de gasto 300,00 (que es donde el umbral del backlog cae sobre el propio gasto) se prueba en
299,99 / 300,00 / 300,01 → 44,9985 / 45,0000 / 45,0015 → **45,00** en los tres, porque el tope está muy
por encima y lo único que se mide es la linealidad del 15 %.

### 2.3 Fronteras del tope de 100,00 (art. 1.Veintiuno)

El tope recae sobre la deducción, así que muerde a partir de `100,00 ÷ 0,30 = 333,333…` euros de gasto.
Como no hay céntimo exacto, se prueban los tres céntimos que rodean el corte:

| Gasto | 30 % en `decimal` | Tope | Deducción |
| ---: | ---: | :--- | ---: |
| 333,30 | 99,9900 | no muerde | 99,99 |
| 333,33 | 99,9990 | no muerde | 100,00 (redondeo del 30 %) |
| 333,34 | 100,0020 | muerde | 100,00 |

### 2.4 Fronteras del tope de 300,00 (art. 1.Veintitrés)

| Gasto | 100 % | Tope | Deducción |
| ---: | ---: | :--- | ---: |
| 299,99 | 299,99 | no muerde | 299,99 |
| 300,00 | 300,00 | en el tope exacto | 300,00 |
| 300,01 | 300,01 | muerde | 300,00 |

### 2.5 El prorrateo del art. 1.Diecisiete.2

`k = taxpayers_sharing_deduction` con el divisor blindado a 1 (`Integer.max of (k, 1)`). Los casos de
reparto se han elegido con cociente **exacto** para que el orden de las operaciones (dividir la deducción
de cada hijo y sumar, o sumar y dividir) no pueda cambiar el resultado: (150,00 + 300,00) ÷ 2 = 225,00
y (225,00 + 300,00 + 150,00) ÷ 3 = 225,00, los dos exactos al céntimo.

| Caso | `k` | Deducciones por hijo antes de repartir | Deducción |
| :--- | ---: | :--- | ---: |
| `Prorate_Two_Children` | 2 | 150,00 + 300,00 = 450,00 | 450,00 ÷ 2 = **225,00** |
| `Prorate_Three_Children` | 3 | 225,00 + 300,00 + 150,00 = 675,00 | 675,00 ÷ 3 = **225,00** |
| `Prorate_Divisor_Zero` | 0 → 1 | 150,00 | 150,00 ÷ 1 = **150,00** |

### 2.6 El redondeo único

El 15 % y el 30 % se componen en `decimal` y se convierten a `money` una sola vez, mitad alejándose de
cero (`src/core/fiscal_types.catala_en.md` §4.2). Dos casos lo fijan:

- 0,15 × 1.000,00 = 150,0000 → 150,00; 0,15 × 333,33 = 49,9995 → **50,00** (no 49,99: no hay truncamiento).
- 0,15 × 0,10 = 0,015 → **0,02** (mitad hacia arriba en valor absoluto, no al par: al par daría 0,02
  también aquí, pero un truncamiento daría 0,01); 0,30 × 0,35 = 0,105 → **0,11**.

## 3. Clases de entrada del ticket

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (declarada) | `language_course_expense = -$500.00` y `-$750.00` (art. 1.Diecisiete); `general_tax_base = -$5,000.00` y `savings_tax_base = -$1,000.00`; `optical_aid_expenses = -$50.00`; `rare_disease_expenses = -$250.00`. Ninguna deducción puede salir negativa: cada sumando se acota en `$0,00` y el total también (ADR 003 §4.1) |
| `zero_divisor` (declarada) | `taxpayers_sharing_deduction = 0` (divisor del art. 1.Diecisiete.2, blindado a 1: la deducción sale íntegra, 150,00) y `general_tax_base = $0.00` con `savings_tax_base = $0.00` (la suma de bases a cero accede al 15 %) |
| `empty_and_singleton_list` (declarada) | lista vacía `[]` en `Empty_List` (deducción 0,00) y lista de un solo hijo en `Singleton_List` (30,00) |
| `boundary_dates` (no declarada) | no aplica: ningún *input* de los tres scopes es una fecha ni una edad. La edad «menores de doce años» del art. 1.Veintiuno y la fecha de devengo llegan resueltas por el llamador, así que no hay 29 de febrero ni fin de mes que ejercitar (duda abierta en el cierre JSON) |

## 4. Casos

Todos los escenarios fijan las entradas del contrato congelado y aseveran la salida del scope. Las listas
se escriben con el nombre completo de la estructura
(`Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense`) y con su único campo
siempre presente, aunque valga cero.

### 4.1 Art. 1.Diecisiete.1 — frontera de 25.000,00 en tributación individual

El gasto de cada caso es 1.000,00 euros, muy por debajo del punto donde el tope de 300,00 muerde
(2.000,00), para que lo que se mida sea la puerta de acceso y no el tope: 0,15 × 1.000,00 = 150,00.

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_Below_25000_00_150_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_Below_25000_00_150_00:
  # u − 0,01 del límite individual: 24.999,99 «es inferior a» 25.000 → acceso (art. 1.Diecisiete.1).
  # 0,15 × 1.000,00 = 150,00; sin reparto (k = 1) → 150,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_At_25000_00_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_At_25000_00_0_00:
  # u del límite individual: 25.000,00 no es «inferior a» 25.000 → sin derecho. La deducción es 0,00
  # aunque el 15 % del gasto dé 150,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_Above_25000_01_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_Above_25000_01_0_00:
  # u + 0,01 del límite individual: 25.000,00 + 0,01 = 25.000,01, un céntimo por encima de
  # 25.000 → sin derecho, 0,00 (el 15 % del gasto daría 150,00).
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_Above_25000_01_Sum_Of_Bases_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_Access_Above_25000_01_Sum_Of_Bases_0_00:
  # El mismo u + 0,01 repartido entre las dos bases: 25.000,00 de base general + 0,01 del ahorro
  # = 25.000,01 > 25.000 → 0,00. Mide que la suma de las dos bases es la magnitud que se compara
  # y no cada base por separado (cada una, mirada sola, está por debajo del límite).
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

### 4.2 Art. 1.Diecisiete.1 — frontera de 40.000,00 en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_Below_40000_00_150_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_Below_40000_00_150_00:
  # u − 0,01 del límite conjunto: 30.000,00 + 9.999,99 = 39.999,99 < 40.000 → acceso.
  # En conjunta no hay prorrateo del art. 1.Diecisiete.2: k = 1. 0,15 × 1.000,00 = 150,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $9,999.99
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_At_40000_00_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_At_40000_00_0_00:
  # u del límite conjunto: 40.000,00 no es «inferior a» 40.000 → 0,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_Above_40000_01_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_Above_40000_01_0_00:
  # u + 0,01 del límite conjunto: 40.000,00 + 0,01 = 40.000,01, un céntimo por encima de
  # 40.000 → sin derecho, 0,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_Above_40000_01_Sum_Of_Bases_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_Access_Above_40000_01_Sum_Of_Bases_0_00:
  # El mismo u + 0,01 repartido entre las dos bases: 40.000,00 + 0,01 del ahorro = 40.000,01 >
  # 40.000 → 0,00. La base general, mirada sola, está justo en el límite; la suma lo excede.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

### 4.3 Art. 1.Diecisiete.1 — el límite se elige por `filing_mode`, no por el importe

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_At_25000_00_150_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Joint_At_25000_00_150_00:
  # 25.000,00 exactos en tributación conjunta: el límite aplicable es 40.000 y el de 25.000 no rige.
  # Acceso → 0,15 × 1.000,00 = 150,00. Si el módulo aplicara el límite individual, daría 0,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_At_39999_99_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Ind_At_39999_99_0_00:
  # 39.999,99 en tributación individual: por debajo del límite conjunto pero muy por encima del
  # individual de 25.000 → sin derecho, 0,00. Es el espejo del caso anterior.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

### 4.4 Art. 1.Diecisiete.1 — el tope de 300,00 es por hijo

Base 10.000,00 en individual (acceso holgado) y `k = 1` en todos los casos, para aislar el tope.

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_At_2000_00_300_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_At_2000_00_300_00:
  # Punto exacto donde el tope de 300,00 empieza a morder: 300,00 ÷ 0,15 = 2.000,00 de gasto.
  # 0,15 × 2.000,00 = 300,00 = tope → 300,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $2,000.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Below_2000_00_299_99:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Below_2000_00_299_99:
  # Un céntimo de gasto por debajo del punto de corte: 0,15 × 1.999,99 = 299,9985 → 300,00 por
  # redondeo (mitad alejándose de cero), no por el tope. El tope no recorta.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,999.99 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Above_2000_01_300_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Above_2000_01_300_00:
  # Un céntimo por encima: 0,15 × 2.000,01 = 300,0015 → el tope de 300,00 recorta → 300,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $2,000.01 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Far_3000_00_300_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Far_3000_00_300_00:
  # 0,15 × 3.000,00 = 450,00 → el tope deja 300,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $3,000.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Per_Child_Two_Children_600_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Tope_Per_Child_Two_Children_600_00:
  # «el límite de 300 euros por hijo»: el tope no es del agregado. Dos hijos con 2.000,00 cada uno →
  # 300,00 + 300,00 = 600,00 (un tope de 300 por declaración daría 300,00).
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $2,000.00 }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $2,000.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $600.00
```

### 4.5 Art. 1.Diecisiete.1 — el 15 % es lineal; umbral de 300,00 de gasto

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Gasto_299_99_45_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Gasto_299_99_45_00:
  # 0,15 × 299,99 = 44,9985 → 45,00 (un solo redondeo al convertir a money).
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $299.99 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $45.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Gasto_300_00_45_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Gasto_300_00_45_00:
  # 0,15 × 300,00 = 45,00 exacto.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $300.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $45.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Gasto_300_01_45_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Gasto_300_01_45_00:
  # 0,15 × 300,01 = 45,0015 → 45,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $300.01 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $45.00
```

### 4.6 Art. 1.Diecisiete.2 — el prorrateo por partes iguales

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Prorrate_Two_Children_225_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Prorrate_Two_Children_225_00:
  # Dos padres, tributación individual: k = 2. Hijos con 1.000,00 y 2.000,00 → 150,00 + 300,00 =
  # 450,00; 450,00 ÷ 2 = 225,00 (cociente exacto: no depende del orden de las operaciones).
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $2,000.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.language_learning_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Prorrate_Three_Children_225_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Prorrate_Three_Children_225_00:
  # k = 3. Hijos con 1.500,00 / 2.000,00 / 1.000,00 → 225,00 + 300,00 (tope) + 150,00 = 675,00;
  # 675,00 ÷ 3 = 225,00 exacto. El tope de 300,00 se aplica por hijo antes de repartir.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,500.00 }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $2,000.00 }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.language_learning_deduction = $225.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Prorrate_Divisor_Zero_150_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Prorrate_Divisor_Zero_150_00:
  # zero_divisor: k = 0 está fuera del dominio del art. 1.Diecisiete.2 (el reparto es entre uno o dos
  # padres). El divisor se blinda a 1 y la deducción sale íntegra, sin ConflictError ni división por
  # cero: 0,15 × 1.000,00 = 150,00; 150,00 ÷ 1 = 150,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.language_learning_deduction = $150.00
```

### 4.7 Art. 1.Diecisiete — lista vacía, lista de un hijo y bases negativas

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Empty_List_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Empty_List_0_00:
  # empty_and_singleton_list: ningún hijo con gasto → Σ vacía = 0,00, con acceso holgado (10.000,00).
  definition result.entitled_children equals []
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Singleton_List_30_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Singleton_List_30_00:
  # empty_and_singleton_list: un solo hijo, 0,15 × 200,00 = 30,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $200.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_General_Base_Zero_150_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_General_Base_Zero_150_00:
  # zero_divisor sobre la base: suma de bases 0,00 + 0,00 = 0,00, que es inferior a 25.000 → acceso.
  # 0,15 × 1.000,00 = 150,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Negative_Bases_150_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Negative_Bases_150_00:
  # negative_money en las bases: -5.000,00 + -1.000,00 = -6.000,00, inferior a 25.000 → acceso.
  # Una base negativa no quita el derecho. 0,15 × 1.000,00 = 150,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $150.00
```

### 4.8 Art. 1.Diecisiete — suelo en $0,00 y gasto mínimo

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Negative_Expense_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Negative_Expense_0_00:
  # negative_money en el gasto: 0,15 × -500,00 = -75,00 → el sumando se acota en $0,00 (ADR 003 §4.1).
  # La deducción es 0,00, nunca negativa.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: -$500.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Negative_And_Positive_150_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Negative_And_Positive_150_00:
  # El suelo es de cada sumando, no solo del total: max(0, 0,15 × -750,00) + max(0, 0,15 × 1.000,00)
  # = 0,00 + 150,00 = 150,00. Sin suelo por sumando saldría 37,50.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: -$750.00 }; Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $1,000.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Expense_Zero_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Expense_Zero_0_00:
  # El suelo del umbral se prueba en $0,00: 0,15 × 0,00 = 0,00 → 0,00.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $0.00 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Expense_0_01_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Expense_0_01_0_00:
  # y en $0,01: 0,15 × 0,01 = 0,0015 → 0,00 al convertir a money (mitad alejándose de cero).
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $0.01 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Rounding_0_10_0_02:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Rounding_0_10_0_02:
  # Redondeo mitad alejándose de cero: 0,15 × 0,10 = 0,015 → 0,02 (un truncamiento daría 0,01).
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $0.10 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Idiomas_Rounding_333_33_50_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaLanguageLearningDeduction

scope Test_Oracle_Murcia_W2MU16_Idiomas_Rounding_333_33_50_00:
  # Redondeo único (ADR 003 §3.d): la cadena en decimal es 0,15 × 333,33 = 49,9995 y solo el paso
  # final a money redondea → 50,00. Truncar en cada paso daría 49,99.
  definition result.entitled_children equals
      [Murcia_education_and_health_expense_deductions.MurciaLanguageCourseExpense { -- language_course_expense: $333.33 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.language_learning_deduction = $50.00
```

### 4.9 Art. 1.Veintiuno — 30 % y tope de 100,00; el umbral de 100,00 sobre el gasto

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Gasto_99_99_30_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Gasto_99_99_30_00:
  # 0,30 × 99,99 = 29,997 → 30,00.
  definition result.optical_aid_expenses equals $99.99
  assertion result.optical_aid_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Gasto_100_00_30_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Gasto_100_00_30_00:
  # 0,30 × 100,00 = 30,00 exacto.
  definition result.optical_aid_expenses equals $100.00
  assertion result.optical_aid_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Gasto_100_01_30_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Gasto_100_01_30_00:
  # 0,30 × 100,01 = 30,003 → 30,00.
  definition result.optical_aid_expenses equals $100.01
  assertion result.optical_aid_deduction = $30.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_Below_333_30_99_99:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_Below_333_30_99_99:
  # Un céntimo de gasto antes del punto donde el tope empieza a morder (100,00 ÷ 0,30 = 333,333…):
  # 0,30 × 333,30 = 99,99 exacto, justo por debajo del tope → 99,99.
  definition result.optical_aid_expenses equals $333.30
  assertion result.optical_aid_deduction = $99.99
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_At_333_33_100_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_At_333_33_100_00:
  # 0,30 × 333,33 = 99,999 → 100,00 por redondeo; el tope de 100,00 no recorta nada.
  definition result.optical_aid_expenses equals $333.33
  assertion result.optical_aid_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_Above_333_34_100_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_Above_333_34_100_00:
  # 0,30 × 333,34 = 100,002 → el tope de 100,00 recorta → 100,00.
  definition result.optical_aid_expenses equals $333.34
  assertion result.optical_aid_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_Far_1000_00_100_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Tope_Far_1000_00_100_00:
  # 0,30 × 1.000,00 = 300,00 → el tope deja 100,00.
  definition result.optical_aid_expenses equals $1,000.00
  assertion result.optical_aid_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Negative_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Negative_0_00:
  # negative_money: 0,30 × -50,00 = -15,00 → suelo en $0,00 (ADR 003 §4.1).
  definition result.optical_aid_expenses equals -$50.00
  assertion result.optical_aid_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Zero_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Zero_0_00:
  # El suelo se prueba en $0,00 → 0,00.
  definition result.optical_aid_expenses equals $0.00
  assertion result.optical_aid_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Expense_0_01_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Expense_0_01_0_00:
  # y en $0,01: 0,30 × 0,01 = 0,003 → 0,00.
  definition result.optical_aid_expenses equals $0.01
  assertion result.optical_aid_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Cristales_Rounding_0_35_0_11:
  output result scope Murcia_education_and_health_expense_deductions.MurciaOpticalAidDeduction

scope Test_Oracle_Murcia_W2MU16_Cristales_Rounding_0_35_0_11:
  # Redondeo mitad alejándose de cero: 0,30 × 0,35 = 0,105 → 0,11 (no 0,10).
  definition result.optical_aid_expenses equals $0.35
  assertion result.optical_aid_deduction = $0.11
```

### 4.10 Art. 1.Veintitrés — 100 % con tope de 300,00 por declaración

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_299_99_299_99:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_299_99_299_99:
  # u − 0,01 del tope: 100 % de 299,99 = 299,99, por debajo de 300,00 → 299,99.
  definition result.rare_disease_expenses equals $299.99
  assertion result.rare_disease_deduction = $299.99
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_300_00_300_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_300_00_300_00:
  # u del tope: 100 % de 300,00 = 300,00, en el tope exacto → 300,00.
  definition result.rare_disease_expenses equals $300.00
  assertion result.rare_disease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_300_01_300_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_300_01_300_00:
  # u + 0,01 del tope: 100 % de 300,01 = 300,01 → el tope recorta → 300,00.
  definition result.rare_disease_expenses equals $300.01
  assertion result.rare_disease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_1000_00_300_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_1000_00_300_00:
  # 100 % de 1.000,00 = 1.000,00 → el tope deja 300,00.
  definition result.rare_disease_expenses equals $1,000.00
  assertion result.rare_disease_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_250_00_250_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Gasto_250_00_250_00:
  # Sin tope ni porcentaje: la deducción es el 100 % de 250,00 → 250,00. Un 30 % daría 75,00 y un
  # 15 % daría 37,50: el caso aísla que el art. 1.Veintitrés no fija porcentaje.
  definition result.rare_disease_expenses equals $250.00
  assertion result.rare_disease_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Negative_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Negative_0_00:
  # negative_money: -250,00 → suelo en $0,00 (ADR 003 §4.1).
  definition result.rare_disease_expenses equals -$250.00
  assertion result.rare_disease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Zero_0_00:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Zero_0_00:
  # El suelo se prueba en $0,00 → 0,00.
  definition result.rare_disease_expenses equals $0.00
  assertion result.rare_disease_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Murcia_W2MU16_Raras_Expense_0_01_0_01:
  output result scope Murcia_education_and_health_expense_deductions.MurciaRareDiseaseDeduction

scope Test_Oracle_Murcia_W2MU16_Raras_Expense_0_01_0_01:
  # y en $0,01: al ser el 100 % de las cantidades, la deducción es 0,01 y no 0,00 (no hay
  # coeficiente que redondear a cero). Distingue el art. 1.Veintitrés del 15 % y del 30 %.
  definition result.rare_disease_expenses equals $0.01
  assertion result.rare_disease_deduction = $0.01
```

## 5. Dudas que este fichero deja abiertas

1. **Art. 1.Veintiuno — la edad de doce años no es ejercitable por la interfaz.** El scope
   `MurciaOpticalAidDeduction` solo recibe `optical_aid_expenses`, así que la frontera de los 12 años
   (11 años y 364 días / 12 años exactos / 12 años y un día) no se puede probar aquí: es una precondición
   del llamador, igual que el mínimo por descendientes del hijo. Se documenta en el cierre JSON.
2. **Art. 1.Veintitrés — el 100 % no está en el BOE.** «Podrán deducir las cantidades satisfechas» no
   fija porcentaje; la spec congelada adopta el 100 % del Manual 2025. Los casos `Raras_Gasto_250_00_250_00`
   y `Raras_Expense_0_01_0_01` fijan esa lectura.
3. **Art. 1.Veintitrés — el tope es «por declaración».** El texto solo dice «con un límite de 300 euros»;
   los casos fijan el tope sobre la suma de los gastos de todos los beneficiarios de la declaración,
   coherente con la nota de la spec congelada.
4. **Art. 1.Diecisiete.2 — el prorrateo depende de un hecho del llamador.** Que los hijos convivan con
   ambos padres no está en la interfaz: se prueba el cociente `÷ k` con `k = 1, 2, 3` y con `k = 0`
   blindado a 1, y el valor que el llamador deba entregar en tributación conjunta es 1.
