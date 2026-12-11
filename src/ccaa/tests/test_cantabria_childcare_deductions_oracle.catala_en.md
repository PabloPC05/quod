> Using Cantabria_childcare_deductions

# Tests (Oracle) — W2-CB-03 Deducción por gastos de guardería y su variante en municipios en riesgo de despoblamiento (Cantabria, arts. 2.8 y 2.11.2)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado,
con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo
es que el módulo o la `catala-metadata` congelada no reproducen el BOE, y se escala con el cierre
JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (`BOCT-c-2008-90028`, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), **art. 2.8** (líneas 234-239) y **art. 2.11.2**
(líneas 270-273). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/cantabria.json`, con huella
`dafa51332e2577edab988c92e9d46c96d2169edac48e2be45bd60c5980b8fbfc`.

## 0. Texto del artículo (cita literal)

### gastos_guarderia_art_2_8 — `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` líneas 234–239

```text
8\. Deducción por gastos de guardería.

El contribuyente se podrá deducir un 15 por ciento en los gastos de guardería de los hijos biológicos o adoptados con un límite de 300 euros anuales por hijo menor de tres años. En caso de tributación individual, se prorrateará la deducción según los gastos justificados por cada contribuyente, sin que pueda superar conjuntamente la cantidad máxima de deducción.

La base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

```

### gastos_guarderia_despoblacion_art_2_11_2 — `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` líneas 270–273

```text
11.2 Deducción por gastos de guardería. Si la vivienda habitual del contribuyente se encuentra situada en municipios afectados por riesgo de despoblamiento, se podrá deducir un 30 % en los gastos de guardería de los hijos o adoptados con un límite de 600 euros anuales por hijo menor de tres años.

Esta deducción es incompatible con la aplicación de la deducción por gastos de guardería prevista en el apartado 8 de este artículo.

