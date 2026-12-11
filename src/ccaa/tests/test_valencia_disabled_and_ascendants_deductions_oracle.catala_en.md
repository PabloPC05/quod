> Using Valencia_disabled_and_ascendants_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CV-07 Deducciones por contribuyente con discapacidad y por ascendientes (art. 4.Uno.g, h)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §5.2).
No se ha leído ni ejecutado el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la
implementación (o la especificación congelada) no reproduce el BOE, y se escala con el cierre JSON del
ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md` (BOE-A-1998-8202, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`), **artículo 4, apartado Uno, letras g) (líneas 368-372) y
h) (líneas 374-386)**, con los apartados **Cuatro** (línea 812) y **Cinco** (línea 816) como preceptos de
la minoración por renta. La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/comunitat_valenciana.json`, con huella
`e2f8523f928e1d7cc0089f73d53fd430704c6debd6f7d451f57ed598c6f4eef0`.

## 0. Texto de partida (cita literal)

**4.Uno.g), párrafo primero:** «Para contribuyentes con discapacidad, con un grado de discapacidad igual
o superior al 33 %, de edad igual o superior a 65 años, siempre que la suma de la base liquidable general
y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el
párrafo primero del apartado Cuatro de este artículo: 197 euros por cada contribuyente.»

**4.Uno.g), párrafo segundo:** «En cualquier caso, no procederá esta deducción si, como consecuencia de la
situación de discapacidad contemplada en el párrafo anterior, el contribuyente percibe algún tipo de
prestación que, de acuerdo con lo dispuesto en la normativa estatal reguladora del Impuesto sobre la Renta
de las Personas Físicas, se halle exenta en el mismo.»

**4.Uno.g), párrafo tercero:** «La determinación de las circunstancias personales que deban tenerse en
cuenta a los efectos de esta deducción se realizará atendiendo a la situación existente en la fecha del
devengo del impuesto.»

**4.Uno.h), párrafo primero:** «Por ascendientes mayores de 75 años, y por ascendientes mayores de 65 años
que tengan un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o
mental reconocido de manera permanente igual o superior al 33 %, cuando, en ambos casos, convivan con el
contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros: 197 euros por
cada ascendiente en línea directa por consanguinidad, afinidad o adopción, siempre que la suma de la base
liquidable general y de la base liquidable del ahorro no sea superior a los límites establecidos en el
párrafo primero del apartado Cuatro de este artículo.»

**4.Uno.h), reglas (párrafo segundo):**

1.º «Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción respecto de
los mismos ascendientes, su importe se prorrateará entre ellos por partes iguales. No obstante, cuando los
contribuyentes declarantes tengan distinto grado de parentesco con el ascendiente, la aplicación de la
deducción corresponderá a los de grado más cercano, salvo que estos no tengan rentas anuales, excluidas
las exentas, superiores a 8.000 euros, en cuyo caso corresponderá a los del siguiente grado.»

2.º «No procederá la aplicación de esta deducción cuando los ascendientes que generen el derecho a la
misma presenten declaración por el Impuesto sobre la Renta de las Personas Físicas con rentas superiores a
1.800 euros.»

3.º «La determinación de las circunstancias personales y familiares que deban tenerse en cuenta se
realizará atendiendo a la situación existente en la fecha de devengo del Impuesto sobre la Renta de las
Personas Físicas. No obstante, será necesario que los ascendientes convivan con el contribuyente, al menos,
la mitad del período impositivo. [...]»

**4.Cuatro, párrafo primero** (el que invocan las dos letras): «la suma de la base liquidable general y de
la base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a
47.000 euros, en tributación conjunta». **4.Cinco.1**, primera parte: «los importes y límites de deducción
se aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del
ahorro sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en tributación
conjunta»; segunda parte: entre 27.000 y 30.000 euros (44.000 y 47.000 en conjunta) «los importes y límites
de deducción serán» el resultado de multiplicar «el importe o límite de deducción por un porcentaje
obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por
3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000)».

## 1. Contrato congelado: qué entrada sostiene cada precepto

### 1.1 `ValenciaDisabledTaxpayerDeduction` (art. 4.Uno.g)

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| g), párrafo 1.º | «grado de discapacidad igual o superior al 33 %» | `disability_level` | `Between33And65` y `AtLeast65` cumplen; `None` (grado inferior al 33 %) no. El 33 % es el suelo, incluido (ADR 003 §1.1, fila «igual o superior a») |
| g), párrafo 1.º | «de edad igual o superior a 65 años» | `age_at_accrual` | la propia letra dice «igual o superior», así que `>= 65`; el dato llega ya referido al devengo por el párrafo 3.º |
| g), párrafo 1.º | «no sea superior a los límites [...] del apartado Cuatro» | `general_income_limit_met` | booleano ya resuelto por W2-CV-03 (`consumes` del backlog) |
| g), párrafo 1.º | «197 euros por cada contribuyente» | importe fijo | 197,00 € por contribuyente, sin escalones |
| g), párrafo 2.º | «no procederá esta deducción si [...] percibe algún tipo de prestación que [...] se halle exenta» | `receives_exempt_disability_benefit` | hecho del llamador: `true` anula la deducción. El `scope` no recalcula la exención del art. 7 LIRPF |
| 4.Cinco.1 | «los importes y límites de deducción serán» el importe multiplicado por el porcentaje | `deduction_amount_coefficient` | multiplica el **importe** de una deducción de cuantía fija (ADR 005 §12, que cita las letras g) y h) entre las de cuantía fija) |

La letra g) **no tiene prorrateo**: el texto dice «197 euros por cada contribuyente» y no contiene ninguna
regla de reparto entre declarantes (a diferencia de las letras a) a f) y de la regla 1.ª de la letra h)).
Por eso su contrato no recibe `taxpayers_sharing_deduction` y ningún caso de este fichero lo usa.

### 1.2 `ValenciaAscendantsDeduction` y `ValenciaAscendantWithDeduction` (art. 4.Uno.h)

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| h), párrafo 1.º | «ascendientes mayores de 75 años» | `ascendant_birth_date` + `accrual_date` | `completed_age >= 75` (ADR 002 y ADR 003 §1.3, fila «mayor de N años») |
| h), párrafo 1.º | «mayores de 65 años que tengan un grado de discapacidad igual o superior al 65 %» | `disability_level` | `completed_age >= 65` **y** `disability_level = AtLeast65` |
| h), párrafo 1.º | «o un grado de discapacidad intelectual o mental reconocido de manera permanente igual o superior al 33 %» | — | **no representable** en la interfaz congelada: `Between33And65` no dice si el grado es intelectual o mental ni si es permanente. Ver §9 y `open_doubts` del cierre |
| h), párrafo 1.º | «convivan con el contribuyente» (con la regla 3.ª) | `cohabited_at_least_half_period` | hecho del llamador: `false` deja el ascendiente fuera |
| h), párrafo 1.º | «no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros» | `non_exempt_annual_income` | `<= $8,000.00`: 8.000,00 exactos sí deducen, 8.000,01 no (ADR 003 §1.1, fila «no supere / no exceda») |
| h), párrafo 1.º | «197 euros por cada ascendiente en línea directa» | importe fijo | 197,00 € por ascendiente que cumpla |
| regla 1.ª | «su importe se prorrateará entre ellos por partes iguales» | `taxpayers_sharing_deduction` | divide el importe de cada ascendiente; precondición `>= 1`. El grado de parentesco se resuelve en el llamador (ADR 003 §4.4: las precondiciones y los hechos que la ley remite a terceros no se modelan en el `scope`) |
| regla 2.ª | «No procederá [...] cuando los ascendientes [...] presenten declaración [...] con rentas superiores a 1.800 euros» | `files_declaration` y `declaration_income` | excluye si `files_declaration = true` **y** `declaration_income > $1,800.00`; 1.800,00 exactos deducen |
| regla 3.ª | «será necesario que los ascendientes convivan [...] la mitad del período» | `cohabited_at_least_half_period` | hecho del llamador |
| 4.Cuatro / 4.Cinco.1 | límite de renta y coeficiente | `general_income_limit_met`, `deduction_amount_coefficient` | igual que en la letra g) |

Las dos deducciones son minoraciones de la cuota íntegra autonómica (art. 3 de la Ley 13/1997) y ninguna
puede ser negativa (ADR 003 §4.1, regla de las deducciones en cuota).

## 2. Fórmulas que se contrastan, con el cálculo a la vista

Escritas como las describe el texto, sin mirar la implementación:

```
# ValenciaDisabledTaxpayerDeduction (g)
elegible     = (disability_level ≠ None) and (age_at_accrual >= 65)
               and (not receives_exempt_disability_benefit) and general_income_limit_met
