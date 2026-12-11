> Using Cantabria_health_expense_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CB-06 Deducciones por gastos de enfermedad: honorarios sanitarios, enfermedades raras y esclerosis lateral amiotrófica (art. 2.7)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), artículo **2.7**, apartados 1 (líneas 208-216), 2 (líneas
218-222), 3 (líneas 224-226) y 4 (líneas 228-232). La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/cantabria.json`, con huella
`7b9bdf9ceefe806dad3032364e98e8bd357a54ebc319b54a3a6763d441346e6d`: tres scopes
(`CantabriaHealthExpenseDeduction`, `CantabriaRareDiseaseExpenseDeduction` y
`CantabriaAlsExpenseDeduction`).

## 0. Texto literal del artículo (cita del BOE, sin resumir)

### Art. 2.7.1 — Honorarios profesionales sanitarios (líneas 208-216)

```text
7\. Deducciones por gastos de enfermedad.

1\. El contribuyente se podrá deducir un 10 % de los honorarios profesionales abonados durante el año por la prestación de servicios sanitarios por motivo de enfermedad, salud dental, embarazo y nacimiento de hijos, accidentes e invalidez, tanto propios como de las personas que se incluyan en el mínimo familiar, siempre y cuando estos honorarios no estén cubiertos por la Seguridad Social o en su caso por la Mutua o entidad aseguradora correspondiente del contribuyente.

Esta deducción tendrá un límite anual de 500 euros en tributación individual y 700 en tributación conjunta.

Estos límites se incrementarán en 100 euros en tributación individual cuando el contribuyente sea una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %. En el caso de tributación conjunta el incremento será de 100 euros por cada contribuyente que se encuentre en dicha situación.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.
```

### Art. 2.7.2 — Enfermedades raras (líneas 218-222)

```text
2\. El contribuyente se podrá deducir un 20 % de los gastos tanto propios como de las personas que se incluyan en el mínimo familiar relacionados con el diagnóstico y tratamiento de una enfermedad de las denominadas «raras», incluidas en el Registro Estatal de enfermedades raras creado por Real Decreto 1091/2015, de 4 de diciembre, siempre y cuando estos gastos no estén cubiertos por la Seguridad Social o en su caso por la Mutua o entidad aseguradora correspondiente del contribuyente.

Esta deducción tendrá un límite anual de 1.000 euros en tributación individual y 1.200 en tributación conjunta. Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción por corresponder a gastos relacionados con personas que ambos incluyan en su mínimo familiar su importe se prorrateará entre ellos por partes iguales.

Requisito para la deducción: Que la base liquidable del periodo, después de las reducciones por mínimo personal y familiar sea inferior a 22.946 euros en tributación individual o a 31.485 euros en tributación conjunta.
```

### Art. 2.7.3 — Esclerosis lateral amiotrófica (líneas 224-226)

```text
3\. El contribuyente se podrá deducir un 50 % de los gastos tanto propios como de las personas que se incluyan en el mínimo familiar relacionados con el diagnóstico y tratamiento de la esclerosis lateral amiotrófica, siempre y cuando estos gastos no estén cubiertos por la Seguridad Social o en su caso por la Mutua o entidad aseguradora correspondiente del contribuyente.

Esta deducción tendrá un límite anual de 2.000 euros. Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción por corresponder a gastos relacionados con personas que ambos incluyan en su mínimo familiar su importe se prorrateará entre ellos por partes iguales.
```

### Art. 2.7.4 — Base común de las tres deducciones (líneas 228-232)

```text
4\. En los tres supuestos anteriores de deducciones por gastos de enfermedad la base de esta deducción estará constituida por las cantidades justificadas con factura y satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

No se integrarán en la base de la deducción las primas satisfechas por seguros médicos ni el importe de las prestaciones médicas que sean reintegrables por la seguridad social o las entidades que la sustituyan.

