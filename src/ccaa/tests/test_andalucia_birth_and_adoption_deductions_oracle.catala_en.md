> Using Andalucia_birth_and_adoption_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AN-04 Deducciones por nacimiento, adopción, acogimiento familiar (art. 11) y adopción internacional (art. 12)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/andalucia/BOE-A-2021-17915.md` (BOE-A-2021-17915, commit
`feeb17585f1e3df312b83aae43ad8f81ce6f41f2`), artículo 11 (líneas 289-308), artículo 12 (líneas
309-318) y artículo 8 (líneas 233-242), más el artículo 5 (concepto de familia numerosa, líneas
227-232) para la incompatibilidad del art. 11.5. La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/andalucia.json`, con huella
`493d02e34ed46a7edd3a9321aebdccb85df08bb6cfb2256f0eaa707fe6f0e409`.

## 0. Texto de los artículos (cita literal)

**Artículo 8. Consideración de municipios con problemas de despoblación.**

1\. A los efectos de esta Ley, tendrán la consideración de municipios con problemas de despoblación aquellos cuya cifra de población sea de menos de 3.000 habitantes.

**Artículo 11. Deducción por nacimiento, adopción de hijos o acogimiento familiar de menores.**

1\. Los contribuyentes tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 200 euros por cada hijo nacido, adoptado o por cada menor en régimen de acogimiento familiar simple, permanente o preadoptivo, administrativo o judicial, en el periodo impositivo en el que se produzca el nacimiento, la adopción o el acogimiento.

2\. No obstante, el importe de la deducción será de 400 euros si el contribuyente reside en un municipio con problemas de despoblación.

3\. En el caso de partos, adopciones o acogimientos múltiples, la cuantía correspondiente de la deducción se incrementará en 200 euros por cada hijo o, en su caso, por cada menor.

4\. Cuando sean dos los contribuyentes que tengan derecho a la aplicación de la deducción, su importe se distribuirá por partes iguales.

5\. Esta deducción es incompatible con la aplicación de la deducción autonómica por adopción de hijos en el ámbito internacional regulada en el artículo 12 y con la aplicación de la deducción para familia numerosa del artículo 14.

6\. En caso de acogimiento familiar, únicamente podrá aplicar la deducción el contribuyente que no haya recibido ayudas de la Administración de la Comunidad Autónoma de Andalucía vinculadas con el acogimiento. Asimismo, será necesario que el menor conviva con el contribuyente al menos 90 días durante el período impositivo en el que se produzca el acogimiento.

No dará lugar a esta deducción el supuesto de acogimiento familiar preadoptivo cuando se haya producido la adopción del menor durante el periodo impositivo, sin perjuicio de la aplicación, en su caso, de la deducción por adopción.

**Artículo 12. Deducción autonómica por adopción de hijos en el ámbito internacional.**

1\. En los supuestos de adopción internacional, los contribuyentes tendrán derecho a aplicar en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas una deducción de 600 euros por cada hijo adoptado en el período impositivo en el que se haya inscrito la adopción en el Registro Civil.

2\. Tendrán derecho a aplicar esta deducción aquellos contribuyentes cuando la suma de las bases imponibles general y del ahorro no sea superior a 80.000 euros, en caso de tributación individual, o a 100.000 euros, en caso de tributación conjunta.

3\. Se entenderá que la adopción tiene carácter internacional cuando así resulte de las normas y convenios aplicables a esta materia.

4\. Cuando sean dos los contribuyentes que tengan derecho a la aplicación de la deducción prevista en este artículo, su importe se distribuirá por partes iguales.

