> Using LaRioja_agrarian_and_celiac_deductions

# Tests (Oracle) — W2-LR-13 Deducción por cuotas a organizaciones profesionales agrarias y por enfermedad celíaca diagnosticada (art. 32.19 y 32.20)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (BOE-A-2017-13750, commit
`6342b51e829deabc0e0147bf848b84ec08e7c152`), artículo **32.19** (líneas 779-786) y artículo **32.20**
(líneas 787-800). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/la_rioja.json`, con huella
`a3feeffc6709dc127a31546a29ee91d14b64be13aea5261976f19d2402fb866a`: la estructura
`LaRiojaCeliacFamilyMember` (`celiac_condition_certified`, `taxpayers_sharing_deduction`) y dos
scopes, `LaRiojaAgrarianFeesDeduction` y `LaRiojaCeliacDeduction`.

## 0. Texto literal de los dos artículos (cita del BOE, sin resumir)

### Art. 32.19 — Cuotas satisfechas a organizaciones profesionales agrarias (líneas 779-786)

```text
19\. Deducción de cuotas satisfechas a organizaciones profesionales agrarias.

Las cantidades abonadas a una organización profesional agraria, constituida al amparo de la Ley 19/1977, de 1 de abril, sobre regulación del derecho de asociación sindical, en concepto de cuotas, ya sean de inscripción, periódicas o extraordinarias, podrán ser deducidas de la cuota íntegra autonómica del impuesto con el límite de 100 euros anuales.

En el supuesto de tributación conjunta, la cuantía de 100 euros de deducción podrá aplicarse por cada uno de los contribuyentes que cumplan los requisitos establecidos en este artículo para su disfrute.

Esta deducción quedará condicionada a su justificación documental mediante certificación, emitida por la organización profesional agraria, de las cuotas satisfechas anualmente.
```

### Art. 32.20 — Enfermedad celíaca diagnosticada (líneas 787-800)

Las dos notas del BOE que siguen al apartado d) se transcriben sin el `>` inicial de la cita, porque
un `>` a principio de línea es una directiva de módulo de Catala y rompería el `typecheck` global.

```text
20\. Deducción por enfermedad celiaca diagnosticada.

a) Los contribuyentes podrán aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 250 euros por cada persona integrante de su unidad familiar que tenga enfermedad celiaca diagnosticada.

b) A los exclusivos efectos de esta deducción, se consideran personas integrantes de la unidad familiar del contribuyente al propio contribuyente, su cónyuge y aquellas personas que le den derecho a la aplicación del mínimo por ascendientes o descendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

c) Cuando dos o más contribuyentes tengan derecho a la aplicación de la deducción por razón de una misma persona, su importe se distribuirá por partes iguales.

d) La condición de enfermedad celiaca deberá acreditarse mediante certificado médico que recoja el diagnóstico definitivo conforme a los criterios reconocidos por la comunidad científica. Dicho certificado deberá ser emitido por médico en activo en el que conste su identificación completa, incluido número de colegiado y especialidad, la fecha de emisión y de diagnóstico.

<small>Se declara la inconstitucionalidad y nulidad del apartado 8, con el alcance previsto en el fundamento jurídico 4, en la redacción dada por el apartado 1 del artículo único de la Ley 5/2025, de 21 de julio, por Sentencia del TC 63/2026, de 22 de septiembre. [Ref. BOE-A-2026-22714](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-22714)</small>