Tampoco se incluirán en la base de la deducción las cantidades satisfechas a asociaciones sin ánimo de lucro declaradas de utilidad pública que disfruten de la deducción por donativos y otras aportaciones reguladas en el apartado 3 del artículo 68 de la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio.
```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 El porcentaje y el tope de cada apartado

| Scope | Artículo | Porcentaje | Tope | ¿Prorrateo? | ¿Requisito de base liquidable? |
| :--- | :--- | ---: | :--- | :--- | :--- |
| `CantabriaHealthExpenseDeduction` | 2.7.1 | 10 % | 500 € individual / 700 € conjunta, +100 € por declarante con discapacidad ≥ 65 % | no | sí: 22.946 € / 31.485 € |
| `CantabriaRareDiseaseExpenseDeduction` | 2.7.2 | 20 % | 1.000 € individual / 1.200 € conjunta | sí, por partes iguales | sí: 22.946 € / 31.485 € |
| `CantabriaAlsExpenseDeduction` | 2.7.3 | 50 % | 2.000 € (sin distinción de modo) | sí, por partes iguales | **no** |

Fórmulas deducidas, con el suelo `$0` de ADR 003 §4.1 y una sola conversión final a `money`
(ADR 003 §3.d.1, mitad al alza):

- 2.7.1: `deducción = max($0, min(tope(mode, discapacitados), 10 % × honorarios))` si
  `taxpayer_income_minus_allowance` cumple el requisito de base liquidable del modo; si no, `$0`.
  `tope = 500 + 100 × declarants_with_disability_at_least_65` en individual y
  `700 + 100 × declarants_with_disability_at_least_65` en conjunta.
- 2.7.2: `deducción = max($0, min(tope(mode), 20 % × gastos) / taxpayers_with_right_for_same_expenses)`
  con el mismo requisito de base liquidable y `tope = 1.000` (individual) o `1.200` (conjunta).
- 2.7.3: `deducción = max($0, min($2,000.00, 50 % × gastos) / taxpayers_with_right_for_same_expenses)`,
  sin requisito de base liquidable.

### 1.2 El requisito de base liquidable es «inferior a», no «igual o inferior»

El párrafo final de los apartados 1 y 2 dice «sea **inferior a** 22.946 euros en tributación
individual o a 31.485 euros en tributación conjunta». «Inferior a U» es `< U` y el valor exacto queda
fuera (ADR 003 §1.1, fila «inferior a U, menor de U»). Por eso el umbral se prueba en `u−0,01`
(cumple), `u` (no cumple) y `u+0,01` (no cumple), y la frontera se prueba en los dos modos de
tributación, porque el umbral cambia con el modo. El apartado 3 (ELA) **no** tiene este requisito: su
texto no menciona base liquidable alguna, y la metadata congelada no recibe ese dato.

### 1.3 El umbral del 65 % no es una entrada de este módulo

El incremento de 100 euros del 2.7.1 exige «un grado de discapacidad igual o superior al 65 %». La
metadata congelada no recibe un grado: recibe un **recuento** de declarantes que ya están en esa
situación (`declarants_with_disability_at_least_65`, `integer`), de modo que la frontera 64 % / 65 %
la resuelve el llamador al acreditar el grado y aquí solo se prueban los recuentos 0, 1 y 2. Es una
decisión del Planner, no del módulo, y por eso el 65 % figura en la tabla de cobertura como umbral
representado por su recuento (ver §19 y la duda del cierre JSON).

### 1.4 El tope y el prorrateo del 2.7.2 y del 2.7.3

El texto pone el límite anual a la deducción y después ordena que, cuando dos declarantes tengan
derecho por la misma persona de su mínimo familiar, «su importe se prorrateará entre ellos por partes
iguales». La lectura que este fichero adopta es que el importe que se reparte es la deducción ya
acotada por su límite, de modo que los dos declarantes se reparten una sola deducción. Los casos de
§13 y §17 están elegidos para que **las dos lecturas posibles coincidan** (el importe sin tope no
supera el límite, o lo iguala justo), de manera que ningún valor esperado de este fichero depende de
esa elección; el único punto donde las dos lecturas discrepan se eleva como duda en el cierre JSON y
no se asevera aquí.

### 1.5 Lo que este ticket no tiene

- **No hay escala autonómica**: los tres scopes reciben la base ya resuelta como importes de entrada.
  Los tramos de escala y la columna «cuota íntegra» del cuadro del BOE son del ticket
  `Cantabria_scale`, no de este.
- **No hay `label` ni `exception`**: los tres apartados son deducciones independientes y acumulables,
  y ningún precepto del art. 2.7 hace prevalecer un supuesto sobre otro. No hay, por tanto, cadena de
  excepciones que probar; lo único que se puede probar es que cada scope devuelve su propio importe
  con las mismas entradas (§5, §6 y §11 enfrentan los dos modos sobre el mismo gasto).
- **No hay listas** en la metadata congelada, así que la clase `empty_and_singleton_list` no aplica.
- **No hay fechas**: el art. 2.7 habla de «durante el año», que es el período impositivo, y la
  metadata no recibe ni fechas ni edades, de modo que la clase `boundary_dates` tampoco aplica.

## 2. Art. 2.7.1 — el 10 % y el céntimo

Base liquidable `$0.00` (cumple el requisito en los dos modos) y sin declarantes con discapacidad.
El producto 10 % × honorarios se arrastra en `decimal` y se convierte una sola vez a `money`.

| Honorarios | 10 % exacto | Redondeo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0 | cero | $0.00 |
| 0,04 | 0,004 | por debajo de medio céntimo | $0.00 |
| 0,05 | 0,005 | mitad al alza | $0.01 |
| 0,10 | 0,010 | exacto | $0.01 |
| 1.000,00 | 100,00 | exacto | $100.00 |
| 1.234,54 | 123,454 | por debajo de medio céntimo | $123.45 |
| 1.234,55 | 123,455 | mitad al alza | $123.46 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Zero_Fees:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Zero_Fees:
  # Punto 0 del umbral del 10 %: 10 % × 0,00 = 0,00 y el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.health_service_fees_paid equals $0.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_One_Cent:
  # 10 % × 0,10 = 0,010 → $0.01.
  definition result.health_service_fees_paid equals $0.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Below_Half_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Below_Half_Cent:
  # 10 % × 0,04 = 0,004, que no llega a medio céntimo → $0.00 (no $0.01).
  definition result.health_service_fees_paid equals $0.04
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Half_Cent_Up:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Half_Cent_Up:
  # 10 % × 0,05 = 0,005 exactos: la mitad se va al alza → $0.01 (ADR 003 §3.d.4).
  definition result.health_service_fees_paid equals $0.05
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Exact_Ten_Percent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Exact_Ten_Percent:
  # 10 % × 1.000,00 = 100,00 exactos, muy por debajo del tope de 500 €.
  definition result.health_service_fees_paid equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Ten_Percent_Rounds_Down:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Ten_Percent_Rounds_Down:
  # 10 % × 1.234,54 = 123,454 → $123.45 y no $123.46.
  definition result.health_service_fees_paid equals $1,234.54
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $123.45
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Ten_Percent_Rounds_Half_Up:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Ten_Percent_Rounds_Half_Up:
  # 10 % × 1.234,55 = 123,455 exactos: mitad al alza → $123.46 y no $123.45.
  definition result.health_service_fees_paid equals $1,234.55
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $123.46
```

## 3. Art. 2.7.1 — frontera del tope de 500 € en tributación individual

`u = $500.00`. El tope no es un umbral de entrada: recorta la deducción. Por eso `u−0,01` y `u` se
observan como salidas de la propia combinación individual, y `u+0,01` (500,01 antes del tope) solo se
puede ver como salida recortada.

| Honorarios | 10 % exacto | Regla | Esperado |
| ---: | ---: | :--- | ---: |
| 2.000,00 | 200,00 | bajo el tope | $200.00 |
| 4.999,90 | 499,99 | `u−0,01`, justo bajo el tope | $499.99 |
| 5.000,00 | 500,00 | `u` exacto | $500.00 |
| 5.000,05 | 500,005 → 500,01 | `u+0,01` antes del tope: el tope recorta 0,01 | $500.00 |
| 5.000,10 | 500,01 | igual que el anterior, sin ambigüedad de céntimo | $500.00 |
| 6.000,00 | 600,00 | muy por encima del tope | $500.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Under_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Under_Cap:
  # 10 % × 2.000,00 = 200,00, por debajo del tope: el tope no se toca.
  definition result.health_service_fees_paid equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_Minus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_Minus_One_Cent:
  # u − 0,01 del tope: 10 % × 4.999,90 = 499,99 → $499.99.
  definition result.health_service_fees_paid equals $4,999.90
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $499.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_At_500:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_At_500:
  # u del tope: 10 % × 5.000,00 = 500,00 = «un límite anual de 500 euros» → $500.00.
  definition result.health_service_fees_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_Plus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_Plus_One_Cent:
  # u + 0,01 del tope antes de aplicar: 10 % × 5.000,05 = 500,005 → 500,01 en la
  # única conversión a money; el tope de 500,00 recorta ese céntimo → $500.00.
  definition result.health_service_fees_paid equals $5,000.05
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_Plus_Ten_Cents:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Cap_Plus_Ten_Cents:
  # 10 % × 5.000,10 = 500,01 exactos: el tope recorta exactamente un céntimo → $500.00.
  definition result.health_service_fees_paid equals $5,000.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Far_Above_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Far_Above_Cap:
  # 10 % × 6.000,00 = 600,00: el tope individual recorta 100,00 → $500.00.
  definition result.health_service_fees_paid equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $500.00
```

## 4. Art. 2.7.1 — frontera del requisito de base liquidable: 22.946 € en individual

Honorarios `$5,000.00` (deducción de 500,00 antes del requisito), sin discapacidad. «Inferior a»
es `<` estricto: 22.946,00 queda fuera (ADR 003 §1.1).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Individual_Under:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Individual_Under:
  # u − 0,01: 22.945,99 < 22.946,00, el requisito se cumple → 10 % × 5.000,00 = $500.00.
  definition result.health_service_fees_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  assertion result.health_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Individual_At_22946:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Individual_At_22946:
  # u: 22.946,00 no es «inferior a 22.946», luego no hay derecho: $0.00 y no $500.00.
  definition result.health_service_fees_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Individual_Over:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Individual_Over:
  # u + 0,01: 22.946,01 tampoco → $0.00.
  definition result.health_service_fees_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Zero_Meets:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Zero_Meets:
  # Base liquidable cero: 0,00 < 22.946,00, el requisito se cumple → $500.00.
  definition result.health_service_fees_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $500.00
```

