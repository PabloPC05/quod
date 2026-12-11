> Using Aragon_childcare_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-AR-11 Deducción por gastos de guardería de hijos menores de 3 años

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md` §2,
fila 4, y §5.2). Ningún valor esperado sale de una ejecución del módulo: el cruce mecánico lo corre
`scripts/cross_check_wave2.py`, que solo devuelve recuentos y se anota en el cierre JSON del ticket. Si
un caso falla, el hallazgo es que la implementación (o la especificación congelada) no reproduce el
BOE, y se escala sin tocar la cifra del caso.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), **artículo 110-17** (líneas 480-495) y **artículo 160-2,
apartado 7** (líneas 1833-1876). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/aragon.json`, huella
`eb13deb91accaee243a242bc4c8bd3b73f06b4f591992f4baccaf93e426e8148`.

La puerta de este fichero es `clerk typecheck` sobre esa `catala-metadata`: el ticket corre en paralelo
al Coder sobre un esqueleto sin lógica, así que `clerk test` fallaría por construcción y no es criterio
de entrega. El cruce de estos escenarios contra la implementación lo hace la auditoría *streaming* al
juntar las dos ramas.

## 0. Texto de partida (cita literal)

**Art. 110-17, apartado 1:** «Los contribuyentes podrán deducir el 15 por 100 de las cantidades
satisfechas en el periodo impositivo por los gastos de custodia de hijos menores de 3 años en
guarderías o centros de educación infantil, con un máximo de 250 euros por cada hijo inscrito en dichas
guarderías o centros. Serán requisitos para la práctica de esta deducción los siguientes:»

**Art. 110-17, apartado 1.a):** «Para la aplicación de la presente deducción solo se tendrán en cuenta
aquellos descendientes que den derecho a la aplicación del mínimo por descendientes en el artículo 58 de
la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de
modificación parcial de otras leyes reguladoras de impuestos.»

**Art. 110-17, apartado 1.b):** «Que la suma de la base liquidable general y de la base liquidable del
ahorro sea inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 euros en
declaraciones conjuntas, siempre que la base imponible del ahorro, sea cual sea la modalidad de
declaración, no supere 4.000 euros.»

**Art. 110-17, apartado 2:** «Cuando los hijos que den derecho a la deducción convivan con más de un
contribuyente, el importe de la deducción se prorrateará por partes iguales.»

**Art. 110-17, apartado 3:** «El límite de la misma, en el período impositivo en el que el niño cumpla
los 3 años de edad, será de 125 euros.»

**Art. 110-17, apartado 4:** «A los efectos de aplicación de esta deducción, se entenderá como guardería
o centro de educación infantil todo centro autorizado por el Departamento competente en materia de
Educación que tenga por objeto la custodia de niños menores de 3 años.»

**Art. 160-2, apartado 7:** «Deducción de la cuota íntegra autonómica del impuesto por gastos de
guardería de hijos menores de 3 años. Los límites establecidos en el artículo 110-17 de este texto
refundido se incrementarán un 20 por 100 cuando resulte aplicable el régimen de fiscalidad
diferenciada.»

**Art. 160-2, apartado 9:** «Las medidas contenidas en este artículo serán de aplicación desde el 1 de
enero de 2023.»

## 1. Contrato congelado: qué entrada sostiene cada precepto

| Precepto | Magnitud del texto | Entrada del `scope` | Lectura adoptada |
| :--- | :--- | :--- | :--- |
| 110-17.1 | «las cantidades satisfechas en el periodo impositivo por los gastos de custodia» | `descendants[].custody_expense` | importe satisfecho por **este declarante** por cada hijo, en `money` |
| 110-17.1 | «el 15 por 100 de las cantidades satisfechas» | — (tipo fijo) | `0.15` sobre el importe de cada hijo |
| 110-17.1 | «con un máximo de 250 euros por cada hijo inscrito» | — (importe fijo) | tope de `$250.00` **por hijo** |
| 110-17.3 | «el límite […] será de 125 euros» | `descendants[].child_turns_three_in_period` | sustituye el tope por `$125.00` en ese hijo |
| 160-2.7 | «Los límites […] se incrementarán un 20 por 100» | `differentiated_taxation_regime` | `× 1.2` sobre los **límites**: 250 → 300 y 125 → 150 |
| 110-17.1.b) | «la suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 35.000 euros en declaraciones individuales, e inferior a 50.000 en conjuntas» | `general_taxable_base`, `savings_taxable_base`, `filing_mode` | `<` estricto sobre la suma de las dos **liquidables** |
| 110-17.1.b) | «la base imponible del ahorro […] no supere 4.000 euros» | `savings_tax_base` | `<=` sobre la **imponible** del ahorro, en las dos modalidades |
| 110-17.2 | «el importe de la deducción se prorrateará por partes iguales» | `descendants[].taxpayers_sharing_deduction` | divide el **importe ya topado**; precondición `>= 1` |

Los requisitos de hecho que el texto no convierte en campo —la inscripción en guardería o centro de
educación infantil, la autorización del centro (110-17.4), el vínculo del hijo y el mínimo por
descendientes del art. 58 LIRPF (110-17.1.a), y el reparto del gasto en el consorcio conyugal
aragonés— son contrato del llamador y no se prueban aquí (ADR 003 §4.2): llegan ya resueltos en
`descendants` y en `custody_expense`.

## 2. Fórmulas que se contrastan, con el cálculo a la vista

Escritas como las describe el texto, sin mirar la implementación:

