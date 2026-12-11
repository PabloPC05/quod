> Using Cantabria_rent_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CB-02 Deducción por arrendamiento de vivienda habitual (art. 2.1) y su variante en municipios en riesgo de despoblamiento (art. 2.11.1)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md` (BOCT-c-2008-90028, commit
`b0a707d5bcda0b0fbd8c44276ecee5cce047b603`), artículo **2.1** (líneas 124-135), chapeau del artículo
**2.11** (líneas 258-265) y apartado **2.11.1** (líneas 266-269). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/cantabria.json`, con huella
`7c0e0f3af3d27a979e918e1fbb636527680de7d09d31980882aaba38d1dc256c`: dos scopes
(`CantabriaPrimaryResidenceRentDeduction` y `CantabriaDepopulationRentDeduction`).

## 0. Texto literal de los artículos (cita del BOE, sin resumir)

### Artículo 2.1 — Deducción por arrendamiento de vivienda habitual (líneas 124-135)

```text
1\. Por arrendamiento de vivienda habitual.

El contribuyente podrá deducir el 10 por ciento, hasta un límite de 300 euros anuales de las cantidades satisfechas en el periodo impositivo por el arrendamiento de su vivienda habitual si reúne los siguientes requisitos:

a) Tener menos de treinta y seis años, o menos de cuarenta años y tener dos o más hijos incluidos en su mínimo familiar, o tener sesenta y cinco o más años. El contribuyente con discapacidad física, psíquica o sensorial que tenga la consideración legal de persona con discapacidad con un grado de disminución igual o superior al 65 % está exonerado de cumplir este requisito para poder aplicarse esa deducción.

b) Que las cantidades satisfechas en concepto de alquiler excedan del 10 por ciento de la renta del contribuyente.

En el caso de tributación conjunta, el importe máximo de la deducción será de 600 euros, pero al menos uno de los declarantes deberá reunir los requisitos enunciados anteriormente para tener derecho a gozar de esta deducción.

La base de esta deducción estará constituida por las cantidades justificadas con factura o recibo satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito, a las personas o entidades que sean arrendadores de la vivienda. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

```

### Artículo 2.11 — chapeau y base de las deducciones (líneas 258-265)

```text
11\. Deducciones aplicables a contribuyentes que tengan su residencia habitual en municipios afectados por riesgo de despoblamiento en Cantabria.

Se entenderá por municipios afectados por riesgo de despoblamiento en Cantabria los municipios incluidos en la orden por la que se aprueba la delimitación de municipios afectados por riesgo de despoblamiento en Cantabria aprobada por la Consejería competente en materia de despoblamiento.

Para determinar el concepto de residencia habitual se estará en los dispuesto en el artículo 72 de la Ley del Impuesto sobre la Renta de las Personas Físicas.

La base de las deducciones contempladas en los apartados 11.1, 11.2, 11.3 y 11.4 estará constituida por las cantidades justificadas con facturas o recibos y satisfechas, mediante tarjeta de crédito o débito, transferencia bancaria, cheque nominativo o ingreso en cuentas en entidades de crédito a las personas o entidades que presten los servicios. En ningún caso, darán derecho a practicar esta deducción las cantidades satisfechas mediante entregas de dinero en efectivo.

```

### Artículo 2.11.1 — Arrendamiento en municipios en riesgo de despoblamiento (líneas 266-269)

```text
11.1 Por contratos de arrendamiento de viviendas situadas en municipios afectados por riesgo de despoblamiento y que constituyan o vayan a constituir la vivienda habitual del arrendatario.

El arrendatario podrá deducir el 20 por ciento, hasta un límite de 600 euros anuales en tributación individual y 1.200 euros en tributación conjunta de las cantidades satisfechas en el periodo impositivo por el arrendamiento de su vivienda habitual. Esta deducción es incompatible con la aplicación de la deducción por arrendamiento de vivienda habitual prevista en el apartado 1 de este artículo.

```

## 1. Regla que este fichero deduce a mano del texto del BOE

### 1.1 Art. 2.1 (`CantabriaPrimaryResidenceRentDeduction`)

El importe es el 10 por ciento de las cantidades satisfechas por el arrendamiento, con dos topes de
importe según el modo de tributación (300 euros anuales en individual; 600 euros anuales en conjunta,
párrafo segundo), y con dos requisitos copulativos:

- **letra a), la edad o la discapacidad.** Se cumple si el contribuyente tiene *menos de 36 años* a la
  fecha de devengo, o *menos de 40 años y dos o más hijos* en su mínimo familiar, o *65 años o más*.
  Y, en todo caso, si su grado de discapacidad es *igual o superior al 65 %*, queda exonerado de
  acreditar la edad. La edad se mide en años cumplidos a la fecha de devengo (art. 61.3.ª LIRPF, que
  la spec congelada recibe como `accrual_date`), con el aniversario recortado al último día del mes
  cuando el 29 de febrero no existe (art. 5.1 CC, vía `Date.add_round_down`: ADR 003 §1.4).
- **letra b), el umbral del 10 por ciento de la renta.** Las cantidades satisfechas tienen que
  **exceder** del 10 por ciento de la renta del contribuyente. «Exceda de» es `>` estricto y el valor
  exacto queda fuera (ADR 003 §1.1, fila «superior a / exceda de / más de»). Por tanto el requisito se
  cumple con `rent_amounts_paid > 0.10 × taxpayer_income`, comparado sin redondear el umbral a
  céntimos (ADR 003 §3.d: la cadena va en `decimal` y hay **una** conversión a `money` al final).

Fórmula deducida: `deducción = max($0, min(tope, 10 % × cantidades))` cuando la letra a) se cumple
(por edad o por exoneración de discapacidad) **y** la letra b) se cumple; si no, `$0`. El suelo `$0`
es el de ADR 003 §4.1.

### 1.2 Art. 2.11.1 (`CantabriaDepopulationRentDeduction`)

Es el mismo esquema cambiando el porcentaje y los topes: 20 por ciento de las cantidades satisfechas,
con tope de 600 euros anuales en individual y 1.200 euros anuales en conjunta. No tiene requisito de
edad ni de renta: el único presupuesto es que la vivienda esté en un municipio de la delimitación
(`dwelling_in_depopulation_municipality`, que el llamador acredita con la Orden PRE/1/2025 y la
residencia habitual del art. 72 LIRPF del chapeau). Si no lo está, no hay deducción.

Fórmula deducida: `deducción = max($0, min(tope, 20 % × cantidades))` si la vivienda está en el
municipio; `$0` si no.

### 1.3 Incompatibilidad del art. 2.11.1 con el art. 2.1

El párrafo segundo del 2.11.1 declara la incompatibilidad, y la metadata congelada la resuelve por la
vía del llamador: «la elección es del contribuyente, que entrega $0 en la que no aplica». No hay
ningún `label` ni `exception` que modelar: los dos scopes son independientes y la exclusividad se
prueba entregando `$0.00` de cantidades al scope que no se aplica (§15).

## 2. Art. 2.1 — letra b): frontera del 10 por ciento de la renta