## 1. Reglas de traducción aplicadas (ADR 003, ADR 004 y convenciones del fragmento)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «de menos de 3.000 habitantes» (art. 8.1, invocado por el art. 11.2) | `municipality_population < 3000` | ADR 003 §1.1, fila «inferior a / menor de U»: el valor exacto queda fuera |
| «no sea superior a 80.000 euros / a 100.000 euros» (art. 12.2) | `suma <= 80,000.00` en individual, `<= 100,000.00` en conjunta | ADR 003 §1.1, fila «no supere U»: el valor exacto queda dentro |
| «por cada hijo» / «por cada hijo o (…) cada menor» (arts. 11.1 y 11.3, 12.1) | multiplicación por el conteo | lectura literal |
| «por partes iguales» (arts. 11.4 y 12.4) | una sola conversión a `money` al final, en `decimal` | ADR 003 §3.c.1 y §3.d.1; `AGENTS.md` §5.4 |
| toda deducción en cuota | se acota en `$0` | ADR 003 §4.1 y convención del fragmento |
| `taxpayers_sharing_deduction` = 0 (fuera de dominio) | divisor protegido a 1 (`Integer.max of 1, …`) | convención del fragmento (`zero_divisor_fields: []`, divisores por defecto de `scripts/check_boundaries.py`) |

### 1.1 Cómo se compone la deducción del art. 11

La cadena que impone el texto, apartado a apartado:

1. **Art. 11.1 — regla general: 200 euros por cada hijo o menor.**
2. **Art. 11.2 — excepción que sustituye la cuantía anterior** («No obstante, el importe de la
   deducción será de 400 euros si el contribuyente reside en un municipio con problemas de
   despoblación»). No se suma a los 200: los reemplaza. Con un hijo en municipio despoblado la
   deducción es **400,00**, no 600,00. El requisito es la **residencia del contribuyente** (así lo
   dice el apartado 2 y así lo recoge el comentario de la `catala-metadata`: art. 11.2 y art. 8), de
   modo que el dato de entrada es la cifra de población del municipio de residencia, no la del lugar
   del nacimiento.
3. **Art. 11.3 — incremento de 200 euros por cada hijo o menor** cuando el parto, la adopción o el
   acogimiento sean múltiples. La «cuantía correspondiente» sobre la que opera el incremento es la
   que resulte del apartado 1 o del 2, es decir, 200 o 400; por eso el incremento se compone con el
   importe ya corregido por despoblación: **municipio despoblado + gemelos = (400 + 200) × 2 =
   1.200,00**. La `catala-metadata` lo dice con un `internal amount_per_child content money`, es decir,
   un importe **por hijo** y no por declaración.
4. **Art. 11.4 — partes iguales entre dos contribuyentes con derecho.** El reparto se hace en
   `decimal` y se convierte a `money` una sola vez.
5. **Art. 11.5 — incompatibilidad con el art. 12 y con el art. 14.** No se modela dentro de ningún
   *scope*: los tres módulos publican su deducción y el llamador entrega `$0` en la que no aplique
   (`docs/wave2_backlog/andalucia.json`, `incompatibilities` del art. 11.5, y ADR 004 §2). Este
   fichero prueba que **cada *scope* publica su importe íntegro**, sin anularse entre sí.
6. **Art. 11.6 — filtros del acogimiento** (no haber recibido ayudas autonómicas, convivencia de al
   menos 90 días, acogimiento preadoptivo con adopción en el período). Llegan **ya depurados** en el
   contador `qualifying_births_adoptions_or_foster_placements`: la `catala-metadata` lo dice
   literalmente («El llamador excluye los supuestos que no dan derecho»). El *scope* no recibe días
   ni booleanos de ayuda, así que el umbral de 90 días no es una frontera ejercitable aquí (§7).

### 1.2 Cómo se compone la deducción del art. 12

1. **Art. 12.1 — 600 euros por cada hijo adoptado** en el período en que se inscribe la adopción en
   el Registro Civil. El *scope* no recibe fechas: la inscripción en el período es un dato del
   llamador.
2. **Art. 12.2 — límite de renta que condiciona el derecho**: la suma de las bases imponibles
   general y del ahorro **no superior** a 80.000 euros en individual o 100.000 en conjunta. Es una
   condición de derecho, no una reducción proporcional: por encima del umbral la deducción es 0,00
   aunque haya hijos adoptados.
3. **Art. 12.4 — partes iguales entre dos contribuyentes con derecho.**

## 2. Cuentas a mano — Art. 11 (nacimiento, adopción y acogimiento)

### 2.1 Cuantía por hijo antes de repartir