```
# AragonChildcareDeduction (art. 110-17 + art. 160-2.7)

límite_hijo(k)      = (125,00 si child_turns_three_in_period(k) ; 250,00 si no)
                      × (1,2 si differentiated_taxation_regime ; 1,0 si no)
importe_hijo(k)     = min( 15 % × custody_expense(k) ; límite_hijo(k) )     ← todo en decimal
sumando(k)          = importe_hijo(k) ÷ max(taxpayers_sharing_deduction(k), 1)
resultado           = 0 si no se cumple el 110-17.1.b)
                      Σ_k max(sumando(k), 0) recortada a 0               ← un solo redondeo a céntimos
```

Las cinco decisiones que este fichero discrimina y que no son obvias al leer el precepto:

1. **El tope es por hijo, no por declaración** («con un máximo de 250 euros por cada hijo inscrito»).
   Dos hijos con 2.000,00 de gasto cada uno deducen `$500.00`, no 250,00 (caso
   `Two_Children_Sum_Of_Caps`).
2. **El tope es el límite entero del hijo y después se reparte** («el importe de la deducción se
   prorrateará por partes iguales»). Con 2.000,00 de gasto y dos contribuyentes, el sumando es
   250,00 ÷ 2 = `$125.00`: repartir el gasto antes de topar daría 150,00 (caso
   `Sharing_Two_Cap_Binding`).
3. **El 20 % del art. 160-2.7 sube los límites, no el porcentaje** («los límites […] se
   incrementarán»). Con 1.000,00 de gasto y régimen diferenciado se sigue deduciendo `$150.00`; con
   2.000,00 el tope es `$300.00` y sin régimen `$250.00` (casos `Differentiated_Rate_Unchanged` y
   `Differentiated_Cap_300_At_Crossing`).
4. **El 110-17.3 rebaja el tope del hijo que cumple 3 años en el período, no lo suma al de 250**
   («el límite de la misma […] será de 125 euros»), y lo rebaja **solo en ese hijo**: el caso
   `Mixed_Turns_Three_Per_Child` (125,00 + 150,00 = `$275.00`) fija la lectura per-hijo.
5. **Un solo redondeo por resultado legal** (ADR 003 §3.d.1): la cadena se compone en `decimal` y se
   convierte a `money` una vez. Dos hijos con tope 250,00 repartido entre tres contribuyentes suman
   2 × 83,3333… = 166,6666… → `$166.67` y no los 166,66 de redondear cada sumando; tres hijos con el
   mismo tope repartido entre siete suman 3 × 35,714285… = 107,14285… → `$107.14` y no 107,13.

## 3. Fronteras de los umbrales del ticket

Umbrales declarados en el backlog: **`$35,000.00`**, **`$50,000.00`**, **`$4,000.00`** y **3 años**.
El texto usa «inferior a» en los dos primeros —`<` estricto, ADR 003 §1.1— y «no supere» en el tercero
—`<=`—, y esa asimetría es la que fijan los tres puntos de cada frontera:

| Umbral | `u − 0.01` | `u` | `u + 0.01` | Precepto y lectura |
| :--- | :--- | :--- | :--- | :--- |
| `$35,000.00` (individual) | 34.999,99 → deducción | 35.000,00 → **no** deducción | 35.000,01 → no deducción | 110-17.1.b), «sea inferior a» |
| `$50,000.00` (conjunta) | 49.999,99 → deducción | 50.000,00 → **no** deducción | 50.000,01 → no deducción | 110-17.1.b), «e inferior a» |
| `$4,000.00` (imponible del ahorro) | 3.999,99 → deducción | 4.000,00 → **deducción** | 4.000,01 → no deducción | 110-17.1.b), «no supere» |

Los topes fijos se prueban además en su punto de cruce sobre el eje del gasto, porque el tope no es una
entrada sino el resultado de un mínimo: `15 % × E = 250,00` en `E = 1.666,66…` (el primer céntimo de
gasto que alcanza el tope es `$1,666.67`), `15 % × E = 125,00` en `E = 833,33…` (`$833.34`), y
`15 % × E = 300,00` y `15 % × E = 150,00` en `E = $2,000.00` y `E = $1,000.00`, que son cruces exactos.

**3 años.** El contrato congelado no recibe la edad ni una fecha: recibe el booleano
`child_turns_three_in_period` que el llamador resuelve en los dos lados del umbral (falso para el hijo
que todavía no los cumple en el período, verdadero para el que los cumple dentro). Los dos valores se
prueban, y §5.M fija con qué fechas se decide, porque el eje del umbral es la fecha de cumpleaños y no
un importe.

## 4. Clases de entrada obligatorias (`edge_classes_strict: true`)

### 4.1 `negative_money`

Un gasto negativo no existe en el texto —«cantidades satisfechas»—, pero la regla de las deducciones en
cuota exige suelo `$0` en **cada sumando** por separado y en el total (ADR 003 §4.1). Se prueba con el
importe negativo literal `-$100.00` y `-$1,000.00`, solo y junto a un hijo positivo, para distinguir el
suelo por sumando (`$150.00`, no 135,00) del suelo global.

### 4.2 `zero_divisor`

El único divisor del cálculo es `taxpayers_sharing_deduction` (art. 110-17.2). La spec congelada le
impone la precondición «entero >= 1», así que un reparto entre cero contribuyentes no es un resultado
legal aseverable (ADR 003 §4.4): se prueba con la convención de `Integer.max of (n, 1)` —un divisor nulo
**no reparte, no anula**—, que es la que ya usan los tickets hermanos de la oleada, y queda como duda
del cierre JSON. Se añade además la evidencia de base a cero (`general_taxable_base = $0.00`), que en el
art. 110-17.1.b) es el mínimo de la suma de bases y no divide nada.