Renta fijada en el caso: `taxpayer_income = $10,000.00`, luego el umbral de la letra b) es
10 % × 10.000,00 = **1.000,00** exactos. Contribuyente de 34 años
(`taxpayer_birth_date = |1992-01-01|`, devengo 31-12-2026), sin hijos, sin discapacidad: la letra a)
se cumple por la primera rama de la edad, de modo que lo único que se mueve es la letra b).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_B_Under_999_99:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_B_Under_999_99:
  # u − 0,01 del umbral de la letra b): 999,99 no excede de 1.000,00, luego no hay
  # deducción aunque la letra a) se cumpla. La no deducción es $0.00, no 99,99.
  definition result.rent_amounts_paid equals $999.99
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_B_At_1_000_00:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_B_At_1_000_00:
  # u del umbral de la letra b): 1.000,00 es exactamente el 10 % de la renta; «excedan
  # de» es > estricto (ADR 003 §1.1) y el valor exacto queda fuera, luego $0.00.
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_B_Over_1_000_01:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_B_Over_1_000_01:
  # u + 0,01 del umbral de la letra b): 1.000,01 sí excede 1.000,00 y la deducción
  # nace. 10 % × 1.000,01 = 100,001 → al céntimo, mitad al alza en valor absoluto,
  # $100.00 (el tercer decimal no llega a medio céntimo).
  definition result.rent_amounts_paid equals $1,000.01
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_B_Centimo_Visible:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_B_Centimo_Visible:
  # Mismo umbral (1.000,00), un céntimo más de renta: 10 % × 1.000,10 = 100,010,
  # que sí deja ver el céntimo → $100.01. El caso fija que el céntimo de la base
  # no se pierde al pasar por el porcentaje.
  definition result.rent_amounts_paid equals $1,000.10
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $100.01
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_B_Umbral_No_Redondeado:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_B_Umbral_No_Redondeado:
  # El umbral de la letra b) se compara en decimal, antes de llevarlo a money
  # (ADR 003 §3.d). Renta 9.999,99 → 10 % = 999,999, que es menor que 1.000,00:
  # el alquiler sí excede y la deducción es 10 % × 1.000,00 = $100.00. Si el umbral
  # se redondeara antes a $1,000.00, el requisito fallaría y saldría $0.00.
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_income equals $9,999.99
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $100.00
```

## 3. Art. 2.1 — tope de 300 euros (individual) y de 600 euros (conjunta)

El tope muerde cuando 10 % × cantidades supera la cifra legal. Frontera del tope: 300,00 ↔
3.000,00 de renta satisfecha; 600,00 ↔ 6.000,00. En todos los casos la renta del contribuyente
(10.000,00) deja muy holgada la letra b) del §2, y la letra a) se cumple con 34 años.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_299_99:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_299_99:
  # u − 0,01 del tope individual: 10 % × 2.999,90 = 299,990 → $299.99, todavía
  # por debajo de los 300,00 euros del párrafo primero.
  definition result.rent_amounts_paid equals $2,999.90
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $299.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_300_00:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_300_00:
  # u del tope individual: 10 % × 3.000,00 = 300,00 exactos → $300.00.
  definition result.rent_amounts_paid equals $3,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_Over_300_01:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_Over_300_01:
  # u + 0,01 del tope individual: 10 % × 3.000,10 = 300,01 → el tope lo recorta a
  # $300.00 (el céntimo de más no se deduce).
  definition result.rent_amounts_paid equals $3,000.10
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_5_000_00:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Ind_5_000_00:
  # 10 % × 5.000,00 = 500,00, muy por encima del tope individual: $300.00 y no
  # $500.00 ni $600.00.
  definition result.rent_amounts_paid equals $5,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_599_99:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_599_99:
  # u − 0,01 del tope de la conjunta: 10 % × 5.999,90 = 599,990 → $599.99, por
  # debajo de los 600 euros del párrafo segundo.
  definition result.rent_amounts_paid equals $5,999.90
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $599.99
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_600_00:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_600_00:
  # u del tope de la conjunta: 10 % × 6.000,00 = 600,00 → $600.00 (y no $300.00: el
  # tope es el de la conjunta).
  definition result.rent_amounts_paid equals $6,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_Over_600_01:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_Over_600_01:
  # u + 0,01 del tope de la conjunta: 10 % × 6.000,10 = 600,01 → recortado a
  # $600.00.
  definition result.rent_amounts_paid equals $6,000.10
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Individual_No_Joint:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Individual_No_Joint:
  # El mismo alquiler de 6.000,00 en tributación INDIVIDUAL: el tope de 600 euros
  # es solo de la conjunta, así que la deducción es la del párrafo primero,
  # $300.00. Discrimina el modo de tributación en la frontera del tope.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_No_Binding_300_00:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Cap_Joint_No_Binding_300_00:
  # En conjunta con 10 % × 3.000,00 = 300,00 el tope de 600 no muerde: $300.00, no
  # $600.00 (el tope es un máximo, no un importe fijo).
  definition result.rent_amounts_paid equals $3,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Joint
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $300.00
```

## 4. Art. 2.1.a) — frontera de los 36 años

`accrual_date = |2026-12-31|` en todos los casos del bloque. Con esa referencia, 36 años cumplidos
corresponden a quien nació en 1990 (el 01-01-1990 cumple 36 el 01-01-2026 y ya los tiene el
31-12-2026), y 35 años a quien nació en 1991. Cantidades 2.000,00 y renta 10.000,00 (10 % = 1.000,00)
en todos: la deducción, cuando la letra a) se cumple, es 10 % × 2.000,00 = $200.00.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_35_Less_Than_36:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_35_Less_Than_36:
  # u − 1 de los 36 años: nacido el 01-01-1991, 35 cumplidos el 31-12-2026 →
  # «menos de treinta y seis años» se cumple (35 < 36). Deducción $200.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_36_Not_Less:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_36_Not_Less:
  # u de los 36 años: nacido el 01-01-1990, 36 cumplidos → «menos de» es < y el
  # valor exacto queda fuera (ADR 003 §1.3: «menor de N años» = edad < N). Sin
  # hijos y sin discapacidad: no hay deducción, $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_36_On_Birthday_Last_Day:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_36_On_Birthday_Last_Day:
  # Fecha de fin de año como cumpleaños: nacido el 31-12-1990, el 31-12-2026
  # cumple los 36 justo en la fecha de devengo, de modo que ya no tiene «menos de
  # treinta y seis años» → $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_35_Day_Before_Birthday:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_35_Day_Before_Birthday:
  # El mismo contribuyente un día antes: el 30-12-2026 todavía tiene 35 años → la
  # letra a) se cumple y la deducción es $200.00. El par con el caso anterior fija
  # que la edad se mide a la fecha de devengo, no al último día del año por defecto.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1990-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