| Municipio | Múltiple | Importe por hijo | Cadena exacta |
| :--- | :--- | ---: | :--- |
| No despoblado (≥ 3.000) | no | $200.00 | 200 (art. 11.1) |
| No despoblado (≥ 3.000) | sí | $400.00 | 200 + 200 (arts. 11.1 y 11.3) |
| Despoblado (< 3.000) | no | $400.00 | 400 (art. 11.2) |
| Despoblado (< 3.000) | sí | $600.00 | 400 + 200 (arts. 11.2 y 11.3) |

### 2.2 Total por declaración, sin reparto (`taxpayers_sharing_deduction = 1`)

| Hijos o menores | Municipio | Múltiple | Cadena exacta | Esperado |
| ---: | :--- | :--- | :--- | ---: |
| 0 | cualquiera | cualquiera | 200 × 0 | $0.00 |
| 1 | no despoblado | no | 200 × 1 | $200.00 |
| 1 | despoblado | no | 400 × 1 | $400.00 |
| 1 | despoblado | sí | (400 + 200) × 1 | $600.00 |
| 2 | no despoblado | no | 200 × 2 | $400.00 |
| 2 | despoblado | no | 400 × 2 | $800.00 |
| 2 | no despoblado | sí | (200 + 200) × 2 = 400 × 2 | $800.00 |
| 2 | despoblado | sí | (400 + 200) × 2 = 600 × 2 | $1,200.00 |
| 3 | no despoblado | no | 200 × 3 | $600.00 |
| 3 | no despoblado | sí | (200 + 200) × 3 = 400 × 3 | $1,200.00 |
| 3 | despoblado | sí | (400 + 200) × 3 = 600 × 3 | $1,800.00 |

### 2.3 Reparto entre contribuyentes (art. 11.4) — un solo redondeo

| Hijos | Municipio | Múltiple | Total | `n` | Cadena exacta | Un solo redondeo (correcto) | Redondeo por hijo (prohibido) |
| ---: | :--- | :--- | ---: | ---: | :--- | ---: | ---: |
| 1 | no despoblado | no | 200,00 | 2 | 200,00 ÷ 2 = 100,00 | $100.00 | $100.00 |
| 2 | despoblado | sí | 1.200,00 | 2 | 1.200,00 ÷ 2 = 600,00 | $600.00 | $600.00 |
| 1 | no despoblado | no | 200,00 | 3 | 200,00 ÷ 3 = 66,666… | $66.67 | $66.67 |
| **2** | **despoblado** | **sí** | **1.200,00** | **7** | **1.200,00 ÷ 7 = 171,428571…** | **$171.43** | **$171.42** |
| **3** | **despoblado** | **sí** | **1.800,00** | **7** | **1.800,00 ÷ 7 = 257,142857…** | **$257.14** | **$257.13** |

Las dos filas de siete discriminan: 600,00 ÷ 7 = 85,714285… → 85,71 por hijo, y 85,71 × 2 = 171,42
frente a los 171,428571… del cociente exacto. Se espera **$171.43** y **$257.14**. Redondear la cuota
de cada hijo y después sumar es exactamente la práctica que ADR 003 §3.c.1 prohíbe.

## 3. Cuentas a mano — Art. 12 (adopción internacional)

### 3.1 Importe sin reparto

| Hijos adoptados | Cadena exacta | Esperado |
| ---: | :--- | ---: |
| 0 | 600 × 0 | $0.00 |
| 1 | 600 × 1 | $600.00 |
| 2 | 600 × 2 | $1,200.00 |
| 3 | 600 × 3 | $1,800.00 |

### 3.2 Reparto entre contribuyentes (art. 12.4)

| Hijos | Total | `n` | Cadena exacta | Esperado |
| ---: | ---: | ---: | :--- | ---: |
| 1 | 600,00 | 2 | 600,00 ÷ 2 = 300,00 | $300.00 |
| 3 | 1.800,00 | 2 | 1.800,00 ÷ 2 = 900,00 | $900.00 |
| **3** | **1.800,00** | **7** | **1.800,00 ÷ 7 = 257,142857…** | **$257.14** |

La última fila discrimina igual que en el art. 11: 600,00 ÷ 7 = 85,714285… → 85,71; 85,71 × 3 =
257,13, frente a 257,142857… → **$257.14**.

