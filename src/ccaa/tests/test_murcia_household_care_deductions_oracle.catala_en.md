> Using Murcia_household_care_deductions

# Tests (Oracle) — W2-MU-12 Deducción autonómica por conciliación (Murcia, art. 1.Once)

**Oracle ciego.** Cada valor esperado de este fichero se ha calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Norma fijada de la comunidad: `sources/ccaa/2026/murcia/BOE-A-2011-10542.md`
(BOE-A-2011-10542, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`), artículo **1.Once**, líneas
395-420. La interfaz que se prueba es la `catala-metadata` congelada por el Planner, con huella
`7ea9a328d3174d543bd4800cdb605d73f01fc53f3dae5ac2bde32b21cec47f2c`.

Los tres *scopes* congelados y su correspondencia con el precepto:

| Scope | Apartado | Salida |
| :--- | :--- | :--- |
| `MurciaChildcareReconciliationDeduction` | art. 1.Once.1 y 2 | `childcare_reconciliation_deduction` |
| `MurciaAscendantCareReconciliationDeduction` | art. 1.Once.3 | `ascendant_care_reconciliation_deduction` |
| `MurciaHouseholdCareDeductionLimit` | art. 1.Once.4 | `combined_household_care_deductions` |

## 0. Texto del artículo (cita literal)

```text
Once. Deducción autonómica por conciliación.

1\. Los contribuyentes que tengan contratada a una persona para atender o cuidar a descendientes menores por razones de conciliación por la que se efectúen cotizaciones por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social podrán deducir el 20 por ciento de las cuotas ingresadas por tales cotizaciones con el límite de deducción de 400 euros anuales.

La deducción resultará aplicable por las cotizaciones efectuadas en los meses del periodo impositivo en los que el contribuyente tenga, al menos, un hijo menor de 12 años por el que se aplique el mínimo por descendientes.

2\. Para la aplicación de la presente deducción deben cumplirse los siguientes requisitos:

a) El contribuyente debe estar en situación de alta en la Seguridad Social como empleador titular de un hogar familiar, tener contratada y cotizar por una o varias personas por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social durante el periodo en que se pretenda aplicar la deducción.

b) La cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro no debe superar la cantidad de 34.000 euros, en la unidad familiar

c) Que el titular del hogar familiar y, en su caso, su cónyuge o pareja de hecho, sean madres o padres de hijos que formen parte de la unidad familiar.

d) Que el titular del hogar familiar y, en su caso, el cónyuge o pareja de hecho que formen parte de la unidad familiar, perciban rendimientos del trabajo o de actividades económicas.

3\. Los contribuyentes que tengan contratada a una persona para atender o cuidar a mayores de sesenta y cinco años que estén a su cuidado y por los que se apliquen el mínimo por ascendientes podrán deducir el 20 por ciento de las cuotas ingresadas por tales cotizaciones con el límite de deducción de 400 euros anuales, siempre que se cumplan los siguientes requisitos:

a) El contribuyente debe estar en situación de alta en la Seguridad Social como empleador y tener contratada y cotizar por una o varias personas por el Sistema Especial de Empleados de Hogar del Régimen General de la Seguridad Social durante el periodo en que se pretenda aplicar la deducción.

b) La cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro del contribuyente no debe superar la cantidad de 34.000 euros.

c) Que el contribuyente perciba rendimientos del trabajo o de actividades económicas.

4\. Para la aplicación simultánea por un mismo contribuyente de las deducciones previstas en los apartados anteriores se requerirá que se haya contratado a personas distintas para las funciones citadas, con un límite máximo en total en ese caso de 800 euros anuales.