## 5. Art. 2.7.1 — frontera del tope de 700 € en tributación conjunta y el modo

`u = $700.00`. La base liquidable se fija muy por debajo de 31.485 € para aislar el tope del modo.

| Honorarios | 10 % exacto | Modo | Esperado |
| ---: | ---: | :--- | ---: |
| 6.999,90 | 699,99 | conjunta | $699.99 |
| 7.000,00 | 700,00 | conjunta | $700.00 |
| 7.000,10 | 700,01 | conjunta | $700.00 |
| 5.500,00 | 550,00 | conjunta | $550.00 |
| 5.500,00 | 550,00 | individual | $500.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_Minus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_Minus_One_Cent:
  # u − 0,01 del tope conjunto: 10 % × 6.999,90 = 699,99 → $699.99.
  definition result.health_service_fees_paid equals $6,999.90
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $699.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_At_700:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_At_700:
  # u del tope conjunto: 10 % × 7.000,00 = 700,00 = «700 en tributación conjunta».
  definition result.health_service_fees_paid equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_Plus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_Plus_One_Cent:
  # u + 0,01 del tope antes de aplicar: 10 % × 7.000,10 = 700,01 → el tope recorta → $700.00.
  definition result.health_service_fees_paid equals $7,000.10
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_Not_Individual_Cap:
  output joint_result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
  output individual_result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_Cap_Not_Individual_Cap:
  # Los mismos 5.500,00 en los dos modos: en conjunta 10 % = 550,00 cabe bajo el tope de
  # 700 → $550.00; en individual el tope de 500 recorta 50,00 → $500.00. Un módulo que
  # aplicara siempre el tope individual devolvería $500.00 en los dos.
  definition joint_result.health_service_fees_paid equals $5,500.00
  definition joint_result.filing_mode equals Joint
  definition joint_result.declarants_with_disability_at_least_65 equals 0
  definition joint_result.taxpayer_income_minus_allowance equals $0.00
  definition individual_result.health_service_fees_paid equals $5,500.00
  definition individual_result.filing_mode equals Individual
  definition individual_result.declarants_with_disability_at_least_65 equals 0
  definition individual_result.taxpayer_income_minus_allowance equals $0.00
  assertion joint_result.health_expense_deduction = $550.00
  assertion individual_result.health_expense_deduction = $500.00
```

## 6. Art. 2.7.1 — frontera del requisito de base liquidable: 31.485 € en conjunta

Honorarios `$7,000.00` (700,00 antes del requisito), sin discapacitados.

| Base liquidable | Modo | Requisito | Esperado |
| ---: | :--- | :--- | ---: |
| 31.484,99 | conjunta | cumple | $700.00 |
| 31.485,00 | conjunta | no cumple | $0.00 |
| 31.485,01 | conjunta | no cumple | $0.00 |
| 30.000,00 | conjunta | cumple | $700.00 |
| 30.000,00 | individual | no cumple (30.000 ≥ 22.946) | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_Under:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_Under:
  # u − 0,01: 31.484,99 < 31.485,00 → 10 % × 7.000,00 = $700.00.
  definition result.health_service_fees_paid equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.health_expense_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_At_31485:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_At_31485:
  # u: 31.485,00 no es «inferior a 31.485» → $0.00.
  definition result.health_service_fees_paid equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_Over:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_Over:
  # u + 0,01: 31.485,01 tampoco → $0.00.
  definition result.health_service_fees_paid equals $7,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_Threshold_Not_Individual:
  output joint_result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
  output individual_result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Income_Joint_Threshold_Not_Individual:
  # La misma base liquidable de 30.000,00 en los dos modos: en conjunta cumple el
  # requisito (30.000,00 < 31.485,00) y da $700.00; en individual no (30.000,00 no es
  # inferior a 22.946,00) y da $0.00. Un módulo que usara el umbral individual en
  # conjunta devolvería $0.00 en conjunta.
  definition joint_result.health_service_fees_paid equals $7,000.00
  definition joint_result.filing_mode equals Joint
  definition joint_result.declarants_with_disability_at_least_65 equals 0
  definition joint_result.taxpayer_income_minus_allowance equals $30,000.00
  definition individual_result.health_service_fees_paid equals $7,000.00
  definition individual_result.filing_mode equals Individual
  definition individual_result.declarants_with_disability_at_least_65 equals 0
  definition individual_result.taxpayer_income_minus_allowance equals $30,000.00
  assertion joint_result.health_expense_deduction = $700.00
  assertion individual_result.health_expense_deduction = $0.00
```

## 7. Art. 2.7.1 — incremento de 100 € por declarante con discapacidad ≥ 65 %

«Estos límites se incrementarán en 100 euros en tributación individual cuando el contribuyente sea
una persona con discapacidad y acredite un grado de discapacidad igual o superior al 65 %. En el caso
de tributación conjunta el incremento será de 100 euros por cada contribuyente que se encuentre en
dicha situación.» Topes resultantes: individual 500 (0) y 600 (1); conjunta 700 (0), 800 (1) y 900 (2).