### 3.3 El límite de renta del art. 12.2

La suma se compara con el umbral de la modalidad de tributación, y el umbral exacto **cumple**.

| Modalidad | Base general | Base del ahorro | Suma | Umbral | ¿Cumple? | Hijos | Esperado |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: |
| Individual | 79.999,99 | 0,00 | 79.999,99 | 80.000,00 | sí (u − 0,01) | 1 | $600.00 |
| Individual | 80.000,00 | 0,00 | 80.000,00 | 80.000,00 | sí (u) | 1 | $600.00 |
| Individual | 80.000,01 | 0,00 | 80.000,01 | 80.000,00 | no (u + 0,01) | 1 | $0.00 |
| Conjunta | 99.999,99 | 0,00 | 99.999,99 | 100.000,00 | sí (u − 0,01) | 1 | $600.00 |
| Conjunta | 100.000,00 | 0,00 | 100.000,00 | 100.000,00 | sí (u) | 1 | $600.00 |
| Conjunta | 100.000,01 | 0,00 | 100.000,01 | 100.000,00 | no (u + 0,01) | 1 | $0.00 |
| Individual | 85.000,00 | 0,00 | 85.000,00 | 80.000,00 | no | 1 | $0.00 |
| Conjunta | 85.000,00 | 0,00 | 85.000,00 | 100.000,00 | sí | 1 | $600.00 |
| Conjunta | 95.000,00 | 5.000,00 | 100.000,00 | 100.000,00 | sí (por la suma de las dos bases) | 1 | $600.00 |
| Conjunta | 0,00 | 100.000,00 | 100.000,00 | 100.000,00 | sí (todo en la base del ahorro) | 1 | $600.00 |
| Individual | 100.000,00 | 0,00 | 100.000,00 | 80.000,00 | no (el umbral de la conjunta no se aplica) | 1 | $0.00 |

Las filas 7 y 8 son las que prueban que el umbral lo elige la **modalidad** y no el importe: la misma
suma de 85.000,00 incumple en individual y cumple en conjunta. La fila 11 hace lo propio con
100.000,00, que es el umbral de la conjunta y no el de la individual.

## 4. Cadena de excepciones que el texto hace prevalecer

1. **Art. 11.1 → art. 11.2.** La despoblación no se suma: la cuantía por hijo pasa de 200 a 400. Con
   un hijo en municipio despoblado la deducción es $400.00 y no $600.00 ni $1.000.00.
2. **Art. 11.2 → art. 11.3.** El incremento de 200 opera sobre la cuantía ya corregida: 600,00 por
   hijo en municipio despoblado con parto múltiple. Si el módulo incrementara los 200 del apartado 1
   obtendría 400,00 por hijo; si ignorara el incremento, 400,00. Los dos errores se ven en las filas
   de 2.000 habitantes con múltiple.
3. **Art. 11.5, párrafo primero.** La incompatibilidad con el art. 12 y con el art. 14 no vive en
   ningún *scope*: el llamador entrega `$0` en la que no aplique. Por eso este fichero prueba el par
   *nacimiento-publica-200,00* / *adopción-internacional-publica-600,00* sobre el mismo hijo: ninguna
   de las dos salidas se anula sola.
4. **Art. 11.6, párrafo segundo.** El acogimiento preadoptivo con adopción en el período no da
   derecho; como entra por el contador ya depurado, el caso ejercitable es el de contador a 0
   (`qualifying_births_adoptions_or_foster_placements = 0` → $0.00).
5. **Art. 12.1 → art. 12.2.** El límite de renta prevalecer sobre la cuantía: por encima del umbral,
   0,00 aunque haya tres hijos adoptados en el período.

