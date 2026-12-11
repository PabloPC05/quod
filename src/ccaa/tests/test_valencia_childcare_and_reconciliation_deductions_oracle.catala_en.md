> Using Valencia_childcare_and_reconciliation_deductions

# Tests (Oracle) — W2-CV-06 Custodia de menores de tres años y conciliación del trabajo con la vida familiar (art. 4.Uno.e, f)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §2,
fila 4, y §5.2). No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que la implementación (o la especificación congelada) no reproduce el BOE, y se escala con
el cierre JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letras e) y f)** (líneas
326-336 y 338-366), con los apartados **Cuatro** (línea 812) y **Cinco** (línea 816) como preceptos de
la minoración por renta. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, huella
`59ff703faa7ebf056167768ed59f7e134a8e53b5e6e3575f58648832eb59f1be`.

La puerta de este fichero es `clerk typecheck` sobre esa `catala-metadata`: el ticket corre en paralelo
al Coder sobre un esqueleto sin lógica, así que `clerk test` fallaría por construcción y no es criterio
de entrega. El cruce de estos escenarios contra la implementación lo hace la auditoría *streaming* al
juntar las dos ramas.

## 0. Texto de partida (cita literal)

**4.Uno.e), párrafo primero:** «Por las cantidades destinadas, durante el período impositivo, a la
custodia no ocasional en guarderías y centros de primer ciclo de educación infantil de hijos e hijas o
personas adoptadas, acogidas o con delegación de guarda con fines de adopción menores de 3 años: el 15
por 100 de las cantidades satisfechas, con un límite de 297 euros por cada una de ellas.»

**4.Uno.e), párrafo segundo:** «Serán requisitos para la práctica de esta deducción los siguientes:
1. Que las personas con el parentesco o función a que se refiere el primer párrafo desarrollen
actividades por cuenta propia o ajena por las que perciban rendimientos del trabajo o de actividades
económicas. 2. Que la suma de la base liquidable general y de la base liquidable del ahorro no sea
superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.»

**4.Uno.e), párrafo tercero:** «El límite de esta deducción se prorrateará por el número de días del
periodo impositivo en que el niño o niña sea menor de 3 años.»

**4.Uno.e), párrafo cuarto:** «Cuando dos contribuyentes declarantes tengan derecho a la aplicación de
esta deducción por el mismo menor, su límite se prorrateará entre ellos por partes iguales.»

**4.Uno.f), párrafo primero:** «Por conciliación del trabajo con la vida familiar: 460 euros por cada
hijo o hija o persona acogida o con delegación de guarda con fines de adopción mayor de tres años y
menor de cinco años.»

**4.Uno.f), párrafo segundo:** «Esta deducción corresponderá exclusivamente a la madre o acogedora y
serán requisitos para su disfrute: 1. Que las personas que generen el derecho a su aplicación permitan
la aplicación del correspondiente mínimo por descendientes establecido por la normativa estatal
reguladora del impuesto. 2. Que la madre o acogedora realice una actividad por cuenta propia o ajena
por la cual esté dada de alta en el régimen correspondiente de la Seguridad Social o mutualidad. 3. Que
la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea
superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.»

**4.Uno.f), párrafo tercero:** «La deducción se calculará de forma proporcional al número de meses en
que se cumplan los requisitos anteriores, entendiéndose a tal efecto que: a. La determinación de las
personas que den derecho a la aplicación de la deducción se realizará de acuerdo con su situación el
último día de cada mes. b. El requisito de alta en el régimen correspondiente de la Seguridad Social o
mutualidad se cumple los meses en que esta situación se produzca en cualquier día del mes.»

**4.Uno.f), párrafo cuarto:** «La deducción tendrá como límite las cotizaciones y cuotas totales a la
Seguridad Social y mutualidades de carácter alternativo devengadas en cada periodo impositivo, y que,
además, lo hubiesen sido desde el día en que el menor cumpla los tres años y hasta el día anterior al
que cumpla los cinco años.»

**4.Uno.f), párrafo quinto:** «A efectos del cálculo de este límite se computarán las cotizaciones y
cuotas por sus importes íntegros, sin tomar en consideración las bonificaciones que pudieran
corresponder.»

**4.Uno.f), párrafo noveno:** «Cuando existan varios contribuyentes declarantes con derecho a la
aplicación de esta deducción con respecto a una misma persona, su importe se prorrateará entre ellos
por partes iguales.»