| Honorarios | Modo | Discapacitados | Tope | 10 % exacto | Esperado |
| ---: | :--- | ---: | ---: | ---: | ---: |
| 5.500,00 | individual | 0 | 500 | 550,00 | $500.00 |
| 5.500,00 | individual | 1 | 600 | 550,00 | $550.00 |
| 5.999,90 | individual | 1 | 600 | 599,99 | $599.99 |
| 6.000,00 | individual | 1 | 600 | 600,00 | $600.00 |
| 6.000,10 | individual | 1 | 600 | 600,01 | $600.00 |
| 7.999,90 | conjunta | 1 | 800 | 799,99 | $799.99 |
| 8.000,00 | conjunta | 1 | 800 | 800,00 | $800.00 |
| 8.000,10 | conjunta | 1 | 800 | 800,01 | $800.00 |
| 8.500,00 | conjunta | 1 | 800 | 850,00 | $800.00 |
| 8.500,00 | conjunta | 2 | 900 | 850,00 | $850.00 |
| 9.000,00 | conjunta | 1 | 800 | 900,00 | $800.00 |
| 9.000,00 | conjunta | 2 | 900 | 900,00 | $900.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_No_Disability_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_No_Disability_Cap:
  # Sin declarantes con discapacidad el tope individual se queda en 500: 10 % de
  # 5.500,00 = 550,00 se recorta a $500.00.
  definition result.health_service_fees_paid equals $5,500.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_One_Disability_Increment:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_One_Disability_Increment:
  # Un declarante con grado ≥ 65 %: tope 500 + 100 = 600, y 10 % de 5.500,00 = 550,00
  # cabe entero → $550.00. Es el caso que discrimina el incremento del párrafo tercero.
  definition result.health_service_fees_paid equals $5,500.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $550.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Incremented_Cap_Minus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Incremented_Cap_Minus_One_Cent:
  # u − 0,01 del tope incrementado (600): 10 % × 5.999,90 = 599,99 → $599.99.
  definition result.health_service_fees_paid equals $5,999.90
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $599.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Incremented_Cap_At_600:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Incremented_Cap_At_600:
  # u del tope incrementado: 10 % × 6.000,00 = 600,00 = 500 + 100 → $600.00.
  definition result.health_service_fees_paid equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Individual_Incremented_Cap_Plus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Individual_Incremented_Cap_Plus_One_Cent:
  # u + 0,01: 10 % × 6.000,10 = 600,01 y el tope de 600 recorta el céntimo → $600.00.
  definition result.health_service_fees_paid equals $6,000.10
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_One_Disability_Cap_Minus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_One_Disability_Cap_Minus_One_Cent:
  # Tope conjunto con un declarante con grado ≥ 65 %: 700 + 100 = 800. u − 0,01:
  # 10 % × 7.999,90 = 799,99 → $799.99.
  definition result.health_service_fees_paid equals $7,999.90
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $799.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_One_Disability_Cap_At_800:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_One_Disability_Cap_At_800:
  # u: 10 % × 8.000,00 = 800,00 = 700 + 100 × 1 → $800.00.
  definition result.health_service_fees_paid equals $8,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_One_Disability_Cap_Plus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_One_Disability_Cap_Plus_One_Cent:
  # u + 0,01: 10 % × 8.000,10 = 800,01 → el tope de 800 recorta → $800.00.
  definition result.health_service_fees_paid equals $8,000.10
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_Same_Fees_One_Vs_Two:
  output one_disability scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
  output two_disabilities scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_Same_Fees_One_Vs_Two:
  # Los mismos 8.500,00 (10 % = 850,00) con dos declarantes con grado ≥ 65 % en vez de
  # uno: tope 700 + 200 = 900, luego 850,00 cabe entero → $850.00, frente a $800.00 con
  # un solo declarante. Es el «por cada contribuyente» del párrafo tercero.
  definition one_disability.health_service_fees_paid equals $8,500.00
  definition one_disability.filing_mode equals Joint
  definition one_disability.declarants_with_disability_at_least_65 equals 1
  definition one_disability.taxpayer_income_minus_allowance equals $0.00
  definition two_disabilities.health_service_fees_paid equals $8,500.00
  definition two_disabilities.filing_mode equals Joint
  definition two_disabilities.declarants_with_disability_at_least_65 equals 2
  definition two_disabilities.taxpayer_income_minus_allowance equals $0.00
  assertion one_disability.health_expense_deduction = $800.00
  assertion two_disabilities.health_expense_deduction = $850.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Joint_Two_Disabilities_Cap_At_900:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Joint_Two_Disabilities_Cap_At_900:
  # Dos declarantes con grado ≥ 65 % en conjunta: tope 700 + 100 × 2 = 900 y
  # 10 % × 9.000,00 = 900,00 exactos → $900.00 (con uno solo serían $800.00, §7).
  definition result.health_service_fees_paid equals $9,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $900.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Disabled_But_Income_At_Limit:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Disabled_But_Income_At_Limit:
  # El incremento del tope no exime del requisito de base liquidable: con 22.946,00 la
  # deducción es $0.00 aunque el tope sea 600 y los honorarios 6.000,00.
  definition result.health_service_fees_paid equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  assertion result.health_expense_deduction = $0.00
```

## 8. Art. 2.7.1 — clase `negative_money`

Un honorario negativo es una entrada fuera de dominio; la deducción es una minoración y nunca puede
ser negativa, así que la salida se acota en `$0` (ADR 003 §4.1, regla de las deducciones de la Oleada 2).

| Honorarios | Base liquidable | Modo | Discapacitados | Esperado |
| ---: | ---: | :--- | ---: | ---: |
| −0,01 | 0,00 | individual | 0 | $0.00 |
| −1.000,00 | 0,00 | individual | 0 | $0.00 |
| −0,01 | −0,01 | individual | 0 | $0.00 |
| 5.000,00 | −100.000,00 | individual | 0 | $500.00 |
| −5.000,00 | 31.485,00 | conjunta | 2 | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Negative_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Negative_One_Cent:
  # 10 % × (−0,01) = −0,001: el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.health_service_fees_paid equals -$0.01
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Negative_Thousand:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Negative_Thousand:
  # 10 % × (−1.000,00) = −100,00 → $0.00, nunca −$100.00.
  definition result.health_service_fees_paid equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Both_Negative:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Both_Negative:
  # Honorarios y base liquidable negativos: la base cumple el requisito (−0,01 < 22.946,00)
  # y la deducción se queda en el suelo → $0.00.
  definition result.health_service_fees_paid equals -$0.01
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals -$0.01
  assertion result.health_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Negative_Income_Meets:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Negative_Income_Meets:
  # Base liquidable −100.000,00: es inferior a 22.946,00, luego el requisito se cumple y
  # la deducción es 10 % × 5.000,00 = $500.00. El módulo no acota la base, solo la deducción.
  definition result.health_service_fees_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.declarants_with_disability_at_least_65 equals 0
  definition result.taxpayer_income_minus_allowance equals -$100,000.00
  assertion result.health_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art271_Negative_Joint_At_Income_Limit:
  output result scope Cantabria_health_expense_deductions.CantabriaHealthExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art271_Negative_Joint_At_Income_Limit:
  # Honorarios −5.000,00 en conjunta con dos declarantes con grado ≥ 65 % (tope 900) y la
  # base liquidable justo en el límite (31.485,00 < 31.485,00 es falso): $0.00 por las dos
  # vías, el requisito y el suelo.
  definition result.health_service_fees_paid equals -$5,000.00
  definition result.filing_mode equals Joint
  definition result.declarants_with_disability_at_least_65 equals 2
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.health_expense_deduction = $0.00
```

## 9. Art. 2.7.2 — el 20 % y el céntimo

Base liquidable `$0.00`, un solo contribuyente con derecho (`taxpayers_with_right_for_same_expenses
= 1`, el caso «de un solo elemento» del prorrateo). El producto 20 % × gastos se arrastra en
`decimal` y se convierte una sola vez a `money`.