## 5. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` / `u − 1` | `u` | `u + 0,01` / `u + 1` |
| :--- | :--- | :--- | :--- |
| 3.000 habitantes (art. 8.1, art. 11.2) | 2.999 → despoblado ($400.00) | 3.000 → **no** despoblado ($200.00) | 3.001 → no despoblado ($200.00) |
| $80,000.00 (art. 12.2, individual) | 79.999,99 → cumple ($600.00) | 80.000,00 → cumple ($600.00) | 80.000,01 → no cumple ($0.00) |
| $100,000.00 (art. 12.2, conjunta) | 99.999,99 → cumple ($600.00) | 100.000,00 → cumple ($600.00) | 100.000,01 → no cumple ($0.00) |
| 90 días (art. 11.6) | no ejercitable: el *scope* no recibe días (§7) | no ejercitable | no ejercitable |
| 0 hijos o menores (arts. 11.1 y 12.1) | — | 0 → $0.00 | — |
| 0 habitantes (art. 8.1) | — | 0 → despoblado ($400.00) | — |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `zero_divisor` (declarada por el ticket) | `taxpayers_sharing_deduction = 0` en los dos *scope*: el divisor se protege a 1 (`Integer.max of 1, …`), así que el importe es el íntegro ($800.00 en el art. 11 con gemelos y $600.00 en el art. 12) |
| `negative_money` (no declarada) | `savings_tax_base = -$500.00` y `-$5,000.00` en el art. 12: la suma baja y el límite se cumple ($600.00); el art. 11 no tiene entradas de importe, solo conteos |
| `empty_and_singleton_list` (no declarada) | no aplica: ningún *input* del ticket es una lista |
| `boundary_dates` (no declarada) | no aplica: ningún *input* del ticket es una fecha (la inscripción registral y la convivencia llegan ya resueltas) |

De las cuatro fronteras que declara el ticket, **tres se prueban en el céntimo o en el habitante** y la
de 90 días no es una entrada del contrato congelado; queda documentada en §7 y en el cierre JSON.

## 6. Casos

### 6.1 Art. 11 — cuantía por hijo y conteo

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Zero_Children_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Zero_Children_0_00:
  # Art. 11.1: la deducción es «por cada hijo o menor». Sin hijos ni menores, 0,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 0
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Zero_Children_Depopulated_Multiple_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Zero_Children_Depopulated_Multiple_0_00:
  # Frontera 0 del conteo con las dos circunstancias activas: 600,00 × 0 = 0,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 0
  definition result.municipality_population equals 2000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_One_Child_200_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_One_Child_200_00:
  # Art. 11.1, regla general: 200,00 por cada hijo en municipio no despoblado.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Three_Children_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Three_Children_600_00:
  # Art. 11.1 con tres hijos no múltiples: 200,00 × 3 = 600,00 (el incremento del art. 11.3
  # exige parto, adopción o acogimiento múltiples, no basta con que haya tres hijos).
  definition result.qualifying_births_adoptions_or_foster_placements equals 3
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $600.00
```

### 6.2 Art. 8.1 y 11.2 — frontera de los 3.000 habitantes («de menos de»)

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Population_Zero_400_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Population_Zero_400_00:
  # Frontera 0 del umbral de población: 0 habitantes es «menos de 3.000» → art. 11.2, 400,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 0
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Population_2999_Depopulated_400_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Population_2999_Depopulated_400_00:
  # u − 1 del umbral de 3.000 habitantes: 2.999 < 3.000 → municipio despoblado, 400,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 2999
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Population_3000_Not_Depopulated_200_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Population_3000_Not_Depopulated_200_00:
  # u del umbral: el art. 8.1 dice «de menos de 3.000 habitantes», así que 3.000 exactos NO son
  # municipio despoblado (ADR 003 §1.1) → regla general del art. 11.1, 200,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 3000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Population_3001_Not_Depopulated_200_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Population_3001_Not_Depopulated_200_00:
  # u + 1 del umbral: 3.001 habitantes → no despoblado, 200,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 3001
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Population_2999_Two_Children_800_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Population_2999_Two_Children_800_00:
  # La cuantía del art. 11.2 es por hijo: 400,00 × 2 = 800,00 con dos hijos no múltiples.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 2999
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $800.00
```