```

## 1. Reglas de traducción aplicadas

| Fórmula del BOE | Regla que se prueba | Fuente |
| :--- | :--- | :--- |
| «un 15 por ciento en los gastos de guardería» (art. 2.8) | el tipo es `0.15` exacto, aplicado en `decimal` sobre el gasto del contribuyente | lectura literal + ADR 003 §3.a |
| «un 30 % en los gastos de guardería» (art. 2.11.2) | el tipo es `0.30` exacto | lectura literal + ADR 003 §3.a |
| «con un límite de 300 euros anuales **por hijo**» (art. 2.8) y «600 euros anuales **por hijo**» (art. 2.11.2) | el tope es por hijo y por ejercicio: dos hijos pueden sumar `2 × 300,00` / `2 × 600,00` | lectura literal + ADR 004 §8 (el tope se aplica por descendiente) |
| «prorrateará la deducción según los gastos justificados por cada contribuyente, sin que pueda superar conjuntamente la cantidad máxima» (art. 2.8) | el tope del hijo se reparte en proporción al gasto de cada contribuyente, de modo que la suma de los dos declarantes no pase del tope: tipo efectivo = `min(tipo; tope ÷ gasto total del hijo)` | lectura literal del párrafo primero |
| tope alcanzado por el reparto | con un solo titular (`gasto propio = gasto total`) el tope se agota en `$300.00` / `$600.00` y nunca se supera | lectura literal + ADR 003 §4.1 |
| «hijo menor de tres años» (arts. 2.8 y 2.11.2) | la edad no llega al *scope*: el llamador entrega solo hijos menores de tres años a la fecha de devengo, con la base ya acotada al mes del cumpleaños (Manual 2025) | comentario congelado del campo `children` + ADR 003 §4.2 y §4.4 |
| «En ningún caso darán derecho … las cantidades satisfechas mediante entregas de dinero en efectivo» (art. 2.8, párrafo segundo) | la base es el gasto **ya depurado** por el llamador; el *scope* no recalifica medios de pago | comentario congelado del campo `children` |
| «Esta deducción es incompatible con la aplicación de la deducción … del apartado 8» (art. 2.11.2, párrafo segundo) | cada *scope* es independiente y el del art. 2.11.2 solo devuelve importe cuando su indicador de residencia es cierto; la exclusión la resuelve el llamador eligiendo *scope*, sin condición negativa (`AGENTS.md` §1.2) | spec congelada, nota 4 y nota 5 |
| deducción en cuota | el importe nunca es negativo: cada sumando se acota en `$0` y el total también | ADR 003 §4.1 (regla de las deducciones) |
| redondeo | la cadena se compone en `decimal` y se convierte a `money` una sola vez por hijo, al céntimo más próximo y mitad al alza (no se trunca) | ADR 003 §3.c.1 y §3.d |

### 1.1 La interfaz congelada

`children` es una lista de `CantabriaChildcareExpense` con dos campos: `deductible_expense` (gasto
del contribuyente en ese hijo) y `total_deductible_expense_for_child` (gasto del mismo hijo entre
todos los contribuyentes con derecho, divisor del prorrateo). La salida es un importe único por
declaración. El tipo efectivo de cada hijo es

```text
tipo_efectivo(i) = min(tipo; tope ÷ total(i))        tope = $300.00 (art. 2.8) o $600.00 (art. 2.11.2)
deducción(i)     = redondeo(tipo_efectivo(i) × gasto(i))
deducción        = max($0.00; Σ deducción(i))
```

La fórmula reproduce las dos frases del precepto a la vez: el porcentaje lo pone el texto («15 por
ciento», «30 %») y el reparto del tope lo pone «según los gastos justificados por cada
contribuyente, sin que pueda superar conjuntamente la cantidad máxima». El gasto propio nunca
supera el total del hijo (precondición del llamador), así que `deducción(i) ≤ tope` sin necesidad de
un segundo `min`.

### 1.2 Los dos puntos donde el reparto cambia de rama

El tipo nominal y el reparto del tope se cruzan cuando `tope ÷ total = tipo`:

| Artículo | Tipo | Tope | Cruce: `total = tope ÷ tipo` |
| :--- | ---: | ---: | ---: |
| 2.8 | 15 % = `0.15` | `$300.00` | `300,00 ÷ 0,15 = $2,000.00` |
| 2.11.2 | 30 % = `0.30` | `$600.00` | `600,00 ÷ 0,30 = $2,000.00` |

Coinciden en `$2,000.00`, que es la frontera que se prueba en §3 y §11. Por encima de ese gasto
total del hijo manda el reparto del tope; por debajo, el porcentaje del texto. En el punto exacto
las dos ramas dan el mismo número (`300 ÷ 2.000 = 0,15`; `600 ÷ 2.000 = 0,30`), así que el
`min` no discrimina y el caso sirve para fijar que el tope no se rebasa.

### 1.3 Un detalle de precisión que conviene dejar escrito

Justo por encima del cruce (`total = $2,000.01`) la desviación respecto del 15 % es
`gasto × 7,5 × 10⁻⁷`, es decir como mucho 0,0015 euros con el gasto máximo posible: el importe
redondeado a céntimos es indistinguible del de la rama del 15 %. Por eso la frontera `u+0,01` no se
puede discriminar por el importe y lo que se prueba en ella es que el tope se respeta (`$300.00` /
`$600.00`), no un céntimo distinto. Lo mismo vale en sentido contrario: por debajo del cruce la
única forma de ver el reparto del tope es un gasto total grande, donde `tipo × gasto` superaría el
tope con holgura (§3 y §11).

### 1.4 La cadena de excepciones de este artículo

El art. 2.8 **no contiene ninguna `label`**: sus dos párrafos no abren supuestos que compitan sobre
el mismo hecho (el párrafo segundo solo depura la base, y esa depuración es del llamador). El art.
2.11.2 sí tiene una exclusión expresa en su párrafo segundo —«Esta deducción es incompatible con la
aplicación de la deducción por gastos de guardería prevista en el apartado 8»—, pero la
`catala-metadata` congelada la resuelve con un booleano de residencia en el *scope* del 2.11.2 y sin
ninguna entrada de residencia en el del 2.8: no hay dos reglas que puedan concurrir dentro de un
mismo *scope*, así que no hay `label` que encadenar y ninguna condición negativa que probar
(`AGENTS.md` §1.2). Lo que sí se prueba es la puerta booleana en sus dos valores (§12) y que los dos
*scope* son independientes para el mismo hijo (§13), que es la consecuencia práctica de esa
modelización: la exclusión no la impone el módulo, la impone el llamador al elegir *scope*. Queda
como duda en el cierre JSON.

### 1.5 La escala autonómica y la columna «cuota íntegra»

Este ticket no trae escala de gravamen ni cuadro de cuota íntegra: las dos deducciones se restan de
una cuota que calcula `Cantabria_tax_liability` (W2-CB-01) y los únicos «tramos» del precepto son el
porcentaje (15 % / 30 %) y el tope por hijo (300 / 600 euros). No hay, por tanto, límite de tramo
que asignar al inferior (ADR 003 §1.2) ni columna del BOE que cuadrar. Se deja dicho para que la
auditoría no lo eche en falta.

## 2. Art. 2.8 — los tres casos de referencia

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Below_Switch_150_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Below_Switch_150_00:
  # Un solo titular con 1.000,00 de gasto justificado en un hijo y total del hijo
  # 1.000,00 (nadie más satisface gastos): el reparto del tope no muerde
  # (300,00 / 1.000,00 = 0,30 > 0,15), así que manda el texto: 0,15 × 1.000,00
  # = 150,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 }]
  assertion result.childcare_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Taxpayers_Equal_75_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Taxpayers_Equal_75_00:
  # Tributación individual con dos contribuyentes que han pagado lo mismo por el
  # mismo hijo: gasto propio 500,00, total del hijo 1.000,00. El porcentaje sigue
  # siendo el 15 % (300,00 / 1.000,00 = 0,30 > 0,15) y cada uno deduce
  # 0,15 × 500,00 = 75,00; conjuntamente 150,00, por debajo del tope de 300,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $500.00 -- total_deductible_expense_for_child: $1,000.00 }]
  assertion result.childcare_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Way_Above_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Way_Above_300_00:
  # Un solo titular con 5.000,00: el reparto del tope manda (300,00 / 5.000,00 =
  # 0,06 < 0,15), luego 0,06 × 5.000,00 = 300,00 exacto. Sin tope serían 750,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $5,000.00 -- total_deductible_expense_for_child: $5,000.00 }]
  assertion result.childcare_deduction = $300.00
```

