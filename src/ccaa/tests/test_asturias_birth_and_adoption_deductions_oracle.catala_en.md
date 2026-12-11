> Using Asturias_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AS-08 Adopción internacional, partos múltiples y nacimiento de segundo y sucesivos hijos en concejos (arts. 9, 10 y 14 quáter)

**Oracle ciego.** Cada valor esperado de este fichero está deducido **a mano** del texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del
módulo (`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el
hallazgo es que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre
JSON del ticket.

Texto fijado: `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (BOE-A-2015-945, commit
`f5bc52e42410dd553485148208fe2b952c8d15cc`), artículos 9 (líneas 355-363), 10 (líneas 365-373) y
14 quáter (líneas 493-507). La interfaz que se prueba es la `catala-metadata` congelada por el
Planner en `docs/wave2_backlog/asturias.json`, con huella
`6e29158a711b2c466ecf10ad924da74b7380dfa72f345a71bba761a902aaedec`.

## 1. Texto literal de los artículos (cita del BOE)

###### Artículo 9. Deducción por adopción internacional de menores.

1\. En los supuestos de adopción internacional de menores, en los términos establecidos en la Ley 54/2007, de 28 de diciembre, de Adopción internacional, el contribuyente podrá practicar una deducción de 1.500 euros por cada hijo adoptado en el período impositivo, siempre que el menor conviva con el declarante.

2\. La adopción se entenderá realizada en el ejercicio impositivo en que se lleve a cabo la inscripción en el Registro Civil español. Cuando la inscripción no sea necesaria, se atenderá al período impositivo en que se produzca la resolución judicial o administrativa correspondiente.

3\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y éstos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

###### Artículo 10. Deducción por partos múltiples.

1\. Como consecuencia de partos múltiples o de dos o más adopciones constituidas en la misma fecha, los contribuyentes tendrán derecho a la aplicación de una deducción de 1.000 euros por hijo nacido o adoptado en el período impositivo en que se lleve a cabo el nacimiento o adopción.

2\. La adopción se entenderá realizada en el ejercicio impositivo en que se lleve a cabo la inscripción en el Registro Civil español. Cuando la inscripción no sea necesaria, se atenderá al período impositivo en que se produzca la resolución judicial o administrativa correspondiente.

3\. Esta deducción únicamente será de aplicación cuando el menor conviva con el progenitor o adoptante. En el supuesto de matrimonios o uniones de hecho la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos cuando éstos opten por la presentación de declaración individual. Las anteriores circunstancias se entenderán referidas a la fecha de devengo del impuesto.

###### Artículo 14 quáter. Deducción por nacimiento o adopción de segundo y sucesivos hijos en concejos en riesgo de despoblamiento o en crisis demográfica.

1\. El contribuyente podrá practicar una deducción de 300 euros por cada segundo hijo y sucesivos, nacido o adoptado en el período impositivo, siempre que el menor conviva con el declarante y que el mismo tenga su residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

2\. La deducción únicamente resultará aplicable en los supuestos de convivencia del contribuyente con el resto de la unidad familiar. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y estos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos aplicándose a aquellos que cumplan los requisitos para aplicarse el beneficio fiscal. Las anteriores circunstancias se entenderán referidas a la fecha de devengo del impuesto.

3\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

4\. **(Suprimido)**

## 2. Contrato de cada entrada (lo que entrega el llamador y con qué cita)

| Scope | Entrada | Tipo | Qué entrega el llamador y con qué cita |
| :--- | :--- | :--- | :--- |
| `AsturiasInternationalAdoptionDeduction` | `internationally_adopted_children` | `integer` | Número de hijos adoptados **en el período** en los supuestos de la Ley 54/2007, con el hecho temporal del art. 9.2 ya resuelto por el llamador (inscripción en el Registro Civil español o, si no fue necesaria, resolución judicial o administrativa). Es un contador ya depurado: el llamador excluye los hijos que no conviven con el declarante (art. 9.1) y los que no son adopción internacional. |
| `AsturiasInternationalAdoptionDeduction` | `taxpayers_sharing_deduction` | `integer` | Número de contribuyentes con derecho que presentan **declaración individual** sobre el mismo hijo (art. 9.3). Vale 1 cuando no hay concurrencia de contribuyentes y también cuando la declaración es conjunta, porque el art. 9.3 solo prorratea en la individual. |
| `AsturiasMultipleBirthDeduction` | `multiple_birth_children` | `integer` | Número de hijos nacidos o adoptados en el período como consecuencia de un parto múltiple o de dos o más adopciones constituidas en la misma fecha (art. 10.1), con el hecho temporal del art. 10.2 resuelto igual que en el art. 9.2. Contador ya depurado por convivencia con el progenitor o adoptante a la fecha de devengo (art. 10.3). |
| `AsturiasMultipleBirthDeduction` | `taxpayers_sharing_deduction` | `integer` | Número de contribuyentes con derecho que presentan declaración individual en el supuesto de matrimonio o unión de hecho (art. 10.3). Vale 1 cuando no hay concurrencia o cuando la declaración es conjunta. |
| `AsturiasDepopulationBirthDeduction` | `second_and_later_children_born` | `integer` | Número de **segundos hijos y sucesivos** nacidos o adoptados en el período que conviven con el declarante a la fecha de devengo (art. 14 quáter.1 y .2). La clasificación «segundo y sucesivos» la hace el llamador: el *scope* no recibe el orden de cada hijo. |
| `AsturiasDepopulationBirthDeduction` | `residence_in_depopulation_risk_council` | `boolean` | Residencia habitual del contribuyente en un concejo en riesgo de despoblamiento o en crisis demográfica según el Decreto 83/2025 (art. 14 quáter.1). Es un hecho del llamador (ADR 003 §4.2): la clasificación del Decreto no está en `sources/`. |
| `AsturiasDepopulationBirthDeduction` | `general_tax_base` | `money` | Base imponible general de la declaración (art. 14 quáter.3), casilla [0435] del Manual práctico de Renta. |
| `AsturiasDepopulationBirthDeduction` | `savings_tax_base` | `money` | Base imponible del ahorro de la declaración (art. 14 quáter.3), casilla [0460] del Manual práctico de Renta. |
| `AsturiasDepopulationBirthDeduction` | `filing_mode` | `Fiscal_types.FilingMode` | Modalidad de tributación de la declaración: `Individual` o `Joint` (art. 14 quáter.3). |
| `AsturiasDepopulationBirthDeduction` | `taxpayers_sharing_deduction` | `integer` | Número de contribuyentes con derecho que presentan declaración individual (art. 14 quáter.2). Vale 1 cuando no hay concurrencia o cuando la declaración es conjunta. |

En los tres *scope* el divisor `taxpayers_sharing_deduction` es un campo de un `integer` que el
precepto no acota por abajo, y el fragmento congelado no declara `zero_divisor_fields`: la
convención del repo (ADR 003 §3.e.2) lo blinda a 1 y este fichero prueba que la cuantía legal no se
reduce cuando el llamador entrega `0`.

## 3. Reglas de traducción aplicadas (ADR 003 y convenciones del fragmento)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «una deducción de 1.500 euros por cada hijo adoptado en el período impositivo» (art. 9.1) | `1.500,00 × internationally_adopted_children` | lectura literal |
| «una deducción de 1.000 euros por hijo nacido o adoptado en el período impositivo» (art. 10.1) | `1.000,00 × multiple_birth_children` | lectura literal |
| «una deducción de 300 euros por cada segundo hijo y sucesivos» (art. 14 quáter.1) | `300,00 × second_and_later_children_born` | lectura literal |
| «se prorrateará por partes iguales en la declaración de cada uno de ellos» (arts. 9.3, 10.3 y 14 quáter.2) | división por `Integer.max of (taxpayers_sharing_deduction, 1)` | lectura literal + ADR 003 §3.e.2 |
| «cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta» (art. 14 quáter.3) | `general_tax_base + savings_tax_base <= 35.000,00` en `Individual`, `<= 45.000,00` en `Joint` | ADR 003 §1.1, fila «no supere U»: **el valor exacto queda dentro**; «base imponible» es la suma de la general y la del ahorro (art. 48 LIRPF) |
| «siempre que el menor conviva con el declarante» / «con el progenitor o adoptante» (arts. 9.1, 10.3, 14 quáter.1 y .2) | contador ya depurado por el llamador | lectura literal del comentario congelado |
| «residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica» (art. 14 quáter.1) | condición `residence_in_depopulation_risk_council` | ADR 003 §4.2 (hecho del llamador) |
| toda deducción en cuota | se acota en `$0` | ADR 003 §4.1 |

### 3.1 Cadena de redondeo

El importe se compone **en `decimal`** —cuantía legal × número de hijos ÷ contribuyentes con
derecho— y se convierte a `money` **una sola vez**, en el último paso (ADR 003 §3.d.1 y `AGENTS.md`
§5.4; el fragmento congelado lo refleja con un `internal sharing_share content decimal`). Los
importes legales son múltiplos de 100 euros, así que el producto es exacto en céntimos y el único
redondeo con pérdida está en la división por el número de cotitulares. `money` redondea a dos
decimales alejándose de cero en cada operación (`src/core/fiscal_types.catala_en.md` §4.2), de modo
que:

- 1.500,00 ÷ 7 = 214,2857… → **214,29**
- 2 × 1.500,00 ÷ 7 = 4.285,714… / 10 = 428,5714… → **428,57** (un solo redondeo al final; ver el
  caso `Adoption_Two_Children_Seven_Taxpayers`, que discrimina esta cadena frente al redondeo
  por hijo, que daría 214,29 × 2 = 428,58)
- 2.000,00 ÷ 3 = 666,666… → **666,67**
- 1.500,00 ÷ 32 = 46,875 → **46,88** (mitad hacia arriba en valor absoluto)
- 300,00 ÷ 32 = 9,375 → **9,38**

### 3.2 Lo que no se aserta

`sharing_share` (`decimal`) e `income_limit_met` (`boolean`) son `internal` de la
`catala-metadata`: `clerk typecheck` rechaza asertarlos («is not a declared output»). El umbral del
art. 14 quáter.3 se comprueba por el importe publicado —300 euros por hijo cuando se cumple, `$0.00`
cuando no— en los tres puntos de cada umbral, que es la única consecuencia observable del test de
renta.

## 4. Cuentas a mano

### 4.1 Cuantía por hijo antes de prorratear

| Artículo | Hijos que dan derecho | Cuantía por hijo | Cadena exacta |
| :--- | :--- | ---: | :--- |
| Art. 9.1 | cada hijo adoptado internacionalmente | $1,500.00 | 1.500 |
| Art. 10.1 | cada hijo de parto múltiple o de adopciones de la misma fecha | $1,000.00 | 1.000 |
| Art. 14 quáter.1 | cada segundo hijo y sucesivos | $300.00 | 300 |

Coincide con las `fixed_amounts` del fragmento congelado (`$1,500.00`, `$1,000.00`, `$300.00`).

### 4.2 Totales por declaración sin reparto (`taxpayers_sharing_deduction = 1`)

| Hijos | Art. 9 (1.500) | Art. 10 (1.000) | Art. 14 quáter (300) |
| ---: | ---: | ---: | ---: |
| 0 | $0.00 | $0.00 | $0.00 |
| 1 | $1,500.00 | $1,000.00 | $300.00 |
| 2 | $3,000.00 | $2,000.00 | $600.00 |
| 3 | $4,500.00 | $3,000.00 | $900.00 |
| 5 | $7,500.00 | $5,000.00 | $1,500.00 |

### 4.3 Reparto con `taxpayers_sharing_deduction = t` (art. 9 y art. 10)

| Hijos | t | Art. 9 | Art. 10 |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 1.500 ÷ 2 = $750.00 | 1.000 ÷ 2 = $500.00 |
| 1 | 3 | 1.500 ÷ 3 = $500.00 | 1.000 ÷ 3 = 333,33 → $333.33 |
| 1 | 7 | 1.500 ÷ 7 = 214,29 | 1.000 ÷ 7 = 142,86 |
| 2 | 2 | 3.000 ÷ 2 = $1,500.00 | 2.000 ÷ 2 = $1,000.00 |
| 2 | 3 | 3.000 ÷ 3 = $1,000.00 | 2.000 ÷ 3 = 666,67 |
| 3 | 2 | 4.500 ÷ 2 = $2,250.00 | 3.000 ÷ 2 = $1,500.00 |
| 3 | 4 | 4.500 ÷ 4 = $1,125.00 | 3.000 ÷ 4 = $750.00 |

## 5. Fronteras del ticket

| Frontera | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| $35,000.00 (art. 14 quáter.3, tributación individual) | base 34.999,99 → cumple ($600.00 con dos hijos) | base 35.000,00 → cumple ($600.00) | base 35.000,01 → no cumple ($0.00) |
| $45,000.00 (art. 14 quáter.3, tributación conjunta) | base 44.999,99 → cumple ($600.00) | base 45.000,00 → cumple ($600.00) | base 45.000,01 → no cumple ($0.00) |
| $0 / $0,01 de la base imponible | 0,00 → cumple ($600.00) | — | 0,01 → cumple ($600.00) |
| Contador de hijos en 0 y en 1 (las tres deducciones) | — | 0 hijos → $0.00 en los tres artículos | 1 hijo → $1,500.00 / $1,000.00 / $300.00 |
| Divisor en 0 (`zero_divisor`) | — | `taxpayers_sharing_deduction = 0` → cuantía íntegra, sin reducción | 1 → cuantía íntegra |

Los dos umbrales del backlog (`$35,000.00` y `$45,000.00`) son los del art. 14 quáter.3. Los
arts. 9 y 10 **no tienen límite de base imponible**: el `catala-metadata` congelado no les da
entradas de base, así que esos dos umbrales no existen en su interfaz y no hay caso que los pruebe
en esos dos *scope*.

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `general_tax_base = -$1,234.56` (caso `Depop_Negative_General_Base`), `savings_tax_base = -$500.00` (caso `Depop_Negative_Savings_Base`) y saldo negativo por suma (`-$1,234.56 + $0.00 = -$1,234.56 ≤ 35.000,00` → cumple) |
| `zero_divisor` | `-- taxpayers_sharing_deduction: 0` en los tres *scope* (`Adoption_Zero_Sharing_Taxpayers`, `Multi_Zero_Sharing_Taxpayers`, `Depop_Zero_Sharing_Taxpayers`): el divisor se blinda a 1 y la cuantía legal no se reduce |

Las clases `empty_and_singleton_list` y `boundary_dates` **no aplican**: los tres *scope* reciben
contadores `integer` (no listas) y ninguna fecha. El hecho temporal de los arts. 9.2 y 10.2
(inscripción o resolución) y la referencia al devengo de los arts. 10.3 y 14 quáter.2 los resuelve
el llamador. Tampoco hay escala en este ticket: la escala autonómica del art. 2 y su columna «cuota
íntegra» son materia de `W2-AS-01` (`Asturias_scale`, ADR 007 §5) y no de estos tres *scope*.

### 5.1 Cadena de excepciones

Ninguno de los tres *scope* congelados declara `exception` ni `label`, y los artículos no hacen
prevalecer ninguna de las tres deducciones sobre otra: no hay cláusula de incompatibilidad en los
arts. 9, 10 ni 14 quáter, de modo que un mismo hijo adoptado internacionalmente en un concejo en
riesgo de despoblamiento puede generar las deducciones de los tres *scope* a la vez, y cada uno
publica su importe íntegro. No hay, por tanto, `label` que probar en este fichero.

## 6. Art. 9 — deducción por adopción internacional (1.500 euros por hijo)

El art. 9 no tiene límite de base imponible ni cuantía alternativa: la deducción es 1.500 euros por
hijo adoptado, repartida por partes iguales cuando concurren varios contribuyentes que tributan
individualmente (art. 9.3). El resto de casos fija los extremos del contador (0 y 1), el suelo, los
dos extremos del divisor y la cadena de redondeo.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_No_Children:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_No_Children:
  # Contador en su extremo inferior: ningún hijo adoptado en el período → 1.500,00 × 0 = 0,00.
  definition result.internationally_adopted_children equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_No_Children_Zero_Sharing:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_No_Children_Zero_Sharing:
  # zero_divisor con un contador nulo y un divisor fuera de dominio: el blindaje del divisor no
  # puede convertir 0 hijos en una deducción → $0.00.
  definition result.internationally_adopted_children equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton:
  # Un hijo adoptado, sin cotitulares: 1.500,00 × 1 ÷ 1 = $1,500.00 (art. 9.1).
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Zero_Sharing_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Zero_Sharing_Taxpayers:
  # zero_divisor: el art. 9.3 no acota el número de contribuyentes por abajo. Divisor blindado a 1
  # (ADR 003 §3.e.2) → 1.500,00 × 1 ÷ 1 = $1,500.00.
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Zero_Sharing:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Zero_Sharing:
  # zero_divisor con dos hijos: 1.500,00 × 2 ÷ 1 = $3,000.00.
  definition result.internationally_adopted_children equals 2
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Five_Children_No_Sharing:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Five_Children_No_Sharing:
  # Cinco hijos adoptados sin cotitulares: 1.500,00 × 5 = $7,500.00.
  definition result.internationally_adopted_children equals 5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $7,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_Two_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_Two_Taxpayers:
  # Art. 9.3, dos contribuyentes con derecho en declaración individual: 1.500,00 ÷ 2 = $750.00.
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_Three_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_Three_Taxpayers:
  # 1.500,00 ÷ 3 = 500,00 exacto → $500.00.
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Two_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Two_Taxpayers:
  # Dos hijos y dos contribuyentes: 3.000,00 ÷ 2 = $1,500.00.
  definition result.internationally_adopted_children equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Three_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Three_Taxpayers:
  # 3.000,00 ÷ 3 = $1,000.00.
  definition result.internationally_adopted_children equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.international_adoption_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Three_Children_Two_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Three_Children_Two_Taxpayers:
  # 4.500,00 ÷ 2 = $2,250.00.
  definition result.internationally_adopted_children equals 3
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $2,250.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Three_Children_Four_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Three_Children_Four_Taxpayers:
  # 4.500,00 ÷ 4 = $1,125.00.
  definition result.internationally_adopted_children equals 3
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.international_adoption_deduction = $1,125.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_Seven_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_Seven_Taxpayers:
  # 1.500,00 ÷ 7 = 214,2857… → $214.29 (un solo redondeo, ADR 003 §3.d.1).
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.international_adoption_deduction = $214.29
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Seven_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Two_Children_Seven_Taxpayers:
  # Caso que discrimina la cadena de redondeo del fragmento congelado (`sharing_share` es
  # `decimal`, ADR 003 §3.d.1): 1.500,00 × 2 ÷ 7 = 3.000,00 ÷ 7 = 428,5714… → $428.57 con una
  # sola conversión a `money`. Redondear por hijo antes de sumar daría 214,29 × 2 = $428.58.
  definition result.internationally_adopted_children equals 2
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.international_adoption_deduction = $428.57
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_ThirtyTwo_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Singleton_ThirtyTwo_Taxpayers:
  # Mitad de céntimo exacta: 1.500,00 ÷ 32 = 46,875 → `money` redondea alejándose de cero
  # (`src/core/fiscal_types.catala_en.md` §4.2) → $46.88.
  definition result.internationally_adopted_children equals 1
  definition result.taxpayers_sharing_deduction equals 32
  assertion result.international_adoption_deduction = $46.88
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Negative_Children:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Negative_Children:
  # Contador negativo (fuera del dominio legal: el art. 9.1 no admite «hijos negativos»). El suelo
  # en $0 de toda deducción (ADR 003 §4.1) impide que 1.500,00 × (−1) se publique como −1.500,00.
  definition result.internationally_adopted_children equals -1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Adoption_Negative_Children_Zero_Sharing:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasInternationalAdoptionDeduction
scope Test_Oracle_Asturias_W2AS08_Adoption_Negative_Children_Zero_Sharing:
  # Contador negativo y divisor en cero a la vez: 1.500,00 × (−2) ÷ 1 = −3.000,00 → suelo → $0.00.
  definition result.internationally_adopted_children equals -2
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $0.00
```

## 7. Art. 10 — deducción por partos múltiples (1.000 euros por hijo)

El art. 10 tampoco tiene límite de base imponible. El contador recibe los hijos de un parto múltiple
o de dos o más adopciones constituidas en la misma fecha, ya depurados por convivencia a la fecha de
devengo (art. 10.3); el hijo único no entra en el *scope* como supuesto, pero el contador `1` sí es
una entrada posible y su tratamiento literal es 1.000 euros por ese hijo.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_No_Children:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_No_Children:
  # Extremo inferior del contador: 1.000,00 × 0 = $0.00.
  definition result.multiple_birth_children equals 0
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_No_Children_Zero_Sharing:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_No_Children_Zero_Sharing:
  # zero_divisor con contador nulo: el blindaje del divisor no crea deducción → $0.00.
  definition result.multiple_birth_children equals 0
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Singleton:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Singleton:
  # Un solo hijo computado: 1.000,00 × 1 ÷ 1 = $1,000.00 (art. 10.1, cuantía por hijo).
  definition result.multiple_birth_children equals 1
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Twins:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Twins:
  # Parto de gemelos: 1.000,00 × 2 = $2,000.00.
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Triplets:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Triplets:
  # Parto de trillizos: 1.000,00 × 3 = $3,000.00.
  definition result.multiple_birth_children equals 3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $3,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Five_Children:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Five_Children:
  # 1.000,00 × 5 = $5,000.00.
  definition result.multiple_birth_children equals 5
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $5,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Zero_Sharing_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Zero_Sharing_Taxpayers:
  # zero_divisor: divisor blindado a 1 → 1.000,00 × 2 = $2,000.00.
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.multiple_birth_deduction = $2,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Twins_Two_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Twins_Two_Taxpayers:
  # Art. 10.3, matrimonio o unión de hecho en declaración individual: 2.000,00 ÷ 2 = $1,000.00.
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.multiple_birth_deduction = $1,000.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Twins_Three_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Twins_Three_Taxpayers:
  # 2.000,00 ÷ 3 = 666,666… → $666.67.
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.multiple_birth_deduction = $666.67
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Triplets_Four_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Triplets_Four_Taxpayers:
  # 3.000,00 ÷ 4 = $750.00.
  definition result.multiple_birth_children equals 3
  definition result.taxpayers_sharing_deduction equals 4
  assertion result.multiple_birth_deduction = $750.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Twins_Seven_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Twins_Seven_Taxpayers:
  # 2.000,00 ÷ 7 = 285,714… → $285.71 (un solo redondeo al final).
  definition result.multiple_birth_children equals 2
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.multiple_birth_deduction = $285.71
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Nine_Children_Eight_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Nine_Children_Eight_Taxpayers:
  # 9.000,00 ÷ 8 = $1,125.00.
  definition result.multiple_birth_children equals 9
  definition result.taxpayers_sharing_deduction equals 8
  assertion result.multiple_birth_deduction = $1,125.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Multi_Negative_Children:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasMultipleBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Multi_Negative_Children:
  # Contador negativo fuera del dominio legal: 1.000,00 × (−3) = −3.000,00 → suelo → $0.00.
  definition result.multiple_birth_children equals -3
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.multiple_birth_deduction = $0.00
```

## 8. Art. 14 quáter — segundo y sucesivos hijos en concejos en riesgo de despoblamiento

Las tres condiciones del precepto son acumulativas y este fichero las prueba por separado y
combinadas: residencia en el concejo (art. 14 quáter.1), base imponible dentro del límite por
modalidad de tributación (art. 14 quáter.3) y prorrateo por partes iguales en declaración individual
(art. 14 quáter.2). La base imponible contra la que se compara el umbral es la **suma** de la base
general y la del ahorro (art. 48 LIRPF), que es lo que publica el fragmento congelado con dos
entradas separadas.

### 8.1 Los extremos del contador y de la residencia

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_No_Children_Resident:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_No_Children_Resident:
  # El llamador no aporta ningún segundo hijo ni sucesivo: 300,00 × 0 = $0.00, aunque la
  # residencia y la base imponible cumplan.
  definition result.second_and_later_children_born equals 0
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_Resident:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_Resident:
  # Un segundo hijo (o sucesivo) en concejo en riesgo de despoblamiento, base imponible 0,00 dentro
  # del límite: 300,00 × 1 = $300.00.
  definition result.second_and_later_children_born equals 1
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Resident:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Resident:
  # 300,00 × 2 = $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Three_Children_Resident:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Three_Children_Resident:
  # 300,00 × 3 = $900.00.
  definition result.second_and_later_children_born equals 3
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_Not_Resident:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_Not_Resident:
  # Sin residencia habitual en concejo en riesgo de despoblamiento o en crisis demográfica
  # (art. 14 quáter.1) la deducción no nace, aunque el hijo exista y la base esté a cero → $0.00.
  definition result.second_and_later_children_born equals 1
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Not_Resident:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Not_Resident:
  # Dos segundos hijos sin el requisito de residencia → $0.00 (la residencia es requisito de
  # derecho, no una reducción proporcional).
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Negative_Children:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Negative_Children:
  # Contador negativo fuera del dominio legal: 300,00 × (−2) = −600,00 → suelo → $0.00.
  definition result.second_and_later_children_born equals -2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

### 8.2 Art. 14 quáter.3 — frontera de 35.000 euros en tributación individual

«No resulte superior a 35.000 euros» incluye el valor exacto (ADR 003 §1.1). El primer trío aísla el
umbral con la base general desnuda; el segundo trío lo cruza con la base del ahorro, de modo que un
módulo que solo mirase la base general acertaría en los tres primeros casos y fallaría en los tres
últimos.

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Individual_34999_99:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Individual_34999_99:
  # u − 0,01 del umbral individual: base imponible 34.999,99 + 0,00 = 34.999,99 ≤ 35.000,00 →
  # 300,00 × 2 = $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Individual_35000_00:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Individual_35000_00:
  # u del umbral individual: 35.000,00 **no es superior** a 35.000,00 → el límite se cumple →
  # 300,00 × 2 = $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Individual_35000_01:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Individual_35000_01:
  # u + 0,01: 35.000,01 es superior a 35.000,00 → el art. 14 quáter.3 niega el derecho → $0.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Individual_Savings_At_Limit:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Individual_Savings_At_Limit:
  # La «base imponible» del art. 14 quáter.3 es general + ahorro (art. 48 LIRPF):
  # 30.000,00 + 5.000,00 = 35.000,00 ≤ 35.000,00 → 300,00 × 2 = $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Individual_Savings_Over_Limit:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Individual_Savings_Over_Limit:
  # Un céntimo de base del ahorro expulsa del límite: 30.000,00 + 5.000,01 = 35.000,01 > 35.000,00
  # → $0.00, aunque la base general sola (30.000,00) cumpliría.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Individual_At_Joint_Threshold:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Individual_At_Joint_Threshold:
  # Los 45.000 euros del art. 14 quáter.3 son del supuesto de tributación conjunta: en individual,
  # con 45.000,00 de base, el límite aplicable sigue siendo 35.000,00 → $0.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Individual_Forty_Thousand:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Individual_Forty_Thousand:
  # 40.000,00 de base en tributación individual: por encima de 35.000,00 → $0.00. Es el mismo
  # hecho que el caso anterior (mismo importe en conjunta) con la otra modalidad, para que la
  # frontera no se pueda satisfacer ignorando `filing_mode`.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

### 8.3 Art. 14 quáter.3 — frontera de 45.000 euros en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Joint_44999_99:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Joint_44999_99:
  # u − 0,01 del umbral conjunto: 44.999,99 ≤ 45.000,00 → 300,00 × 2 = $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Joint_45000_00:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Joint_45000_00:
  # u del umbral conjunto: 45.000,00 no es superior a 45.000,00 → $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Joint_45000_01:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Joint_45000_01:
  # u + 0,01: 45.000,01 > 45.000,00 → $0.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Joint_Savings_At_Limit:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Joint_Savings_At_Limit:
  # 40.000,00 + 5.000,00 = 45.000,00 ≤ 45.000,00 en conjunta → $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Joint_Savings_Over_Limit:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Joint_Savings_Over_Limit:
  # 40.000,00 + 5.000,01 = 45.000,01 > 45.000,00 → $0.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Joint_At_Individual_Threshold:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Joint_At_Individual_Threshold:
  # En conjunta el límite es 45.000,00: una base de 35.000,00 (que en individual estaría justo en
  # el límite) cumple holgadamente → $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Joint_50000_00_Not_Resident:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Joint_50000_00_Not_Resident:
  # Los dos requisitos fallan a la vez (sin residencia y base 50.000,00 > 45.000,00) → $0.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals false
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $0.00
```

### 8.4 Frontera de $0 y bases negativas

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Zero_Base_One_Cent_Savings:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Zero_Base_One_Cent_Savings:
  # Segundo punto de la frontera de $0: base imponible 0,00 + 0,01 = 0,01 ≤ 35.000,00 → $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Negative_General_Base:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Negative_General_Base:
  # negative_money: base imponible general −1.234,56 (fuera de dominio en la declaración real, pero
  # el precepto solo pone un techo «no resulte superior a»). −1.234,56 ≤ 35.000,00 cumple el límite
  # → 300,00 × 2 = $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals -$1,234.56
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Negative_Savings_Base:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Negative_Savings_Base:
  # negative_money en la base del ahorro: 0,00 + (−500,00) = −500,00 ≤ 35.000,00 en individual →
  # 300,00 × 1 = $300.00 (la deducción nunca es negativa).
  definition result.second_and_later_children_born equals 1
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.depopulation_birth_deduction = $300.00
```

### 8.5 Art. 14 quáter.2 — prorrateo por partes iguales

```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Zero_Sharing_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Zero_Sharing_Taxpayers:
  # zero_divisor con todos los requisitos cumplidos: divisor blindado a 1 (ADR 003 §3.e.2) →
  # 300,00 × 2 ÷ 1 = $600.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.depopulation_birth_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Two_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Two_Taxpayers:
  # Art. 14 quáter.2 con dos contribuyentes con derecho en declaración individual y la base dentro
  # del límite: 600,00 ÷ 2 = $300.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.depopulation_birth_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Three_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Three_Taxpayers:
  # 600,00 ÷ 3 = $200.00.
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.depopulation_birth_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Three_Children_Two_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Three_Children_Two_Taxpayers:
  # 900,00 ÷ 2 = $450.00.
  definition result.second_and_later_children_born equals 3
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.depopulation_birth_deduction = $450.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Five_Children_Three_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Five_Children_Three_Taxpayers:
  # 1.500,00 ÷ 3 = $500.00.
  definition result.second_and_later_children_born equals 5
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.depopulation_birth_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Seven_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Two_Children_Seven_Taxpayers:
  # 600,00 ÷ 7 = 85,7142… → $85.71 (un solo redondeo al final, ADR 003 §3.d.1).
  definition result.second_and_later_children_born equals 2
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.depopulation_birth_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_ThirtyTwo_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_ThirtyTwo_Taxpayers:
  # Mitad de céntimo: 300,00 ÷ 32 = 9,375 → redondeo alejándose de cero → $9.38.
  definition result.second_and_later_children_born equals 1
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 32
  assertion result.depopulation_birth_deduction = $9.38
```
```catala
#[test]
declaration scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_At_Joint_Limit_Two_Taxpayers:
  output result scope Asturias_birth_and_adoption_deductions.AsturiasDepopulationBirthDeduction
scope Test_Oracle_Asturias_W2AS08_Depop_Singleton_At_Joint_Limit_Two_Taxpayers:
  # Requisitos cumplidos justo en el límite conjunto (40.000,00 + 5.000,00 = 45.000,00) con dos
  # contribuyentes con derecho: 300,00 ÷ 2 = $150.00.
  definition result.second_and_later_children_born equals 1
  definition result.residence_in_depopulation_risk_council equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.depopulation_birth_deduction = $150.00
```

## 9. Cierre

Los sesenta y dos escenarios anteriores cubren, para los tres *scope* congelados: el importe legal
de cada uno (1.500 / 1.000 / 300 euros por hijo) en los extremos del contador (0 y 1), el suelo en
`$0` frente a contadores negativos, el divisor en 0 frente al divisor 1, el reparto por partes
iguales con divisores exactos y con división periódica, la modalidad de tributación en los dos
valores del enumerado y los tres puntos de los dos umbrales del art. 14 quáter.3 medidos sobre la
suma de las bases general y del ahorro. Ningún valor esperado se ha tomado de una ejecución del
módulo.