| Caso | Divisor | Lectura | Esperado |
| :--- | :--- | :--- | ---: |
| `Sharing_Zero_No_Prorate` | `taxpayers_sharing_deduction = 0`, gasto 1.000,00 | el importe queda íntegro | $150.00 |
| `Sharing_Zero_Cap_Binding` | `taxpayers_sharing_deduction = 0`, gasto 2.000,00 | el importe topado queda íntegro | $250.00 |
| `Zero_Bases_And_Expense` | `general_taxable_base = $0.00` | 0 es inferior a 35.000 | $150.00 |

### 4.3 `empty_and_singleton_list`

La lista del contrato es `descendants`. Se prueban los dos extremos: `[]` —sin hijos a los que el
llamador reconozca el mínimo por descendientes, la suma de la lista vacía es `$0.00`— y las listas de
un solo elemento, que son la mayoría de los escenarios de §5, más las de dos y tres elementos de §5.I
para el orden del tope y el redondeo único.

### 4.4 `boundary_dates`

El contrato congelado **no tiene entradas de tipo `date`**: el llamador entrega el booleano de los 3
años ya resuelto. La clase se acredita con las fechas que deciden ese booleano, anotadas en el bloque
`catala` del caso: el hijo nacido el **31 de julio** cumple los 3 años el **31 de julio** del período
(fin de mes, `|2026-07-31|`); el nacido el **29 de febrero** de un año bisiesto (`|2024-02-29|`) cumple
los 3 años el **28 de febrero** de un año no bisiesto, ya fuera del período (`|2027-02-28|`); y el
nacido el **1 de enero** los cumple el **1 de enero** del período.

## 5. Escenarios

Todas las entradas del `scope` se fijan en cada caso, aunque repitan el valor por defecto, para que el
escenario sea legible sin mirar el anterior. Los seis campos son `descendants`,
`general_taxable_base`, `savings_taxable_base`, `savings_tax_base`, `filing_mode` y
`differentiated_taxation_regime`.

### 5.A Frontera de `$35,000.00` en declaración individual (art. 110-17.1.b)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Individual_Just_Below_35k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Individual_Just_Below_35k:
  # Suma de liquidables 34.999,99 + 0,00 = 34.999,99 < 35.000,00 → cumple; imponible del ahorro
  # 0,00 <= 4.000,00. Deducción: 15 % × 1.000,00 = 150,00, tope 250,00 sin atar, un contribuyente.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $34,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Individual_At_35k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Individual_At_35k:
  # El umbral exacto: 35.000,00 no es «inferior a 35.000 euros» (ADR 003 §1.1), luego no hay derecho
  # y la deducción es 0,00 aunque el gasto sea de 1.000,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $35,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Individual_Just_Above_35k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Individual_Just_Above_35k:
  # Un céntimo por encima del umbral: 35.000,01 → no cumple → 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $35,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

### 5.B Frontera de `$50,000.00` en declaración conjunta (art. 110-17.1.b)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Joint_Just_Below_50k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Joint_Just_Below_50k:
  # Conjunta: 49.999,99 < 50.000,00 → cumple; imponible del ahorro 0,00 <= 4.000,00.
  # 15 % × 1.000,00 = 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $49,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Joint_At_50k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Joint_At_50k:
  # 50.000,00 no es «inferior a 50.000 euros» → 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $50,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Joint_Just_Above_50k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Joint_Just_Above_50k:
  # 50.000,01 → no cumple → 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $50,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

### 5.C La modalidad de declaración decide el umbral, con la misma suma

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Joint_40k_Passes:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Joint_40k_Passes:
  # 40.000,00 < 50.000,00 en conjunta → cumple → 15 % × 1.000,00 = 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Income_Individual_40k_Fails:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Income_Individual_40k_Fails:
  # La misma suma de 40.000,00 en individual no es inferior a 35.000,00 → 0,00. Es el caso que
  # separa la lectura conjunta de la individual: cambiar solo filing_mode cambia el resultado.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

### 5.D Frontera de `$4,000.00` en la base imponible del ahorro (art. 110-17.1.b)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_Just_Below_4k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_Just_Below_4k:
  # Suma de liquidables 10.000,00 + 3.999,99 = 13.999,99 < 35.000,00 e imponible del ahorro
  # 3.999,99 <= 4.000,00 → cumple → 15 % × 1.000,00 = 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $3,999.99
  definition result.savings_tax_base equals $3,999.99
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_At_4k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_At_4k:
  # El tercer umbral no es «inferior a» sino «no supere»: 4.000,00 cumple el requisito.
  # Suma de liquidables 10.000,00 + 4.000,00 = 14.000,00 < 35.000,00 → 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $4,000.00
  definition result.savings_tax_base equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_Just_Above_4k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_Just_Above_4k:
  # Imponible del ahorro 4.000,01 > 4.000,00 → no cumple → 0,00, aunque la suma de liquidables
  # (14.000,01) esté muy por debajo de 35.000,00. Este caso aísla el tercer umbral del primero.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $4,000.01
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_Above_4k_Joint:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Savings_Tax_Base_Above_4k_Joint:
  # «sea cual sea la modalidad de declaración»: en conjunta, 4.000,01 de imponible del ahorro sigue
  # incumpliendo aunque la suma de liquidables (14.000,01) quede lejísimos de 50.000,00 → 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $10,000.00
  definition result.savings_taxable_base equals $4,000.01
  definition result.savings_tax_base equals $4,000.01
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Savings_Liquidable_Crosses_35k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Savings_Liquidable_Crosses_35k:
  # La suma que compara el precepto lleva la base *liquidable* del ahorro: 34.999,99 + 0,02 =
  # 35.000,01 >= 35.000,00 → no cumple → 0,00, aunque la imponible del ahorro sea de 0,02.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $34,999.99
  definition result.savings_taxable_base equals $0.02
  definition result.savings_tax_base equals $0.02
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Savings_Liquidable_Just_Below_35k:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Savings_Liquidable_Just_Below_35k:
  # 34.999,90 + 0,09 = 34.999,99 < 35.000,00 → cumple → 150,00. El céntimo de la base liquidable
  # del ahorro es el que decide.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $34,999.90
  definition result.savings_taxable_base equals $0.09
  definition result.savings_tax_base equals $0.09
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