<small>Se modifican los apartados 7, 14 y se añade el 20 por el art. 1.2, 3 y 4 de la Ley 9/2025, de 29 de diciembre. [Ref. BOE-A-2026-991](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-991)</small>
```

## 1. Reglas que este fichero deduce a mano del texto del BOE

### 1.1 Art. 32.19: es el 100 % de las cuotas, con un tope que se multiplica

El precepto no fija porcentaje alguno: «las cantidades abonadas … **podrán ser deducidas** de la
cuota íntegra autonómica del impuesto con el límite de 100 euros anuales». Se deduce el 100 % de lo
pagado, acotado por el tope:

```text
deducción = max($0.00, min(fees_paid, $100.00 × contributors_meeting_requirements))
```

Dos consecuencias que se prueban por separado:

- El tope es **por contribuyente que cumpla los requisitos**, no por declaración: «la cuantía de 100
  euros de deducción podrá aplicarse **por cada uno de los contribuyentes**». En tributación conjunta
  el tope se **multiplica** por el número de contribuyentes con derecho; no se reparte ni se prorratea
  (§3, caso `Joint_Single_Below_With_Two_Contributors`: 50,00 pagados con dos contribuyentes dan
  50,00, no 25,00).
- El segundo párrafo del art. 32.20.c) no aplica aquí: no hay reparto entre cónyuges, solo
  acumulación de límites.

El suelo `$0` es de ADR 003 §4.1: una cuota negativa no puede convertirse en una deducción negativa.

### 1.2 Art. 32.20: 250 euros por persona, repartidos por partes iguales, sumados en `decimal`

Por cada persona integrante de la unidad familiar (art. 32.20.b) con la enfermedad acreditada
(art. 32.20.d) se aplica una deducción de 250 euros. Cuando varios contribuyentes tienen derecho por
la misma persona, «su importe se distribuirá por partes iguales» (art. 32.20.c). Con el contrato
congelado —una entrada por persona, con `taxpayers_sharing_deduction` = número de contribuyentes con
derecho por esa misma persona— la cadena es:

```text
member_amount(p) = if celiac_condition_certified(p)
                   then max(0.00, 250.00 ÷ Integer.max(taxpayers_sharing_deduction(p), 1))
                   else 0.00