```

## 1. Convenciones con las que se fijan los valores esperados

1. **«no debe superar la cantidad de 34.000 euros»** (art. 1.Once.2.b y 1.Once.3.b) → `<= $34,000.00`
   (ADR 003 §1.1, fila «no supere / no exceda»): el importe exacto **cumple** y `34.000,01` **no
   cumple**.
2. **La magnitud limitada es la suma de las bases, no cada base** (art. 1.Once.2.b y 1.Once.3.b: «la
   cantidad resultante de la suma de la base imponible general y de la base imponible del ahorro»).
   En el apartado 2 la suma es **de la unidad familiar** y llega ya compuesta en
   `family_unit_tax_bases_sum` (`consumes` del fragmento congelado: W1-13 más los miembros de la
   unidad); en el apartado 3 es **del contribuyente** y llega desdoblada en `general_tax_base` y
   `savings_tax_base`. La suma es algebraica: `34.000,00 + 0,00` cumple igual que
   `20.000,00 + 14.000,00`, y una base del ahorro negativa compensa a la general.
3. **«el 20 por ciento de las cuotas ingresadas … con el límite de deducción de 400 euros anuales»**
   (art. 1.Once.1 y 1.Once.3) → `min(redondeo(0,20 × cuotas), $400.00)`, con suelo `$0` (ADR 003
   §4.1, regla de las deducciones en cuota). El coeficiente se aplica en `decimal` y se convierte a
   `money` **una sola vez** (ADR 003 §3.d.1: la AEAT arrastra la cadena exacta y redondea al céntimo
   más próximo, mitad al alza; no se trunca). Con cuotas de dos decimales el producto `0,20 × cuotas`
   nunca cae en un céntimo exacto a medias, así que el redondeo no depende del empate.
4. **El 20 % es exactamente `0,20`**: el caso de `$1,234.58` da `246,916` → **246,92**, valor que
   distingue el 20 % del 15 % (`185,19`) y del 25 % (`308,65`). El redondeo se comprueba con un caso
   que sí separa redondear de truncar: `1.234,58 × 0,20 = 246,916` → **246,92** (truncar daría
   `246,91`).
5. **«se requerirá que se haya contratado a personas distintas …, con un límite máximo en total en ese
   caso de 800 euros anuales»** (art. 1.Once.4) → `min(max(suma de las dos deducciones, 0), $800.00)`.
   El apartado 4 fija una sola operación, la suma con un tope conjunto de 800,00, y **no acota cada
   sumando**: en el dominio del texto cada deducción es ya `20 % × cuotas` con tope de 400,00, de modo
   que nunca es negativa y la suma tampoco. El suelo en `$0` de ADR 003 §4.1 se aplica al **importe de
   la deducción** —la salida del *scope*— y no a cada sumando antes de sumar; un sumando negativo es
   un dato fuera de dominio del llamador (ADR 003 §4.4) y entra en la suma con su signo. El comentario
   congelado del scope recoge la precisión del Manual 2025: la doble aplicación también procede «por la
   contratación de una única persona que preste los servicios de cuidado de forma sucesiva, no
   simultánea», de modo que `has_contracted_distinct_persons = false` **no** rebaja el importe (el
   llamador ya ha acreditado el supuesto del apartado 4, ADR 003 §4.2). Caso discutido: §5, caso 33.
6. **El tope de 800 euros no puede desplazar a la baja ninguna combinación legal**: cada deducción
   está ya acotada a `400,00`, así que la suma máxima que producen los dos *scopes* es `800,00` y el
   tope solo muerde si el llamador entrega un sumando fuera de contrato (`400,01`). Los casos 29, 30
   y 31 recorren las tres fronteras del umbral, el caso 32 un sumando de `500,00` y el caso 38 el
   céntimo de exceso dentro de un solo sumando (`800,01 + 0,00`).
7. **Los umbrales en años entran por `requirements_met`**, no como campo de edad: la `catala-metadata`
   congelada no declara ninguna edad y agrupa en ese booleano los requisitos de las letras a) a d) del
   apartado 2 y los del apartado 3, incluidos el «hijo menor de 12 años por el que se aplique el
   mínimo por descendientes» (art. 1.Once.1, párrafo segundo) y «mayores de sesenta y cinco años … por
   los que se apliquen el mínimo por ascendientes» (art. 1.Once.3). Lectura que fija el booleano, con
   las tablas del ADR 003 §1.1: «menor de 12 años» → `completed_age < 12` (11 años cumple, 12 no) y
   «mayores de sesenta y cinco años» → `completed_age >= 65` (65 años cumple, 64 no; ADR 003 §1.1,
   fila «mayor de N años», y la divergencia D-1). El borde exacto de esas dos edades **no es
   asertable** en esta interfaz: §6 lo abre como duda.
8. **Los `internal` no son asertables.** `clerk typecheck` rechaza `result.income_limit_met`,
   `result.coefficient`, `result.maximum_deduction` y `result.combined_deduction` con «is not a
   declared output», así que el 20 %, el límite de renta y los topes se comprueban solo por el
   importe de deducción devuelto.
9. **Divisores**: el módulo no divide por ningún campo, así que no hay divisor que blindar a cero y la
   clase `zero_divisor` no aplica. El ticket declara una sola clase de borde, `negative_money`
   (casos 11, 12, 20, 27, 35 y 36). Tampoco hay listas ni fechas en la interfaz, de modo que
   `empty_and_singleton_list` y `boundary_dates` no son representables aquí (§6).

## 2. Aritmética a mano de los tres scopes

### 2.1 Art. 1.Once.1 y 2 — `childcare_reconciliation_deduction`

`min(0,20 × cuotas, 400,00)` si `requirements_met and (suma de bases de la unidad <= 34.000,00)`;
`0,00` en cualquier otro caso.

| Cuotas (u = 400 en la deducción) | 0,20 × cuotas | Deducción |
| :--- | ---: | ---: |
| $1,234.58 | 246,916 → 246,92 | $246.92 |
| $1,000.00 | 200,000 | $200.00 |
| $1,999.95 | 399,990 | $399.99 |
| $2,000.00 | 400,000 | $400.00 |
| $2,000.05 | 400,010 → 400,01 → tope | $400.00 |
| $5,000.00 | 1.000,00 → tope | $400.00 |
| $0.00 | 0,000 | $0.00 |
| $0.01 | 0,002 → 0,00 | $0.00 |
| -$1,000.00 | -200,00 → suelo | $0.00 |

Fronteras de la suma de bases de la unidad familiar (u = 34.000,00): `33.999,99` y `34.000,00`
cumplen; `34.000,01` no.

### 2.2 Art. 1.Once.3 — `ascendant_care_reconciliation_deduction`

`min(0,20 × cuotas, 400,00)` si `requirements_met and (general + ahorro <= 34.000,00)`; `0,00` en
cualquier otro caso. La tabla de cuotas es la de §2.1 (mismo 20 % y mismo tope).

Fronteras de `general_tax_base + savings_tax_base` (u = 34.000,00): `20.000,00 + 13.999,99` y
`20.000,00 + 14.000,00` y `34.000,00 + 0,00` cumplen; `20.000,00 + 14.000,01` y `34.000,01 + 0,00` no.

### 2.3 Art. 1.Once.4 — `combined_household_care_deductions`

`min(max(childcare + ascendant, 0), 800,00)`.

| Descendientes | Ascendientes | Suma | Salida (u = 800,00) |
| ---: | ---: | ---: | ---: |
| $200.00 | $150.00 | 350,00 | $350.00 |
| $399.99 | $400.00 | 799,99 | $799.99 |
| $400.00 | $400.00 | 800,00 | $800.00 |
| $400.01 | $400.00 | 800,01 → tope | $800.00 |
| $500.00 | $350.00 | 850,00 → tope | $800.00 |
| -$100.00 | $250.00 | -100,00 + 250,00 = 150,00 | $150.00 |
| -$100.00 | -$150.00 | -100,00 + -150,00 = -250,00 → suelo | $0.00 |

## 3. Art. 1.Once.1 y 2 — `MurciaChildcareReconciliationDeduction`

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Twenty_Percent_Of_Contributions:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Twenty_Percent_Of_Contributions:
  # Art. 1.Once.1: «el 20 por ciento de las cuotas ingresadas». 1.234,58 × 0,20 = 246,916, que
  # redondeado al céntimo más próximo (mitad al alza, ADR 003 §3.d.1) es 246,92; truncar daría
  # 246,91. Bases de la unidad familiares dentro del umbral del art. 1.Once.2.b.
  definition result.household_employee_contributions equals $1,234.58
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $246.92
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Family_Bases_Below_34k:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Family_Bases_Below_34k:
  # Frontera u - 0,01 del art. 1.Once.2.b: 33.999,99 <= 34.000,00, el límite de la unidad familiar
  # se cumple. Deducción: 1.000,00 × 0,20 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.family_unit_tax_bases_sum equals $33,999.99
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Family_Bases_At_34k:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Family_Bases_At_34k:
  # Frontera u del art. 1.Once.2.b: «no debe superar la cantidad de 34.000 euros» deja dentro el
  # importe exacto (ADR 003 §1.1). Deducción: 1.000,00 × 0,20 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.family_unit_tax_bases_sum equals $34,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Family_Bases_Above_34k:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Family_Bases_Above_34k:
  # Frontera u + 0,01 del art. 1.Once.2.b: 34.000,01 supera el umbral de la unidad familiar y la
  # deducción no procede aunque las cuotas y el resto de requisitos sean correctos: 0,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.family_unit_tax_bases_sum equals $34,000.01
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Requirements_Not_Met:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Requirements_Not_Met:
  # Art. 1.Once.2.a) a d) y párrafo segundo del 1: alta como empleador del hogar familiar, hijo menor
  # de 12 años con mínimo por descendientes, titular y cónyuge padres y rendimientos del trabajo o de
  # actividades económicas. Cualquier requisito incumplido deja la deducción en 0,00 aunque las bases
  # estén muy por debajo del umbral: 0,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.family_unit_tax_bases_sum equals $10,000.00
  definition result.requirements_met equals false
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Cap_Below:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Cap_Below:
  # Frontera u - 0,01 del tope del art. 1.Once.1: 1.999,95 × 0,20 = 399,990, que no alcanza el
  # «límite de deducción de 400 euros anuales». Deducción: 399,99.
  definition result.household_employee_contributions equals $1,999.95
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Cap_At:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Cap_At:
  # Frontera u del tope: 2.000,00 × 0,20 = 400,000, exactamente el límite de 400 euros del
  # art. 1.Once.1. Deducción: 400,00.
  definition result.household_employee_contributions equals $2,000.00
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Cap_Above:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Cap_Above:
  # Frontera u + 0,01 del tope: 2.000,05 × 0,20 = 400,010, que redondeado es 400,01 y queda acotado
  # por el límite de 400 euros del art. 1.Once.1. Deducción: 400,00 (no 400,01).
  definition result.household_employee_contributions equals $2,000.05
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Zero_Contributions:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Zero_Contributions:
  # Frontera inferior del importe: 0,00 × 0,20 = 0,00. Las bases cumplen y los requisitos también,
  # pero sin cotizaciones ingresadas no hay deducción: 0,00.
  definition result.household_employee_contributions equals $0.00
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_One_Cent_Contributions:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_One_Cent_Contributions:
  # El otro punto de la frontera inferior: 0,01 × 0,20 = 0,002, que redondeado al céntimo más
  # próximo es 0,00. Deducción: 0,00.
  definition result.household_employee_contributions equals $0.01
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Negative_Contributions:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Negative_Contributions:
  # Clase de entrada negative_money: una cotización negativa (-1.000,00) daría -1.000,00 × 0,20 =
  # -200,00, y una deducción en cuota no puede ser negativa. Suelo en 0,00 (ADR 003 §4.1).
  definition result.household_employee_contributions equals -$1,000.00
  definition result.family_unit_tax_bases_sum equals $30,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Negative_Family_Bases:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Negative_Family_Bases:
  # Clase de entrada negative_money sobre la magnitud comparada: la suma de bases de la unidad es
  # algebraica y -1.000,00 <= 34.000,00, así que el límite del art. 1.Once.2.b se cumple y la
  # deducción es 1.000,00 × 0,20 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.family_unit_tax_bases_sum equals -$1,000.00
  definition result.requirements_met equals true
  assertion result.childcare_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Childcare_Every_Requirement_Fails:
  output result scope Murcia_household_care_deductions.MurciaChildcareReconciliationDeduction

scope Test_W2MU12_Oracle_Childcare_Every_Requirement_Fails:
  # Los tres requisitos incumplidos a la vez (bases por encima del umbral, requisitos de las letras
  # a) a d) sin acreditar y cuotas por encima del tope): 5.000,00 × 0,20 = 1.000,00 quedaría en
  # 400,00 si solo fallara el tope, pero el resultado es 0,00.
  definition result.household_employee_contributions equals $5,000.00
  definition result.family_unit_tax_bases_sum equals $40,000.00
  definition result.requirements_met equals false
  assertion result.childcare_reconciliation_deduction = $0.00
```