## 3. Art. 2.8 — frontera del tope `$300.00` y del cruce `$2,000.00`

Aritmética a mano de los cuatro puntos (un solo titular, `gasto = total`):

| Punto | `total = gasto` | `tipo_efectivo` | Producto exacto | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| `u − 0,01` del tope | `$1,999.93` | 0,15 | 0,15 × 1.999,93 = 299,9895 | `$299.99` |
| `u` del tope | `$2,000.00` | 0,15 (`300 ÷ 2.000` = 0,15) | 300,0000 | `$300.00` |
| `u + 0,01` del tope | `$2,000.01` | 0,14999925… | 299,99999… | `$300.00` |
| tope bloqueado | `$2,001.00` | 0,14992503… | 299,99999… | `$300.00` |

El `u + 0,01` del tope **no puede observarse** como `$300.01`: el tope lo impide por construcción
(§1.3). Se prueba, por tanto, que el importe se queda en `$300.00` y no se dispara.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_Minus_01_299_99:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_Minus_01_299_99:
  # u − 0,01 del tope: 0,15 × 1.999,93 = 299,9895 → 299,99 al céntimo.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,999.93 -- total_deductible_expense_for_child: $1,999.93 }]
  assertion result.childcare_deduction = $299.99
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_At_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_At_300_00:
  # u del tope: 0,15 × 2.000,00 = 300,00 exacto; el tope y el porcentaje
  # coinciden (300,00 / 2.000,00 = 0,15).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,000.00 -- total_deductible_expense_for_child: $2,000.00 }]
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_Plus_01_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_Plus_01_300_00:
  # u + 0,01 del tope: el tipo efectivo pasa a 300,00 / 2.000,01 = 0,14999925…
  # y el producto exacto es 299,99999…, que redondea a 300,00. Nunca 300,01.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,000.01 -- total_deductible_expense_for_child: $2,000.01 }]
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_Beyond_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Cap_Beyond_300_00:
  # Un céntimo más de gasto total (2.001,00) sigue topado en 300,00: el tope
  # es el que manda por encima del cruce.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,001.00 -- total_deductible_expense_for_child: $2,001.00 }]
  assertion result.childcare_deduction = $300.00
```

Frontera del **cruce** `$2,000.00` (el punto donde `tope ÷ total` iguala al 15 %):

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Switch_Minus_01_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Switch_Minus_01_300_00:
  # Cruce − 0,01: total 1.999,99 → 300,00 / 1.999,99 = 0,15000750… > 0,15, así
  # que manda el 15 %: 0,15 × 1.999,99 = 299,9985 → 300,00 (mitad al alza, no
  # se trunca: truncado daría 299,99).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,999.99 -- total_deductible_expense_for_child: $1,999.99 }]
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Switch_At_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Switch_At_300_00:
  # Cruce exacto: 300,00 / 2.000,00 = 0,15, las dos ramas coinciden y el
  # importe es 300,00 (el tope, agotado).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,000.00 -- total_deductible_expense_for_child: $2,000.00 }]
  assertion result.childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Switch_Plus_01_150_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Switch_Plus_01_150_00:
  # Cruce + 0,01 con la mitad del gasto del hijo: gasto propio 1.000,00, total
  # 2.000,01 → 0,15 × 1.000,00 = 150,00 exacto (la desviación del reparto,
  # 0,00075, no llega al céntimo). Sirve de control: la rama del tope no
  # inventa un importe distinto con el gasto propio.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $2,000.01 }]
  assertion result.childcare_deduction = $150.00
```

## 4. Art. 2.8 — el tope se reparte «según los gastos justificados»

| Reparto | Gasto propio | Total del hijo | `tipo_efectivo` | Producto | Esperado |
| :--- | ---: | ---: | ---: | ---: | ---: |
| mitades, tope agotado | `$2,000.00` | `$4,000.00` | 0,075 | 150,00 | `$150.00` |
| tres cuartas partes | `$3,000.00` | `$4,000.00` | 0,075 | 225,00 | `$225.00` |