deducción        = money(max(0.00, Σ member_amount(p)))
```

Tres decisiones de lectura, todas de la spec o de ADR 003, no del módulo:

- **Un solo redondeo (ADR 003 §3.d y las `rounding_notes` del ticket).** Los 250,00 ÷ n se arrastran
  en `decimal` (`internal member_amounts content list of decimal`), se suman y se convierten a `money`
  **una sola vez**. Con dos personas repartidas entre 3 contribuyentes: 83,3333… + 83,3333… =
  166,6666… → **$166.67**; sumar dos conversiones de 83,33 daría 166,66 y es un fallo de redondeo
  (§7, caso `Two_Members_Shared_By_Three`).
- **Divisor blindado (ADR 003 §3.e.2 y regla del divisor a salvo de cero).** `taxpayers_sharing_deduction`
  a 0 se comporta como 1: el precepto solo concibe el reparto entre uno o más contribuyentes, y el
  contrato del campo lo declara como precondición `>= 1`, así que fuera de contrato no hay importe
  indefinido sino el importe íntegro (§6).
- **Suelo por sumando (ADR 003 §4.1).** Un término no puede aportar un importe negativo a la suma;
  ninguna combinación de este contrato lo produce, pero el suelo se prueba ahí donde el contrato sí
  lo permite: el importe negativo literal del art. 32.19 (§4).

### 1.3 Umbrales de frontera: `(no aplica)` en el backlog, pero el tope de 100 € sí tiene frontera

El ticket no declara `boundary_thresholds`: los dos importes legales son **importes fijos**
(`fixed_amounts`: `$100.00` y `$250.00`), no umbrales de base. Aun así, el tope de 100 euros se
comporta como una frontera y se prueba con los tres puntos canónicos más el `$0`:

| Umbral | `u − 0.01` | `u` | `u + 0.01` |
| :--- | :--- | :--- | :--- |
| $100.00 × 1 contribuyente | $99.99 → $99.99 | $100.00 → $100.00 | $100.01 → $100.00 |
| $100.00 × 2 contribuyentes | $199.99 → $199.99 | $200.00 → $200.00 | $200.01 → $200.00 |
| $100.00 × 3 contribuyentes | $299.99 → $299.99 | $300.00 → $300.00 | $300.01 → $300.00 |
| suelo `$0` | $0.00 → $0.00 | — | $0.01 → $0.01 |

El importe fijo de 250 euros no se compara con ninguna entrada: se **divide** por el número de
contribuyentes con derecho (§5), y por eso su frontera se prueba sobre el cociente (n = 1, 2, 3, 4, 7,
8, 9 y 32) y sobre la suma de varios cocientes.

### 1.4 Tramos de escala y cadena de excepciones: no hay

- **No hay escala autonómica en este módulo.** Los dos artículos son deducciones sobre la cuota
  íntegra autonómica, que llega ya resuelta desde `LaRioja_scale` (otro ticket). No hay tramos ni
  columna «cuota íntegra» que comprobar aquí.
- **No hay `label` ni `exception`.** Ninguno de los dos preceptos hace prevalecer un supuesto sobre
  otro ni declara incompatibilidades: el art. 32.19 y el art. 32.20 son deducciones independientes y
  acumulables entre sí y con el resto de deducciones riojanas, y dentro de cada uno no hay supuestos
  alternativos. La única exclusión del art. 32.20 —tener el certificado médico de la letra d)— llega
  como `celiac_condition_certified`, ya decidida por el llamador, y no como conflicto entre ramas.
  Por eso este fichero no prueba ninguna cadena de excepciones: no existe.
- **No hay precondición de base liquidable.** A diferencia de otras deducciones autonómicas, ni el
  art. 32.19 ni el art. 32.20 exigen un límite de base liquidable, y la metadata congelada no recibe
  ninguna: no hay umbral de renta que probar.

## 2. Art. 32.19 — un solo contribuyente con derecho: el tope de 100,00

Tope `$100.00 × 1 = $100.00`. Cálculo a mano: `min(fees_paid, $100.00)`, con suelo `$0.00`.

| `fees_paid` | `min` | Esperado |
| ---: | ---: | ---: |
| 0,00 | 0,00 | $0.00 |
| 0,01 | 0,01 | $0.01 |
| 50,00 | 50,00 | $50.00 |
| 99,99 | 99,99 | $99.99 |
| 100,00 | 100,00 | $100.00 |
| 100,01 | 100,00 | $100.00 |
| 1.234,56 | 100,00 | $100.00 |

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Zero_Fees:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Zero_Fees:
  # Suelo de la deducción (ADR 003 §4.1). Cálculo a mano: min(0,00; 100,00 × 1) = 0,00.
  definition result.fees_paid equals $0.00
  definition result.contributors_meeting_requirements equals 1
  assertion result.agrarian_fees_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_One_Cent:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_One_Cent:
  # Punto inferior del suelo: min(0,01; 100,00 × 1) = 0,01. Se deduce el 100 % de la cuota.
  definition result.fees_paid equals $0.01
  definition result.contributors_meeting_requirements equals 1
  assertion result.agrarian_fees_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Just_Below_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Just_Below_Limit:
  # Frontera u − 0,01 del tope de 100 euros: min(99,99; 100,00) = 99,99.
  definition result.fees_paid equals $99.99
  definition result.contributors_meeting_requirements equals 1
  assertion result.agrarian_fees_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_At_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_At_Limit:
  # Frontera u del tope: min(100,00; 100,00) = 100,00. El límite pertenece al tramo del tope
  # (ADR 003 §1.2): en 100,00 no se deduce un céntimo más de lo pagado.
  definition result.fees_paid equals $100.00
  definition result.contributors_meeting_requirements equals 1
  assertion result.agrarian_fees_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Just_Above_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Just_Above_Limit:
  # Frontera u + 0,01: min(100,01; 100,00) = 100,00. El céntimo que pasa del tope no se deduce.
  definition result.fees_paid equals $100.01
  definition result.contributors_meeting_requirements equals 1
  assertion result.agrarian_fees_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Far_Above_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Far_Above_Limit:
  # El tope es «de 100 euros anuales», no un porcentaje: min(1.234,56; 100,00) = 100,00.
  definition result.fees_paid equals $1,234.56
  definition result.contributors_meeting_requirements equals 1
  assertion result.agrarian_fees_deduction = $100.00
```

## 3. Art. 32.19 — tributación conjunta: el tope se multiplica, no se reparte

«La cuantía de 100 euros de deducción podrá aplicarse por cada uno de los contribuyentes que cumplan
los requisitos». Tope `$100.00 × n`. Cálculo a mano: `min(fees_paid, $100.00 × n)`.