## 5. Art. 2.1.a) — frontera de los 40 años con dos o más hijos

La segunda rama exige las dos cosas a la vez: *menos de 40 años* **y** *dos o más hijos* incluidos
en el mínimo familiar. El umbral de hijos es 2 (1 no basta, 2 sí). Cantidades 2.000,00, renta
10.000,00 en todos: deducción $200.00 cuando la rama se cumple.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_39_Two_Children:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_39_Two_Children:
  # u − 1 de los 40 años y u de los hijos: 39 años (nacido el 01-01-1987) y 2
  # hijos → la segunda rama se cumple → $200.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1987-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 2
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_39_One_Child:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_39_One_Child:
  # u − 1 de los hijos: 39 años y 1 hijo → no llega a «dos o más» y tampoco tiene
  # menos de 36 ni 65 → $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1987-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 1
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_40_Two_Children:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_40_Two_Children:
  # u de los 40 años: 40 cumplidos (nacido el 01-01-1986) y 2 hijos → «menos de
  # cuarenta años» es < y el valor exacto queda fuera → $0.00, aunque los hijos
  # sobren.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 2
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_40_Three_Children:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_40_Three_Children:
  # Tres hijos no rescatan los 40 años: la rama sigue exigiendo menos de cuarenta.
  # Nacido el 01-01-1986, 40 años → $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 3
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_40_On_Birthday_Last_Day:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_40_On_Birthday_Last_Day:
  # Fecha de fin de año como cumpleaños de los 40: nacido el 31-12-1986, el
  # 31-12-2026 cumple 40 con 2 hijos → fuera de la rama → $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 2
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_39_Day_Before_Birthday:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_39_Day_Before_Birthday:
  # Un día antes del devengo: 39 años el 30-12-2026 (nacido el 31-12-1986) con 2
  # hijos → la rama se cumple → $200.00. Cierra el par con el caso anterior.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1986-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 2
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

## 6. Art. 2.1.a) — frontera de los 65 años

La tercera rama es «tener sesenta y cinco o más años», que el ADR 002 (integrado en ADR 003 §1.3)
traduce como edad cumplida >= 65: los 65 exactos sí valen. Nacido el 01-01-1961 tiene 65 el
31-12-2026; nacido el 01-01-1962 tiene 64. Cantidades 2.000,00 en todos.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_65_At:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_65_At:
  # u de los 65 años: 65 cumplidos → «sesenta y cinco o más» (>= 65) se cumple →
  # 10 % × 2.000,00 = $200.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_64_Under:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_64_Under:
  # u − 1 de los 65 años: 64 cumplidos, sin hijos y sin discapacidad → ninguna de
  # las tres ramas se cumple → $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1962-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Age_65_Still_Needs_Letter_B:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Age_65_Still_Needs_Letter_B:
  # La letra a) no sustituye a la letra b): 65 años, pero el alquiler de 2.000,00
  # no excede del 10 % de una renta de 25.000,00 (2.500,00) → $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $25,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1961-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

## 7. Art. 2.1.a) — frontera del 65 % de discapacidad

El grado que exonera es «igual o superior al 65 %», que la enumeración congelada
`Fiscal_types.DisabilityLevel` representa con `AtLeast65`; `Between33And65` es el grado entre el 33 %
y por debajo del 65 % y `None` la ausencia de discapacidad. El contribuyente de estos casos tiene
50 años (nacido el 01-01-1976) y ningún hijo: sin la exoneración no cumple la letra a).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Disability_At_Least_65:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Disability_At_Least_65:
  # u del 65 %: grado igual o superior al 65 % con 50 años → exonerado de la letra
  # a) → 10 % × 2.000,00 = $200.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1976-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals AtLeast65
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Disability_Between_33_And_65:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Disability_Between_33_And_65:
  # u − 1 del 65 %: grado entre el 33 % y por debajo del 65 % → NO exonera, y con
  # 50 años y sin hijos la letra a) no se cumple → $0.00.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1976-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals Between33And65
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Disability_None:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Disability_None:
  # Sin discapacidad (None): 50 años y sin hijos → $0.00. Tercer punto de la
  # frontera del grado, junto con AtLeast65 y Between33And65.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1976-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Disability_Does_Not_Waive_B:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Disability_Does_Not_Waive_B:
  # La exoneración del texto alcanza solo al requisito de edad («exonerado de
  # cumplir este requisito»). Con grado >= 65 % pero alquiler de 1.000,00 que no
  # excede del 10 % de 10.000,00, no hay deducción: $0.00.
  definition result.rent_amounts_paid equals $1,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1976-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals AtLeast65
  assertion result.primary_residence_rent_deduction = $0.00