En los dos casos la suma conjunta de los contribuyentes es exactamente el tope
(150,00 + 150,00 = 300,00 y 225,00 + 75,00 = 300,00): eso es «sin que pueda superar conjuntamente
la cantidad máxima de deducción». Un reparto a partes iguales daría 150,00 en los dos casos y no
distinguiría la letra del precepto.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Shared_Cap_Halves_150_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Shared_Cap_Halves_150_00:
  # Tope repartido entre dos contribuyentes que han pagado lo mismo: total del
  # hijo 4.000,00, gasto propio 2.000,00 → 300,00 / 4.000,00 = 0,075;
  # 0,075 × 2.000,00 = 150,00. El otro contribuyente deduce otros 150,00 y la
  # suma conjunta es el tope.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,000.00 -- total_deductible_expense_for_child: $4,000.00 }]
  assertion result.childcare_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Shared_Cap_Three_Quarters_225_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Shared_Cap_Three_Quarters_225_00:
  # Reparto desigual: total del hijo 4.000,00, gasto propio 3.000,00 →
  # 0,075 × 3.000,00 = 225,00. A partes iguales serían 150,00: el texto manda
  # prorratear «según los gastos justificados por cada contribuyente».
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $3,000.00 -- total_deductible_expense_for_child: $4,000.00 }]
  assertion result.childcare_deduction = $225.00
```

## 5. Art. 2.8 — el tope es **por hijo**, no del agregado

| Caso | Hijo 1 | Hijo 2 | Por hijo (BOE) | Un solo tope para todos | Tope × nº de hijos |
| :--- | ---: | ---: | ---: | ---: | ---: |
| dos hijos, los dos topados | 300,00 | 150,00 | **450,00** | 300,00 | 600,00 |
| uno topado y otro no | 300,00 | 15,00 | **315,00** | 300,00 | 600,00 |

Detalle: hijo 1 con gasto 5.000,00 → 300,00 / 5.000,00 = 0,06 → 300,00; hijo 2 con gasto
1.000,00 → 300,00 / 1.000,00 = 0,30 > 0,15 → 0,15 × 1.000,00 = 150,00. En el segundo caso el hijo 2
aporta 0,15 × 100,00 = 15,00 con un total de 1.000,00 (compartido con otro contribuyente).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Children_Cap_Per_Child_450_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Children_Cap_Per_Child_450_00:
  # Dos hijos, un titular en los dos: el tope de 300,00 es «por hijo» y se
  # agota dos veces. 300,00 + 150,00 = 450,00. Ninguna lectura agregada da 450,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $5,000.00 -- total_deductible_expense_for_child: $5,000.00 };
       Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 }]
  assertion result.childcare_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Children_Mixed_315_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Children_Mixed_315_00:
  # Hijo 1: 0,06 × 5.000,00 = 300,00 (topado). Hijo 2: gasto propio 100,00 de
  # un total de 1.000,00 → 0,15 × 100,00 = 15,00. Suma 315,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $5,000.00 -- total_deductible_expense_for_child: $5,000.00 };
       Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $100.00 -- total_deductible_expense_for_child: $1,000.00 }]
  assertion result.childcare_deduction = $315.00
```

## 6. Art. 2.8 — lista vacía y lista de un solo elemento

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Children_Empty_List_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Children_Empty_List_0_00:
  # Clase empty_and_singleton_list (vacía): sin hijo menor de tres años con gasto
  # justificado no hay sumando que aplicar y la suma sobre la lista vacía es
  # $0.00; el suelo de ADR 003 §4.1 no cambia nada.
  definition result.children equals
      []
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Zero_Expense_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Zero_Expense_0_00:
  # Clase empty_and_singleton_list (un elemento) con gasto $0.00: un hijo sin
  # gasto justificado no consume tope ni inventa importe (0,15 × 0,00 = 0,00).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.00 -- total_deductible_expense_for_child: $1,000.00 }]
  assertion result.childcare_deduction = $0.00
```

## 7. Art. 2.8 — el céntimo y el suelo `$0`

| Gasto = total | Producto exacto | Esperado | Comentario |
| ---: | ---: | ---: | :--- |
| `$0.00` | 0,0000 | `$0.00` | suelo |
| `$0.01` | 0,0015 | `$0.00` | 0,0015 < medio céntimo |
| `$0.04` | 0,0060 | `$0.01` | 0,006 ≥ medio céntimo |
| `$0.10` | 0,0150 | `$0.02` | mitad exacta, al alza |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_One_Cent_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_One_Cent_0_00:
  # 0,15 × 0,01 = 0,0015 → $0.00. Un céntimo de gasto no genera deducción.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.01 -- total_deductible_expense_for_child: $0.01 }]
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Four_Cents_0_01:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Four_Cents_0_01:
  # 0,15 × 0,04 = 0,006 → $0.01 al céntimo más próximo.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.04 -- total_deductible_expense_for_child: $0.04 }]
  assertion result.childcare_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Ten_Cents_0_02:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Singleton_Ten_Cents_0_02:
  # 0,15 × 0,10 = 0,015, mitad exacta: se redondea al alza → $0.02. Truncado
  # daría $0.01 (ADR 003 §3.e.1: se redondea salvo el art. 80.2).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.10 -- total_deductible_expense_for_child: $0.10 }]
  assertion result.childcare_deduction = $0.02
```