**4.Cinco.1**, párrafo segundo: «Cuando la suma de la base liquidable general y de la base liquidable
del ahorro del contribuyente esté comprendida entre 27.000 y 30.000 euros, en tributación individual, o
entre 44.000 y 47.000 euros, en tributación conjunta, los importes y límites de deducción serán los
siguientes: … el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido
de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la
diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000).»

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| e), párrafo 1.º | «las cantidades destinadas … a la custodia no ocasional en guarderías y centros de primer ciclo de educación infantil» | `children[].childcare_amount` | importe satisfecho por cada menor, en `money` |
| e), párrafo 1.º | «el 15 por 100 de las cantidades satisfechas» | — (tipo fijo) | `0.15` sobre el importe de cada menor |
| e), párrafo 1.º | «con un límite de 297 euros por cada una de ellas» | — (importe fijo) | tope de `$297.00` **por menor** |
| e), párrafo 3.º | «se prorrateará por el número de días del periodo impositivo en que el niño o niña sea menor de 3 años» | `children[].days_under_three` y `period_days` | factor `días / días del período`, en `decimal` |
| e), párrafo 4.º | «su límite se prorrateará entre ellos por partes iguales» | `children[].taxpayers_sharing_deduction` | divide el **límite**; precondición `>= 1` |
| e), párrafo 2.º, punto 1 | «desarrollen actividades por cuenta propia o ajena» | `parents_work_for_third_parties` | booleano del llamador: si es falso, `$0` |
| e), párrafo 2.º, punto 2, y 4.Cuatro | «no sea superior a los límites establecidos en el párrafo primero del apartado cuatro» | `general_income_limit_met` | booleano ya resuelto por W2-CV-03 (`consumes` del backlog) |
| f), párrafo 1.º | «460 euros por cada hijo o hija … mayor de tres años y menor de cinco años» | `eligible_children_count` | recuento de menores en la ventana de edad |
| f), párrafo 3.º | «se calculará de forma proporcional al número de meses en que se cumplan los requisitos» | `qualifying_months` | meses ya contados por el llamador con la regla a) (situación el último día de cada mes) |
| f), párrafo 4.º | «tendrá como límite las cotizaciones y cuotas totales … desde el día en que el menor cumpla los tres años y hasta el día anterior al que cumpla los cinco» | `social_security_contributions_in_age_window` | cotizaciones de la ventana, «por sus importes íntegros» (párrafo 5.º) |
| 4.Cinco.1 | «los importes y límites de deducción serán» el importe o límite multiplicado por el porcentaje | `deduction_amount_coefficient` | minora el **límite** en e) y el **importe** en f), nunca el resultado (ADR 005 §12) |
| f), párrafo 9.º | «su importe se prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` | divide el importe; precondición `>= 1` |

Las dos deducciones son minoraciones de la cuota íntegra autonómica (art. 3 de la Ley 13/1997) y ninguna
puede ser negativa (ADR 003 §4.1, regla de las deducciones en cuota). No tienen entrada en la spec
congelada, y por tanto son contrato del llamador y no se prueban aquí (ADR 003 §4.2): el requisito de
hecho de la custodia no ocasional en guardería o centro de primer ciclo, el vínculo (hijo, adoptado,
acogido o guarda con fines de adopción), el mínimo por descendientes del f), la condición de madre o
acogedora con sus salvedades de fallecimiento y de guarda exclusiva al padre, y la incompatibilidad con
la letra i) que el fragmento resuelve en `incompatibilities`.

## 2. Fórmulas que se contrastan, con el cálculo a la vista

Escritas como las describe el texto, sin mirar la implementación:

```
# ValenciaChildcareDeduction (4.Uno.e)

límite_menor(k)    = 297,00 × coeficiente × días_menor_3_años(k) ÷ días_del_período
                        ÷ declarantes(k)                        ← todo en decimal
importe_menor(k)   = mínimo( 15 % × cantidad(k) ; límite_menor(k) )
resultado          = 0 si no trabajan por cuenta propia o ajena
                     0 si no se cumple el límite de renta del 4.Cuatro
                     0 si la suma es negativa
                     Σ_k importe_menor(k) recortada a 0          ← un solo redondeo a céntimos

# ValenciaWorkFamilyReconciliationDeduction (4.Uno.f)

importe_anual      = 460,00 × coeficiente × nº_menores
proporción_meses   = meses ÷ 12
importe_menor      = importe_anual × proporción_meses ÷ declarantes   ← todo en decimal
resultado          = 0 si no se cumple el límite de renta del 4.Cuatro
                     mínimo( importe_menor ; cotizaciones de la ventana )  ← el tope NO se minora
                        recortado a 0                                     ← un solo redondeo