resultado    = 0 si no elegible
               max($0, $197 × coeficiente)          ← un solo redondeo a céntimos

# ValenciaAscendantsDeduction (h)
elegible_k   = ((edad_k >= 75) or (edad_k >= 65 and grado_k = AtLeast65))
               and cohabited_at_least_half_period_k
               and non_exempt_annual_income_k <= $8,000.00
               and not (files_declaration_k and declaration_income_k > $1,800.00)
importe_k    = 0 si no elegible_k
               197 × coeficiente ÷ taxpayers_sharing_deduction_k     ← decimal exacto, sin redondear
resultado    = 0 si no general_income_limit_met
               max($0, Σ_k importe_k)                                 ← un solo redondeo, al final
```

Las tres decisiones que este fichero discrimina y que no son obvias:

1. **El reparto entre declarantes no redondea por ascendiente.** El importe se arrastra en `decimal` y se
   convierte a `money` una sola vez sobre la suma (ADR 003 §3.d.1 y los `rounding_notes` del backlog:
   «se arrastra en `decimal` y se redondea una sola vez por sumando»). El caso que lo separa es
   `H_Two_Ascendants_Sharing_Three_Single_Rounding`: 197 ÷ 3 exacto = 65,6666…; dos ascendientes dan
   131,3333… → **131,33**, mientras que redondear cada sumando daría 65,67 + 65,67 = 131,34.
2. **El coeficiente del 4.Cinco multiplica el importe, no el resultado ya redondeado** (ADR 005 §12). Los
   casos que lo fijan son `G_Coefficient_One_Thousandth` (197 × 0,001 = 0,197 → 0,20) y
   `H_Coefficient_Near_One` (197 × 0,9989 = 196,7833 → 196,78).
3. **La edad se juzga a la fecha de devengo y con el aniversario recortado al fin de mes** (ADR 001,
   `Fiscal_types.CompletedAge`): quien nace el 29 de febrero cumple el 28 de febrero en los años no
   bisiestos. Lo fijan `H_Leap_Day_Birth_74_Years` y la pareja `H_Eve_Of_75th_Birthday` /
   `H_75th_Birthday_On_Accrual`.

## 3. Cuentas a mano

### 3.1 Importe fijo y coeficiente del art. 4.Cinco.1

El módulo recibe el coeficiente ya resuelto por W2-CV-03, pero el valor se deduce de la fórmula del
4.Cinco.1 para poder comprobarlo: `coeficiente = 1 − (base − 27.000) ÷ 3.000`, en tributación individual.

| Base liquidable general + ahorro | Coeficiente exacto | Cuenta | `money` |
| ---: | ---: | :--- | ---: |
| 27.000,00 | 1 − 0 ÷ 3.000 = 1,0000 | 197 × 1 = 197,0000 | $197.00 |
| 27.003,30 | 1 − 3,30 ÷ 3.000 = 0,9989 | 197 × 0,9989 = 196,7833 | $196.78 |
| 28.500,00 | 1 − 1.500 ÷ 3.000 = 0,5000 | 197 × 0,5 = 98,5000 | $98.50 |
| 29.000,10 | 1 − 2.000,10 ÷ 3.000 = 0,3333 | 197 × 0,3333 = 65,6601 | $65.66 |
| 29.997,00 | 1 − 2.997 ÷ 3.000 = 0,0010 | 197 × 0,001 = 0,1970 | $0.20 |
| 30.000,00 | 1 − 3.000 ÷ 3.000 = 0,0000 | 197 × 0 = 0 | $0.00 |
| 30.000,01 | límite del 4.Cuatro incumplido | — | $0.00 |

La fila de 0,001 es la que hace visible el redondeo alejándose de cero: 0,197 → **0,20** (ADR 003 §3.e).
La fila de 0,3333 (29.000,10) da 65,6601 → **65,66**, que no es una mitad exacta: sirve para fijar que el
producto se hace sobre 197 en un solo paso y no sobre un importe ya redondeado.

### 3.2 Reparto entre declarantes — letra h), regla 1.ª

`importe = 197 × coeficiente ÷ declarantes`, arrastrado en `decimal`:

| Coeficiente | Declarantes | Cociente exacto | `money` |
| ---: | ---: | ---: | ---: |
| 1,0000 | 1 | 197,000000 | $197.00 |
| 1,0000 | 2 | 98,500000 | $98.50 |
| 1,0000 | 7 | 28,142857… | $28.14 |
| 0,5000 | 1 | 98,500000 | $98.50 |
| 0,5000 | 2 | 49,250000 | $49.25 |
| 0,9989 | 1 | 196,783300 | $196.78 |
| 0,0000 | 1 | 0,000000 | $0.00 |
| 1,0000 | 3 (dos ascendientes) | 2 × 65,666666… = 131,333333… | **$131.33** |

### 3.3 Combinaciones de la lista — suma con un solo redondeo

| Caso | Ascendientes | Suma exacta en `decimal` | `money` |
| :--- | :--- | ---: | ---: |
| `H_Two_Ascendants_Both_Qualify` | 2 elegibles × 197 | 394,000000 | $394.00 |
| `H_Two_Ascendants_One_Qualifies` | 1 elegible × 197 | 197,000000 | $197.00 |
| `H_Two_Ascendants_Sharing_Three_Single_Rounding` | 2 elegibles, 3 declarantes cada uno | 65,666666 + 65,666666 = 131,333333 | $131.33 |
| `H_Empty_List` | ninguno | 0 (suma vacía) | $0.00 |

### 3.4 Edades a la fecha de devengo (`accrual_date` = 31-12-2026 salvo donde se indica)

`completed_age = 2026 − año de nacimiento − (0 si el devengo ya alcanzó el aniversario de 2026; 1 si no)`,
con el día del aniversario recortado a la longitud del mes.

| `ascendant_birth_date` | `accrual_date` | Aniversario 2026 | Edad | Caso |
| :--- | :--- | :--- | ---: | :--- |
| `\|1950-06-15\|` | `\|2026-12-31\|` | 15-06 | 76 | `H_Singleton_76_Years`, `H_Age_Route_With_33_To_65_Disability` |
| `\|1951-12-31\|` | `\|2026-12-31\|` | 31-12 (el mismo día) | 75 | `H_75th_Birthday_On_Accrual_Date` |
| `\|1951-02-28\|` | `\|2026-02-27\|` | 28-02 (aún no) | 74 | `H_Eve_Of_75th_Birthday` |
| `\|1951-02-28\|` | `\|2026-02-28\|` | 28-02 (el mismo día) | 75 | `H_75th_Birthday_On_Accrual` |
| `\|1952-01-01\|` | `\|2026-12-31\|` | 01-01 (ya pasó) | 74 | `H_74_Years_No_Disability`, `H_74_Years_With_65_Percent` |
| `\|1952-02-29\|` | `\|2026-12-31\|` | 28-02 (recortado: 2026 no es bisiesto) | 74 | `H_Leap_Day_Birth_74_Years` |
| `\|1961-12-31\|` | `\|2026-12-31\|` | 31-12 (el mismo día) | 65 | `H_65_Exact_With_65_Percent` |
| `\|1962-01-01\|` | `\|2026-12-31\|` | 01-01 (ya pasó) | 64 | `H_64_Years_With_65_Percent` |
| `\|1960-06-15\|` | `\|2026-12-31\|` | 15-06 | 66 | `H_66_Years_With_65_Percent` |

La pareja `\|1951-02-28\|` con devengo el 27 y el 28 de febrero de 2026 es la frontera del umbral de 75
años en el día: el mismo contribuyente no deduce el 27 y sí el 28. El 29 de febrero de 1952 cae en 2026 en
el 28 de febrero (recorte al fin de mes), así que a 31-12-2026 tiene 74 años cumplidos y no 75.

## 4. Clases de entrada declaradas

### 4.1 `negative_money`

La letra g) no tiene ninguna entrada de tipo `money`; la letra h) tiene dos: `non_exempt_annual_income` y
`declaration_income`. Se prueban los dos signos negativos construibles desde el contrato:

| Caso | Entrada negativa | Lectura | Esperado |
| :--- | :--- | :--- | ---: |
| `H_Negative_Annual_Income` | `non_exempt_annual_income = -$500.00` | «no tengan rentas anuales [...] superiores a 8.000 euros»: una renta negativa no supera 8.000 | $197.00 |
| `H_Negative_Declaration_Income` | `declaration_income = -$100.00` con `files_declaration = true` | la regla 2.ª excluye con rentas «superiores a 1.800 euros»; −100 no lo es | $197.00 |
| `G_Negative_Coefficient_Floor_At_Zero` | `deduction_amount_coefficient = -0.5` | 197 × (−0,5) = −98,50: la deducción en cuota no puede ser negativa (ADR 003 §4.1) | $0.00 |

### 4.2 `zero_divisor`

El único divisor del ticket (`zero_divisor_fields` del backlog) es `taxpayers_sharing_deduction`. La
convención que ya usan W2-CV-04 y W2-CV-08 para el reparto es que **un divisor nulo no reparte, no anula**:
el importe queda íntegro. La precondición `>= 1` está declarada en la `catala-metadata` congelada.

| Caso | Divisor | Lectura | Esperado |
| :--- | :--- | :--- | ---: |
| `H_Sharing_Zero_No_Prorate` | `taxpayers_sharing_deduction = 0` | el importe de ese ascendiente queda íntegro | $197.00 |
| `H_Sharing_One_No_Prorate` | `taxpayers_sharing_deduction = 1` | un solo declarante: 197 ÷ 1 | $197.00 |

### 4.3 `empty_and_singleton_list`

| Caso | Lista | Esperado |
| :--- | :--- | ---: |
| `H_Empty_List` | `[]` | $0.00 |
| `H_Singleton_76_Years` | un solo ascendiente elegible | $197.00 |

La lista vacía devuelve `$0,00` porque la letra h) da la deducción «por cada ascendiente»: sin ninguno no
hay importe que sumar, y el `$0` es la suma vacía, no un suelo.

### 4.4 `boundary_dates`

Aunque el ticket no declara esta clase, la interfaz recibe dos fechas y el cómputo de la edad es donde se
rompen los plazos, así que se cubre: `H_75th_Birthday_On_Accrual_Date` y `H_75th_Birthday_On_Accrual`
devengan el 31 de diciembre y el 28 de febrero (fin de mes), y `H_Leap_Day_Birth_74_Years` usa un
nacimiento el 29 de febrero de un año bisiesto.

## 5. Escala autonómica y cadena de excepciones

- **Escala autonómica: no aplica.** Ninguna de las dos letras contiene tipos de gravamen ni tramos de
  escala: 197 euros es un importe fijo de deducción que se resta de la cuota íntegra autonómica ya
  calculada (la escala es W2-CV-01/W2-CV-02). No hay columna «cuota íntegra» del cuadro del BOE que
  contrastar ni límite que asignar al tramo inferior (ADR 003 §1.2 no tiene objeto aquí). El papel de
  «tramos» lo hacen los dos escalones de la letra h) —75 años, y 65 años con grado del 65 %— y el importe
  único de 197 euros, y se prueban en sus tres puntos.
- **Cadena de excepciones que el texto hace prevalecer sobre la cuantía**, en el orden del precepto:
  1. **Prestación exenta por la discapacidad** (g, párrafo 2.º: «En cualquier caso, no procederá»):
     prevalece sobre el importe. `G_Exempt_Benefit_Excludes`.
  2. **Límite de renta del 4.Cuatro con la minoración del 4.Cinco** (las dos letras): sin derecho por la
     base liquidable, el importe es $0 aunque se cumplan edad y grado.
     `G_Income_Limit_Not_Met`, `H_Income_Limit_Not_Met`.
  3. **Regla 2.ª de la letra h)** («No procederá [...] cuando los ascendientes [...] presenten declaración
     [...] con rentas superiores a 1.800 euros»): prevalece sobre el importe de 197 aunque el ascendiente
     tenga 76 años y rentas por debajo de 8.000. `H_Declaration_Over_1800_Excludes`.
  4. **Regla 3.ª de la letra h)** (convivencia al menos la mitad del período): prevalece sobre la edad.
     `H_No_Cohabitation`.
- **Lo que este fichero no puede probar:** el grado de parentesco (consanguinidad, afinidad o adopción) y
  la línea directa, que la letra h) exige y la estructura congelada no recoge; el carácter «intelectual o
  mental» y «permanente» del grado del 33 % al 65 %; y la regla 1.ª, párrafo segundo (preferencia del grado
  más cercano), que necesita el grado de cada declarante. Se documentan en el cierre JSON (§9), no se
  prueban aquí.

## 6. Fronteras cubiertas

| Umbral del backlog | Lectura | inferior (`u−1` / `u−0,01`) | valor exacto (`u`) | superior (`u+1` / `u+0,01`) |
| :--- | :--- | :--- | :--- | :--- |
| **65 años** (g) | `age_at_accrual >= 65` | 64 → $0.00 | 65 → $197.00 | 66 → $197.00 |
| **33 %** (g) | `disability_level ≠ None` | `None` → $0.00 | `Between33And65` → $197.00 | `AtLeast65` → $197.00 |
| **65 años** (h) | `edad >= 65` con grado del 65 % | 64 → $0.00 | 65 → $197.00 | 66 → $197.00 |
| **65 %** (h) | `disability_level = AtLeast65` | `None` con 76 años → deduce por edad; `Between33And65` con 74 años → no representable (§9) | `AtLeast65` con 65 años → $197.00 | `AtLeast65` con 74 años → $197.00 |
| **75 años** (h) | `edad >= 75` sin mirar el grado | 74 → $0.00 | 75 → $197.00 | 76 → $197.00 |
| **$8,000.00** (h) | `non_exempt_annual_income <= $8,000.00` | $7,999.99 → $197.00 | $8,000.00 → $197.00 | $8,000.01 → $0.00 |
| **$1,800.00** (h) | excluye con `declaration_income > $1,800.00` | $1,799.99 → $197.00 | $1,800.00 → $197.00 | $1,800.01 → $0.00 |
| Coeficiente 1 (4.Cinco.1) | base 27.000,00 | base 27.003,30 → 0,9989 → $196.78 | 1,0000 → $197.00 | — |
| Coeficiente 0 (4.Cinco.1) | base 30.000,00 | 0,0010 → $0.20 | 0,0000 → $0.00 | límite del 4.Cuatro incumplido → $0.00 |

Los umbrales de importe del 4.Cinco no son puntos de la deducción sino del coeficiente: el `scope` los
recibe ya resueltos y este fichero comprueba el producto con el coeficiente deducido de la fórmula del
precepto (§3.1), no el cálculo del coeficiente, que es de W2-CV-03.

## 7. Escenarios — `ValenciaDisabledTaxpayerDeduction` (art. 4.Uno.g)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Age_65_Exact_With_33_Percent:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Age_65_Exact_With_33_Percent:
  # «edad igual o superior a 65 años» y «grado [...] igual o superior al 33 %»: los dos umbrales en su
  # valor exacto (65 años cumplidos y grado 33-65 %), base 27.000,00 (coeficiente 1) y sin prestación
  # exenta. 197 × 1,0000 = 197,00.
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Age_64_Below_Threshold:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Age_64_Below_Threshold:
  # u−1 del umbral de 65 años: con 64 años cumplidos no se llega a «igual o superior a 65», aunque el
  # grado sea el máximo. Dato a la fecha de devengo (párrafo 3.º).
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 64
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Age_66_Above_Threshold:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Age_66_Above_Threshold:
  # u+1 del umbral de 65 años: 66 años siguen dentro de «igual o superior a 65». 197 × 1,0000 = 197,00.
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 66
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Disability_Below_33_Percent:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Disability_Below_33_Percent:
  # u−1 del umbral del 33 %: sin grado reconocido (`None`) no hay «contribuyente con discapacidad» a
  # efectos de la letra g), aunque tenga 66 años y cumpla el límite de renta.
  definition result.disability_level equals None
  definition result.age_at_accrual equals 66
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Disability_At_Least_65_Percent:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Disability_At_Least_65_Percent:
  # Lado alto del umbral del 33 %: con grado igual o superior al 65 % la letra g) exige lo mismo que con
  # el grado intermedio (el 65 % es umbral de la letra h), no de la g)). 197 × 1,0000 = 197,00.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Exempt_Benefit_Excludes:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Exempt_Benefit_Excludes:
  # g), párrafo 2.º: «En cualquier caso, no procederá esta deducción si [...] percibe algún tipo de
  # prestación [...] exenta». Prevalece sobre la edad y el grado, que se dejan cumplidos.
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 70
  definition result.receives_exempt_disability_benefit equals true
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Income_Limit_Not_Met:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Income_Limit_Not_Met:
  # Remisión al 4.Cuatro (base liquidable 30.000,01 en individual): el booleano llega resuelto por
  # W2-CV-03 en `false` y la deducción es $0 aunque la edad y el grado se cumplan.
  definition result.disability_level equals AtLeast65
  definition result.age_at_accrual equals 66
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.disabled_taxpayer_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Coefficient_Half:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Coefficient_Half:
  # 4.Cinco.1 con base 28.500,00: coeficiente 1 − 1.500/3.000 = 0,5. El coeficiente multiplica el
  # importe de cuantía fija (ADR 005 §12): 197 × 0,5 = 98,50.
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.disabled_taxpayer_deduction = $98.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Coefficient_Near_One:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Coefficient_Near_One:
  # 4.Cinco.1 con base 27.003,30: coeficiente 1 − 3,30/3.000 = 0,9989.
  # 197 × 0,9989 = 196,7833 → 196,78 (un solo redondeo).
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.9989
  assertion result.disabled_taxpayer_deduction = $196.78
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Coefficient_One_Third:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Coefficient_One_Third:
  # 4.Cinco.1 con base 29.000,10: coeficiente 1 − 2.000,10/3.000 = 0,3333.
  # 197 × 0,3333 = 65,6601 → 65,66.
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.3333
  assertion result.disabled_taxpayer_deduction = $65.66
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Coefficient_One_Thousandth:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Coefficient_One_Thousandth:
  # 4.Cinco.1 con base 29.997,00: coeficiente 1 − 2.997/3.000 = 0,001.
  # 197 × 0,001 = 0,197 → 0,20 (se redondea alejándose de cero, ADR 003 §3.e).
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.001
  assertion result.disabled_taxpayer_deduction = $0.20
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Coefficient_Zero:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Coefficient_Zero:
  # 4.Cinco.1 con base 30.000,00: coeficiente 1 − 3.000/3.000 = 0. El límite del 4.Cuatro se cumple
  # («no podrá ser superior a 30.000 euros») pero el porcentaje anula el importe: 197 × 0 = 0,00.
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.disabled_taxpayer_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_G_Negative_Coefficient_Floor_At_Zero:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaDisabledTaxpayerDeduction
scope Test_Oracle_Valencia_W2CV07_G_Negative_Coefficient_Floor_At_Zero:
  # Entrada fuera de dominio (un coeficiente negativo no existe en el 4.Cinco.1): 197 × (−0,5) =
  # −98,50. La deducción en cuota no puede ser negativa, así que la salida se acota en $0 (ADR 003 §4.1).
  definition result.disability_level equals Between33And65
  definition result.age_at_accrual equals 65
  definition result.receives_exempt_disability_benefit equals false
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals -0.5
  assertion result.disabled_taxpayer_deduction = $0.00
```