## 8. Art. 2.8 — clase `negative_money`

La ley no prevé un gasto negativo: es una entrada fuera de dominio (ADR 003 §4.1). Como toda
deducción es una minoración, el importe nunca puede ser negativo y se acota en `$0` **sumando a
sumando**, de modo que un hijo con gasto negativo no resta del otro.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Negative_Expense_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Negative_Expense_0_00:
  # Gasto propio −100,00 con total 100,00: 0,15 × (−100,00) = −15,00 → suelo $0.00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: -$100.00 -- total_deductible_expense_for_child: $100.00 }]
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Negative_Expense_Wide_Total_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Negative_Expense_Wide_Total_0_00:
  # Gasto propio −100,00 con total 1.000,00: el tipo es 0,15 y el producto
  # −15,00; el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: -$100.00 -- total_deductible_expense_for_child: $1,000.00 }]
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Children_One_Negative_150_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Two_Children_One_Negative_150_00:
  # Suelo por cada sumando: hijo 1 aporta 0,15 × 1.000,00 = 150,00 e hijo 2,
  # con −200,00, aporta −30,00 que se acota en $0.00 (no resta). Total 150,00;
  # el suelo solo en el total daría lo mismo aquí, pero no restar es la regla.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 };
       Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: -$200.00 -- total_deductible_expense_for_child: $1,000.00 }]
  assertion result.childcare_deduction = $150.00
```

## 9. Art. 2.8 — clase `zero_divisor` (`total_deductible_expense_for_child`)

El `total` es el divisor del reparto y la spec congelada lo declara `> 0` como precondición del
llamador: un total a `$0.00` es un dato fuera de dominio, un error de quien llama y no un supuesto
regulado (ADR 003 §4.4). El artículo, aun así, sigue teniendo algo que decir sobre el gasto que sí
está declarado, y es lo único que estos casos fijan:

- El tipo es la regla positiva del precepto: «se podrá deducir un 15 por ciento en los gastos de
  guardería». Con 100,00 de gasto justificado, el 15 % son 15,00 (el 30 % del art. 2.11.2, 30,00).
- El tope se enuncia como cota —«con un límite de 300 euros anuales por hijo»— y solo muerde cuando
  el porcentaje la supera. Aquí no la supera: 15,00 < 300,00, y 30,00 < 600,00 en el 2.11.2.
- El prorrateo del párrafo primero —«se prorrateará la deducción según los gastos justificados por
  cada contribuyente, sin que pueda superar conjuntamente la cantidad máxima de deducción»— reparte
  el tope entre varios contribuyentes con derecho sobre el mismo hijo, así que presupone un gasto
  del hijo que unos y otros comparten. No es una tercera regla que anule la deducción.

Con el total del hijo a `$0.00` y el gasto propio a 100,00 los dos campos del `structure` se
contradicen (el total del hijo no puede ser menor que lo que el contribuyente pagó por él), de modo
que el caso está justo en el borde del contrato. El texto deduce 15,00 / 30,00 y en ninguna de sus
tres frases dice que un contribuyente con gasto justificado pase a deducir cero: la cifra cero no
sale del BOE. Se deja, por tanto, la lectura del artículo —tipo entero, tope que no muerde y
prorrateo sin objeto— y la duda de contrato que se escaló con `needs_adr: true` en
`docs/ticket_reports/W2-CB-03__oracle.json` quedó cerrada en este cierre: la resuelven ADR 003 §4.4
(la precondición del llamador se documenta y no se enmascara, así que el *scope* no puede taparla
devolviendo un cero que el precepto no concede) y la nota de redondeo de la spec congelada, cuyo
`min(15 %; 300 / gasto total del hijo)` vale el tipo cuando el divisor se anula. Los valores
esperados de los dos casos no cambian.

Nota de la verificación (no cambia ningún valor): el programa de test de los backends compilados se
detiene en la primera aserción que falla, así que el caso del divisor cero con gasto positivo arrastra
a los 22 que vienen detrás. Retirados los dos casos del divisor cero con gasto positivo, los 44
restantes pasan al 100 % en `ocaml`, `c` y `python`, y con `catala interpret` solo fallan las dos
aserciones de §9 y §13: no hay ninguna otra discrepancia detrás de la parada.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Zero_Divisor_Zero_Expense_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Zero_Divisor_Zero_Expense_0_00:
  # Clase zero_divisor: total del hijo $0.00 y gasto propio $0.00. No hay base
  # que repartir y el producto es 0,00 en cualquier lectura → $0.00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.00 -- total_deductible_expense_for_child: $0.00 }]
  assertion result.childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Zero_Divisor_Positive_Expense_15_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Zero_Divisor_Positive_Expense_15_00:
  # Clase zero_divisor con gasto declarado: total del hijo $0.00 y gasto propio
  # 100,00. El 15 % del gasto justificado es 0,15 × 100,00 = 15,00 y el límite
  # de 300,00 no muerde, así que la regla del artículo se aplica entera; lo que
  # no tiene objeto es el prorrateo del tope (no hay gasto del hijo que
  # repartir entre contribuyentes). El precepto no dice en ninguna parte que la
  # deducción pase a ser cero: la duda de contrato va al cierre (needs_adr).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $100.00 -- total_deductible_expense_for_child: $0.00 }]
  assertion result.childcare_deduction = $15.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art28_Negative_Total_Zero_Expense_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art28_Negative_Total_Zero_Expense_0_00:
  # Total del hijo negativo (fuera de dominio: el total no puede ser menor que
  # el gasto propio). Sea cual sea el blindaje, el producto por un gasto de
  # $0.00 es 0,00 y el suelo lo confirma → $0.00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.00 -- total_deductible_expense_for_child: -$1,000.00 }]
  assertion result.childcare_deduction = $0.00
```