### 5.E El 15 por 100 y el tope de `$250.00`, hijo a hijo (art. 110-17.1)

En todos los casos de este bloque la suma de liquidables es 20.000,00 y la imponible del ahorro 0,00, así
que el requisito del 110-17.1.b) se cumple y el único límite que actúa es el del apartado 1.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Fifteen_Percent_1_000:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Fifteen_Percent_1_000:
  # 15 % × 1.000,00 = 150,00; mínimo(150,00 ; tope 250,00) = 150,00. El porcentaje manda, no el tope.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Cap_250_Just_Below_Crossing:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Cap_250_Just_Below_Crossing:
  # Punto inferior del cruce del tope: 15 % × 1.666,60 = 249,99 < 250,00 → el tope no ata → 249,99.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,666.60 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $249.99
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Cap_250_At_1_666_66:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Cap_250_At_1_666_66:
  # El cruce exacto está en 250,00 ÷ 0,15 = 1.666,666…, que no es un importe en céntimos. Con
  # 1.666,66 el producto exacto es 249,999 y el caso fija el céntimo en que el tope y el 15 % caen en
  # el mismo importe: 249,999 → 250,00 (mitad al alza, ADR 003 §3.d).
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,666.66 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Cap_250_Just_Above_Crossing:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Cap_250_Just_Above_Crossing:
  # Primer céntimo de gasto que supera el tope: 15 % × 1.666,67 = 250,0005 > 250,00 → 250,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,666.67 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Cap_250_Just_Above_Crossing_Two_Cents:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Cap_250_Just_Above_Crossing_Two_Cents:
  # 15 % × 1.666,74 = 250,011 > 250,00 → el tope ata en 250,00 (el exceso de 0,011 se pierde).
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,666.74 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Cap_250_Binding_2_000:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Cap_250_Binding_2_000:
  # 15 % × 2.000,00 = 300,00, pero «un máximo de 250 euros por cada hijo» → 250,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Cap_250_Binding_100_000:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Cap_250_Binding_100_000:
  # Un gasto muy alto no mueve el resultado: 15 % × 100.000,00 = 15.000,00 → tope 250,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $100,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Expense_Zero:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Expense_Zero:
  # Gasto nulo: 15 % × 0,00 = 0,00 → 0,00. El suelo de la deducción en $0 (ADR 003 §4.1).
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $0.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Expense_One_Cent:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Expense_One_Cent:
  # El punto $0,01 del umbral del gasto: 15 % × 0,01 = 0,0015 → el céntimo no llega → 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $0.01 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

### 5.F El límite de `$125.00` del hijo que cumple 3 años en el período (art. 110-17.3)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Turns_Three_Cap_125_1_000:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Turns_Three_Cap_125_1_000:
  # 15 % × 1.000,00 = 150,00, pero «el límite de la misma […] será de 125 euros» → 125,00. Es el caso
  # que separa el tope de 125,00 del de 250,00 con el mismo gasto.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Turns_Three_Below_800:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Turns_Three_Below_800:
  # 15 % × 800,00 = 120,00 < 125,00 → 120,00. Por debajo del tope el 110-17.3 no cambia nada.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $800.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Turns_Three_Just_Below_Crossing:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Turns_Three_Just_Below_Crossing:
  # Cruce del tope de 125,00 en 125,00 ÷ 0,15 = 833,333…: 15 % × 833,32 = 124,998 → 125,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $833.32 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Turns_Three_Just_Above_Crossing:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Turns_Three_Just_Above_Crossing:
  # Primer céntimo por encima del cruce: 15 % × 833,34 = 125,001 > 125,00 → 125,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $833.34 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Turns_Three_Binding_2_000:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Turns_Three_Binding_2_000:
  # 15 % × 2.000,00 = 300,00 → tope de 125,00. Un gasto alto no rescata el límite rebajado.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