| Contribuyentes `n` | `fees_paid` | Tope | Esperado |
| ---: | ---: | ---: | ---: |
| 2 | 50,00 | 200,00 | $50.00 |
| 2 | 150,00 | 200,00 | $150.00 |
| 2 | 199,99 | 200,00 | $199.99 |
| 2 | 200,00 | 200,00 | $200.00 |
| 2 | 200,01 | 200,00 | $200.00 |
| 2 | 1.000,00 | 200,00 | $200.00 |
| 3 | 299,99 | 300,00 | $299.99 |
| 3 | 300,00 | 300,00 | $300.00 |
| 3 | 300,01 | 300,00 | $300.00 |

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Single_Below_With_Two_Contributors:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Single_Below_With_Two_Contributors:
  # El tope se multiplica, no se prorratea: min(50,00; 100,00 × 2 = 200,00) = 50,00. Si el
  # módulo repartiera el tope entre cónyuges (25,00 + 25,00) daría 25,00 y este caso lo detecta.
  definition result.fees_paid equals $50.00
  definition result.contributors_meeting_requirements equals 2
  assertion result.agrarian_fees_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Two_Half_Of_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Two_Half_Of_Limit:
  # min(150,00; 200,00) = 150,00: por debajo del tope doble se deduce todo lo pagado.
  definition result.fees_paid equals $150.00
  definition result.contributors_meeting_requirements equals 2
  assertion result.agrarian_fees_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Below_Double_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Below_Double_Limit:
  # Frontera u − 0,01 del tope doble: min(199,99; 200,00) = 199,99.
  definition result.fees_paid equals $199.99
  definition result.contributors_meeting_requirements equals 2
  assertion result.agrarian_fees_deduction = $199.99
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_At_Double_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_At_Double_Limit:
  # Frontera u del tope doble: min(200,00; 200,00) = 200,00.
  definition result.fees_paid equals $200.00
  definition result.contributors_meeting_requirements equals 2
  assertion result.agrarian_fees_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Above_Double_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Above_Double_Limit:
  # Frontera u + 0,01: min(200,01; 200,00) = 200,00.
  definition result.fees_paid equals $200.01
  definition result.contributors_meeting_requirements equals 2
  assertion result.agrarian_fees_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Two_Far_Above:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Two_Far_Above:
  # min(1.000,00; 200,00) = 200,00: el exceso sobre el tope doble se pierde.
  definition result.fees_paid equals $1,000.00
  definition result.contributors_meeting_requirements equals 2
  assertion result.agrarian_fees_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Three_Below_Triple_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Three_Below_Triple_Limit:
  # Frontera u − 0,01 del tope triple: min(299,99; 300,00) = 299,99.
  definition result.fees_paid equals $299.99
  definition result.contributors_meeting_requirements equals 3
  assertion result.agrarian_fees_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Three_At_Triple_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Three_At_Triple_Limit:
  # Frontera u del tope triple: min(300,00; 300,00) = 300,00.
  definition result.fees_paid equals $300.00
  definition result.contributors_meeting_requirements equals 3
  assertion result.agrarian_fees_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Joint_Three_Above_Triple_Limit:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Joint_Three_Above_Triple_Limit:
  # Frontera u + 0,01: min(300,01; 300,00) = 300,00.
  definition result.fees_paid equals $300.01
  definition result.contributors_meeting_requirements equals 3
  assertion result.agrarian_fees_deduction = $300.00
```

## 4. Art. 32.19 — clases de borde: importe negativo y número de contribuyentes a cero

- **`negative_money`** (no la declara el ticket, pero se añade): una cuota negativa es un abono o un
  dato corrupto; el art. 32.19 habla de «cantidades abonadas» y el suelo de ADR 003 §4.1 impide que
  se convierta en una deducción negativa. Esperado `$0.00`.
- **`zero_divisor`** sobre `contributors_meeting_requirements` (divisor propio del ticket): el tope es
  `100,00 × n`, así que con `n = 0` el tope es 0,00 y la deducción `max($0.00, min(250,00; 0,00)) =
  $0.00`. La precondición del contrato congela `n >= 1`; este caso documenta que por debajo de la
  precondición el módulo no inventa un tope, devuelve el suelo.

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Negative_Fees:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Negative_Fees:
  # Clase negative_money: un importe negativo literal. Cálculo a mano:
  # max(0,00; min(-500,00; 100,00 × 1 = 100,00)) = max(0,00; -500,00) = 0,00.
  definition result.fees_paid equals -$500.00
  definition result.contributors_meeting_requirements equals 1
  assertion result.agrarian_fees_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3219_Zero_Contributors:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaAgrarianFeesDeduction
scope Test_W2LR13_Oracle_Art3219_Zero_Contributors:
  # Clase zero_divisor sobre contributors_meeting_requirements (fuera de la precondición >= 1):
  # tope 100,00 × 0 = 0,00 y la deducción es max(0,00; min(250,00; 0,00)) = 0,00. «Por cada uno
  # de los contribuyentes» con cero contribuyentes no hay cuota que deducir.
  definition result.fees_paid equals $250.00
  definition result.contributors_meeting_requirements equals 0
  assertion result.agrarian_fees_deduction = $0.00
```