```

## 8. Art. 2.1 — clases de entrada: fechas frontera y 29 de febrero

La clase `boundary_dates` exige una fecha de fin de mes o un 29 de febrero bisiesto. El cómputo de
la edad recorta el aniversario al último día del mes cuando el día no existe (art. 5.1 CC; ADR 003
§1.4 y `Date.add_round_down`), de modo que el 29-02-1960 cumple años el 28-02 en los años no
bisiestos y el 28-02-2026 tiene 66 años (2026 − 1960 = 66, aniversario ya recortado y alcanzado).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Boundary_Leap_Birthday_65:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Boundary_Leap_Birthday_65:
  # Nacido el 29-02-1960, devengo el 28-02-2026 (fin de mes y año no bisiesto):
  # 66 años por el recorte del 5.1 CC → «sesenta y cinco o más» se cumple y la
  # deducción es 10 % × 2.000,00 = $200.00. Bajo la otra lectura del recorte
  # (aniversario el 01-03) tendría 65, que también cumple: el resultado no cambia.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1960-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Boundary_Leap_Birthday_34:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Boundary_Leap_Birthday_34:
  # Nacido el 29-02-1992 (bisiesto), devengo el 28-02-2026: el aniversario de 2026
  # no existe (2026 no es bisiesto) y se recorta al 28-02, así que ese mismo día
  # cumple 34 → la letra a) se cumple → $200.00. Bajo la otra lectura del recorte
  # (aniversario el 01-03) tendría 33, que también cumple: el importe no cambia,
  # solo la edad interna, que es la del ADR 003 §1.4 y que un scope de test no
  # puede aseverar (Catala solo expone los outputs del scope).
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Boundary_Month_End_Birthday:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Boundary_Month_End_Birthday:
  # Fecha de fin de mes como cumpleaños: nacido el 31-03-1991, el 31-03-2026
  # cumple 35 → sigue por debajo de 36 → $200.00. Fija que el 31 no se confunde
  # con el 30 al comparar meses de 30 días.
  definition result.rent_amounts_paid equals $2,000.00
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1991-03-31|
  definition result.accrual_date equals |2026-03-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $200.00
```

## 9. Art. 2.1 — clase `negative_money`, cero y suelo de $0

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Negative_Rent_Floor:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Negative_Rent_Floor:
  # Importe negativo literal por el céntimo más pequeño: −0,01 no excede del 10 %
  # de una renta de 0,00 (0,00), así que la letra b) falla y no hay deducción.
  # El resultado es $0.00 y nunca un importe negativo.
  definition result.rent_amounts_paid equals -$0.01
  definition result.taxpayer_income equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Negative_Rent_And_Income_Floor:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Negative_Rent_And_Income_Floor:
  # Importe negativo literal de las dos entradas de dinero: −1.000,00 sí excede del
  # 10 % de −100.000,00 (−10.000,00), así que el requisito se cumple y lo que
  # decide es el suelo de ADR 003 §4.1: 10 % × (−1.000,00) = −100,00 queda en
  # $0.00. Las dos lecturas posibles (acotar la base antes del producto o acotar
  # el resultado) coinciden en $0.00, que es lo que se exige.
  definition result.rent_amounts_paid equals -$1,000.00
  definition result.taxpayer_income equals -$100,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Zero_Rent:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Zero_Rent:
  # $0 en $0: sin cantidades satisfechas no hay base (0,00 no excede del 10 % de
  # 0,00) → $0.00.
  definition result.rent_amounts_paid equals $0.00
  definition result.taxpayer_income equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Zero_Rent_And_Income_One_Cent:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Zero_Rent_And_Income_One_Cent:
  # $0,01 de cantidades con renta de $0,00: sí excede del 10 % de 0 (0,00), pero
  # 10 % × 0,01 = 0,001 → al céntimo no llega a medio céntimo → $0.00.
  definition result.rent_amounts_paid equals $0.01
  definition result.taxpayer_income equals $0.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $0.00