### 5.G El 20 por 100 del art. 160-2.7 sobre los límites (`$300.00` y `$150.00`)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Rate_Unchanged:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Rate_Unchanged:
  # «Los límites […] se incrementarán un 20 por 100»: el 15 % no cambia. 15 % × 1.000,00 = 150,00
  # con tope 300,00: el régimen diferenciado no altera el resultado cuando el tope no ata.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_At_Crossing:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_At_Crossing:
  # El tope incrementado: 250,00 × 1,2 = 300,00. Cruce exacto en 300,00 ÷ 0,15 = 2.000,00:
  # 15 % × 2.000,00 = 300,00 = tope → 300,00 (sin el 20 % este mismo gasto da 250,00).
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_Just_Below:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_Just_Below:
  # 15 % × 1.999,99 = 299,9985 → 300,00 (el tope no ata y el céntimo se alcanza redondeando).
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,999.99 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_Just_Above:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_Just_Above:
  # 15 % × 2.000,01 = 300,0015 > 300,00 → 300,00: el tope incrementado ata.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.01 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_Binding:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Cap_300_Binding:
  # 15 % × 2.100,00 = 315,00 → 300,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,100.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Turns_Three_At_Crossing:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Turns_Three_At_Crossing:
  # El 20 % también alcanza al límite de 125,00: 125,00 × 1,2 = 150,00, y su cruce es
  # 150,00 ÷ 0,15 = 1.000,00: 15 % × 1.000,00 = 150,00 = tope → 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Turns_Three_Below:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Turns_Three_Below:
  # 15 % × 900,00 = 135,00 < 150,00 → 135,00. El tope incrementado no ata tampoco aquí.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $900.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $135.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Differentiated_Turns_Three_Binding:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Differentiated_Turns_Three_Binding:
  # 15 % × 1.200,00 = 180,00 → tope incrementado 150,00 → 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,200.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Undifferentiated_Turns_Three_900:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Undifferentiated_Turns_Three_900:
  # El mismo gasto de 900,00 sin régimen diferenciado: 135,00 > tope 125,00 → 125,00. Comparado con
  # el caso diferenciado equivalente (135,00), aísla el 20 % sobre el límite de 125,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $900.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

### 5.H Prorrateo por partes iguales y divisores (art. 110-17.2)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Two_1_000:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Two_1_000:
  # Dos contribuyentes con derecho al mismo hijo: 150,00 ÷ 2 = 75,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 2 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Three_1_000:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Three_1_000:
  # 150,00 ÷ 3 = 50,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 3 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Cap_Binding:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Cap_Binding:
  # El prorrateo recae sobre «el importe de la deducción», ya topado: mínimo(15 % × 2.000,00 = 300,00 ;
  # 250,00) = 250,00, y 250,00 ÷ 2 = 125,00. Repartir el gasto antes de topar daría 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 2 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Four_Cap_Binding:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Four_Cap_Binding:
  # 250,00 ÷ 4 = 62,50.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 4 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $62.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Three_Cap_Binding:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Three_Cap_Binding:
  # 250,00 ÷ 3 = 83,3333… → 83,33 con el único redondeo final.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 3 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $83.33
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Seven_Cap_Binding:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Seven_Cap_Binding:
  # 250,00 ÷ 7 = 35,7142857… → 35,71.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 7 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $35.71
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Differentiated:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Differentiated:
  # 15 % × 2.000,00 = 300,00 = tope incrementado 300,00; 300,00 ÷ 2 = 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 2 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Turns_Three:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Turns_Three:
  # Tope 125,00 repartido entre dos: 125,00 ÷ 2 = 62,50.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 2 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $62.50
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Turns_Three_Differentiated:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Two_Turns_Three_Differentiated:
  # Tope 150,00 repartido entre dos: 150,00 ÷ 2 = 75,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 2 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Zero_No_Prorate:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Zero_No_Prorate:
  # Clase zero_divisor: la spec impone «entero >= 1», así que el 0 no es un reparto legal; con la
  # convención de Integer.max of (n, 1) el divisor nulo no reparte ni anula → 150,00 ÷ 1 = 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 0 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Sharing_Zero_Cap_Binding:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Sharing_Zero_Cap_Binding:
  # El mismo divisor nulo con el tope atado: 250,00 ÷ 1 = 250,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 0 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $250.00
```

### 5.I Varios hijos: el tope es por hijo y el redondeo es único

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Two_Children_Sum_Of_Caps:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Two_Children_Sum_Of_Caps:
  # Dos hijos, cada uno con su tope: 250,00 + 250,00 = 500,00. Un tope por declaración daría 250,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Two_Children_One_Below_Cap:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Two_Children_One_Below_Cap:
  # 15 % × 100,00 = 15,00 y 15 % × 2.000,00 = 300,00 → tope 250,00; 15,00 + 250,00 = 265,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $100.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $265.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Two_Children_Single_Rounding_Thirds:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Two_Children_Single_Rounding_Thirds:
  # Redondeo único (ADR 003 §3.d.1): 250,00 ÷ 3 = 83,3333… dos veces → 166,6666… → 166,67.
  # Redondear cada sumando daría 83,33 + 83,33 = 166,66.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 3 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 3 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $166.67
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Three_Children_Single_Rounding_Sevenths:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Three_Children_Single_Rounding_Sevenths:
  # Tres hijos, cada uno con 250,00 ÷ 7 = 35,7142857…: la suma exacta es 107,1428571… → 107,14.
  # Redondear cada sumando daría 35,71 × 3 = 107,13.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 7 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 7 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 7 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $107.14
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Mixed_Turns_Three_Per_Child:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Mixed_Turns_Three_Per_Child:
  # El 110-17.3 es por hijo: el que cumple 3 años aporta mínimo(150,00 ; 125,00) = 125,00 y el otro
  # mínimo(150,00 ; 250,00) = 150,00 → 275,00. Un tope único de 125,00 daría 250,00 y uno de 250,00
  # daría 300,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $275.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Mixed_Turns_Three_Differentiated:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Mixed_Turns_Three_Differentiated:
  # Con régimen diferenciado y 1.200,00 por hijo: el que cumple 3 años aporta mínimo(180,00 ; 150,00)
  # = 150,00 y el otro mínimo(180,00 ; 300,00) = 180,00 → 330,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,200.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,200.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.childcare_deduction = $330.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Three_Children_Mixed_Sharing:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Three_Children_Mixed_Sharing:
  # Hijo A: 15 % × 1.000,00 = 150,00, sin compartir → 150,00. Hijo B: tope 250,00 ÷ 2 = 125,00.
  # Hijo C: 15 % × 1.000,00 = 150,00 ÷ 3 = 50,00. Total 150,00 + 125,00 + 50,00 = 325,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 2 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 3 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $325.00
```