## 10. Art. 2.11.2 — el 30 % y el tope `$600.00`

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Singleton_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Singleton_300_00:
  # Vivienda habitual en municipio en riesgo de despoblamiento: el 30 % del
  # art. 2.11.2 sobre 1.000,00 = 300,00 (600,00 / 1.000,00 = 0,60 > 0,30, luego
  # manda el porcentaje). El mismo hijo en el art. 2.8 daría 150,00: el doble,
  # que es el efecto del 30 % frente al 15 % (caso de §13, mismo hijo).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Two_Taxpayers_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Two_Taxpayers_300_00:
  # Individual con dos contribuyentes a partes iguales por el mismo hijo:
  # total 2.000,00, gasto propio 1.000,00 → 600,00 / 2.000,00 = 0,30, que es
  # justo el tipo; 0,30 × 1.000,00 = 300,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $2,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Singleton_Way_Above_600_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Singleton_Way_Above_600_00:
  # Un titular con 5.000,00: 600,00 / 5.000,00 = 0,12 < 0,30, luego el tope
  # manda: 0,12 × 5.000,00 = 600,00. Sin tope serían 1.500,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $5,000.00 -- total_deductible_expense_for_child: $5,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $600.00
```

## 11. Art. 2.11.2 — frontera del tope `$600.00` y del cruce `$2,000.00`

| Punto | `total = gasto` | `tipo_efectivo` | Producto exacto | Esperado |
| :--- | ---: | ---: | ---: | ---: |
| `u − 0,01` del tope | `$1,999.97` | 0,30 | 0,30 × 1.999,97 = 599,991 | `$599.99` |
| `u` del tope | `$2,000.00` | 0,30 (`600 ÷ 2.000` = 0,30) | 600,0000 | `$600.00` |
| `u + 0,01` del tope | `$2,000.01` | 0,2999985… | 599,99999… | `$600.00` |
| tope bloqueado | `$1,999.99` (rama del 30 %) | 0,30 | 599,997 | `$600.00` |
| muy por encima | `$5,000.00` | 0,12 | 600,0000 | `$600.00` |

Igual que en el art. 2.8, el `u + 0,01` del tope no puede dar `$600.01`: el tope lo impide.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Cap_Minus_01_599_99:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Cap_Minus_01_599_99:
  # u − 0,01 del tope: 0,30 × 1.999,97 = 599,991 → 599,99.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,999.97 -- total_deductible_expense_for_child: $1,999.97 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $599.99
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Cap_At_600_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Cap_At_600_00:
  # u del tope: 0,30 × 2.000,00 = 600,00 exacto y el reparto coincide
  # (600,00 / 2.000,00 = 0,30).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,000.00 -- total_deductible_expense_for_child: $2,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Cap_Plus_01_600_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Cap_Plus_01_600_00:
  # u + 0,01 del tope: tipo efectivo 600,00 / 2.000,01 = 0,29999850…, producto
  # 599,99999… → 600,00. El tope no se rebasa.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,000.01 -- total_deductible_expense_for_child: $2,000.01 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Switch_Minus_01_600_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Switch_Minus_01_600_00:
  # Cruce − 0,01 en la rama del 30 %: 600,00 / 1.999,99 = 0,30000150… > 0,30,
  # manda el porcentaje: 0,30 × 1.999,99 = 599,997 → 600,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,999.99 -- total_deductible_expense_for_child: $1,999.99 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Shared_Cap_Halves_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Shared_Cap_Halves_300_00:
  # Tope de 600,00 repartido entre dos contribuyentes al 50 % del gasto del
  # hijo: total 4.000,00, gasto propio 2.000,00 → 600,00 / 4.000,00 = 0,15;
  # 0,15 × 2.000,00 = 300,00. La suma conjunta es el tope.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $2,000.00 -- total_deductible_expense_for_child: $4,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Shared_Cap_Three_Quarters_450_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Shared_Cap_Three_Quarters_450_00:
  # Mismo reparto con tres cuartas partes del gasto: 0,15 × 3.000,00 = 450,00;
  # el otro contribuyente deduce 150,00 y la suma conjunta es 600,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $3,000.00 -- total_deductible_expense_for_child: $4,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $450.00
```