## 4. Art. 1.Once.3 — `MurciaAscendantCareReconciliationDeduction`

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Twenty_Percent_Of_Contributions:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Twenty_Percent_Of_Contributions:
  # Art. 1.Once.3: «el 20 por ciento de las cuotas ingresadas … con el límite de deducción de 400
  # euros anuales». 1.234,58 × 0,20 = 246,916 → 246,92 (redondeo al céntimo, no truncamiento). Bases
  # del contribuyente: 20.000,00 + 5.000,00 = 25.000,00 <= 34.000,00.
  definition result.household_employee_contributions equals $1,234.58
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $246.92
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Bases_Below_34k:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Bases_Below_34k:
  # Frontera u - 0,01 del art. 1.Once.3.b: 20.000,00 + 13.999,99 = 33.999,99 <= 34.000,00.
  # Deducción: 1.000,00 × 0,20 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $13,999.99
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Bases_At_34k:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Bases_At_34k:
  # Frontera u del art. 1.Once.3.b: 20.000,00 + 14.000,00 = 34.000,00, que «no debe superar la
  # cantidad de 34.000 euros» deja dentro (ADR 003 §1.1). Deducción: 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $14,000.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Bases_Above_34k:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Bases_Above_34k:
  # Frontera u + 0,01 del art. 1.Once.3.b: 20.000,00 + 14.000,01 = 34.000,01 supera el umbral del
  # contribuyente. Deducción: 0,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $14,000.01
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_General_Base_Alone_At_34k:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_General_Base_Alone_At_34k:
  # El umbral se mide sobre la suma, no sobre cada base: 34.000,00 + 0,00 = 34.000,00 cumple.
  # Deducción: 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.general_tax_base equals $34,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_General_Base_Alone_Above_34k:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_General_Base_Alone_Above_34k:
  # 34.000,01 + 0,00 = 34.000,01 supera el umbral del art. 1.Once.3.b: deducción 0,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.general_tax_base equals $34,000.01
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Negative_Savings_Offset:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Negative_Savings_Offset:
  # Clase de entrada negative_money en la suma: 34.000,01 + (-0,02) = 33.999,99 <= 34.000,00. La
  # suma de las bases es algebraica, así que la base del ahorro negativa devuelve la deducción:
  # 1.000,00 × 0,20 = 200,00.
  definition result.household_employee_contributions equals $1,000.00
  definition result.general_tax_base equals $34,000.01
  definition result.savings_tax_base equals -$0.02
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Cap_Below:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Cap_Below:
  # Frontera u - 0,01 del tope del art. 1.Once.3: 1.999,95 × 0,20 = 399,990, por debajo del límite
  # de 400 euros anuales. Deducción: 399,99.
  definition result.household_employee_contributions equals $1,999.95
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $399.99
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Cap_At:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Cap_At:
  # Frontera u del tope: 2.000,00 × 0,20 = 400,000, exactamente el límite de 400 euros del
  # art. 1.Once.3. Deducción: 400,00.
  definition result.household_employee_contributions equals $2,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Cap_Above:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Cap_Above:
  # Frontera u + 0,01 del tope: 2.000,05 × 0,20 = 400,010 → 400,01, acotado por el límite de 400
  # euros del art. 1.Once.3. Deducción: 400,00.
  definition result.household_employee_contributions equals $2,000.05
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $400.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Requirements_Not_Met:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Requirements_Not_Met:
  # Art. 1.Once.3.a) y c): alta como empleador del hogar familiar y rendimientos del trabajo o de
  # actividades económicas; el booleano agrupa además la edad del ascendiente y el mínimo por
  # ascendientes. Sin acreditarlos: 0,00 aunque las bases y las cuotas sean correctas.
  definition result.household_employee_contributions equals $1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.requirements_met equals false
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Zero_Contributions:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Zero_Contributions:
  # Frontera inferior del importe: 0,00 × 0,20 = 0,00 con bases y requisitos cumplidos. Deducción:
  # 0,00.
  definition result.household_employee_contributions equals $0.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_One_Cent_Contributions:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_One_Cent_Contributions:
  # 0,01 × 0,20 = 0,002 → 0,00 al céntimo más próximo. Deducción: 0,00.
  definition result.household_employee_contributions equals $0.01
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Ascendant_Negative_Contributions:
  output result scope Murcia_household_care_deductions.MurciaAscendantCareReconciliationDeduction