### 5.J Clase `negative_money`: suelo en cada sumando (ADR 003 §4.1)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Negative_Expense_Only:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Negative_Expense_Only:
  # Importe negativo literal: 15 % × (-100,00) = -15,00 → suelo 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: -$100.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Negative_And_Positive:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Negative_And_Positive:
  # El suelo es por sumando: (-15,00 → 0,00) + (15 % × 1.000,00 = 150,00) = 150,00. Compensar en vez
  # de recortar cada sumando daría 135,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: -$100.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Negative_And_Positive_Shared:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Negative_And_Positive_Shared:
  # Con prorrateo: (0,00) + (150,00 ÷ 2 = 75,00) = 75,00. Un negativo no puede restar al otro hijo.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: -$1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 2 }; Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 2 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Negative_Expense_Turns_Three:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Negative_Expense_Turns_Three:
  # Un gasto negativo con el límite rebajado: mínimo(15 % × (-500,00) = -75,00 ; 125,00) = -75,00 →
  # suelo 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: -$500.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Negative_Expense_Income_Limit_Failed:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Negative_Expense_Income_Limit_Failed:
  # Las dos causas de importe nulo a la vez —requisito del 110-17.1.b) incumplido y gasto negativo—:
  # 0,00 sin conflicto. El texto no crea una excepción que gane a la otra; las dos llevan al mismo
  # importe nulo.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: -$100.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $40,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

### 5.K Lista vacía (`empty_and_singleton_list`)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_No_Descendants:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_No_Descendants:
  # Ningún descendiente con derecho al mínimo del art. 58 LIRPF: la suma de la lista vacía es 0,00,
  # aunque el 110-17.1.b) se cumpla (20.000,00 < 35.000,00).
  definition result.descendants equals []
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_No_Descendants_Income_Limit_Failed:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_No_Descendants_Income_Limit_Failed:
  # Lista vacía y límite de renta incumplido (60.000,00 >= 35.000,00): 0,00 por las dos vías.
  definition result.descendants equals []
  definition result.general_taxable_base equals $60,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

### 5.L Bases a cero

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Zero_Bases_And_Expense:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Zero_Bases_And_Expense:
  # Bases a $0.00: la suma 0,00 es inferior a 35.000,00 y la imponible del ahorro 0,00 no supera
  # 4.000,00 → cumple → 15 % × 1.000,00 = 150,00. Cero en las bases no anula la deducción.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Zero_Bases_And_Zero_Expense:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Zero_Bases_And_Zero_Expense:
  # Todo a cero: 15 % × 0,00 = 0,00 → 0,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $0.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $0.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $0.00
```

### 5.M Clase `boundary_dates`: las fechas que deciden el booleano de los 3 años

El contrato congelado recibe el booleano ya resuelto, así que estas fechas son contrato del llamador y
se anotan en el bloque `catala` del caso. Son los tres bordes de calendario que rompen el cómputo de la
edad (ADR 001 y art. 5.1 CC): el cumpleaños en fin de mes, el nacido el 29 de febrero y el cumpleaños
el 1 de enero.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Child_Born_31_July:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Child_Born_31_July:
  # Nacido el |2023-07-31|: cumple los 3 años el |2026-07-31|, último día de julio y dentro del
  # período impositivo → child_turns_three_in_period = true → tope 125,00. 15 % × 2.000,00 = 300,00 →
  # 125,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $2,000.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $125.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Child_Born_29_February:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Child_Born_29_February:
  # Nacido el |2024-02-29| (año bisiesto): cumple los 3 años el |2027-02-28|, porque 2027 no es
  # bisiesto y el art. 5.1 CC lleva el vencimiento al último día del mes → fuera del período 2026 →
  # child_turns_three_in_period = false → tope 250,00: 15 % × 1.000,00 = 150,00.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $1,000.00 -- child_turns_three_in_period: false -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR11_Child_Born_1_January:
  output result scope Aragon_childcare_deduction.AragonChildcareDeduction
scope Test_Oracle_Aragon_W2AR11_Child_Born_1_January:
  # Nacido el |2023-01-01|: cumple los 3 años el |2026-01-01|, el primer día del período → dentro →
  # tope 125,00. 15 % × 300,00 = 45,00, por debajo del tope.
  definition result.descendants equals
      [Aragon_childcare_deduction.AragonChildcareExpense { -- custody_expense: $300.00 -- child_turns_three_in_period: true -- taxpayers_sharing_deduction: 1 }]
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.childcare_deduction = $45.00
```

## 6. Escala autonómica y cadena de excepciones

- **Escala autonómica:** el art. 110-17 no aplica ningún tramo. La deducción se resta de la cuota
  íntegra autonómica ya calculada por el ticket de la escala (W2-AR-01, `Aragon_scale`, a partir del
  cuadro del art. 160-1 del texto refundido), y la coherencia límite a límite de su columna «Cuota
  íntegra» se contrasta en `src/ccaa/tests/test_aragon_scale_oracle.catala_en.md`. Por eso este fichero
  no tiene tramos ni umbral que asignar al tramo inferior: **ADR 003 §1.2 no tiene objeto aquí**. Los
  tres umbrales del 110-17.1.b) no son tramos de escala sino requisitos de renta, y entran por
  `general_taxable_base`, `savings_taxable_base` y `savings_tax_base`, no por una cuota.