## 5. Art. 32.20 — 250 euros por persona, repartidos por partes iguales

Un solo contribuyente con derecho por cada persona: `250,00 ÷ 1 = 250,00` por persona. Cálculo a
mano de cada fila, con el cociente arrastrado en `decimal` y una sola conversión final:

| Caso | Personas certificadas | Reparto | Cálculo | Esperado |
| :--- | :--- | ---: | :--- | ---: |
| lista vacía | 0 | — | Σ = 0,00 | $0.00 |
| una acreditada | 1 | 1 | 250,00 ÷ 1 = 250,00 | $250.00 |
| una no acreditada | 0 | 1 | 0,00 | $0.00 |
| dos no acreditadas | 0 | 1 y 2 | 0,00 + 0,00 | $0.00 |
| dos acreditadas | 2 | 1 y 1 | 250,00 + 250,00 = 500,00 | $500.00 |
| tres acreditadas | 3 | 1, 1 y 1 | 3 × 250,00 = 750,00 | $750.00 |
| una acreditada, mixta | 1 | 1 y 2 | 250,00 + 0,00 = 250,00 | $250.00 |

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Empty_List:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Empty_List:
  # Clase empty_and_singleton_list, extremo vacío. Sin personas en la unidad familiar no hay
  # 250 euros que aplicar: Σ sobre la lista vacía = 0,00 → $0.00.
  definition result.family_members equals []
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Singleton_Certified_One_Taxpayer:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Singleton_Certified_One_Taxpayer:
  # Clase empty_and_singleton_list, extremo de un solo elemento. Cálculo a mano:
  # 250,00 ÷ 1 = 250,00 → $250.00. Es el importe fijo del art. 32.20.a) sin reparto.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Singleton_Not_Certified:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Singleton_Not_Certified:
  # Art. 32.20.d): sin certificado médico que acredite el diagnóstico no hay deducción, aunque la
  # persona integre la unidad familiar. Cálculo a mano: la condición no se cumple → 0,00 → $0.00.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: false -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Two_Not_Certified:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Two_Not_Certified:
  # Dos personas sin certificado: 0,00 + 0,00 = 0,00 → $0.00. El reparto (1 y 2) es irrelevante
  # cuando ningún sumando existe.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: false -- taxpayers_sharing_deduction: 1 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: false -- taxpayers_sharing_deduction: 2 }]
  assertion result.celiac_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Two_Certified_One_Taxpayer_Each:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Two_Certified_One_Taxpayer_Each:
  # Una entrada por persona (art. 32.20.b): 250,00 ÷ 1 + 250,00 ÷ 1 = 500,00 → $500.00.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $500.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Three_Certified_One_Taxpayer_Each:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Three_Certified_One_Taxpayer_Each:
  # Tres personas acreditadas sin reparto: 3 × 250,00 = 750,00 → $750.00.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }]
  assertion result.celiac_deduction = $750.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Certified_And_Not_Certified:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Certified_And_Not_Certified:
  # Mixta: la persona acreditada aporta 250,00 ÷ 1 = 250,00 y la no acreditada 0,00, aunque su
  # reparto sea 2. Total 250,00 → $250.00.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 1 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: false -- taxpayers_sharing_deduction: 2 }]
  assertion result.celiac_deduction = $250.00