## 12. Art. 2.11.2 — la puerta de residencia (`incompatible con el apartado 8`)

El párrafo segundo del art. 2.11.2 hace incompatible esta deducción con la del art. 2.8. La
`catala-metadata` congelada lo modela con `residence_in_depopulation_municipality`: sin residencia
en municipio en riesgo de despoblamiento no hay derecho, y el *scope* devuelve `$0.00` sin tocar los
gastos. Los dos casos usan exactamente los mismos `children` que los casos con derecho, para que lo
único que cambie sea el booleano.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Non_Resident_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Non_Resident_0_00:
  # Mismos 1.000,00 del caso con derecho, pero sin residencia en municipio en
  # riesgo de despoblamiento: no hay derecho al 30 % → $0.00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 }]
  definition result.residence_in_depopulation_municipality equals false
  assertion result.depopulation_childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Non_Resident_Cap_Binding_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Non_Resident_Cap_Binding_0_00:
  # Mismos 5.000,00 que agotan el tope en el caso con derecho; sin residencia,
  # $0.00: la puerta está antes que el reparto del tope.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $5,000.00 -- total_deductible_expense_for_child: $5,000.00 }]
  definition result.residence_in_depopulation_municipality equals false
  assertion result.depopulation_childcare_deduction = $0.00
```

## 13. Art. 2.11.2 — tope por hijo, lista vacía, céntimos, negativos y divisor cero

```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Two_Children_Cap_Per_Child_900_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Two_Children_Cap_Per_Child_900_00:
  # Hijo 1: 600,00 / 5.000,00 = 0,12 → 600,00. Hijo 2: 0,30 × 1.000,00 = 300,00.
  # El tope de 600,00 es «por hijo»: 600,00 + 300,00 = 900,00. Un tope único
  # daría 600,00 y «600 × nº de hijos» daría 1.200,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $5,000.00 -- total_deductible_expense_for_child: $5,000.00 };
       Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Children_Empty_List_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Children_Empty_List_0_00:
  # Clase empty_and_singleton_list (vacía): con residencia y sin hijos que
  # computen, la suma es $0.00.
  definition result.children equals
      []
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Singleton_Zero_Expense_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Singleton_Zero_Expense_0_00:
  # Clase empty_and_singleton_list (un elemento) con gasto $0.00: 0,30 × 0,00
  # = 0,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.00 -- total_deductible_expense_for_child: $1,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Singleton_Two_Cents_0_01:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Singleton_Two_Cents_0_01:
  # 0,30 × 0,02 = 0,006 → $0.01 al céntimo más próximo.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.02 -- total_deductible_expense_for_child: $0.02 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Singleton_Five_Cents_0_02:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Singleton_Five_Cents_0_02:
  # 0,30 × 0,05 = 0,015, mitad exacta: al alza → $0.02 (truncado daría $0.01).
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.05 -- total_deductible_expense_for_child: $0.05 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0.02
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Negative_Expense_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Resident_Negative_Expense_0_00:
  # Clase negative_money: 0,30 × (−100,00) = −30,00 → suelo $0.00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: -$100.00 -- total_deductible_expense_for_child: $100.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Two_Children_One_Negative_300_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Two_Children_One_Negative_300_00:
  # Suelo por sumando: hijo 1 aporta 0,30 × 1.000,00 = 300,00; hijo 2, con
  # −200,00 de un total de 1.000,00, aporta −60,00 acotado en $0.00. Total 300,00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 };
       Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: -$200.00 -- total_deductible_expense_for_child: $1,000.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Zero_Divisor_Zero_Expense_0_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Zero_Divisor_Zero_Expense_0_00:
  # Clase zero_divisor: total del hijo $0.00 y gasto propio $0.00 → $0.00.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $0.00 -- total_deductible_expense_for_child: $0.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Art2112_Zero_Divisor_Positive_Expense_30_00:
  output result scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Art2112_Zero_Divisor_Positive_Expense_30_00:
  # Clase zero_divisor con gasto declarado: total $0.00 y gasto propio 100,00.
  # El 30 % del gasto justificado es 0,30 × 100,00 = 30,00 y el límite de
  # 600,00 no muerde, así que la regla del precepto se aplica entera. No hay
  # gasto del hijo que repartir y el texto no convierte el importe en cero.
  # Misma duda de contrato que en §9, cerrada en el cierre del Oracle.
  definition result.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $100.00 -- total_deductible_expense_for_child: $0.00 }]
  definition result.residence_in_depopulation_municipality equals true
  assertion result.depopulation_childcare_deduction = $30.00