- **Cadena de excepciones:** el `scope` congelado **no declara ningún `label` ni `exception`**. Los
  requisitos del art. 110-17.1 son dos —letra a), mínimo por descendientes, y letra b), límite de
  renta—, pero solo la letra b) llega como entrada (la letra a) es contrato del llamador y `descendants`
  llega ya depurada), y el texto no hace prevalecer ningún requisito sobre otro: un hijo que no da
  derecho al mínimo del art. 58 LIRPF simplemente no está en la lista. Por eso aquí no hay una
  excepción que encadenar ni un `Conflict` que resolver (`AGENTS.md` §1.2). Lo que sí se fija es que las
  dos causas de importe nulo conviven sin conflicto (`Negative_Expense_Income_Limit_Failed`) y que el
  suelo en `$0` se aplica al total (`Negative_Expense_Only`).

## 7. Resumen de valores esperados

| Caso | Entrada que mueve el resultado | Cálculo a mano | Esperado |
| :--- | :--- | :--- | ---: |
| `Income_Individual_Just_Below_35k` | suma 34.999,99 | 15 % × 1.000,00 | $150.00 |
| `Income_Individual_At_35k` | suma 35.000,00 | no cumple | $0.00 |
| `Income_Individual_Just_Above_35k` | suma 35.000,01 | no cumple | $0.00 |
| `Income_Joint_Just_Below_50k` | suma 49.999,99 | 15 % × 1.000,00 | $150.00 |
| `Income_Joint_At_50k` | suma 50.000,00 | no cumple | $0.00 |
| `Income_Joint_Just_Above_50k` | suma 50.000,01 | no cumple | $0.00 |
| `Income_Joint_40k_Passes` | 40.000,00 conjunta | 15 % × 1.000,00 | $150.00 |
| `Income_Individual_40k_Fails` | 40.000,00 individual | no cumple | $0.00 |
| `Savings_Tax_Base_Just_Below_4k` | imponible 3.999,99 | 15 % × 1.000,00 | $150.00 |
| `Savings_Tax_Base_At_4k` | imponible 4.000,00 | 15 % × 1.000,00 | $150.00 |
| `Savings_Tax_Base_Just_Above_4k` | imponible 4.000,01 | no cumple | $0.00 |
| `Savings_Tax_Base_Above_4k_Joint` | imponible 4.000,01 en conjunta | no cumple | $0.00 |
| `Savings_Liquidable_Crosses_35k` | suma 35.000,01 | no cumple | $0.00 |
| `Savings_Liquidable_Just_Below_35k` | suma 34.999,99 | 15 % × 1.000,00 | $150.00 |
| `Fifteen_Percent_1_000` | gasto 1.000,00 | 15 % × 1.000,00 | $150.00 |
| `Cap_250_Just_Below_Crossing` | gasto 1.666,60 | 249,99 < 250,00 | $249.99 |
| `Cap_250_At_1_666_66` | gasto 1.666,66 | 249,999 → 250,00 | $250.00 |
| `Cap_250_Just_Above_Crossing` | gasto 1.666,67 | 250,0005 → tope | $250.00 |
| `Cap_250_Just_Above_Crossing_Two_Cents` | gasto 1.666,74 | 250,011 → tope | $250.00 |
| `Cap_250_Binding_2_000` | gasto 2.000,00 | 300,00 → tope | $250.00 |
| `Cap_250_Binding_100_000` | gasto 100.000,00 | 15.000,00 → tope | $250.00 |
| `Expense_Zero` | gasto 0,00 | 15 % × 0,00 | $0.00 |
| `Expense_One_Cent` | gasto 0,01 | 0,0015 → 0,00 | $0.00 |
| `Turns_Three_Cap_125_1_000` | 3 años, gasto 1.000,00 | 150,00 → tope 125,00 | $125.00 |
| `Turns_Three_Below_800` | 3 años, gasto 800,00 | 120,00 < 125,00 | $120.00 |
| `Turns_Three_Just_Below_Crossing` | 3 años, gasto 833,32 | 124,998 → 125,00 | $125.00 |
| `Turns_Three_Just_Above_Crossing` | 3 años, gasto 833,34 | 125,001 → tope | $125.00 |
| `Turns_Three_Binding_2_000` | 3 años, gasto 2.000,00 | 300,00 → tope 125,00 | $125.00 |
| `Differentiated_Rate_Unchanged` | diferenciado, gasto 1.000,00 | 15 % × 1.000,00 | $150.00 |
| `Differentiated_Cap_300_At_Crossing` | diferenciado, gasto 2.000,00 | 300,00 = tope | $300.00 |
| `Differentiated_Cap_300_Just_Below` | diferenciado, gasto 1.999,99 | 299,9985 → 300,00 | $300.00 |
| `Differentiated_Cap_300_Just_Above` | diferenciado, gasto 2.000,01 | 300,0015 → tope | $300.00 |
| `Differentiated_Cap_300_Binding` | diferenciado, gasto 2.100,00 | 315,00 → tope | $300.00 |
| `Differentiated_Turns_Three_At_Crossing` | diferenciado + 3 años, 1.000,00 | 150,00 = tope | $150.00 |
| `Differentiated_Turns_Three_Below` | diferenciado + 3 años, 900,00 | 135,00 < 150,00 | $135.00 |
| `Differentiated_Turns_Three_Binding` | diferenciado + 3 años, 1.200,00 | 180,00 → tope 150,00 | $150.00 |
| `Undifferentiated_Turns_Three_900` | 3 años sin régimen, 900,00 | 135,00 → tope 125,00 | $125.00 |
| `Sharing_Two_1_000` | dos contribuyentes | 150,00 ÷ 2 | $75.00 |
| `Sharing_Three_1_000` | tres contribuyentes | 150,00 ÷ 3 | $50.00 |
| `Sharing_Two_Cap_Binding` | dos, tope atado | 250,00 ÷ 2 | $125.00 |
| `Sharing_Four_Cap_Binding` | cuatro, tope atado | 250,00 ÷ 4 | $62.50 |
| `Sharing_Three_Cap_Binding` | tres, tope atado | 250,00 ÷ 3 = 83,3333… | $83.33 |
| `Sharing_Seven_Cap_Binding` | siete, tope atado | 250,00 ÷ 7 = 35,7142857… | $35.71 |
| `Sharing_Two_Differentiated` | dos, diferenciado | 300,00 ÷ 2 | $150.00 |
| `Sharing_Two_Turns_Three` | dos, 3 años | 125,00 ÷ 2 | $62.50 |
| `Sharing_Two_Turns_Three_Differentiated` | dos, 3 años, diferenciado | 150,00 ÷ 2 | $75.00 |
| `Sharing_Zero_No_Prorate` | divisor 0 | 150,00 ÷ 1 | $150.00 |
| `Sharing_Zero_Cap_Binding` | divisor 0, tope atado | 250,00 ÷ 1 | $250.00 |
| `Two_Children_Sum_Of_Caps` | dos hijos topados | 250,00 + 250,00 | $500.00 |
| `Two_Children_One_Below_Cap` | 100,00 y 2.000,00 | 15,00 + 250,00 | $265.00 |
| `Two_Children_Single_Rounding_Thirds` | dos hijos, ÷ 3 | 83,3333… × 2 = 166,6666… | $166.67 |
| `Three_Children_Single_Rounding_Sevenths` | tres hijos, ÷ 7 | 35,7142857… × 3 = 107,1428571… | $107.14 |
| `Mixed_Turns_Three_Per_Child` | un hijo de 3 años | 125,00 + 150,00 | $275.00 |
| `Mixed_Turns_Three_Differentiated` | ídem diferenciado | 150,00 + 180,00 | $330.00 |
| `Three_Children_Mixed_Sharing` | tres hijos, divisores 1/2/3 | 150,00 + 125,00 + 50,00 | $325.00 |
| `Negative_Expense_Only` | gasto -100,00 | -15,00 → 0,00 | $0.00 |
| `Negative_And_Positive` | -100,00 y 1.000,00 | 0,00 + 150,00 | $150.00 |
| `Negative_And_Positive_Shared` | -1.000,00 y 1.000,00, ÷ 2 | 0,00 + 75,00 | $75.00 |
| `Negative_Expense_Turns_Three` | -500,00 con 3 años | -75,00 → 0,00 | $0.00 |
| `Negative_Expense_Income_Limit_Failed` | -100,00 y suma 40.000,00 | no cumple y suelo | $0.00 |
| `No_Descendants` | lista vacía | suma vacía | $0.00 |
| `No_Descendants_Income_Limit_Failed` | lista vacía y 60.000,00 | no cumple | $0.00 |
| `Zero_Bases_And_Expense` | bases 0,00 | 15 % × 1.000,00 | $150.00 |
| `Zero_Bases_And_Zero_Expense` | bases 0,00 y gasto 0,00 | 15 % × 0,00 | $0.00 |
| `Child_Born_31_July` | cumple 3 años el 31-07 | 300,00 → tope 125,00 | $125.00 |
| `Child_Born_29_February` | cumple 3 años en 2027 | 15 % × 1.000,00 | $150.00 |
| `Child_Born_1_January` | cumple 3 años el 01-01 | 15 % × 300,00 | $45.00 |