| Gastos | 20 % exacto | Redondeo | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0 | cero | $0.00 |
| 0,02 | 0,004 | por debajo de medio céntimo | $0.00 |
| 0,03 | 0,006 | por encima de medio céntimo | $0.01 |
| 0,05 | 0,010 | exacto | $0.01 |
| 1.234,55 | 246,910 | exacto | $246.91 |
| 1.234,57 | 246,914 | por debajo de medio céntimo | $246.91 |
| 1.234,58 | 246,916 | por encima de medio céntimo | $246.92 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Zero_Expenses:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Zero_Expenses:
  # Punto 0 del umbral del 20 %: 20 % × 0,00 = 0,00 → $0.00.
  definition result.rare_disease_expenses_paid equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Below_Half_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Below_Half_Cent:
  # 20 % × 0,02 = 0,004 → $0.00.
  definition result.rare_disease_expenses_paid equals $0.02
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Above_Half_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Above_Half_Cent:
  # 20 % × 0,03 = 0,006 → $0.01.
  definition result.rare_disease_expenses_paid equals $0.03
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_One_Cent:
  # 20 % × 0,05 = 0,010 exactos → $0.01.
  definition result.rare_disease_expenses_paid equals $0.05
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Exact_Twenty_Percent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Exact_Twenty_Percent:
  # 20 % × 1.234,55 = 246,910 → $246.91.
  definition result.rare_disease_expenses_paid equals $1,234.55
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Twenty_Percent_Rounds_Down:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Twenty_Percent_Rounds_Down:
  # 20 % × 1.234,57 = 246,914 → $246.91 y no $246.92.
  definition result.rare_disease_expenses_paid equals $1,234.57
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Twenty_Percent_Rounds_Up:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Twenty_Percent_Rounds_Up:
  # 20 % × 1.234,58 = 246,916 → $246.92.
  definition result.rare_disease_expenses_paid equals $1,234.58
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $246.92
```

## 10. Art. 2.7.2 — frontera del tope de 1.000 € en tributación individual

`u = $1,000.00`, un solo contribuyente con derecho.

| Gastos | 20 % exacto | Regla | Esperado |
| ---: | ---: | :--- | ---: |
| 2.000,00 | 400,00 | muy por debajo del tope | $400.00 |
| 4.999,95 | 999,99 | `u−0,01` | $999.99 |
| 5.000,00 | 1.000,00 | `u` exacto | $1,000.00 |
| 5.000,05 | 1.000,01 | `u+0,01` antes del tope: recorta 0,01 | $1,000.00 |
| 6.000,00 | 1.200,00 | el tope recorta 200,00 | $1,000.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Individual_Under_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Individual_Under_Cap:
  # 20 % × 2.000,00 = 400,00, por debajo del tope de 1.000 → $400.00.
  definition result.rare_disease_expenses_paid equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Individual_Cap_Minus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Individual_Cap_Minus_One_Cent:
  # u − 0,01 del tope: 20 % × 4.999,95 = 999,99 → $999.99.
  definition result.rare_disease_expenses_paid equals $4,999.95
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $999.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Individual_Cap_At_1000:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Individual_Cap_At_1000:
  # u del tope: 20 % × 5.000,00 = 1.000,00 = «un límite anual de 1.000 euros» → $1,000.00.
  definition result.rare_disease_expenses_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Individual_Cap_Plus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Individual_Cap_Plus_One_Cent:
  # u + 0,01: 20 % × 5.000,05 = 1.000,01 y el tope recorta el céntimo → $1,000.00.
  definition result.rare_disease_expenses_paid equals $5,000.05
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Individual_Far_Above_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Individual_Far_Above_Cap:
  # 20 % × 6.000,00 = 1.200,00: el tope individual recorta 200,00 → $1,000.00.
  definition result.rare_disease_expenses_paid equals $6,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $1,000.00
```

## 11. Art. 2.7.2 — frontera del tope de 1.200 € en tributación conjunta y el modo

`u = $1,200.00`.

| Gastos | 20 % exacto | Modo | Esperado |
| ---: | ---: | :--- | ---: |
| 5.000,00 | 1.000,00 | conjunta | $1,000.00 |
| 5.999,95 | 1.199,99 | conjunta | $1,199.99 |
| 6.000,00 | 1.200,00 | conjunta | $1,200.00 |
| 6.000,05 | 1.200,01 | conjunta | $1,200.00 |
| 6.000,00 | 1.200,00 | individual | $1,000.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Joint_Under_Individual_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Joint_Under_Individual_Cap:
  # 20 % × 5.000,00 = 1.000,00 en conjunta: no llega al tope de 1.200 → $1,000.00. Es el
  # caso que descarta que se aplique el tope individual en conjunta con gastos bajos.
  definition result.rare_disease_expenses_paid equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_Minus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_Minus_One_Cent:
  # u − 0,01 del tope conjunto: 20 % × 5.999,95 = 1.199,99 → $1,199.99.
  definition result.rare_disease_expenses_paid equals $5,999.95
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $1,199.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_At_1200:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_At_1200:
  # u del tope conjunto: 20 % × 6.000,00 = 1.200,00 = «1.200 en tributación conjunta».
  definition result.rare_disease_expenses_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_Plus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_Plus_One_Cent:
  # u + 0,01: 20 % × 6.000,05 = 1.200,01 → el tope recorta el céntimo → $1,200.00.
  definition result.rare_disease_expenses_paid equals $6,000.05
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_Not_Individual_Cap:
  output joint_result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
  output individual_result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Joint_Cap_Not_Individual_Cap:
  # Los mismos 6.000,00 de gastos: en conjunta el tope es 1.200 y la deducción llega
  # entera → $1,200.00; en individual el tope de 1.000 recorta 200,00 → $1,000.00.
  definition joint_result.rare_disease_expenses_paid equals $6,000.00
  definition joint_result.filing_mode equals Joint
  definition joint_result.taxpayers_with_right_for_same_expenses equals 1
  definition joint_result.taxpayer_income_minus_allowance equals $0.00
  definition individual_result.rare_disease_expenses_paid equals $6,000.00
  definition individual_result.filing_mode equals Individual
  definition individual_result.taxpayers_with_right_for_same_expenses equals 1
  definition individual_result.taxpayer_income_minus_allowance equals $0.00
  assertion joint_result.rare_disease_expense_deduction = $1,200.00
  assertion individual_result.rare_disease_expense_deduction = $1,000.00