```
```catala
#[test]
declaration scope Test_Oracle_Cantabria_W2CB03_Both_Scopes_Same_Child_150_And_300:
  # Los dos *scope* con los mismos hijos y residencia en municipio en riesgo de
  # despoblamiento. El art. 2.8 no recibe indicador de residencia, así que
  # devuelve su 15 % (150,00) y el art. 2.11.2 su 30 % (300,00): la
  # incompatibilidad del párrafo segundo no la impone el módulo, la resuelve el
  # llamador eligiendo *scope* (duda en el cierre JSON). Lo que se fija aquí es
  # que ninguno de los dos depende del otro.
  output base scope Cantabria_childcare_deductions.CantabriaChildcareDeduction
  output depopulation scope Cantabria_childcare_deductions.CantabriaDepopulationChildcareDeduction
scope Test_Oracle_Cantabria_W2CB03_Both_Scopes_Same_Child_150_And_300:
  definition base.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 }]
  definition depopulation.children equals
      [Cantabria_childcare_deductions.CantabriaChildcareExpense { -- deductible_expense: $1,000.00 -- total_deductible_expense_for_child: $1,000.00 }]
  definition depopulation.residence_in_depopulation_municipality equals true
  assertion base.childcare_deduction = $150.00
  assertion depopulation.depopulation_childcare_deduction = $300.00
```

## 14. Lo que no llega al *scope*

- **El umbral de tres años** (arts. 2.8 y 2.11.2: «por hijo menor de tres años»). El contrato
  congelado no recibe la edad ni la fecha de nacimiento: el llamador entrega solo los hijos menores
  de tres años a la fecha de devengo, con la base acotada al día del cumpleaños y prorrateado el mes
  (Manual 2025, citado en el comentario del campo). No hay, por tanto, frontera de edad que aseverar
  aquí, y la clase `boundary_dates` no aplica (el ticket no la declara).
- **La calificación del gasto** (art. 2.8, párrafo segundo: factura y medio de pago distinto del
  efectivo). Es una precondición del llamador; el *scope* recibe el gasto ya depurado. Se prueba su
  efecto solo a través de importes (§2 a §9).
- **El reparto en gananciales** y la titularidad de la factura son del llamador; lo que el *scope*
  modela es el reparto «según los gastos justificados por cada contribuyente» del párrafo primero
  (§4 y §11).
- **La escala autonómica** no está en este contrato (§1.5).

## 15. Resumen de cobertura

| Elemento | Dónde |
| :--- | :--- |
| Tipo del 15 % (art. 2.8) | §2 (`$150.00` sobre `$1,000.00`), §3, §4 |
| Tipo del 30 % (art. 2.11.2) | §10 (`$300.00` sobre `$1,000.00`), §11 |
| Tope `$300.00` por hijo | §3 (`$299.99`, `$300.00`, `$300.00`, `$300.00`), §5 (`$450.00`) |
| Tope `$600.00` por hijo | §11 (`$599.99`, `$600.00`, `$600.00`), §13 (`$900.00`) |
| Cruce `$2,000.00` (`tope ÷ tipo`) | §3 (`u−0,01`, `u`, `u+0,01`) y §11 (`u−0,01`, `u`, `u+0,01`) |
| Prorrateo del tope por gastos justificados | §2 (`$75.00`), §4 (`$150.00`, `$225.00`), §11 (`$300.00`, `$450.00`) |
| Incompatibilidad art. 2.11.2 / 2.8 | §12 (`residence… = false` → `$0.00`), §13 (dos *scope* independientes) |
| `negative_money` | §8 (`−$100.00`, `−$200.00`), §13 |
| `zero_divisor` (`total_deductible_expense_for_child`) | §9 (`$0.00`, `$15.00`, `−$1,000.00`), §13 (`$0.00`, `$30.00`) |
| `empty_and_singleton_list` | §6 (`[]` y un elemento), §13 |
| Suelo `$0` de la deducción | §6, §7 (`$0.00` con `$0.00` y `$0.01`), §8 |
| Redondeo al céntimo, mitad al alza | §7 (`$0.01` y `$0.02`), §13 |
| Tres años | §14 (precondición del llamador, no aseverable en este contrato) |
| Escala autonómica y cuota íntegra | §1.5 (fuera de alcance: otro módulo) |