## 8. Dudas que este fichero deja abiertas

Se detallan en `docs/ticket_reports/W2-AR-11__oracle.json` (`open_doubts`). En resumen: (i) el
significado de `taxpayers_sharing_deduction = 0`, que la spec declara imposible con «entero >= 1»;
(ii) el tope se declara como `internal maximum_deduction_per_child` único mientras el art. 110-17.3 lo
rebaja hijo a hijo, que es lo que discrimina `Mixed_Turns_Three_Per_Child`; y (iii) el art. 110-17.3
rebaja el límite en el período en que el niño cumple 3 años aunque el apartado 1 hable de «menores de 3
años», sin decir si el 15 por 100 se aplica también al gasto anterior al cumpleaños (aquí se aplica a
todo el gasto del período, que es lo que la spec congelada entrega como un único `custody_expense`); y
(iv) el redondeo del prorrateo del art. 110-17.2, que la spec congela como `internal
deduction_per_child content money` mientras ADR 003 §3.d.1 pide un solo redondeo por resultado legal:
`Two_Children_Single_Rounding_Thirds` (2 × 250,00 ÷ 3 = 166,6666… → $166.67) y
`Three_Children_Single_Rounding_Sevenths` (3 × 250,00 ÷ 7 = 107,1428571… → $107.14) se quedan con la
cifra del texto. El cruce ciego del 2026-12-11 dejó estas dos en un céntimo de diferencia y el Coder
cerró la suma con un solo redondeo (commit `6353e0f`) sin tocar la `catala-metadata` congelada; los dos
casos quedan verdes en ocaml, python y c y son la guarda por si el tipo `money` del sumando vuelve a
imponer el redondeo por hijo.