scope Test_W2MU12_Oracle_Ascendant_Negative_Contributions:
  # Clase de entrada negative_money: -1.000,00 × 0,20 = -200,00 y la deducción tiene suelo en 0,00
  # (ADR 003 §4.1). Deducción: 0,00.
  definition result.household_employee_contributions equals -$1,000.00
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.requirements_met equals true
  assertion result.ascendant_care_reconciliation_deduction = $0.00
```

## 5. Art. 1.Once.4 — `MurciaHouseholdCareDeductionLimit`

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Distinct_Persons_Below_Cap:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Distinct_Persons_Below_Cap:
  # Art. 1.Once.4 con personas distintas contratadas: la suma de las dos deducciones del apartado 1 y
  # del 3 es 200,00 + 150,00 = 350,00, por debajo del límite máximo de 800 euros anuales.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $200.00
  definition result.ascendant_care_reconciliation_deduction equals $150.00
  assertion result.combined_household_care_deductions = $350.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Cap_Below:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Cap_Below:
  # Frontera u - 0,01 del tope del art. 1.Once.4: 399,99 + 400,00 = 799,99 < 800,00. La suma se
  # devuelve íntegra: 799,99.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $399.99
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $799.99
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Cap_At:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Cap_At:
  # Frontera u del tope: 400,00 + 400,00 = 800,00, exactamente el «límite máximo en total … de 800
  # euros anuales» del art. 1.Once.4, que deja dentro el importe exacto (ADR 003 §1.1).
  # Deducción conjunta: 800,00.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $400.00
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $800.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Cap_Above:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Cap_Above:
  # Frontera u + 0,01 del tope: 400,01 + 400,00 = 800,01 supera el límite máximo y se acota a 800,00.
  # El sumando de 400,01 está fuera del contrato de los dos scopes anteriores (cada uno acota a
  # 400,00) y sirve precisamente para probar que el tope del apartado 4 muerde.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $400.01
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $800.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Summand_Well_Above_The_Cap:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Summand_Well_Above_The_Cap:
  # Con un sumando muy por encima del tope, 500,00 + 350,00 = 850,00, el límite máximo de 800 euros
  # anuales del art. 1.Once.4 deja la deducción conjunta en 800,00.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $500.00
  definition result.ascendant_care_reconciliation_deduction equals $350.00
  assertion result.combined_household_care_deductions = $800.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_One_Person_Successive:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_One_Person_Successive:
  # Caso discutido (§6, duda 1). Art. 1.Once.4 con una única persona contratada que presta los dos
  # cuidados «de forma sucesiva, no simultánea» (Manual 2025, citado en el comentario congelado del
  # scope): la doble aplicación procede igual y la suma es 200,00 + 150,00 = 350,00. Un módulo que
  # devolviera 0,00 con has_contracted_distinct_persons = false haría perder la deducción al
  # contribuyente que sí cumple el supuesto del Manual.
  definition result.has_contracted_distinct_persons equals false
  definition result.childcare_reconciliation_deduction equals $200.00
  definition result.ascendant_care_reconciliation_deduction equals $150.00
  assertion result.combined_household_care_deductions = $350.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_One_Person_At_Cap:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_One_Person_At_Cap:
  # Una única persona con los dos cuidados sucesivos y las dos deducciones en su tope:
  # 400,00 + 400,00 = 800,00. Es la misma cifra con las dos lecturas posibles del apartado 4 (con
  # tope y sin él), así que fija el máximo sin depender de la duda 1.
  definition result.has_contracted_distinct_persons equals false
  definition result.childcare_reconciliation_deduction equals $400.00
  definition result.ascendant_care_reconciliation_deduction equals $400.00
  assertion result.combined_household_care_deductions = $800.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Negative_Summand_Sign_Conserved:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Negative_Summand_Sign_Conserved:
  # Clase de entrada negative_money: el sumando de descendientes llega negativo (-100,00). El art.
  # 1.Once.4 manda sumar las dos deducciones con un tope conjunto de 800,00 y no acota cada sumando,
  # así que el signo entra tal cual en la suma: -100,00 + 250,00 = 150,00, por debajo del tope y sin
  # suelo que muerda. Acotar cada sumando a 0,00 antes de sumar daría 250,00, y eso no está en el
  # texto: el suelo en $0 de ADR 003 §4.1 es del importe de la deducción, no de sus entradas.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals -$100.00
  definition result.ascendant_care_reconciliation_deduction equals $250.00
  assertion result.combined_household_care_deductions = $150.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Both_Summands_Negative:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Both_Summands_Negative:
  # Clase de entrada negative_money: los dos sumandos negativos, -100,00 y -150,00, suman -250,00 y
  # el importe de la deducción se acota en $0 (ADR 003 §4.1, suelo de la salida). Deducción
  # conjunta: 0,00.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals -$100.00
  definition result.ascendant_care_reconciliation_deduction equals -$150.00
  assertion result.combined_household_care_deductions = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Both_Zero:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Both_Zero:
  # Frontera inferior de los dos sumandos: 0,00 + 0,00 = 0,00. Sin ninguna de las dos deducciones no
  # hay importe que aplicar y el tope no interviene.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $0.00
  definition result.ascendant_care_reconciliation_deduction equals $0.00
  assertion result.combined_household_care_deductions = $0.00
```