### 6.3 Art. 11.3 — partos, adopciones o acogimientos múltiples

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_Two_Children_800_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_Two_Children_800_00:
  # Art. 11.3 con gemelos en municipio no despoblado: (200 + 200) × 2 = 800,00. Si el incremento
  # fuera por parto y no por hijo, saldría 600,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_Three_Children_1200_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_Three_Children_1200_00:
  # Art. 11.3 con trillizos: (200 + 200) × 3 = 1.200,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 3
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_And_Depopulation_Two_1200_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_And_Depopulation_Two_1200_00:
  # Art. 11.2 y 11.3 encadenados: (400 + 200) × 2 = 1.200,00. Incrementar los 200 del apartado 1
  # daría 800,00; ignorar el incremento daría 800,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 2000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_And_Depopulation_Three_1800_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_And_Depopulation_Three_1800_00:
  # Art. 11.2 y 11.3 con trillizos: (400 + 200) × 3 = 1.800,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 3
  definition result.municipality_population equals 2000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $1,800.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_Depopulated_One_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Multiple_Depopulated_One_600_00:
  # Forma del contrato (un solo menor con la marca de múltiple): el incremento del art. 11.3 es
  # una cuantía por hijo, que se suma a la del art. 11.2: 400 + 200 = 600,00. Prueba que el
  # incremento no depende del conteo, sino de la marca de multiplicidad.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 2000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $600.00
```

### 6.4 Arts. 11.4 y 11.6 — reparto por partes iguales y contador depurado

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Two_100_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Two_100_00:
  # Art. 11.4: dos contribuyentes con derecho → 200,00 ÷ 2 = 100,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_adoption_or_foster_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Two_1200_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Two_1200_600_00:
  # Gemelos en municipio despoblado entre dos contribuyentes: 600,00 × 2 = 1.200,00 ÷ 2 = 600,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 2000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.birth_adoption_or_foster_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Three_66_67:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Three_66_67:
  # Art. 11.4 entre tres: 200,00 ÷ 3 = 66,666… → 66,67 (un solo redondeo, alejándose de cero).
  definition result.qualifying_births_adoptions_or_foster_placements equals 1
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 3
  assertion result.birth_adoption_or_foster_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Seven_Single_Rounding_171_43:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Seven_Single_Rounding_171_43:
  # Discriminador de redondeo (ADR 003 §3.c.1): 1.200,00 ÷ 7 = 171,428571… → 171,43. Redondear
  # los 600,00 de cada hijo (85,71) y sumar daría 171,42.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 2000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.birth_adoption_or_foster_deduction = $171.43
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Seven_Three_257_14:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Seven_Three_257_14:
  # Segundo discriminador de redondeo: 1.800,00 ÷ 7 = 257,142857… → 257,14; por hijo, 85,71 × 3
  # = 257,13.
  definition result.qualifying_births_adoptions_or_foster_placements equals 3
  definition result.municipality_population equals 2000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.birth_adoption_or_foster_deduction = $257.14
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Zero_Divisor_800_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Sharing_Zero_Divisor_800_00:
  # zero_divisor: el art. 11.4 solo prevé dos contribuyentes, así que 0 está fuera de dominio; el
  # fragmento protege el divisor con Integer.max of 1 y el importe es el íntegro: (200 + 200) × 2 =
  # 800,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals 2
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals true
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.birth_adoption_or_foster_deduction = $800.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Birth_Negative_Count_Clamped_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaBirthAdoptionOrFosterDeduction
scope Test_Oracle_Andalucia_W2AN04_Birth_Negative_Count_Clamped_0_00:
  # Entrada fuera de dominio (un conteo negativo). Convención del fragmento y ADR 003 §4.1: la
  # deducción en cuota nunca es negativa, 200,00 × (−1) se acota en 0,00.
  definition result.qualifying_births_adoptions_or_foster_placements equals -1
  definition result.municipality_population equals 5000
  definition result.multiple_birth_adoption_or_foster_placement equals false
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.birth_adoption_or_foster_deduction = $0.00
```