```

## 6. Art. 32.20 — el reparto por partes iguales y el divisor blindado

Art. 32.20.c): «su importe se distribuirá por partes iguales». El cociente vive en `decimal` y la
conversión a `money` es única (ADR 003 §3.d). Cálculo a mano de cada cociente:

| Reparto `n` | Cociente `250,00 ÷ n` | Redondeo a céntimos | Esperado |
| ---: | ---: | :--- | ---: |
| 1 | 250,000000 | exacto | $250.00 |
| 2 | 125,000000 | exacto | $125.00 |
| 3 | 83,333333… | por debajo de medio céntimo | $83.33 |
| 4 | 62,500000 | exacto | $62.50 |
| 7 | 35,714285… | por encima de medio céntimo | $35.71 |
| 8 | 31,250000 | exacto | $31.25 |
| 9 | 27,777777… | por encima de medio céntimo | $27.78 |
| 32 | 7,812500 | exacto a dos decimales | $7.81 |
| 0 | blindado a 1 | 250,000000 | $250.00 |
| −2 | blindado a 1 | 250,000000 | $250.00 |

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Two:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Two:
  # Reparto entre dos contribuyentes con derecho por la misma persona (art. 32.20.c):
  # 250,00 ÷ 2 = 125,00 → $125.00.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 2 }]
  assertion result.celiac_deduction = $125.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Three:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Three:
  # 250,00 ÷ 3 = 83,333333… → $83.33 (medio céntimo 83,335 no se alcanza).
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }]
  assertion result.celiac_deduction = $83.33
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Four:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Four:
  # 250,00 ÷ 4 = 62,50 exacto → $62.50.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 4 }]
  assertion result.celiac_deduction = $62.50
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Seven:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Seven:
  # 250,00 ÷ 7 = 35,714285… → $35.71.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 7 }]
  assertion result.celiac_deduction = $35.71
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Eight:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Eight:
  # 250,00 ÷ 8 = 31,25 exacto → $31.25.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 8 }]
  assertion result.celiac_deduction = $31.25
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Nine:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Nine:
  # 250,00 ÷ 9 = 27,777777… → $27.78.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 9 }]
  assertion result.celiac_deduction = $27.78
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_ThirtyTwo:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_ThirtyTwo:
  # Cociente pequeño: 250,00 ÷ 32 = 7,8125 → $7.81. Prueba que el suelo no se dispara y que
  # el cociente no se trunca a cero.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 32 }]
  assertion result.celiac_deduction = $7.81
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Zero:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Zero:
  # Clase zero_divisor sobre taxpayers_sharing_deduction (divisor propio del ticket): fuera de la
  # precondición >= 1 el divisor se blinda con Integer.max of (n, 1), así que se comporta como un
  # contribuyente y la deducción es 250,00 ÷ 1 = 250,00 → $250.00. Nunca un importe indefinido ni
  # un cero: el art. 32.20.a) reconoce los 250 euros por persona acreditada.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 0 }]
  assertion result.celiac_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Shared_By_Negative_Two:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Shared_By_Negative_Two:
  # Un reparto negativo está fuera de contrato: Integer.max of (n, 1) lo lleva a 1, de modo que la
  # deducción sigue siendo 250,00 ÷ 1 = 250,00 → $250.00 y no aparece un importe negativo por un
  # divisor negativo (ADR 003 §3.e.2 y suelo de §4.1).
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: -2 }]
  assertion result.celiac_deduction = $250.00
```

## 7. Redondeo único de la cadena (ADR 003 §3.d)

La suma se hace en `decimal` y se convierte **una vez** a `money`. Estos dos casos separan la
lectura correcta de la que redondea cada sumando por su cuenta:

| Composición | Suma en `decimal` | Una conversión | Si se redondeara cada sumando |
| :--- | ---: | ---: | ---: |
| 2 × (250,00 ÷ 3) | 166,666666… | **$166.67** | 83,33 + 83,33 = 166,66 |
| (250,00 ÷ 3) + (250,00 ÷ 7) | 119,047619… | **$119.05** | 83,33 + 35,71 = 119,04 |
| 3 × (250,00 ÷ 3) | 250,000000 | **$250.00** | 250,00 (no distingue) |
| 5 × (250,00 ÷ 2) | 625,000000 | **$625.00** | 625,00 (no distingue) |
| 8 × (250,00 ÷ 3) | 666,666666… | **$666.67** | 666,64 |

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Two_Members_Shared_By_Three:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Two_Members_Shared_By_Three:
  # Redondeo único (ADR 003 §3.d): 83,333333… + 83,333333… = 166,666666… → $166.67.
  # Si el módulo convirtiera cada sumando a money, daría 166,66 y este caso lo detecta.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }]
  assertion result.celiac_deduction = $166.67
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Three_And_Seven_Shared:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Three_And_Seven_Shared:
  # Repartos distintos en la misma lista: 83,333333… + 35,714285… = 119,047619… → $119.05.
  # Con dos conversiones daría 119,04.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 7 }]
  assertion result.celiac_deduction = $119.05
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Three_Members_Shared_By_Three:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Three_Members_Shared_By_Three:
  # Tres personas acreditadas, cada una repartida entre tres: 3 × 83,333333… = 250,000000 →
  # $250.00. El reparto no pierde céntimos cuando la suma cierra exacta.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }]
  assertion result.celiac_deduction = $250.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Five_Members_Shared_By_Two:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Five_Members_Shared_By_Two:
  # Cinco personas acreditadas repartidas entre dos: 5 × 125,00 = 625,00 → $625.00.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 2 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 2 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 2 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 2 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 2 }]
  assertion result.celiac_deduction = $625.00