## 8. Escenarios — `ValenciaAscendantsDeduction` (art. 4.Uno.h)

El ascendiente base de los casos es un ascendiente en línea directa, conviviente al menos la mitad del
período, sin rentas no exentas, sin declaración y con un solo declarante con derecho; solo cambia la
columna que prueba cada caso. El devengo es el 31-12-2026 salvo donde el caso diga otra cosa.

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Singleton_76_Years:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Singleton_76_Years:
  # Lista de un solo ascendiente. «ascendientes mayores de 75 años»: nacido el 15-06-1950, 76 años
  # cumplidos a 31-12-2026 (el aniversario de 2026 ya pasó), sin grado reconocido — la edad sola basta.
  # 197 × 1,0000 ÷ 1 = 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Empty_List:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Empty_List:
  # Lista vacía: «197 euros por cada ascendiente» sin ascendientes no da importe. La suma vacía es 0,00.
  definition result.ascendants equals
      []
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_75th_Birthday_On_Accrual_Date:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_75th_Birthday_On_Accrual_Date:
  # Umbral de 75 años en su valor exacto y en el día: nacido el 31-12-1951, cumple 75 el mismo día del
  # devengo (31-12-2026) → 2026 − 1951 = 75. «mayores de 75 años» = edad >= 75 (ADR 002): deduce.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_74_Years_No_Disability:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_74_Years_No_Disability:
  # u−1 del umbral de 75 años: nacido el 01-01-1952, 74 años a 31-12-2026 (el aniversario ya pasó). Sin
  # grado reconocido no llega a la segunda rama de la letra h) → $0,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Eve_Of_75th_Birthday:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Eve_Of_75th_Birthday:
  # Frontera del umbral en el día, lado negativo: nacido el 28-02-1951 y devengo el 27-02-2026. El
  # aniversario de 2026 (28-02) todavía no ha llegado → 2026 − 1951 − 1 = 74 años → $0,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1951-02-28| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-02-27|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_75th_Birthday_On_Accrual:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_75th_Birthday_On_Accrual:
  # El mismo contribuyente del caso anterior con el devengo un día después: 28-02-2026, fin de mes y día
  # del aniversario → 2026 − 1951 = 75 años → deduce 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1951-02-28| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-02-28|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_65_Exact_With_65_Percent:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_65_Exact_With_65_Percent:
  # Segunda rama de la letra h) en sus dos umbrales exactos: nacido el 31-12-1961 (65 años justo el día
  # del devengo) y grado igual o superior al 65 % → 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1961-12-31| -- disability_level: AtLeast65 -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_64_Years_With_65_Percent:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_64_Years_With_65_Percent:
  # u−1 de los 65 años: nacido el 01-01-1962 → 64 años a 31-12-2026. Con grado del 65 % pero sin llegar
  # a los 65 ni a los 75 años, no cumple ninguna de las dos ramas → $0,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1962-01-01| -- disability_level: AtLeast65 -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_66_Years_With_65_Percent:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_66_Years_With_65_Percent:
  # u+1 de los 65 años: nacido el 15-06-1960 → 66 años a 31-12-2026, con grado del 65 % → 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1960-06-15| -- disability_level: AtLeast65 -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_74_Years_With_65_Percent:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_74_Years_With_65_Percent:
  # 74 años (u−1 de 75) con grado del 65 %: no llega al umbral de edad de la primera rama pero sí al de
  # la segunda («mayores de 65 años que tengan un grado [...] igual o superior al 65 %») → 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1952-01-01| -- disability_level: AtLeast65 -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Age_Route_With_33_To_65_Disability:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Age_Route_With_33_To_65_Disability:
  # 76 años con grado del 33-65 %: la primera rama («mayores de 75 años») no mira el grado, así que la
  # deducción no depende de la duda del grado del 33 % al 65 % (§9) → 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: Between33And65 -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Leap_Day_Birth_74_Years:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Leap_Day_Birth_74_Years:
  # Nacido el 29-02-1952 (año bisiesto). En 2026, año no bisiesto, el aniversario se recorta al 28-02
  # (ADR 001 y CompletedAge), así que a 31-12-2026 tiene 74 años cumplidos y no 75. Deduce por la segunda
  # rama, con grado del 65 % → 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1952-02-29| -- disability_level: AtLeast65 -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Income_7999_99:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Income_7999_99:
  # u−0,01 del umbral de 8.000: rentas anuales no exentas de 7.999,99 no son «superiores a 8.000 euros»
  # → deduce 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $7,999.99 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Income_8000_Exact:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Income_8000_Exact:
  # u del umbral de 8.000: «no tengan rentas anuales [...] superiores a 8.000 euros»; 8.000,00 exactos
  # no son superiores → deduce 197,00 (ADR 003 §1.1, fila «no supere / no exceda»).
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $8,000.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Income_8000_01:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Income_8000_01:
  # u+0,01 del umbral de 8.000: 8.000,01 ya es «superior a 8.000 euros» → el ascendiente no da derecho
  # a la deducción aunque tenga 76 años → $0,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $8,000.01 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Negative_Annual_Income:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Negative_Annual_Income:
  # Clase `negative_money`: rentas anuales no exentas negativas (−500,00). No son «superiores a 8.000
  # euros», así que el ascendiente de 76 años deduce 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: -$500.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Declaration_1799_99:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Declaration_1799_99:
  # Regla 2.ª, u−0,01 del umbral de 1.800: el ascendiente presenta declaración con rentas de 1.799,99,
  # que no son «superiores a 1.800 euros» → deduce 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: true -- declaration_income: $1,799.99 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Declaration_1800_Exact:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Declaration_1800_Exact:
  # Regla 2.ª, u del umbral de 1.800: «rentas superiores a 1.800 euros»; 1.800,00 exactos no son
  # superiores → deduce 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: true -- declaration_income: $1,800.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Declaration_Over_1800_Excludes:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Declaration_Over_1800_Excludes:
  # Regla 2.ª, u+0,01 del umbral de 1.800: 1.800,01 es «superior a 1.800 euros» y la deducción «no
  # procederá» aunque el ascendiente tenga 76 años y rentas no exentas por debajo de 8.000 → $0,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: true -- declaration_income: $1,800.01 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Declaration_Income_Without_Filing:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Declaration_Income_Without_Filing:
  # La regla 2.ª exige que el ascendiente «presente declaración»: con `files_declaration = false`, unas
  # rentas de 5.000,00 no excluyen nada y el ascendiente de 76 años deduce 197,00 (el umbral que se
  # aplica es el de 8.000 de rentas anuales, que sí cumple).
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $5,000.00 -- files_declaration: false -- declaration_income: $5,000.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Negative_Declaration_Income:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Negative_Declaration_Income:
  # Clase `negative_money` en el segundo importe: el ascendiente presenta declaración con rentas de
  # −100,00, que no son «superiores a 1.800 euros» → deduce 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: true -- declaration_income: -$100.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_No_Cohabitation:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_No_Cohabitation:
  # Regla 3.ª: «será necesario que los ascendientes convivan con el contribuyente, al menos, la mitad
  # del período impositivo». Sin convivencia no hay deducción aunque el ascendiente tenga 76 años.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Sharing_One_No_Prorate:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Sharing_One_No_Prorate:
  # Regla 1.ª con un solo declarante con derecho: 197 × 1,0000 ÷ 1 = 197,00 (el reparto no cambia nada).
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Sharing_Two:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Sharing_Two:
  # Regla 1.ª: «su importe se prorrateará entre ellos por partes iguales». Dos declarantes con derecho
  # sobre el mismo ascendiente: 197 × 1,0000 ÷ 2 = 98,50.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 2 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $98.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Sharing_Seven:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Sharing_Seven:
  # Reparto entre siete declarantes: 197 ÷ 7 = 28,142857… → 28,14 (un solo redondeo).
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 7 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $28.14
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Sharing_Zero_No_Prorate:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Sharing_Zero_No_Prorate:
  # Clase `zero_divisor`: la precondición de la `catala-metadata` congelada es `>= 1`; con 0 el reparto
  # no procede y el importe queda íntegro (convención de W2-CV-04 y W2-CV-08: un divisor nulo no
  # reparte, no anula) → 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 0 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Half:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Half:
  # 4.Cinco.1 con base 28.500,00: coeficiente 0,5. 197 × 0,5 ÷ 1 = 98,50.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.ascendants_deduction = $98.50
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Near_One:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Near_One:
  # 4.Cinco.1 con base 27.003,30: coeficiente 0,9989. 197 × 0,9989 = 196,7833 → 196,78.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.9989
  assertion result.ascendants_deduction = $196.78
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Zero:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Zero:
  # 4.Cinco.1 con base 30.000,00: coeficiente 0. El límite del 4.Cuatro se cumple, pero el porcentaje
  # anula el importe: 197 × 0 = 0,00, aunque el ascendiente tenga 76 años.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Income_Limit_Not_Met:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Income_Limit_Not_Met:
  # Remisión al 4.Cuatro (base liquidable 30.000,01 en individual): el booleano llega resuelto en `false`
  # y no hay deducción aunque el ascendiente sea elegible → $0,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals false
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Two_Ascendants_Both_Qualify:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Two_Ascendants_Both_Qualify:
  # «197 euros por cada ascendiente»: dos ascendientes elegibles (76 y 75 años) sin reparto.
  # 197 + 197 = 394,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 };
       Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1951-12-31| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $394.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Two_Ascendants_One_Qualifies:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Two_Ascendants_One_Qualifies:
  # El segundo ascendiente (74 años, sin grado) no cumple ninguna rama: su sumando es 0,00 y la
  # deducción es solo la del primero: 197 + 0 = 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 };
       Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1952-01-01| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Two_Ascendants_Sharing_Three_Single_Rounding:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Two_Ascendants_Sharing_Three_Single_Rounding:
  # Dos ascendientes de 76 años, cada uno con tres declarantes con derecho:
  # 197 ÷ 3 = 65,666666…; 65,666666… + 65,666666… = 131,333333… → 131,33.
  # Redondear cada sumando daría 65,67 + 65,67 = 131,34: la cadena es en `decimal` y el redondeo es
  # único al final (ADR 003 §3.d.1 y `rounding_notes` del backlog).
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 3 };
       Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 3 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $131.33
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Half_And_Sharing_Two:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Coefficient_Half_And_Sharing_Two:
  # Coeficiente y reparto en la misma cadena: 197 × 0,5 ÷ 2 = 49,25 (exacto, sin redondeo intermedio).
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1950-06-15| -- disability_level: None -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 2 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 0.5
  assertion result.ascendants_deduction = $49.25