### 6.5 Art. 12.1 — cuantía por hijo adoptado en el ámbito internacional

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Zero_Children_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Zero_Children_0_00:
  # Art. 12.1: «600 euros por cada hijo adoptado». Sin hijos adoptados, 0,00 aunque la renta cumpla.
  definition result.internationally_adopted_children_count equals 0
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_One_Child_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_One_Child_600_00:
  # Art. 12.1: 600,00 × 1 con renta muy por debajo del umbral.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Two_Children_1200_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Two_Children_1200_00:
  # Art. 12.1: 600,00 × 2 = 1.200,00.
  definition result.internationally_adopted_children_count equals 2
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,200.00
```

### 6.6 Art. 12.2 — frontera de 80.000,00 € en tributación individual

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_79999_99_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_79999_99_600_00:
  # u − 0,01 del umbral individual: 79.999,99 no es superior a 80.000 → art. 12.2 se cumple: 600,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $79,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_80000_00_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_80000_00_600_00:
  # u del umbral individual: «no sea superior a 80.000 euros» incluye el valor exacto (ADR 003
  # §1.1) → 600,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_80000_01_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_80000_01_0_00:
  # u + 0,01 del umbral individual: 80.000,01 sí es superior a 80.000 → sin derecho, 0,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_Two_At_Limit_1200_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_Two_At_Limit_1200_00:
  # Dos hijos en el umbral exacto: el límite no recorta el importe, solo condiciona el derecho:
  # 600,00 × 2 = 1.200,00.
  definition result.internationally_adopted_children_count equals 2
  definition result.general_tax_base equals $80,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_Two_Over_Limit_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Individual_Two_Over_Limit_0_00:
  # Dos hijos un céntimo por encima del umbral: el art. 12.2 prevalece sobre el art. 12.1 y la
  # deducción es 0,00, no 1.200,00.
  definition result.internationally_adopted_children_count equals 2
  definition result.general_tax_base equals $80,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

### 6.7 Art. 12.2 — frontera de 100.000,00 € en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_99999_99_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_99999_99_600_00:
  # u − 0,01 del umbral conjunto: 99.999,99 cumple el art. 12.2 → 600,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $99,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_100000_00_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_100000_00_600_00:
  # u del umbral conjunto: 100.000,00 exactos cumplen («no sea superior») → 600,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_100000_01_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_100000_01_0_00:
  # u + 0,01 del umbral conjunto: 100.000,01 no da derecho → 0,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $100,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_Sum_Across_Both_Bases_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_Sum_Across_Both_Bases_600_00:
  # El límite se aplica a la suma de las dos bases: 95.000,00 + 5.000,00 = 100.000,00 = u → 600,00.
  # Comparar solo la base general (95.000 en individual) también cumpliría, pero comparar solo la
  # base del ahorro o no sumar dejaría el caso indeterminado.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $95,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_Savings_Only_At_Limit_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Joint_Savings_Only_At_Limit_600_00:
  # Suma con la base del ahorro sola: 0,00 + 100.000,00 = 100.000,00 = u en conjunta → 600,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $100,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```

### 6.8 Art. 12.2 — el umbral lo elige la modalidad, no el importe

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_85000_Individual_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_85000_Individual_0_00:
  # Con 85.000,00 en individual se supera el umbral de 80.000 → 0,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $85,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_85000_Joint_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_85000_Joint_600_00:
  # La misma suma de 85.000,00 en conjunta está por debajo de 100.000 → 600,00. Este par prueba
  # que el umbral depende de filing_mode.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $85,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_100000_Individual_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_100000_Individual_0_00:
  # Los 100.000,00 del umbral conjunto, aplicados en individual: 100.000 > 80.000 → 0,00. El
  # módulo no puede tomar el umbral más alto para cualquier modalidad.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $100,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

### 6.9 Art. 12.4 — reparto por partes iguales y redondeo único

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Two_300_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Two_300_00:
  # Art. 12.4 entre dos contribuyentes: 600,00 ÷ 2 = 300,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Two_Three_900_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Two_Three_900_00:
  # Art. 12.4 con tres hijos: 600,00 × 3 = 1.800,00 ÷ 2 = 900,00.
  definition result.internationally_adopted_children_count equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 2
  assertion result.international_adoption_deduction = $900.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Seven_Single_Rounding_257_14:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Seven_Single_Rounding_257_14:
  # Discriminador de redondeo: 1.800,00 ÷ 7 = 257,142857… → 257,14. Redondeando por hijo
  # (600,00 ÷ 7 = 85,71) y sumando saldría 257,13.
  definition result.internationally_adopted_children_count equals 3
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 7
  assertion result.international_adoption_deduction = $257.14
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Zero_Divisor_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sharing_Zero_Divisor_600_00:
  # zero_divisor: 0 contribuyentes está fuera de dominio (el art. 12.4 prevé dos); con el divisor
  # protegido a 1 el importe íntegro es 600,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 0
  assertion result.international_adoption_deduction = $600.00