```

## 12. Art. 2.7.2 — frontera del requisito de base liquidable (22.946 € y 31.485 €)

El párrafo final del apartado 2 repite el requisito del apartado 1, con los mismos dos umbrales.
Gastos `$5,000.00` en individual (1.000,00) y `$6,000.00` en conjunta (1.200,00), un solo
contribuyente con derecho.

| Base liquidable | Modo | Requisito | Esperado |
| ---: | :--- | :--- | ---: |
| 22.945,99 | individual | cumple | $1,000.00 |
| 22.946,00 | individual | no cumple | $0.00 |
| 22.946,01 | individual | no cumple | $0.00 |
| 31.484,99 | conjunta | cumple | $1,200.00 |
| 31.485,00 | conjunta | no cumple | $0.00 |
| 31.485,01 | conjunta | no cumple | $0.00 |
| 30.000,00 | conjunta | cumple | $1,000.00 |
| 30.000,00 | individual | no cumple | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Income_Individual_Under:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Income_Individual_Under:
  # u − 0,01: 22.945,99 < 22.946,00 → 20 % × 5.000,00 = $1,000.00.
  definition result.rare_disease_expenses_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $22,945.99
  assertion result.rare_disease_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Income_Individual_At_22946:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Income_Individual_At_22946:
  # u: 22.946,00 no es «inferior a 22.946» → $0.00.
  definition result.rare_disease_expenses_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.00
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Income_Individual_Over:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Income_Individual_Over:
  # u + 0,01: 22.946,01 → $0.00.
  definition result.rare_disease_expenses_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $22,946.01
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Income_Joint_Under:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Income_Joint_Under:
  # u − 0,01 en conjunta: 31.484,99 < 31.485,00 → 20 % × 6.000,00 = $1,200.00.
  definition result.rare_disease_expenses_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $31,484.99
  assertion result.rare_disease_expense_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Income_Joint_At_31485:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Income_Joint_At_31485:
  # u: 31.485,00 no es «inferior a 31.485» → $0.00.
  definition result.rare_disease_expenses_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Income_Joint_Over:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Income_Joint_Over:
  # u + 0,01: 31.485,01 → $0.00.
  definition result.rare_disease_expenses_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $31,485.01
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Income_Threshold_By_Mode:
  output joint_result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
  output individual_result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Income_Threshold_By_Mode:
  # Base liquidable 30.000,00 en los dos modos con los mismos 5.000,00 de gastos: en
  # conjunta cumple (30.000,00 < 31.485,00) → $1,000.00; en individual no cumple
  # (30.000,00 ≥ 22.946,00) → $0.00.
  definition joint_result.rare_disease_expenses_paid equals $5,000.00
  definition joint_result.filing_mode equals Joint
  definition joint_result.taxpayers_with_right_for_same_expenses equals 1
  definition joint_result.taxpayer_income_minus_allowance equals $30,000.00
  definition individual_result.rare_disease_expenses_paid equals $5,000.00
  definition individual_result.filing_mode equals Individual
  definition individual_result.taxpayers_with_right_for_same_expenses equals 1
  definition individual_result.taxpayer_income_minus_allowance equals $30,000.00
  assertion joint_result.rare_disease_expense_deduction = $1,000.00
  assertion individual_result.rare_disease_expense_deduction = $0.00
```

## 13. Art. 2.7.2 — prorrateo «por partes iguales» y divisor cero

«Cuando dos contribuyentes declarantes tengan derecho a la aplicación de esta deducción […] su
importe se prorrateará entre ellos por partes iguales.» El divisor entra protegido con
`Integer.max of (n, 1)` (la precondición del contrato es `>= 1`), y la división se hace dentro de la
cadena `decimal`, antes del único redondeo. Todos los casos de esta sección tienen el importe sin
tope por debajo del límite de 1.000 €, de modo que las dos lecturas del prorrateo coinciden.

| Gastos | Divisor | 20 % exacto | Reparto | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 2.000,00 | 1 | 400,00 | un solo contribuyente | $400.00 |
| 2.000,00 | 2 | 400,00 | 400 ÷ 2 = 200,00 | $200.00 |
| 2.000,00 | 3 | 400,00 | 400 ÷ 3 = 133,333… | $133.33 |
| 2.000,00 | 4 | 400,00 | 400 ÷ 4 = 100,00 | $100.00 |
| 2.000,00 | 0 | 400,00 | divisor protegido a 1 | $400.00 |
| 1.234,55 | 2 | 246,91 | 246,91 ÷ 2 = 123,455 | $123.46 |
| 1.000,00 | 3 | 200,00 | 200 ÷ 3 = 66,666… | $66.67 |
| 0,05 | 2 | 0,01 | 0,01 ÷ 2 = 0,005 | $0.01 |
| 6.000,00 | 2 (conjunta) | 1.200,00 | 1.200 ÷ 2 = 600,00 | $600.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Single_Taxpayer:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Single_Taxpayer:
  # Caso de un solo elemento de la lista de derechohabientes: 20 % × 2.000,00 ÷ 1 = $400.00.
  definition result.rare_disease_expenses_paid equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Two_Taxpayers:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Two_Taxpayers:
  # «entre ellos por partes iguales»: 20 % × 2.000,00 = 400,00 ÷ 2 → $200.00.
  definition result.rare_disease_expenses_paid equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 2
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Three_Taxpayers:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Three_Taxpayers:
  # Tres derechohabientes: 400,00 ÷ 3 = 133,333…, que la única conversión a money lleva a
  # $133.33 (no a $133.34 ni a $133.32).
  definition result.rare_disease_expenses_paid equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 3
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $133.33
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Four_Taxpayers:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Four_Taxpayers:
  # Cuatro derechohabientes: 400,00 ÷ 4 = 100,00 exactos → $100.00.
  definition result.rare_disease_expenses_paid equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 4
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Half_Cent_Up:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Half_Cent_Up:
  # 20 % × 1.234,55 = 246,91 y 246,91 ÷ 2 = 123,455 exactos: mitad al alza → $123.46.
  definition result.rare_disease_expenses_paid equals $1,234.55
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 2
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Chain_One_Round:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Chain_One_Round:
  # Cadena completa en decimal: 20 % × 1.000,00 = 200,00 ÷ 3 = 66,666… → $66.67. El único
  # redondeo es el final (ADR 003 §3.d.1).
  definition result.rare_disease_expenses_paid equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 3
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $66.67
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Two_Cents:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_Two_Cents:
  # 20 % × 0,05 = 0,01 y 0,01 ÷ 2 = 0,005: mitad al alza → $0.01, y nunca $0.00.
  definition result.rare_disease_expenses_paid equals $0.05
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 2
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Zero_Divisor:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Zero_Divisor:
  # Clase zero_divisor sobre `taxpayers_with_right_for_same_expenses`: el divisor se acota
  # con Integer.max of (n, 1) y con cero se comporta como un solo derechohabiente:
  # 20 % × 2.000,00 ÷ 1 = $400.00, sin excepción de división por cero.
  definition result.rare_disease_expenses_paid equals $2,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 0
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Prorate_At_Joint_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Prorate_At_Joint_Cap:
  # Dos derechohabientes en conjunta con gastos que llegan justo al tope: 20 % × 6.000,00
  # = 1.200,00 = tope, ÷ 2 = 600,00 → $600.00. Las dos lecturas del prorrateo dan lo
  # mismo porque el importe iguala el límite y no lo supera.
  definition result.rare_disease_expenses_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 2
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $600.00
```

## 14. Art. 2.7.2 — clase `negative_money`

| Gastos | Divisor | Base liquidable | Modo | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| −0,01 | 1 | 0,00 | individual | $0.00 |
| −5.000,00 | 2 | 0,00 | individual | $0.00 |
| 5.000,00 | 2 | −1.000,00 | individual | $500.00 |
| −0,01 | 0 | 31.485,00 | conjunta | $0.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Negative_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Negative_One_Cent:
  # 20 % × (−0,01) = −0,002: el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.rare_disease_expenses_paid equals -$0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 1
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Negative_Prorated:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Negative_Prorated:
  # 20 % × (−5.000,00) = −1.000,00, ÷ 2 = −500,00 → $0.00, nunca −$500.00.
  definition result.rare_disease_expenses_paid equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 2
  definition result.taxpayer_income_minus_allowance equals $0.00
  assertion result.rare_disease_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Negative_Income_Meets:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Negative_Income_Meets:
  # Base liquidable −1.000,00: inferior a 22.946,00, luego el requisito se cumple y la
  # deducción es 20 % × 5.000,00 ÷ 2 = $500.00.
  definition result.rare_disease_expenses_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_with_right_for_same_expenses equals 2
  definition result.taxpayer_income_minus_allowance equals -$1,000.00
  assertion result.rare_disease_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art272_Negative_With_Zero_Divisor_At_Limit:
  output result scope Cantabria_health_expense_deductions.CantabriaRareDiseaseExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art272_Negative_With_Zero_Divisor_At_Limit:
  # Las dos entradas fuera de dominio a la vez, en conjunta y con la base liquidable justo
  # en el límite (31.485,00 no es inferior a 31.485,00): $0.00 por el requisito y por el
  # suelo, sin excepción de división por cero.
  definition result.rare_disease_expenses_paid equals -$0.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_with_right_for_same_expenses equals 0
  definition result.taxpayer_income_minus_allowance equals $31,485.00
  assertion result.rare_disease_expense_deduction = $0.00
```