```

## 10. Art. 2.1 — un solo redondeo al céntimo

La cadena se compone en `decimal` y se convierte a `money` una sola vez (ADR 003 §3.d). El redondeo
de `money` en Catala 1.3.2 es al céntimo y mitad al alza en valor absoluto
(`src/core/fiscal_types.catala_en.md` §4).

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Rounding_Half_Up:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Rounding_Half_Up:
  # 10 % × 1.234,55 = 123,455 → medio céntimo exacto, mitad al alza → $123.46 (no
  # $123.45, que es el redondeo al par).
  definition result.rent_amounts_paid equals $1,234.55
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $123.46
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art21_Rounding_Below_Half:
  output result scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
scope Test_Oracle_Cantabria_CB02_Art21_Rounding_Below_Half:
  # 10 % × 1.234,54 = 123,454 → el tercer decimal no llega a medio céntimo →
  # $123.45.
  definition result.rent_amounts_paid equals $1,234.54
  definition result.taxpayer_income equals $10,000.00
  definition result.filing_mode equals Individual
  definition result.taxpayer_birth_date equals |1992-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.children_in_taxpayer_personal_and_family_allowance equals 0
  definition result.disability_level equals None
  assertion result.primary_residence_rent_deduction = $123.45
```

## 11. Art. 2.11.1 — base, porcentaje del 20 por ciento y tope de 600 euros (individual)

Sin requisito de edad ni de renta: el único presupuesto es que la vivienda esté en un municipio de la
delimitación (`dwelling_in_depopulation_municipality = true`). Frontera del tope individual: 600,00 ↔
3.000,00 de cantidades satisfechas.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Ind_20_Percent:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Ind_20_Percent:
  # 20 % × 1.000,00 = 200,00 → $200.00. El porcentaje es el 20 del 2.11.1, no el
  # 10 del 2.1 (que daría $100.00).
  definition result.rent_amounts_paid equals $1,000.00
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Ind_100_00:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Ind_100_00:
  # 20 % × 100,00 = 20,00 → $20.00, sin tope a la vista.
  definition result.rent_amounts_paid equals $100.00
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $20.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Ind_Cap_599_98:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Ind_Cap_599_98:
  # u − 0,01 del tope individual: 20 % × 2.999,90 = 599,98 → $599.98, por debajo
  # de los 600,00 euros.
  definition result.rent_amounts_paid equals $2,999.90
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $599.98
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Ind_Cap_600_00:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Ind_Cap_600_00:
  # u del tope individual: 20 % × 3.000,00 = 600,00 → $600.00.
  definition result.rent_amounts_paid equals $3,000.00
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Ind_Cap_Over_600_02:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Ind_Cap_Over_600_02:
  # u + 0,01 del tope individual: 20 % × 3.000,10 = 600,02 → recortado a $600.00.
  definition result.rent_amounts_paid equals $3,000.10
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $600.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Ind_5_000_00:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Ind_5_000_00:
  # 20 % × 5.000,00 = 1.000,00 → el tope individual deja $600.00 (y no $1.000,00
  # ni $1.200,00, que es el de la conjunta).
  definition result.rent_amounts_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $600.00
```

## 12. Art. 2.11.1 — tope de 1.200 euros (conjunta)

Frontera del tope de la conjunta: 1.200,00 ↔ 6.000,00 de cantidades satisfechas.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Cap_1_199_98:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Cap_1_199_98:
  # u − 0,01 del tope de la conjunta: 20 % × 5.999,90 = 1.199,98 → $1,199.98.
  definition result.rent_amounts_paid equals $5,999.90
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $1,199.98
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Cap_1_200_00:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Cap_1_200_00:
  # u del tope de la conjunta: 20 % × 6.000,00 = 1.200,00 → $1,200.00.
  definition result.rent_amounts_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Cap_Over_1_200_02:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Cap_Over_1_200_02:
  # u + 0,01 del tope de la conjunta: 20 % × 6.000,10 = 1.200,02 → recortado a
  # $1,200.00.
  definition result.rent_amounts_paid equals $6,000.10
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $1,200.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Above_Individual_Cap:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Joint_Above_Individual_Cap:
  # Conjunta con 20 % × 4.000,00 = 800,00 → $800.00, por encima del tope individual
  # de 600: un módulo que aplicara el tope de 600 en conjunta daría $600.00.
  definition result.rent_amounts_paid equals $4,000.00
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Joint_No_Binding:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Joint_No_Binding:
  # En conjunta con 20 % × 1.000,00 = 200,00 el tope de 1.200 no muerde: $200.00,
  # no $1,200.00 (el tope es un máximo).
  definition result.rent_amounts_paid equals $1,000.00
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $200.00
```