```

### 6.10 Art. 12.2 con bases negativas y casos límite de la suma

```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Negative_Savings_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Negative_Savings_600_00:
  # negative_money: 79.000,00 + (−500,00) = 78.500,00 ≤ 80.000 → el art. 12.2 se cumple y la
  # deducción es 600,00. La base del ahorro negativa no anula el derecho.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $79,000.00
  definition result.savings_tax_base equals -$500.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_At_Limit_With_Negative_Savings_600_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Sum_At_Limit_With_Negative_Savings_600_00:
  # El límite se mide sobre la suma, no sobre cada base: 85.000,00 + (−5.000,00) = 80.000,00 = u
  # en individual → 600,00. Comparar la base general sola daría 0,00.
  definition result.internationally_adopted_children_count equals 1
  definition result.general_tax_base equals $85,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Andalucia_W2AN04_Intl_Over_Limit_No_Children_0_00:
  output result scope Andalucia_birth_and_adoption_deductions.AndaluciaInternationalAdoptionDeduction
scope Test_Oracle_Andalucia_W2AN04_Intl_Over_Limit_No_Children_0_00:
  # Las dos barreras a la vez: sin hijos adoptados y por encima del umbral → 0,00.
  definition result.internationally_adopted_children_count equals 0
  definition result.general_tax_base equals $90,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayers_sharing_deduction equals 1
  assertion result.international_adoption_deduction = $0.00
```

## 7. Cobertura declarada y cobertura no aplicable

- **Fronteras probadas en el céntimo o en el habitante:** $80,000.00 y $100,000.00 del art. 12.2
  (u − 0,01, u y u + 0,01 de cada uno, más el cruce de modalidades) y 3.000 habitantes del art. 8.1
  (0, 2.999, 3.000 y 3.001). Las cuantías fijas de 200, 400 y 600 euros se prueban multiplicadas por
  0, 1, 2 y 3 hijos y divididas entre 1, 2, 3 y 7 contribuyentes.
- **Umbral de 90 días (art. 11.6):** no es una entrada del contrato congelado. El *scope* recibe el
  contador `qualifying_births_adoptions_or_foster_placements` ya depurado (comentario de la
  `catala-metadata`), de modo que los días de convivencia, la percepción de ayudas autonómicas y el
  acogimiento preadoptivo con adopción en el período se resuelven en el llamador. Este fichero prueba
  el extremo que sí le corresponde: contador a 0 → $0.00. Queda anotado como duda en el cierre JSON.
- **Escala autonómica y columna «Cuota íntegra»:** no aplica a este ticket. Los arts. 11 y 12 son
  deducciones de cuota con importe fijo, no tipos de gravamen ni tramos; la escala de la Comunidad
  (art. 23) y el contraste de la columna «Cuota íntegra» del cuadro del BOE son de `W2-AN-01`
  (`Andalucia_scale`). No hay, por tanto, límite de tramo que asignar al inferior en este fichero
  (ADR 003 §1.2 no se ejercita aquí).
- **`empty_and_singleton_list` y `boundary_dates`:** no aplican (`edge_classes_strict: true`, lista
  vacía en el backlog). Ningún *input* del ticket es una lista ni una fecha; la inscripción registral
  del art. 12.1 y la convivencia del art. 11.6 llegan resueltas por el llamador.
- **`zero_divisor`:** es la única clase declarada y se prueba en los dos *scope* con
  `taxpayers_sharing_deduction = 0`.
- **`negative_money`:** no está declarada, pero se añade evidencia con `-$500.00` y `-$5,000.00` en la
  base del ahorro del art. 12, porque es la única entrada de importe del ticket.