```


### Integrador — ADR 005 §19 (discapacidad intelectual o mental permanente)

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Integrador_66_Years_33_To_65_Intellectual:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Integrador_66_Years_33_To_65_Intellectual:
  # ADR 005 §19, caso de control: 66 años (nacido el 15-06-1960), grado del 33 al 65 % intelectual
  # o mental permanente: «o un grado de discapacidad intelectual o mental ... igual o superior al
  # 33 %» → 197 × 1 ÷ 1 = 197,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1960-06-15| -- disability_level: Between33And65 -- permanent_intellectual_or_mental_disability: true -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $197.00
```

```catala
#[test]
declaration scope Test_Oracle_Valencia_W2CV07_H_Integrador_66_Years_33_To_65_Not_Intellectual:
  output result scope Valencia_disabled_and_ascendants_deductions.ValenciaAscendantsDeduction
scope Test_Oracle_Valencia_W2CV07_H_Integrador_66_Years_33_To_65_Not_Intellectual:
  # ADR 005 §19, caso de control: el mismo ascendiente con un grado del 33 al 65 % que no es
  # intelectual o mental permanente: de 65 a 74 años exige el 65 % → 0,00.
  definition result.ascendants equals
      [Valencia_disabled_and_ascendants_deductions.ValenciaAscendantWithDeduction { -- ascendant_birth_date: |1960-06-15| -- disability_level: Between33And65 -- permanent_intellectual_or_mental_disability: false -- non_exempt_annual_income: $0.00 -- files_declaration: false -- declaration_income: $0.00 -- cohabited_at_least_half_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.accrual_date equals |2026-12-31|
  definition result.general_income_limit_met equals true
  definition result.deduction_amount_coefficient equals 1.0
  assertion result.ascendants_deduction = $0.00
```