## 13. Art. 2.11.1 — vivienda fuera de la delimitación

El presupuesto del apartado es que la vivienda esté «situada en municipios afectados por riesgo de
despoblamiento». Si el llamador acredita que no lo está, no hay deducción por este apartado.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Outside_Municipality_Individual:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Outside_Municipality_Individual:
  # Vivienda fuera de la delimitación en individual: $0.00 aunque las cantidades
  # sean las mismas que en el caso del tope ($5,000.00 → $600.00 si estuviera).
  definition result.rent_amounts_paid equals $5,000.00
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals false
  assertion result.depopulation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Outside_Municipality_Joint:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Outside_Municipality_Joint:
  # Vivienda fuera de la delimitación en conjunta: $0.00 (no $1,200.00).
  definition result.rent_amounts_paid equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.dwelling_in_depopulation_municipality equals false
  assertion result.depopulation_rent_deduction = $0.00
```

## 14. Art. 2.11.1 — clase `negative_money`, cero y redondeo

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Negative_Rent_Floor:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Negative_Rent_Floor:
  # Importe negativo literal: 20 % × (−1.000,00) = −200,00 → suelo de ADR 003
  # §4.1 → $0.00, nunca un importe negativo.
  definition result.rent_amounts_paid equals -$1,000.00
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Zero_Rent:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Zero_Rent:
  # $0 en $0: sin cantidades satisfechas, $0.00 (no un tope de $600.00).
  definition result.rent_amounts_paid equals $0.00
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_One_Cent:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_One_Cent:
  # $0,01 de cantidades: 20 % × 0,01 = 0,002 → al céntimo no llega a medio céntimo
  # → $0.00.
  definition result.rent_amounts_paid equals $0.01
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Rounding_To_Cent:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Rounding_To_Cent:
  # 20 % × 1.234,56 = 246,912 → $246.91 (el cuarto decimal no llega a medio).
  definition result.rent_amounts_paid equals $1,234.56
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $246.91
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Rounding_Above_Half:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Rounding_Above_Half:
  # 20 % × 567,89 = 113,578 → el tercer decimal llega a medio céntimo y sube →
  # $113.58 (no $113.57).
  definition result.rent_amounts_paid equals $567.89
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $113.58
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Art2111_Rounding_To_500_00:
  output result scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Art2111_Rounding_To_500_00:
  # 20 % × 2.499,99 = 499,998 → un solo redondeo al céntimo, mitad al alza →
  # $500.00 (no $499.99), y sigue por debajo del tope de 600.
  definition result.rent_amounts_paid equals $2,499.99
  definition result.filing_mode equals Individual
  definition result.dwelling_in_depopulation_municipality equals true
  assertion result.depopulation_rent_deduction = $500.00
```

## 15. Incompatibilidad entre el art. 2.1 y el art. 2.11.1

El párrafo segundo del 2.11.1 hace incompatibles las dos deducciones para la misma vivienda y la
metadata congelada deja la elección en el llamador, que entrega `$0.00` de cantidades al scope que no
aplica. Los dos casos siguientes fijan las dos elecciones posibles con el mismo alquiler de 3.000,00
euros en un municipio de la delimitación: la suma nunca es 300 + 600.

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Incompatibility_Chooses_Art_2_11_1:
  output habitual scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
  output despoblacion scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Incompatibility_Chooses_Art_2_11_1:
  # El contribuyente elige la deducción del 2.11.1 (20 %, hasta 600) y entrega
  # $0.00 al 2.1: 20 % × 3.000,00 = 600,00 → $600.00 por la vía autonómica del
  # despoblamiento y $0.00 por la del 2.1.
  definition despoblacion.rent_amounts_paid equals $3,000.00
  definition despoblacion.filing_mode equals Individual
  definition despoblacion.dwelling_in_depopulation_municipality equals true
  definition habitual.rent_amounts_paid equals $0.00
  definition habitual.taxpayer_income equals $10,000.00
  definition habitual.filing_mode equals Individual
  definition habitual.taxpayer_birth_date equals |1992-01-01|
  definition habitual.accrual_date equals |2026-12-31|
  definition habitual.children_in_taxpayer_personal_and_family_allowance equals 0
  definition habitual.disability_level equals None
  assertion despoblacion.depopulation_rent_deduction = $600.00
  assertion habitual.primary_residence_rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Cantabria_CB02_Incompatibility_Chooses_Art_2_1:
  output habitual scope Cantabria_rent_deductions.CantabriaPrimaryResidenceRentDeduction
  output despoblacion scope Cantabria_rent_deductions.CantabriaDepopulationRentDeduction