## 15. Art. 2.7.3 — el 50 % y el céntimo

Un solo contribuyente con derecho. El apartado 3 no tiene requisito de base liquidable: el scope no
recibe ese dato y por eso estos casos no pueden fallar por la base.

| Gastos | 50 % exacto | Regla | Esperado |
| ---: | ---: | :--- | ---: |
| 0,00 | 0 | cero | $0.00 |
| 0,01 | 0,005 | mitad al alza | $0.01 |
| 0,02 | 0,010 | exacto | $0.01 |
| 0,03 | 0,015 | mitad al alza | $0.02 |
| 1.234,53 | 617,265 | mitad al alza | $617.27 |
| 1.234,55 | 617,275 | mitad al alza | $617.28 |
| 1.234,57 | 617,285 | mitad al alza | $617.29 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Zero_Expenses:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Zero_Expenses:
  # Punto 0 del umbral del 50 %: 50 % × 0,00 = 0,00 → $0.00.
  definition result.als_expenses_paid equals $0.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Half_Cent_Up:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Half_Cent_Up:
  # 50 % × 0,01 = 0,005 exactos: mitad al alza → $0.01.
  definition result.als_expenses_paid equals $0.01
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_One_Cent:
  # 50 % × 0,02 = 0,010 exactos → $0.01.
  definition result.als_expenses_paid equals $0.02
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Two_Cents:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Two_Cents:
  # 50 % × 0,03 = 0,015 exactos: mitad al alza → $0.02, y no $0.01.
  definition result.als_expenses_paid equals $0.03
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Fifty_Percent_Half_Up_265:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Fifty_Percent_Half_Up_265:
  # 50 % × 1.234,53 = 617,265 exactos → $617.27.
  definition result.als_expenses_paid equals $1,234.53
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $617.27
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Fifty_Percent_Half_Up_275:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Fifty_Percent_Half_Up_275:
  # 50 % × 1.234,55 = 617,275 exactos → $617.28.
  definition result.als_expenses_paid equals $1,234.55
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $617.28
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Fifty_Percent_Half_Up_285:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Fifty_Percent_Half_Up_285:
  # 50 % × 1.234,57 = 617,285 exactos → $617.29.
  definition result.als_expenses_paid equals $1,234.57
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $617.29
```

## 16. Art. 2.7.3 — frontera del tope de 2.000 € (único, sin distinción de modo)

`u = $2,000.00`. El apartado 3 no distingue individual de conjunta: el tope es el mismo y el scope no
recibe `filing_mode`.

| Gastos | 50 % exacto | Regla | Esperado |
| ---: | ---: | :--- | ---: |
| 2.000,00 | 1.000,00 | muy por debajo del tope | $1,000.00 |
| 3.999,98 | 1.999,99 | `u−0,01` | $1,999.99 |
| 4.000,00 | 2.000,00 | `u` exacto | $2,000.00 |
| 4.000,02 | 2.000,01 | `u+0,01` antes del tope: recorta 0,01 | $2,000.00 |
| 10.000,00 | 5.000,00 | el tope recorta 3.000,00 | $2,000.00 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Under_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Under_Cap:
  # 50 % × 2.000,00 = 1.000,00, por debajo del tope de 2.000 → $1,000.00.
  definition result.als_expenses_paid equals $2,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Cap_Minus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Cap_Minus_One_Cent:
  # u − 0,01 del tope: 50 % × 3.999,98 = 1.999,99 → $1,999.99.
  definition result.als_expenses_paid equals $3,999.98
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $1,999.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Cap_At_2000:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Cap_At_2000:
  # u del tope: 50 % × 4.000,00 = 2.000,00 = «un límite anual de 2.000 euros» → $2,000.00.
  definition result.als_expenses_paid equals $4,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Cap_Plus_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Cap_Plus_One_Cent:
  # u + 0,01: 50 % × 4.000,02 = 2.000,01 y el tope recorta el céntimo → $2,000.00.
  definition result.als_expenses_paid equals $4,000.02
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Far_Above_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Far_Above_Cap:
  # 50 % × 10.000,00 = 5.000,00: el tope recorta 3.000,00 → $2,000.00.
  definition result.als_expenses_paid equals $10,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $2,000.00
```

## 17. Art. 2.7.3 — prorrateo «por partes iguales» y divisor cero

Mismo prorrateo que el 2.7.2, con el tope único de 2.000 €. Igual que en §13, los casos tienen el
importe sin tope por debajo del límite, de modo que las dos lecturas del prorrateo coinciden.

| Gastos | Divisor | 50 % exacto | Reparto | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 2.000,00 | 1 | 1.000,00 | un solo contribuyente | $1,000.00 |
| 2.000,00 | 2 | 1.000,00 | 1.000 ÷ 2 = 500,00 | $500.00 |
| 4.000,00 | 2 | 2.000,00 | 2.000 ÷ 2 = 1.000,00 | $1,000.00 |
| 2.000,00 | 0 | 1.000,00 | divisor protegido a 1 | $1,000.00 |
| 1.234,55 | 2 | 617,275 | 617,275 ÷ 2 = 308,6375 | $308.64 |
| 3.000,00 | 3 | 1.500,00 | 1.500 ÷ 3 = 500,00 | $500.00 |
| 0,05 | 2 | 0,025 | 0,025 ÷ 2 = 0,0125 | $0.01 |

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Single_Taxpayer:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Single_Taxpayer:
  # Caso de un solo elemento: 50 % × 2.000,00 ÷ 1 = $1,000.00.
  definition result.als_expenses_paid equals $2,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Two_Taxpayers:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Two_Taxpayers:
  # «entre ellos por partes iguales»: 50 % × 2.000,00 = 1.000,00 ÷ 2 → $500.00.
  definition result.als_expenses_paid equals $2,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 2
  assertion result.als_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Two_At_Cap:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Two_At_Cap:
  # El importe sin repartir iguala justo el tope: 50 % × 4.000,00 = 2.000,00 = límite,
  # ÷ 2 = 1.000,00 → $1,000.00. Las dos lecturas del prorrateo coinciden aquí.
  definition result.als_expenses_paid equals $4,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 2
  assertion result.als_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Zero_Divisor:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Zero_Divisor:
  # Clase zero_divisor: con cero derechohabientes el divisor se acota con
  # Integer.max of (n, 1) y el importe es 50 % × 2.000,00 = $1,000.00, sin excepción.
  definition result.als_expenses_paid equals $2,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 0
  assertion result.als_expense_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Chain_One_Round:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Chain_One_Round:
  # Cadena en decimal: 50 % × 1.234,55 = 617,275, ÷ 2 = 308,6375 → $308.64 (céntimo más
  # próximo), y no 308,63 ni 308,65. El redondeo es único y al final (ADR 003 §3.d.1).
  definition result.als_expenses_paid equals $1,234.55
  definition result.taxpayers_with_right_for_same_expenses equals 2
  assertion result.als_expense_deduction = $308.64
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Three_Taxpayers:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Three_Taxpayers:
  # Tres derechohabientes: 50 % × 3.000,00 = 1.500,00 ÷ 3 = 500,00 exactos → $500.00.
  definition result.als_expenses_paid equals $3,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 3
  assertion result.als_expense_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Two_Cents:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Prorate_Two_Cents:
  # 50 % × 0,05 = 0,025 y 0,025 ÷ 2 = 0,0125 → $0.01 (por debajo de medio céntimo), y no
  # $0.03 ni $0.00.
  definition result.als_expenses_paid equals $0.05
  definition result.taxpayers_with_right_for_same_expenses equals 2
  assertion result.als_expense_deduction = $0.01