```catala
#[test]
declaration scope Test_W2MU12_Oracle_Combined_Cap_Above_One_Cent_In_A_Single_Summand:
  output result scope Murcia_household_care_deductions.MurciaHouseholdCareDeductionLimit

scope Test_W2MU12_Oracle_Combined_Cap_Above_One_Cent_In_A_Single_Summand:
  # Frontera u + 0,01 del tope, con el céntimo de exceso dentro de un solo apartado: 800,01 + 0,00 =
  # 800,01 se acota a 800,00. El sumando de 800,01 solo lo produce un llamador fuera de contrato (cada
  # scope acota a 400,00), igual que el 500,00 del caso 32, y sirve para fijar el máximo del apartado 4
  # sin depender de que el exceso venga repartido entre los dos sumandos.
  definition result.has_contracted_distinct_persons equals true
  definition result.childcare_reconciliation_deduction equals $800.01
  definition result.ascendant_care_reconciliation_deduction equals $0.00
  assertion result.combined_household_care_deductions = $800.00
```

## 6. Dudas que este fichero deja abiertas

1. **`has_contracted_distinct_persons` no puede distinguir «sucesiva» de «simultánea»** (art.
   1.Once.4). El texto exige personas distintas para la aplicación simultánea; el Manual 2025,
   citado en el comentario congelado del scope, admite la doble aplicación cuando una única persona
   presta los dos cuidados de forma sucesiva. Como el booleano solo dice si hay personas distintas,
   con `false` caben los dos supuestos y la única lectura que no perjudica al contribuyente que
   cumple el del Manual es devolver la suma. Los casos 33 y 34 fijan esa lectura; el 34 está elegido
   para dar 800,00 con las dos lecturas. Severidad media y sin ADR, porque la spec no contradice el
   BOE (sigue el Manual); si el módulo devolviera 0,00 con `false`, el caso 33 falla y el hallazgo es
   legal, no de lectura interna.
2. **Los umbrales de 12 y 65 años no son asertables en esta interfaz.** `requirements_met` agrupa el
   «hijo menor de 12 años» del párrafo segundo del apartado 1 y los «mayores de sesenta y cinco
   años» del apartado 3, de modo que el módulo no puede comprobar ninguno de los dos bordes ni
   prorratear por meses. La deducción del apartado 1 «resultará aplicable por las cotizaciones
   efectuadas en los meses del periodo impositivo en los que» concurra el hijo menor de 12 años, y
   el Manual precisa que del apartado 3 solo cuentan «las cotizaciones pagadas a partir del momento
   en que el ascendiente cumple los 65 años»: el reparto por meses queda entero en el contrato del
   llamador. Severidad media, `needs_adr: false`.
3. **El tope de 800 euros del apartado 4 es redundante con los dos topes de 400.** Cada deducción
   está acotada a 400,00, así que la suma nunca supera 800,00 y el tope solo muerde con una entrada
   fuera de contrato (caso 31) o si un día la cuantía de uno de los dos apartados cambia. Se fija
   igualmente en sus tres fronteras porque es umbral del backlog.