```

Las cinco decisiones que este fichero discrimina y que no son obvias del texto:

1. **El coeficiente del 4.Cinco minora el límite de 297 euros en e), no el resultado** (ADR 005 §12, que
   reproduce el Manual 2025: «el resultado de multiplicar el límite máximo de la deducción (297 euros)
   por un porcentaje»). Caso de control obligatorio: coeficiente 0,5 y 1.000,00 de guardería dan
   `$148.50`, no 75,00 ni 150,00. El mismo coeficiente minora el **importe** de 460 euros en f), no el
   tope de las cotizaciones, que el propio precepto manda computar «por sus importes íntegros».
2. **El prorrateo por días de e) recae sobre el límite, no sobre el 15 %.** Por eso un gasto pequeño de
   un menor que solo ha estado bajo custodia 182 días deduce el 15 % íntegro (15,00), mientras que un
   gasto grande se queda en el límite prorrateado (47,19 con 58 días de 365).
3. **El reparto entre declarantes divide el límite antes del mínimo** en e) («su límite se prorrateará
   entre ellos») y divide el importe antes del tope en f) («su importe se prorrateará»). La nota de
   redondeo congelada fija el mismo orden: primero coeficiente, días y reparto; después el mínimo o el
   tope.
4. **Un solo redondeo por resultado legal** (ADR 003 §3.d.1). La suma de e) se compone en `decimal` y se
   convierte una vez, de modo que dos menores con un límite periódico suman `$94.39` y no los 94,38 de
   redondear cada uno por separado. En f) el importe mensual no se redondea antes de multiplicar por los
   meses: 460 × 11/12 son 421,6666… → `$421.67`, no los 421,63 de redondear primero 38,33 × 11.
5. **Ni el número de menores ni los meses son divisores del cociente**: `eligible_children_count` y
   `qualifying_months` multiplican, y los únicos divisores son `period_days` (e), el 12 constante y
   `taxpayers_sharing_deduction`. Ese detalle decide los casos de la clase `zero_divisor`.

## 3. Fronteras de los umbrales del ticket

Umbrales declarados en el backlog: **3 años**, **5 años** y **15 %**, más los importes fijos `$297.00` y
`$460.00` y el denominador anual de 12 meses. Los tres puntos `u − 0,01`, `u` y `u + 0,01` se dan sobre el
eje en que cada umbral vive: en el 15 % el eje es el gasto que agota el tope (15 % × E = 297,00 →
E = 1.980,00); en los 297,00 el eje es ese mismo gasto y, además, la diferencia respecto del tope; en los
460,00 el eje son las cotizaciones, que son el otro extremo del mínimo; en la edad, el eje son los días o
los meses que el llamador aporta, porque el texto mide la edad el último día de cada mes (f.a) y por días
(e, párrafo 3.º).

| Umbral | `u − 0,01` | `u` | `u + 0,01` | Casos |
| :--- | :--- | :--- | :--- | :--- |
| 15 % (tipo) con el cruce del tope en E = 1.980,00 | E = 1.979,99 → 296,9985 | E = 1.980,00 → 297,00 exacto | E = 1.980,01 → 297,0015 | `Fifteen_Percent_Below_Crossing`, `Fifteen_Percent_At_Crossing`, `Fifteen_Percent_Above_Crossing` |
| $297,00 (tope de e) | 1.000,00 → 150,00 (no ata) | 1.980,00 → 297,00 (= tope) | 2.000,00 → 300,00 ata en 297,00 | `Fifteen_Percent_Below_Cap`, `Fifteen_Percent_At_Crossing`, `Cap_Binding` |
| $460,00 (importe de f) | cotizaciones 459,99 | cotizaciones 460,00 | cotizaciones 460,01 | `Contributions_One_Cent_Below_Amount`, `Full_Year_Single_Child`, `Contributions_One_Cent_Above_Amount` |
| 3 años (e) | 0 días bajo custodia (los cumple el 1 de enero) | 58 días (los cumple el 29 de febrero) | 365 días (todo el período) | `Zero_Days_Under_Three`, `Days_Under_Three_Fifty_Eight`, `Full_Period_365_Days` |
| 3 años (f) | 11 meses (los cumple 3 el 1 de febrero: enero no computa) | 12 meses (los cumple 3 el 1 de enero) | — | `Months_Eleven_Turned_Three_In_February`, `Full_Year_Single_Child` |
| 5 años (f) | 6 meses (los cumple 5 el 1 de julio: junio computa) | 5 meses (los cumple 5 el 30 de junio: junio no computa) | — | `Months_Six_Turned_Five_On_First_Of_July`, `Months_Five_Turned_Five_On_Last_Day_Of_June` |
| 12 meses (denominador de f) | 0 meses → `$0.00` | 1 mes → 38,33 | 12 meses → 460,00 | `Zero_Months`, `Single_Month_Single_Rounding`, `Full_Year_Single_Child` |

Nota aritmética sobre el cruce del 15 %: en `u ± 0,01` del gasto la diferencia entre el 15 % y el tope es
de 0,0015 €, que el céntimo de `money` absorbe, así que los tres puntos valen `$297.00`. Eso no es un
defecto del caso: es el comportamiento del tope en su frontera exacta. El tope se acredita además con
E = 2.000,00, donde el 15 % da 300,00 y el tope 297,00 sí discrepan.

## 4. Clases de entrada declaradas

### 4.1 `negative_money`

Los dos `scope` tienen entradas `money`, así que la clase se prueba con el literal negativo y no por
analogía: una cantidad satisfecha de guardería de `-$500.00` daría 15 % × (−500,00) = −75,00, y unas
cotizaciones de `-$500.00` darían un tope de −500,00. Los dos son minoraciones negativas de la cuota
íntegra autonómica, que el art. 3 de la Ley 13/1997 no permite: la salida se acota en `$0.00` (ADR 003
§4.1, regla de las deducciones en cuota). Un coeficiente negativo (`-0.5`) produce el mismo efecto por el
otro camino: 297 × (−0,5) = −148,50 en e) y 460 × (−0,5) = −230,00 en f).

| Caso | Entrada negativa | Cálculo sin suelo | Esperado |
| :--- | :--- | :--- | ---: |
| `Negative_Childcare_Amount_Floor_At_Zero` | `childcare_amount = -$500.00` | 15 % × (−500,00) = −75,00 | $0.00 |
| `Negative_Coefficient_Floor_At_Zero` | `deduction_amount_coefficient = -0.5` | tope 297 × (−0,5) = −148,50 | $0.00 |
| `Negative_Contributions_Floor_At_Zero` | `social_security_contributions_in_age_window = -$500.00` | mínimo(460,00; −500,00) = −500,00 | $0.00 |
| `Negative_Coefficient_F_Floor_At_Zero` | `deduction_amount_coefficient = -0.5` | 460 × (−0,5) = −230,00 | $0.00 |

### 4.2 `zero_divisor`

Los divisores declarados por el ticket son `period_days`, `month` y `taxpayers_sharing_deduction`. Se
aplican las tres reglas ya fijadas en la tanda:

- **`period_days` y `taxpayers_sharing_deduction` llevan precondición en la spec congelada** («> 0» y
  «>= 1»). Un período impositivo de cero días y un reparto entre cero declarantes no existen en el texto,
  y el cociente no es un resultado legal que se pueda aseverar (ADR 003 §4.4). Por eso `period_days = 0`
  **no se prueba**: se prueba el mínimo del dominio (`period_days = 1`), que acredita el cociente, y el
  divisor cero del reparto con la convención que ya usan W2-CV-04, W2-CV-08, W2-GA-05 y W2-M-17: **un
  divisor nulo no reparte, no anula**. Queda como duda del cierre JSON.
- **`month` no es un divisor del cálculo**: el 12 es una constante del texto («proporcional al número de
  meses», doce meses en el año) y `qualifying_months` es numerador. El cero que la clase exige se prueba
  como **numerador nulo** (`qualifying_months = 0`), que da `$0.00` sin dividir por cero: la deducción es
  cero porque no hay ningún mes en que se cumplan los requisitos.

| Caso | Divisor | Lectura | Esperado |
| :--- | :--- | :--- | ---: |
| `Period_One_Day_Single_Day` | `period_days = 1`, 1 día de custodia | 1/1 = 1: no prorratea | $297.00 |
| `Sharing_Zero_No_Prorate` | `taxpayers_sharing_deduction = 0` en e) | el límite queda íntegro | $150.00 |
| `Sharing_Zero_F_No_Prorate` | `taxpayers_sharing_deduction = 0` en f) | el importe queda íntegro | $460.00 |
| `Zero_Months` | `qualifying_months = 0` | 460 × 0 ÷ 12 = 0 | $0.00 |

### 4.3 `empty_and_singleton_list`

La lista de e) es `children`. Se prueban los dos extremos: `[]` (sin menores no hay importe por menor y la
suma de la lista vacía es `$0.00`) y las listas de un solo elemento, que son casi todos los escenarios de
§6, más las listas de dos elementos de §6 para el orden de los prorrateos y el redondeo único.

### 4.4 `boundary_dates`

El contrato congelado **no tiene entradas de tipo `date`**: los días y los meses llegan ya contados. La
clase se acredita con los recuentos que producen las fechas límite, calculados sobre 2026 (365 días) y
sobre un período bisiesto (366 días):

| Caso | Fecha que se cuenta | Recuento | Esperado |
| :--- | :--- | :--- | ---: |
| `Days_Under_Three_Fifty_Eight` | nacido el **29 de febrero** de 2024: cumple 3 años el 28 de febrero de 2027 (año no bisiesto; ADR 001 y art. 5.1 CC), luego está bajo custodia «de 0 a 2 años» del 1 de enero al 27 de febrero = 31 + 27 | 58 de 365 | $47.19 |
| `Leap_Period_Sixty_Of_366` | cumple 3 años el **1 de marzo** de 2028, año bisiesto: 31 de enero + **29** de febrero | 60 de 366 | $48.69 |
| `Days_Under_Three_Two_Hundred_Forty_Two` | nacido el **31 de agosto**: cumple 3 años el 31 de agosto, luego cuenta del 1 de enero al 30 de agosto = 31 + 28 + 31 + 30 + 31 + 30 + 31 + 30 | 242 de 365 | $196.92 |
| `Months_Five_Turned_Five_On_Last_Day_Of_June` | cumple 5 años el **30 de junio**: el último día de junio ya tiene 5, luego junio no computa | 5 meses | $191.67 |
| `Months_Six_Turned_Five_On_First_Of_July` | cumple 5 años el **1 de julio**: el 30 de junio tiene 4, luego junio computa | 6 meses | $230.00 |

## 5. Escala autonómica y cadena de excepciones

- **Escala autonómica:** ni el art. 4.Uno.e) ni el art. 4.Uno.f) aplican tramo alguno. Las dos deducciones
  se restan de la cuota íntegra autonómica ya calculada, que publica el ticket de la escala (W2-CV-01) a
  partir del cuadro del art. 2 de la Ley 13/1997, y su coherencia límite a límite se contrasta en
  `src/ccaa/tests/test_valencia_scale_oracle.catala_en.md`. Por eso este fichero no tiene tramos, ni
  columna «Cuota íntegra» propia, ni umbral que asignar al tramo inferior (ADR 003 §1.2 no tiene objeto
  aquí). Los umbrales del art. 4.Cuatro y del 4.Cinco **no son tramos de escala** sino umbrales de base
  liquidable: entran ya resueltos como `general_income_limit_met` y `deduction_amount_coefficient` desde
  W2-CV-03 (`consumes` del backlog) y aquí solo se comprueba qué magnitud minoran.
- **Cadena de excepciones de e):** el texto hace prevalecer dos requisitos sobre la cuantía —el punto 1
  (trabajar por cuenta propia o ajena) y el punto 2 (límite de base liquidable del 4.Cuatro con la
  minoración del 4.Cinco)— y los dos devuelven `$0.00`. Cada uno se fija por separado y, sobre todo,
  `Exception_Both_Chained_No_Conflict` los pone a la vez: si el módulo modela las dos excepciones como
  hermanas del mismo `label` en vez de encadenarlas, ese caso levanta `Conflict` (`AGENTS.md` §1.2 y
  ADR 003 §4.3) en lugar de devolver `$0.00`.
- **Cadena de excepciones de f):** el único requisito con booleano es el punto 3, pero las causas de
  importe nulo (`eligible_children_count = 0`, `qualifying_months = 0` y el límite de renta incumplido)
  conviven en el mismo `scope`; `Zero_Children_And_Income_Limit_Failed` pone dos a la vez por la misma
  razón.

## 6. Escenarios — ValenciaChildcareDeduction (art. 4.Uno.e)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Coefficient_Half_Limit_Not_Result:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Coefficient_Half_Limit_Not_Result:
  # Control del ADR 005 §12 (Manual 2025: el coeficiente multiplica «el límite máximo de la deducción
  # (297 euros)»). Límite = 297 × 0,5 × 365/365 ÷ 1 = 148,50; 15 % × 1.000,00 = 150,00;
  # mínimo(150,00; 148,50) = 148,50. Minorar el resultado ya topado daría 75,00 y no minorar el
  # límite daría 150,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.childcare_deduction = $148.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Below_Cap:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Below_Cap:
  # «el 15 por 100 de las cantidades satisfechas» con el tope sin atar: 15 % × 1.000,00 = 150,00;
  # mínimo(150,00; 297,00 × 1,0) = 150,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Cap_Binding:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Cap_Binding:
  # Por encima del tope de 297 euros: 15 % × 2.000,00 = 300,00 y el tope ata en 297,00 → 297,00. Es
  # el caso que separa el tope real (297,00) del 15 % sin tope (300,00).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_At_Crossing:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_At_Crossing:
  # Valor exacto del umbral: 15 % × E = 297,00 → E = 297,00 ÷ 0,15 = 1.980,00. 15 % × 1.980,00 =
  # 297,00 y el tope vale 297,00: los dos operandos del mínimo coinciden → 297,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,980.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Below_Crossing:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Below_Crossing:
  # u − 0,01 del gasto que agota el tope: 1.980,00 − 0,01 = 1.979,99. 15 % × 1.979,99 = 296,9985,
  # menor que 297,00: el mínimo toma el producto y el único redondeo lo lleva a 297,00 (tercer
  # decimal 8).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,979.99 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Above_Crossing:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Above_Crossing:
  # u + 0,01 del gasto que agota el tope: 1.980,01. 15 % × 1.980,01 = 297,0015 > 297,00, así que
  # ahora sí muerde el tope y el mínimo devuelve 297,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,980.01 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Exact_Amount:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Exact_Amount:
  # Identidad del 15 % sobre un importe redondo: 15 % × 400,00 = 60,00, muy por debajo del tope.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $400.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $60.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Fraction_Of_Cent:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Fifteen_Percent_Fraction_Of_Cent:
  # 15 % × 333,33 = 49,9995, que no es un número entero de céntimos: el único redondeo lo lleva a
  # 50,00 (no se trunca a 49,99; ADR 003 §3.d.2). El tope no ata.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $333.33 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Days_Under_Three_Fifty_Eight:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Days_Under_Three_Fifty_Eight:
  # boundary_dates: menor nacido el 29 de febrero de 2024. Cumple 3 años el 28 de febrero de 2027
  # (año no bisiesto: art. 5.1 CC y ADR 001), así que en 2027 está bajo custodia «de 0 a 2 años» del
  # 1 de enero al 27 de febrero = 31 + 27 = 58 días. Límite = 297,00 × 1,0 × 58 ÷ 365 =
  # 17.226 ÷ 365 = 47,1945205479…; 15 % × 1.000,00 = 150,00 > límite → 47,19 (tercer decimal 4).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 58 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $47.19
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Leap_Period_Sixty_Of_366:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Leap_Period_Sixty_Of_366:
  # boundary_dates en período bisiesto: el menor cumple 3 años el 1 de marzo de 2028, así que está
  # bajo custodia «de 0 a 2 años» en enero (31) y febrero (29 en 2028) = 60 días de 366.
  # Límite = 297,00 × 60 ÷ 366 = 17.820 ÷ 366 = 48,6885245901…; 15 % × 2.000,00 = 300,00 > límite
  # → 48,69.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 60 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 366
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $48.69
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Days_Under_Three_Two_Hundred_Forty_Two:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Days_Under_Three_Two_Hundred_Forty_Two:
  # boundary_dates con fin de mes: menor nacido el 31 de agosto, que cumple 3 años el 31 de agosto de
  # 2027; está bajo custodia «de 0 a 2 años» del 1 de enero al 30 de agosto = 31 + 28 + 31 + 30 + 31 +
  # 30 + 31 + 30 = 242 días de 365. Límite = 297,00 × 242 ÷ 365 = 71.874 ÷ 365 = 196,9150684931…;
  # 15 % × 2.000,00 = 300,00 > límite → 196,92.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 242 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $196.92
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Prorate_Does_Not_Touch_The_Rate:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Prorate_Does_Not_Touch_The_Rate:
  # El prorrateo del párrafo 3.º recae sobre el LÍMITE, no sobre el 15 %: con 182 días el límite es
  # 297,00 × 182 ÷ 365 = 54.054 ÷ 365 = 148,0931506849… y 15 % × 100,00 = 15,00 queda muy por debajo
  # → 15,00. Prorratear el resultado daría 15,00 × 182 ÷ 365 = 7,4794… → 7,48.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $100.00 -- days_under_three: 182 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $15.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Zero_Days_Under_Three:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Zero_Days_Under_Three:
  # Frontera inferior de los 3 años: el menor los cumple el 1 de enero, así que no hay ningún día del
  # período en que sea menor de 3 y el límite prorrateado vale 297,00 × 0 ÷ 365 = 0,00:
  # mínimo(150,00; 0,00) = 0,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 0 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Full_Period_365_Days:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Full_Period_365_Days:
  # Frontera superior del prorrateo: 365 días de 365 no prorratean el límite, así que ata el tope
  # entero: 15 % × 2.000,00 = 300,00 → mínimo(300,00; 297,00 × 365 ÷ 365) = 297,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Sharing_Two_Limit_Not_Result:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Sharing_Two_Limit_Not_Result:
  # Párrafo 4.º: «su límite se prorrateará entre ellos por partes iguales». Límite = 297,00 × 1,0 ÷ 2
  # = 148,50; mínimo(150,00; 148,50) = 148,50. Repartir el resultado ya topado daría 75,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 2 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $148.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Sharing_Three_Exact:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Sharing_Three_Exact:
  # Tres declarantes con derecho por el mismo menor: límite = 297,00 ÷ 3 = 99,00; 15 % × 2.000,00 =
  # 300,00 → mínimo(300,00; 99,00) = 99,00. 297 ÷ 3 es exacto, así que el reparto no redondea.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 3 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $99.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Coefficient_Days_And_Sharing_Chained:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Coefficient_Days_And_Sharing_Chained:
  # Los tres factores del límite encadenados, con un cociente periódico:
  # 297,00 × 0,5 × 58 ÷ 365 ÷ 2 = 8.613 ÷ 365 ÷ 2 = 23,5972602740 ÷ 2 = 11,7986301370…;
  # 15 % × 1.000,00 = 150,00 > límite → 11,80 (tercer decimal 8). Redondear el límite antes de
  # repartir daría 23,60 ÷ 2 = 11,80 y truncar los pasos intermedios daría 11,79: el cálculo
  # completo queda a la vista.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 58 -- taxpayers_sharing_deduction: 2 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.childcare_deduction = $11.80
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Two_Same_Children_Single_Rounding:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Two_Same_Children_Single_Rounding:
  # Dos menores con el mismo importe y el mismo límite periódico de 47,1945205479… cada uno.
  # La lista se compone en decimal: 2 × 47,1945205479 = 94,3890410959 → 94,39. Redondear cada menor
  # por separado (47,19 + 47,19) daría 94,38 (ADR 003 §3.d.1 y nota de redondeo de la spec: «un
  # único redondeo al convertir la lista a money»).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 58 -- taxpayers_sharing_deduction: 1 }
      ; Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 58 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $94.39
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Two_Children_Cap_And_Rate:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Two_Children_Cap_And_Rate:
  # «con un límite de 297 euros por cada una de ellas»: el tope es por menor, no por declaración.
  # Menor A: 15 % × 1.000,00 = 150,00 < 297,00 → 150,00. Menor B: 15 % × 2.000,00 = 300,00 → 297,00.
  # Suma = 447,00 (con un solo tope por declaración serían 297,00).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }
      ; Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $447.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Empty_List:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Empty_List:
  # empty_and_singleton_list, extremo vacío: sin menores en la lista no hay importe por menor y la
  # suma de la lista vacía es 0,00 (la deducción por custodia no tiene cuantía propia).
  definition result.children equals []
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Exception_No_Work:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Exception_No_Work:
  # Requisito 1 del párrafo 2.º: sin actividad por cuenta propia o ajena no hay deducción, aunque el
  # gasto y el límite de renta sean los del caso favorable → 0,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Exception_Income_Limit:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Exception_Income_Limit:
  # Requisito 2 del párrafo 2.º con el art. 4.Cuatro: por encima de la base liquidable que el booleano
  # ya resuelve (W2-CV-03) la deducción es nula → 0,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Exception_Both_Chained_No_Conflict:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Exception_Both_Chained_No_Conflict:
  # Los dos requisitos a la vez. Si el módulo los modela como excepciones hermanas del mismo label en
  # vez de encadenarlas, este caso levanta Conflict en lugar de devolver 0,00 (AGENTS.md §1.2 y
  # ADR 003 §4.3).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals false
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Sharing_Zero_No_Prorate:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Sharing_Zero_No_Prorate:
  # zero_divisor: cero declarantes. La precondición congelada es >= 1 y el reparto «por partes
  # iguales» sin nadie entre quien repartir no reduce el límite legal → límite 297,00 y
  # 15 % × 1.000,00 = 150,00 → 150,00 (convención de W2-CV-04, W2-CV-08, W2-GA-05 y W2-M-17; duda del
  # cierre JSON).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $1,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 0 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Period_One_Day_Single_Day:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Period_One_Day_Single_Day:
  # zero_divisor por el lado del dominio: el valor mínimo de `period_days` es 1 (precondición «> 0»).
  # Con 1 día de período y 1 día de custodia el factor es 1/1 y ata el tope: 15 % × 2.000,00 = 300,00
  # → mínimo(300,00; 297,00 × 1 ÷ 1) = 297,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 1
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $297.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Negative_Childcare_Amount_Floor_At_Zero:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Negative_Childcare_Amount_Floor_At_Zero:
  # negative_money: una cantidad satisfecha negativa no existe en el art. 4.Uno.e) y el 15 % de un
  # negativo sería una minoración negativa de la cuota, que el art. 3 de la Ley 13/1997 no permite:
  # 15 % × (−500,00) = −75,00 → se acota en $0.00 (ADR 003 §4.1).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: -$500.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Negative_Coefficient_Floor_At_Zero:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Negative_Coefficient_Floor_At_Zero:
  # negative_money por el camino del coeficiente: 297,00 × (−0,5) = −148,50 de límite; el mínimo con
  # 300,00 da −148,50, que no puede minorar la cuota → $0.00 (ADR 003 §4.1).
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Childcare_Zero_Coefficient_No_Limit:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareDeduction
scope Test_Oracle_Valencia_W2CV06_Childcare_Zero_Coefficient_No_Limit:
  # Frontera inferior del coeficiente del art. 4.Cinco (base liquidable de 30.000,00 en individual):
  # el coeficiente vale 0 y el límite queda en 297,00 × 0 = 0,00; mínimo(300,00; 0,00) = 0,00.
  definition result.children equals
      [Valencia_childcare_and_reconciliation_deductions.ValenciaChildcareExpense { -- childcare_amount: $2,000.00 -- days_under_three: 365 -- taxpayers_sharing_deduction: 1 }]
  definition result.period_days equals 365
  definition result.parents_work_for_third_parties equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.childcare_deduction = $0.00
```