scope Test_Oracle_Cantabria_CB02_Incompatibility_Chooses_Art_2_1:
  # La otra elección, con el mismo alquiler de 3.000,00: la deducción del 2.1 es
  # 10 % × 3.000,00 = 300,00 → $300.00, y el 2.11.1 recibe $0.00 y devuelve $0.00.
  # La suma de las dos vías es una sola deducción, nunca $900.00.
  definition habitual.rent_amounts_paid equals $3,000.00
  definition habitual.taxpayer_income equals $10,000.00
  definition habitual.filing_mode equals Individual
  definition habitual.taxpayer_birth_date equals |1992-01-01|
  definition habitual.accrual_date equals |2026-12-31|
  definition habitual.children_in_taxpayer_personal_and_family_allowance equals 0
  definition habitual.disability_level equals None
  definition despoblacion.rent_amounts_paid equals $0.00
  definition despoblacion.filing_mode equals Individual
  definition despoblacion.dwelling_in_depopulation_municipality equals true
  assertion habitual.primary_residence_rent_deduction = $300.00
  assertion despoblacion.depopulation_rent_deduction = $0.00
```

## 16. Cobertura de umbrales y clases de entrada

| Umbral del backlog | Dónde se prueba |
| --- | --- |
| 10 % (porcentaje del art. 2.1) | §2 y §10 (100,001 → 100,00; 123,455 → 123,46; 123,454 → 123,45) |
| 10 % (requisito de la letra b)) | §2: 999,99 / 1.000,00 / 1.000,01 y el umbral sin redondear a céntimos |
| 20 % (porcentaje del art. 2.11.1) | §11: 1.000,00 → 200,00 (y no 100,00) |
| 36 años | §4: 35, 36, cumpleaños el 31-12 y un día antes |
| 40 años | §5: 39, 40, tres hijos, cumpleaños el 31-12 y un día antes |
| 65 años | §6: 65, 64, 65 con la letra b) incumplida; §8: 29 de febrero |
| 65 % de discapacidad | §7: `AtLeast65`, `Between33And65`, `None`, y con la letra b) incumplida |
| $300 / $600 / $1,200 | §3 (tope individual y conjunto del 2.1) y §11-§12 (tope individual y conjunto del 2.11.1) |

| Clase de entrada | Evidencia |
| --- | --- |
| `negative_money` | §9: −$0.01 y −$1,000.00 con renta −$100,000.00 (suelo $0); §14: −$1,000.00 |
| `boundary_dates` | §4 y §5: cumpleaños el 31-12 y el 30-12-2026; §8: 29-02 bisiesto (1960 y 1992) con devengo el 28-02-2026, y 31-03 como cumpleaños |

No hay lista vacía ni de un solo elemento que probar: la metadata congelada de este ticket no declara
ninguna entrada de tipo lista, no hay ningún divisor que pueda valer cero (`zero_divisor_fields` está
vacío en el backlog) y tampoco hay escala autonómica en este ticket: los tramos de escala que menciona
el protocolo pertenecen al ticket de `Cantabria_scale`, no a estos dos artículos.

### 16.1 Una limitación del formato, no del modelo

Un `scope` de test de Catala solo expone los **outputs** del scope que prueba: los `internal` de la
metadata congelada (`taxpayer_age`, `age_requirement_met`,
`disability_exonerates_from_age_requirement`, `rent_exceeds_ten_percent_of_income`,
`applicable_cap`, `deduction_before_cap`) no se pueden aseverar desde aquí, y el typecheck lo rechaza
con «is not a declared output of scope». Por eso todas las aserciones de este fichero son sobre
`primary_residence_rent_deduction` y `depopulation_rent_deduction`, y cada caso elige las entradas de
modo que el valor del output identifique unívocamente qué rama legal se ha aplicado.