## 9. Lo que este fichero no prueba (y pasa al cierre JSON)

1. **La rama del grado intelectual o mental permanente del 33 %** (h, párrafo 1.º): la interfaz congelada
   solo recibe `disability_level` con `None` / `Between33And65` / `AtLeast65`, que no distingue el grado
   intelectual o mental ni su permanencia. Un ascendiente de 66 años con un 40 % intelectual permanente da
   derecho a 197 euros según el texto y el `scope` no tiene con qué saberlo. No se escribe ningún caso de
   ese lado porque el valor esperado no es deducible con la interfaz actual; se registra como duda abierta
   de severidad alta en el cierre del ticket.
2. **La regla 1.ª, párrafo segundo** (preferencia del grado más cercano cuando los declarantes tienen
   distinto parentesco): necesita el grado de cada declarante, que no está en la estructura. La lectura
   adoptada es que el llamador resuelve el parentesco y pasa ya contados los declarantes con derecho
   (ADR 003 §4.4), que es lo que prueba `taxpayers_sharing_deduction`.
3. **El grado de parentesco y la línea directa** y las condiciones de hecho de la letra g) que la
   `catala-metadata` no recoge (que la prestación esté exenta por el art. 7 LIRPF) no tienen entrada: se
   dan por resueltas en el llamador.
4. **`non_exempt_annual_income` no distingue rentas exentas**: el texto dice «excluidas las exentas» y el
   dato llega ya neto de exentas; el `scope` no recalcula la exención.