## 7. Escenarios — ValenciaWorkFamilyReconciliationDeduction (art. 4.Uno.f)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Full_Year_Single_Child:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Full_Year_Single_Child:
  # «460 euros por cada hijo o hija … mayor de tres años y menor de cinco años» con los doce meses
  # cumplidos: 460,00 × 1 × 12 ÷ 12 ÷ 1 = 460,00. Las cotizaciones de la ventana son 460,00 exactas,
  # así que el tope iguala el importe y no lo reduce.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $460.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Contributions_One_Cent_Above_Amount:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Contributions_One_Cent_Above_Amount:
  # u + 0,01 del umbral de 460,00 por el lado de las cotizaciones: 460,01 > 460,00, luego el mínimo
  # toma el importe de la deducción → 460,00.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $460.01
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Contributions_One_Cent_Below_Amount:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Contributions_One_Cent_Below_Amount:
  # u − 0,01 del umbral de 460,00 por el lado de las cotizaciones: 459,99 < 460,00, luego el tope
  # muerde por un céntimo → 459,99.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $459.99
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $459.99
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_Eleven_Turned_Three_In_February:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_Eleven_Turned_Three_In_February:
  # Frontera inferior de los 3 años con la regla f.a) («su situación el último día de cada mes»): el
  # menor cumple 3 años el 1 de febrero, así que el 31 de enero todavía tiene 2 y enero no computa →
  # 11 meses. 460,00 × 11 ÷ 12 = 5.060 ÷ 12 = 421,666666… → 421,67. Redondear el importe mensual
  # antes (38,33 × 11 = 421,63) daría otro valor: un solo redondeo (ADR 003 §3.d.1).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 11
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $421.67
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_Six_Turned_Five_On_First_Of_July:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_Six_Turned_Five_On_First_Of_July:
  # Frontera superior de los 5 años: el menor cumple 5 años el 1 de julio, luego el 30 de junio
  # todavía tiene 4 y junio sí computa → 6 meses (enero a junio). 460,00 × 6 ÷ 12 = 2.760 ÷ 12 = 230,00.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 6
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $230.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_Five_Turned_Five_On_Last_Day_Of_June:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_Five_Turned_Five_On_Last_Day_Of_June:
  # El mismo menor si cumple 5 años el 30 de junio: el último día de junio ya tiene 5 y junio no
  # computa → 5 meses (enero a mayo). 460,00 × 5 ÷ 12 = 2.300 ÷ 12 = 191,666666… → 191,67. Frente al
  # caso anterior fija que el criterio es la edad el último día del mes, no el momento del alta.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 5
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $191.67
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Single_Month_Single_Rounding:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Single_Month_Single_Rounding:
  # Un solo mes de los doce: 460,00 × 1 ÷ 12 = 38,333333… → 38,33 (no se trunca, ADR 003 §3.d.2).
  # Es la frontera inferior del denominador 12 del párrafo 3.º.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 1
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $38.33
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Months:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Months:
  # zero_divisor por el lado del numerador: ningún mes cumple los requisitos (por ejemplo, el menor
  # sale de la ventana de edad en enero) → 460,00 × 0 ÷ 12 = 0,00, sin dividir por cero.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 0
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Two_Children:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Two_Children:
  # «460 euros por cada hijo o hija»: dos menores en la ventana todo el año → 460,00 × 2 × 12 ÷ 12
  # ÷ 1 = 920,00, con cotizaciones de 1.000,00 que no atan.
  definition result.eligible_children_count equals 2
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $920.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Three_Children:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Three_Children:
  # Tres menores en la ventana todo el año: 460,00 × 3 × 12 ÷ 12 ÷ 1 = 1.380,00, con cotizaciones de
  # 2.000,00 que no atan.
  definition result.eligible_children_count equals 3
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $2,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $1,380.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Two:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Two:
  # Párrafo 9.º: «su importe se prorrateará entre ellos por partes iguales». Dos menores, dos
  # declarantes con derecho por cada uno: 460,00 × 2 × 12 ÷ 12 ÷ 2 = 460,00.
  definition result.eligible_children_count equals 2
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Three_Single_Rounding:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Three_Single_Rounding:
  # Tres declarantes por un mismo menor: 460,00 × 12 ÷ 12 ÷ 3 = 153,333333… → 153,33. El reparto no
  # se redondea antes de llegar a la salida (ADR 003 §3.d.1).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.work_family_reconciliation_deduction = $153.33
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_and_Sharing_Single_Rounding:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Months_and_Sharing_Single_Rounding:
  # Cinco meses de doce y dos declarantes: 460,00 × 5 ÷ 12 ÷ 2 = 2.300 ÷ 12 ÷ 2 = 191,666666… ÷ 2 =
  # 95,833333… → 95,83. Redondear el importe prorrateado por meses antes de repartir (191,67 ÷ 2 =
  # 95,835) daría 95,84: el caso separa el redondeo único de la cadena con dos redondeos.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 5
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.work_family_reconciliation_deduction = $95.83
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Coefficient_Half_Amount_Not_Cap:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Coefficient_Half_Amount_Not_Cap:
  # ADR 005 §12 sobre la letra f): el coeficiente minora el importe de 460 euros y NO el tope de las
  # cotizaciones, que el párrafo 5.º manda computar «por sus importes íntegros». 460,00 × 0,5 = 230,00
  # y mínimo(230,00; 300,00) = 230,00. Minorar también el tope daría mínimo(230,00; 150,00) = 150,00.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $300.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $230.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Coefficient_Half_With_Months_Single_Rounding:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Coefficient_Half_With_Months_Single_Rounding:
  # Coeficiente 0,5 y siete meses: 460,00 × 0,5 × 7 ÷ 12 = 230,00 × 7 ÷ 12 = 1.610 ÷ 12 =
  # 134,166666… → 134,17. Redondear el importe mensual primero (230,00 ÷ 12 = 19,166666… → 19,17 y
  # 19,17 × 7 = 134,19) daría 134,19: un solo redondeo al final.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 7
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $134.17
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Cap_Binding:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Cap_Binding:
  # El tope del párrafo 4.º ata cuando las cotizaciones de la ventana son menores que la deducción:
  # mínimo(460,00; 100,00) = 100,00.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $100.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Then_Cap:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Then_Cap:
  # Orden congelado: primero el reparto entre declarantes y después el tope por cotizaciones.
  # 460,00 ÷ 2 = 230,00 y mínimo(230,00; 200,00) = 200,00. Aplicar el tope antes de repartir daría
  # mínimo(460,00; 200,00) ÷ 2 = 100,00 (ADR 003 §3.d.1 y nota de redondeo de la spec).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $200.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.work_family_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Children:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Children:
  # Sin ningún menor en la ventana de 3 a 5 años (por ejemplo, todos fuera de ella): 460,00 × 0 ×
  # 12 ÷ 12 = 0,00. Frontera inferior del recuento, que multiplica y no divide.
  definition result.eligible_children_count equals 0
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Contributions:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Contributions:
  # Cotizaciones nulas en la ventana (sin alta en la Seguridad Social en esos meses): el tope es 0,00
  # y mínimo(460,00; 0,00) = 0,00, sin dividir por cero.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $0.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Coefficient:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Coefficient:
  # Coeficiente 0 (base liquidable de 30.000,00 en individual): 460,00 × 0 = 0,00 y
  # mínimo(0,00; 1.000,00) = 0,00.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Exception_Income_Limit:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Exception_Income_Limit:
  # Requisito 3 del párrafo 2.º con el art. 4.Cuatro: base liquidable por encima del límite ya
  # resuelto por W2-CV-03 → 0,00 aunque el menor y los meses cumplan.
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Children_And_Income_Limit_Failed:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Zero_Children_And_Income_Limit_Failed:
  # Dos causas de importe nulo a la vez (sin menores y sin derecho por renta). Si el módulo las modela
  # como excepciones hermanas del mismo label, este caso levanta Conflict en lugar de devolver 0,00
  # (AGENTS.md §1.2 y ADR 003 §4.3).
  definition result.eligible_children_count equals 0
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Zero_F_No_Prorate:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Sharing_Zero_F_No_Prorate:
  # zero_divisor: cero declarantes en la letra f). La precondición congelada es >= 1 y el reparto
  # «por partes iguales» sin nadie entre quien repartir no reduce el importe legal → 460,00
  # (convención de W2-CV-04, W2-CV-08, W2-GA-05 y W2-M-17; duda del cierre JSON).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.work_family_reconciliation_deduction = $460.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Negative_Contributions_Floor_At_Zero:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Negative_Contributions_Floor_At_Zero:
  # negative_money: unas cotizaciones devengadas negativas no existen en el párrafo 4.º y permitirían
  # una minoración negativa de la cuota, que el art. 3 de la Ley 13/1997 no admite:
  # mínimo(460,00; −500,00) = −500,00 → se acota en $0.00 (ADR 003 §4.1).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals -$500.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV06_Reconciliation_Negative_Coefficient_F_Floor_At_Zero:
  output result scope Valencia_childcare_and_reconciliation_deductions.ValenciaWorkFamilyReconciliationDeduction
scope Test_Oracle_Valencia_W2CV06_Reconciliation_Negative_Coefficient_F_Floor_At_Zero:
  # negative_money por el camino del coeficiente: 460,00 × (−0,5) = −230,00 y
  # mínimo(−230,00; 1.000,00) = −230,00 → se acota en $0.00 (ADR 003 §4.1).
  definition result.eligible_children_count equals 1
  definition result.qualifying_months equals 12
  definition result.social_security_contributions_in_age_window equals $1,000.00
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.work_family_reconciliation_deduction = $0.00
```