```

```catala
#[test]
declaration scope Test_W2LR13_Oracle_Art3220_Eight_Members_Shared_By_Three:
  output result scope LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacDeduction
scope Test_W2LR13_Oracle_Art3220_Eight_Members_Shared_By_Three:
  # Lista larga con reparto no exacto: 8 × 83,333333… = 666,666666… → $666.67. El error de
  # redondear cada sumando se acumularía hasta 666,64.
  definition result.family_members equals [LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }; LaRioja_agrarian_and_celiac_deductions.LaRiojaCeliacFamilyMember { -- celiac_condition_certified: true -- taxpayers_sharing_deduction: 3 }]
  assertion result.celiac_deduction = $666.67
```

## 8. Clase `boundary_dates`: las fechas quedan fuera de esta interfaz

El art. 32.20.d) exige que el certificado médico haga constar «la fecha de emisión y de
diagnóstico», y el art. 32.19 condiciona la deducción a una «certificación … de las cuotas satisfechas
**anualmente**». Ninguna de esas fechas entra en la interfaz congelada: los dos scopes reciben la
condición ya acreditada (`celiac_condition_certified`) o el importe ya pagado (`fees_paid`), y el
período impositivo es el del llamador (ADR 003 §2). La frontera de fin de mes y el 29 de febrero de
un año bisiesto —el caso donde se rompen los cómputos de plazos, ADR 003, divergencia D-2— se
resuelven, por tanto, al acreditar el certificado: por ejemplo, un diagnóstico emitido el
|2024-02-29| (29 de febrero bisiesto) y un certificado de cuotas cerrado el |2026-12-31| (fin de mes y
de período) llegan al módulo convertidos en un booleano y en un importe. Se deja constancia aquí para
que la clase quede documentada, y se eleva en el cierre JSON como duda de interfaz, no como caso
ejecutable: inventar un campo de fecha que la metadata congelada no tiene sería contradecir la spec.

## 9. Cobertura de lo pedido

| Requisito | Dónde se prueba |
| :--- | :--- |
| Fronteras `u − 0.01`, `u`, `u + 0.01` del tope de 100 € (×1, ×2, ×3) | §2 y §3 (99,99 / 100,00 / 100,01; 199,99 / 200,00 / 200,01; 299,99 / 300,00 / 300,01) |
| Suelo `$0` en `$0` y `$0.01` | §2 (`Zero_Fees`, `One_Cent`) y §4 (`Negative_Fees`) |
| Importe fijo de 250 € y su reparto por partes iguales | §5 y §6 (n = 1, 2, 3, 4, 7, 8, 9, 32) |
| Redondeo único de la cadena en `decimal` | §7 (166,67 / 119,05 / 250,00 / 625,00 / 666,67) |
| `negative_money` (no declarada; se añade) | §4 `Negative_Fees` (`-$500.00` → $0.00) |
| `zero_divisor` (`contributors_meeting_requirements`, `taxpayers_sharing_deduction`) | §4 `Zero_Contributors` y §6 `Shared_By_Zero` y `Shared_By_Negative_Two` |
| `empty_and_singleton_list` | §5 `Empty_List` (lista vacía) y `Singleton_*` (lista de un elemento) |
| `boundary_dates` | §8: la interfaz no recibe fechas; se documenta y se eleva como duda |
| Tramos de escala autonómica y columna «cuota íntegra» | no aplican: este módulo no contiene escala (§1.4) |
| Cadena de excepciones (`label` / `exception`) | no aplica: ninguno de los dos preceptos declara incompatibilidades ni prevalencias (§1.4) |

## 10. Lo que este fichero NO asevera, y por qué

- **No asevera el orden de las deducciones ni su tope conjunto**: el art. 32.19 y el art. 32.20 no
  fijan un límite global de deducciones autonómicas; ese tope, si existe, es de otro artículo y de
  otro ticket. Aquí solo se prueba cada scope por separado.
- **No asevera qué pasa si la unidad familiar incluye a la misma persona dos veces**: la metadata
  congela «una entrada por cada persona integrante», así que la lista no puede duplicar personas y
  el caso está fuera de contrato.
- **No asevera un tope de renta**: ninguno de los dos preceptos lo tiene (§1.4).