```

## 18. Art. 2.7.3 — clase `negative_money`

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Negative_One_Cent:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Negative_One_Cent:
  # 50 % × (−0,01) = −0,005: el suelo de ADR 003 §4.1 lo deja en $0.00.
  definition result.als_expenses_paid equals -$0.01
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Negative_Four_Thousand:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Negative_Four_Thousand:
  # 50 % × (−4.000,00) = −2.000,00 → $0.00, nunca −$2,000.00.
  definition result.als_expenses_paid equals -$4,000.00
  definition result.taxpayers_with_right_for_same_expenses equals 1
  assertion result.als_expense_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB06_Art273_Negative_With_Zero_Divisor:
  output result scope Cantabria_health_expense_deductions.CantabriaAlsExpenseDeduction
scope Test_Oracle_Cantabria_CB06_Art273_Negative_With_Zero_Divisor:
  # Las dos entradas fuera de dominio a la vez: gasto −0,01 y divisor 0. El divisor se
  # protege a 1 y el resultado se queda en el suelo → $0.00, sin excepción.
  definition result.als_expenses_paid equals -$0.01
  definition result.taxpayers_with_right_for_same_expenses equals 0
  assertion result.als_expense_deduction = $0.00
```

## 19. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Dónde se prueba |
| --- | --- |
| 10 % (art. 2.7.1) | §2 (0,004 → $0.00; 0,005 → $0.01; 123,454 → $123.45; 123,455 → $123.46) y §3 a §7 |
| 20 % (art. 2.7.2) | §9 (0,004 → $0.00; 0,006 → $0.01; 246,914 → $246.91; 246,916 → $246.92) y §10 a §13 |
| 50 % (art. 2.7.3) | §15 (0,005 → $0.01; 0,015 → $0.02; 617,265 → $617.27; 617,285 → $617.29) y §16 a §17 |
| 65 % de discapacidad (art. 2.7.1) | §7: recuentos 0, 1 y 2 con los topes 500/600 en individual y 700/800/900 en conjunta; el grado exacto lo acredita el llamador (§1.3) |
| $22,946.00 | §4 (2.7.1: 22.945,99 / 22.946,00 / 22.946,01) y §12 (2.7.2: los mismos tres) |
| $31,485.00 | §6 (2.7.1: 31.484,99 / 31.485,00 / 31.485,01) y §12 (2.7.2: los mismos tres) |
| $500.00 | §3: 499,99 / 500,00 / 500,01 antes del tope |
| $700.00 | §5: 699,99 / 700,00 / 700,01 antes del tope, y el contraste con el tope individual |
| $100.00 (incremento) | §7: 500 → 600 en individual y 700 → 800 → 900 en conjunta |
| $1,000.00 | §10: 999,99 / 1.000,00 / 1.000,01 antes del tope |
| $1,200.00 | §11: 1.199,99 / 1.200,00 / 1.200,01 antes del tope |
| $2,000.00 | §16: 1.999,99 / 2.000,00 / 2.000,01 antes del tope |

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | §8: −$0,01 y −$1.000,00 de honorarios, base liquidable −$100.000,00; §14: −$0,01 y −$5.000,00 de gastos, base −$1.000,00; §18: −$0,01 y −$4.000,00 de gastos |
| `zero_divisor` | §13 y §17: `taxpayers_with_right_for_same_expenses` a 0 (único campo de `zero_divisor_fields`), además del caso de un solo elemento (1) frente a 2, 3 y 4 |

No hay listas ni fechas en la metadata congelada de este ticket, de modo que las clases
`empty_and_singleton_list` y `boundary_dates` no tienen entrada que probar; el «caso de un solo
elemento» que pide el protocolo se cubre con el divisor 1 de §13 y §17.

### 19.1 Una limitación del formato, no del modelo

Un `scope` de test de Catala solo expone los **outputs** del scope que prueba: los `internal` de la
metadata congelada (`applicable_cap`, `income_limit_met`, `deduction_before_cap`,
`prorated_deduction`) no se pueden aseverar desde aquí y el typecheck lo rechaza con «is not a
declared output of scope». Por eso todas las aserciones de este fichero son sobre
`health_expense_deduction`, `rare_disease_expense_deduction` y `als_expense_deduction`, y cada caso
elige las entradas de modo que el importe del output identifique unívocamente qué rama legal se ha
aplicado.

### 19.2 Dudas que este fichero deja abiertas (al cierre JSON, no al módulo)

- **Orden del tope y del prorrateo del 2.7.2 y del 2.7.3** cuando el importe sin tope supera el
  límite: repartir primero y acotar después (`min(tope, p % × gastos ÷ n)`) da un importe distinto de
  acotar primero y repartir (`min(tope, p % × gastos) ÷ n`) — 1.000,00 frente a 500,00 en el 2.7.2
  individual con 10.000,00 de gastos y dos derechohabientes, y 2.000,00 frente a 1.000,00 en el
  2.7.3 con 8.000,00 y dos derechohabientes. Ningún caso de §13 y §17 depende de esa elección a
  propósito; se eleva como duda de la spec congelada, que no fija el orden.
- **La lectura del apartado 4** (base de la deducción: factura y pago por tarjeta, transferencia,
  cheque nominativo o ingreso; exclusión del efectivo, de las primas de seguros médicos, de las
  prestaciones reintegrables y de las cantidades a asociaciones de utilidad pública con derecho a la
  deducción por donativos) no tiene entrada en la metadata congelada: la acredita el llamador. No hay
  test posible de un dato que no existe, pero conviene que el contrato del scope lo diga para que la
  auditoría no lo lea como una omisión del módulo.
- **El grado del 65 %** se condensa en un recuento de declarantes (§1.3), así que la frontera 64 % /
  65 % no se puede probar desde este fichero.
