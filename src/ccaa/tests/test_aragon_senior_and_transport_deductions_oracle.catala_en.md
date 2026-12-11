> Using Aragon_senior_and_transport_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AR-10 Deducción para mayores de 70 años (art. 110-14) y deducción por abonos de transporte público (art. 110-20)

**Oracle ciego.** Cada valor esperado de este fichero está calculado a mano desde el texto legal
fijado, con la aritmética escrita al lado de cada caso, y no procede de ninguna ejecución del módulo
(`AGENTS.md` §5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es
que el módulo o la especificación están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículo 110-14 (líneas 440-449) y artículo 110-20
(líneas 532-539). La interfaz que se prueba es la `catala-metadata` congelada por el Planner en
`docs/wave2_backlog/aragon.json`, con huella
`70dc0e540abc40c214e540c02b64d8fddaa72870633ac2ac05a30591f9f8cb33`.

## 0. Texto de los dos artículos (cita literal)

Artículo 110-14, líneas 440-449:

```text
###### Artículo 110-14. Deducción de la cuota íntegra autonómica para mayores de 70 años.

1\. Con efectos desde 1 de enero de 2014, los contribuyentes podrán deducirse de la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas la cantidad de 75 euros, siempre que cumplan los siguientes requisitos:

a) Que el contribuyente tenga 70 o más años de edad y obtenga rendimientos integrables en la base imponible general, siempre que no procedan exclusivamente del capital.

b) Que la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro no sea superior a 35.000 euros en declaración conjunta y 23.000 euros en declaración individual.

> <small>Se añade por el art. 1.11 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>
```

Artículo 110-20, líneas 532-539:

```text
###### Artículo 110-20. Deducción por adquisición de abonos de transporte público.

Los contribuyentes que incurran en gastos para adquirir abonos de transporte público de carácter unipersonal y nominal, incluidas las cuotas para el uso de sistemas públicos de alquiler de bicicletas, podrán aplicar una deducción por el importe de dichos gastos, con el límite de 50 euros.

Esta deducción se podrá aplicar una vez entre en vigor el reglamento que establezca las condiciones de su acceso, control y comprobación.

> <small>Se añade por el art. 3.2 de la Ley 2/2016, de 28 de enero. [Ref. BOE-A-2016-2408](https://www.boe.es/buscar/doc.php?id=BOE-A-2016-2408).</small>
```

Norma auxiliar para el cómputo de la edad: `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`,
artículo 61, norma 3.ª (líneas 2204-2229): «La determinación de las circunstancias personales y
familiares […] se realizará atendiendo a la situación existente en la fecha de devengo del Impuesto».

## 1. Convenciones con las que se fijan los valores esperados

1. **Art. 110-14 es una cuantía fija, no un porcentaje.** «la cantidad de 75 euros» →
   `$75.00` cuando concurren los dos requisitos y `$0.00` cuando falta cualquiera de ellos. No hay
   producto, división ni redondeo que decidir, así que el resultado es siempre exacto al céntimo y
   ningún caso de este fichero depende de una regla de redondeo.
2. **«70 o más años de edad»** → `completed_age >= 70`, con la edad cumplida en la fecha de devengo
   (art. 61.3.ª LIRPF y `Fiscal_types.CompletedAge`, ADR 002 y ADR 003 §1.1). Quien cumple 70 años el
   mismo día del devengo **sí** tiene derecho; quien los cumple al día siguiente, no. El aniversario
   de los nacidos el 29 de febrero se recorta al último día del mes en los años no bisiestos
   (`src/core/fiscal_types.catala_en.md` §2 y ADR 001).
3. **«no sea superior a» → `<=`** (ADR 003 §1.1, fila «no supere / no exceda»): la suma de las dos
   bases imponibles **igual** al umbral da derecho a la deducción y el céntimo de exceso la retira.
4. **Los dos umbrales son excluyentes por modalidad de declaración:** 23.000 euros en
   `Individual` y 35.000 euros en `Joint`. El de la conjunta no sirve en la individual ni al revés;
   los casos §8.4 y §8.5 fijan esa exclusividad.
5. **La suma es de las dos bases, no de cada base.** La letra b) manda comparar «la cantidad
   resultante de la suma de la base imponible general y la base imponible del ahorro», así que dos
   bases cada una por debajo del umbral pueden retirar la deducción (§6.5 y §6.6).
6. **Art. 110-20 es una deducción del importe del gasto con un techo:** `min(gastos, $50.00)`.
   «con el límite de 50 euros» deja el importe en `$50.00` exactos en el techo y solo recorta por
   encima; el importe gastado por debajo del techo se deduce íntegro, céntimo a céntimo.
7. **Suelo `$0` en toda deducción en cuota** (ADR 003 §4.1): unas entradas negativas —fuera de
   dominio— no pueden aumentar la cuota íntegra autonómica, así que la salida se acota en `$0.00`
   (§9.9, §9.10 y §7.1 a §7.3).
8. **La vigencia del reglamento es una condición de la deducción, no un recorte de su importe.**
   «Esta deducción se podrá aplicar una vez entre en vigor el reglamento […]»: con
   `deduction_in_force` a `false` la salida es `$0.00` aunque el gasto sea enorme (§9.7 y §9.8), y
   eso es distinto de que el gasto sea cero (§9.1).
9. **No hay `label` ni `exception` que encadenar en ninguno de los dos scopes.** Los requisitos de
   la letra a), de la letra b) y de la vigencia del reglamento son condiciones acumulativas del
   derecho, sin prelación entre ellas: el orden en que fallen no cambia el resultado, que es
   `$0.00` en todos los casos (§7.1 y §7.2 lo prueban con dos y con tres condiciones fallando a la
   vez). Tampoco hay escala autonómica en juego: estos dos preceptos no se aplican sobre la base
   liquidable ni sobre la cuota íntegra de la escala del art. 2 del Decreto Legislativo 1/2005,
   sino que restan una cuantía fija o el importe de un gasto, de modo que los tramos de la escala y
   la coherencia de su columna «cuota íntegra» no se tocan en este ticket (los cubre `W2-AR-01`).

## 2. Tablas de cálculo a mano

### 2.1 Edad del art. 110-14.1.a)

Años completos al devengo; el aniversario se recorta al último día del mes cuando el día de
nacimiento no existe en el año de referencia.

| Nacimiento | Devengo | Edad cumplida | ¿≥ 70? | Caso |
| :--- | :--- | ---: | :--- | :--- |
| `\|1957-01-01\|` | `\|2026-12-31\|` | 69 (2026 − 1957 = 69, aniversario 01-01 ya pasado) | no (u − 1) | §4.1 |
| `\|1956-12-31\|` | `\|2026-12-31\|` | 70 (2026 − 1956 = 70, aniversario el mismo día del devengo) | sí (u) | §4.2 |
| `\|1955-12-31\|` | `\|2026-12-31\|` | 71 (2026 − 1955 = 71) | sí (u + 1) | §4.3 |
| `\|1956-12-31\|` | `\|2026-12-30\|` | 69 (el aniversario 2026-12-31 aún no llegó) | no (un día antes) | §4.4 |
| `\|1956-02-29\|` | `\|2026-02-28\|` | 70 (2026 no es bisiesto: aniversario recortado al 28-02) | sí | §4.5 |
| `\|1956-02-29\|` | `\|2026-01-31\|` | 69 (fin de mes anterior al aniversario recortado al 28-02) | no | §4.6 |
| `\|1952-02-29\|` | `\|2024-02-29\|` | 72 (2024 es bisiesto: aniversario el 29-02; 1954 no era bisiesto y no existe el 29-02-1954) | sí | §4.7 |
| `\|1956-06-30\|` | `\|2026-06-30\|` | 70 (fin de mes, aniversario el mismo día) | sí | §4.8 |

### 2.2 Límite de `$23,000.00` en declaración individual (art. 110-14.1.b)

| Punto | Base general | Base del ahorro | Suma | ¿≤ 23.000,00? | Caso |
| :--- | ---: | ---: | ---: | :--- | :--- |
| u − 0,01 | `$22,999.99` | `$0.00` | 22.999,99 | sí | §6.1 |
| u | `$20,000.00` | `$3,000.00` | 23.000,00 | sí | §6.2 |
| u + 0,01 | `$20,000.00` | `$3,000.01` | 23.000,01 | no | §6.3 |
| u + 0,01 en una sola base | `$23,000.01` | `$0.00` | 23.000,01 | no | §6.4 |
| suelo | `$0.00` | `$0.00` | 0,00 | sí | §6.5 |
| suma, no bases | `$22,500.00` | `$500.01` | 23.000,01 | no (cada base, sola, está por debajo) | §6.6 |

### 2.3 Límite de `$35,000.00` en declaración conjunta (art. 110-14.1.b)

| Punto | Base general | Base del ahorro | Suma | ¿≤ 35.000,00? | Caso |
| :--- | ---: | ---: | ---: | :--- | :--- |
| u − 0,01 | `$34,999.99` | `$0.00` | 34.999,99 | sí | §8.1 |
| u | `$30,000.00` | `$5,000.00` | 35.000,00 | sí | §8.2 |
| u + 0,01 | `$30,000.00` | `$5,000.01` | 35.000,01 | no | §8.3 |
| u + 0,01 en una sola base | `$35,000.01` | `$0.00` | 35.000,01 | no | §8.4 |
| exclusividad | `$35,000.00` | `$0.00` | 35.000,00 en **Individual** | no: el umbral de la conjunta no se aplica | §8.5 |
| exclusividad | `$20,000.00` | `$3,000.01` | 23.000,01 en **Joint** | sí: sobra margen hasta 35.000,00 | §8.6 |

### 2.4 Tope de `$50.00` del art. 110-20

| Punto | Gastos | Importe | Caso |
| :--- | ---: | ---: | :--- |
| cero | `$0.00` | `$0.00` | §9.1 |
| cero + 0,01 | `$0.01` | `$0.01` | §9.2 |
| u − 0,01 | `$49.99` | `$49.99` (el techo no llega a morder) | §9.3 |
| u | `$50.00` | `$50.00` (techo exacto: no recorta) | §9.4 |
| u + 0,01 | `$50.01` | `$50.00` (el céntimo de exceso no entra) | §9.5 |
| techo mordiendo | `$1,000.00` | `$50.00` | §9.6 |

### 2.5 Suelo `$0` e importes negativos (ADR 003 §4.1)

| Caso | Entradas | Resultado a mano | Caso |
| :--- | :--- | ---: | :--- |
| abonos negativos | `transport_pass_expenses = -$10.00` | min(−10,00; 50,00) = −10,00 → suelo `$0.00` | §9.9 |
| abonos negativos, un céntimo | `transport_pass_expenses = -$0.01` | −0,01 → suelo `$0.00` | §9.10 |
| bases negativas, suma negativa | general `-$5,000.00`, ahorro `$2,000.00` | suma −3.000,00 ≤ 23.000,00 → `$75.00` | §7.1 |
| base del ahorro negativa, suma justo en el umbral | general `$30,000.00`, ahorro `-$7,000.00` | 30.000,00 − 7.000,00 = 23.000,00 → `$75.00` | §7.2 |
| base del ahorro negativa, suma un céntimo por encima | general `$30,000.00`, ahorro `-$6,999.99` | 23.000,01 > 23.000,00 → `$0.00` | §7.3 |

## 3. Art. 110-14.1.a) — la fuente de renta como condición del derecho

`obtains_employment_or_business_income` no es un recorte del importe fijo: es un requisito de la
letra a) («obtenga rendimientos integrables en la base imponible general, siempre que no procedan
exclusivamente del capital»). Con `false` la deducción es `$0.00` aunque el contribuyente tenga 70
años y esté muy por debajo del límite de renta.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Income_Source_False:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Income_Source_False:
  # 75 años, bases 0,00 y 0,00 (suma 0,00 <= 23.000,00) pero rentas que proceden
  # exclusivamente del capital: falta la letra a) y la deducción es 0,00.
  definition result.taxpayer_birth_date equals |1951-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```

## 4. Art. 110-14.1.a) — frontera de los 70 años

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_69_Under:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_69_Under:
  # u - 1 de la edad: nacido el 01-01-1957, devengo el 31-12-2026 -> 69 años
  # (2026 - 1957 = 69, aniversario ya pasado). No cumple la letra a) -> 0,00.
  definition result.taxpayer_birth_date equals |1957-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_70_At:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_70_At:
  # u de la edad cumplida el mismo día del devengo: nacido el 31-12-1956 y
  # devengo el 31-12-2026 -> 70 años exactos, "70 o más años" cumple -> 75,00.
  definition result.taxpayer_birth_date equals |1956-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_71_Over:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_71_Over:
  # u + 1 de la edad: nacido el 31-12-1955, devengo el 31-12-2026 -> 71 años.
  # La cuantía es fija, no crece con la edad: 75,00 y no 150,00.
  definition result.taxpayer_birth_date equals |1955-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_Day_Before_70:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_Day_Before_70:
  # Un día antes del aniversario: nacido el 31-12-1956, devengo el 30-12-2026.
  # Los 70 años se cumplen al día siguiente, así que la edad cumplida es 69
  # y la deducción 0,00.
  definition result.taxpayer_birth_date equals |1956-12-31|
  definition result.accrual_date equals |2026-12-30|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_Leap_Birth_Clipped:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_Leap_Birth_Clipped:
  # Nacido el 29-02-1956 y devengo el 28-02-2026 (2026 no es bisiesto): el
  # aniversario se recorta al 28 de febrero, de modo que ese día cumple 70 años
  # (2026 - 1956 = 70) y la deducción es 75,00. Si el aniversario se corriera al
  # 1 de marzo, el resultado sería 0,00.
  definition result.taxpayer_birth_date equals |1956-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_Month_End_Before_Anniversary:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_Month_End_Before_Anniversary:
  # Nacido el 29-02-1956 y devengo el 31-01-2026 (fin de mes anterior al
  # aniversario recortado al 28-02): 2026 - 1956 = 70 pero el aniversario aún no
  # llegó, luego 69 años y 0,00.
  definition result.taxpayer_birth_date equals |1956-02-29|
  definition result.accrual_date equals |2026-01-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_Leap_Accrual:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_Leap_Accrual:
  # Devengo en 29 de febrero de un año bisiesto: nacido el 29-02-1952 y devengo
  # el 29-02-2024 -> 72 años (2024 - 1952 = 72), muy por encima de los 70 y el
  # aniversario cae el mismo día del devengo -> 75,00.
  definition result.taxpayer_birth_date equals |1952-02-29|
  definition result.accrual_date equals |2024-02-29|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Age_Month_End_Anniversary:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Age_Month_End_Anniversary:
  # Aniversario en fin de mes: nacido el 30-06-1956 y devengo el 30-06-2026 ->
  # 70 años el mismo día -> 75,00.
  definition result.taxpayer_birth_date equals |1956-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```

## 5. Art. 110-14.1 — las dos condiciones son acumulativas, sin prelación

No hay `label` ni `exception` que haga prevalecer un requisito sobre otro: la deducción exige
«siempre que cumplan los siguientes requisitos», en plural. Estos dos casos fallan dos y tres
condiciones a la vez y esperan `$0.00`, igual que los que fallan una sola.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Two_Requirements_Failing:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Two_Requirements_Failing:
  # 69 años (letra a) y rentas solo del capital (letra a)) con bases 0,00 y
  # 0,00 (letra b) cumplida): la deducción es 0,00 y no 75,00.
  definition result.taxpayer_birth_date equals |1957-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals false
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_All_Requirements_Failing:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_All_Requirements_Failing:
  # Los tres requisitos fallan a la vez: 60 años, rentas solo del capital y
  # suma 50.000,00 > 35.000,00 en conjunta. La deducción es 0,00.
  definition result.taxpayer_birth_date equals |1966-03-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.over_70_deduction = $0.00
```

## 6. Art. 110-14.1.b) — frontera de los `$23,000.00` en declaración individual

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Under:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Under:
  # u - 0,01: 22.999,99 + 0,00 = 22.999,99 <= 23.000,00 -> 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $22,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Individual_Limit_At:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Individual_Limit_At:
  # u: 20.000,00 + 3.000,00 = 23.000,00, que no es "superior a" 23.000,00
  # -> la deducción se conserva: 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Over:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Over:
  # u + 0,01: 20.000,00 + 3.000,01 = 23.000,01 > 23.000,00 -> 0,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Over_Single_Base:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Over_Single_Base:
  # u + 0,01 en una sola base: 23.000,01 + 0,00 = 23.000,01 > 23.000,00 -> 0,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $23,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Zero_Base:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Zero_Base:
  # Las dos bases en $0.00: la suma es 0,00 y no es superior a 23.000,00, luego
  # la letra b) se cumple y la deducción es la cuantía fija: 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Sum_Not_Parts:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Individual_Limit_Sum_Not_Parts:
  # Cada base está muy por debajo de 23.000,00 pero la suma no:
  # 22.500,00 + 500,01 = 23.000,01 > 23.000,00 -> 0,00. Un módulo que
  # comparase las bases por separado daria 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $22,500.00
  definition result.savings_tax_base equals $500.01
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```

## 7. Art. 110-14.1.b) — bases negativas (clase `negative_money`)

Las bases imponibles pueden ser negativas en la declaración real. La letra b) manda comparar «la
cantidad resultante de la suma» con el umbral y no pone suelo a esa suma, así que una suma negativa
—o una base del ahorro negativa que deja la suma justo en el umbral— no es «superior» al límite y la
deducción se conserva. Los tres casos son aritmética exacta en céntimos, sin redondeo.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Negative_Bases_Negative_Sum:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Negative_Bases_Negative_Sum:
  # Base general -5.000,00 y del ahorro 2.000,00: suma = -3.000,00. Una suma
  # negativa no es superior a 23.000,00, luego la letra b) se cumple -> 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals -$5,000.00
  definition result.savings_tax_base equals $2,000.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Negative_Savings_At_Limit:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Negative_Savings_At_Limit:
  # Base del ahorro negativa: 30.000,00 + (-7.000,00) = 23.000,00 exactos,
  # luego igual al umbral y no superior -> 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals -$7,000.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Negative_Savings_Over_Limit:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Negative_Savings_Over_Limit:
  # 30.000,00 + (-6.999,99) = 23.000,01 > 23.000,00 -> 0,00. El límite muerde
  # también con una base del ahorro negativa.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals -$6,999.99
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```

## 8. Art. 110-14.1.b) — frontera de los `$35,000.00` en declaración conjunta y exclusividad por modalidad

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Joint_Limit_Under:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Joint_Limit_Under:
  # u - 0,01: 34.999,99 + 0,00 = 34.999,99 <= 35.000,00 -> 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Joint_Limit_At:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Joint_Limit_At:
  # u: 30.000,00 + 5.000,00 = 35.000,00, que no es superior a 35.000,00 -> 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.over_70_deduction = $75.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Joint_Limit_Over:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Joint_Limit_Over:
  # u + 0,01: 30.000,00 + 5.000,01 = 35.000,01 > 35.000,00 -> 0,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Joint_Limit_Over_Single_Base:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Joint_Limit_Over_Single_Base:
  # u + 0,01 en una sola base, en conjunta: 35.000,01 + 0,00 = 35.000,01
  # > 35.000,00 -> 0,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Limit_Joint_Not_Used_In_Individual:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Limit_Joint_Not_Used_In_Individual:
  # Exclusividad de umbrales: 35.000,00 en Individual no da derecho, porque el
  # límite de la letra b) en individual es 23.000,00 -> 0,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.over_70_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Limit_Individual_Not_Used_In_Joint:
  output result scope Aragon_senior_and_transport_deductions.AragonOver70Deduction
scope Test_Oracle_Aragon_W2AR10_Limit_Individual_Not_Used_In_Joint:
  # El otro lado de la exclusividad: la misma suma de 23.000,01 que retira la
  # deducción en individual la conserva en conjunta, donde el límite es
  # 35.000,00 -> 75,00.
  definition result.taxpayer_birth_date equals |1956-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.obtains_employment_or_business_income equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Joint
  assertion result.over_70_deduction = $75.00
```

## 9. Art. 110-20 — deducción por abonos de transporte público

El importe es el gasto, con techo de `$50.00`, y solo si el reglamento está en vigor.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Zero:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Zero:
  # Gasto 0,00 con la deducción en vigor: 0,00 (no hay nada que deducir).
  definition result.transport_pass_expenses equals $0.00
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Zero_Plus_One_Cent:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Zero_Plus_One_Cent:
  # Suelo + 0,01: gasto 0,01 -> deducción 0,01 (el importe del gasto, céntimo a
  # céntimo, sin redondeo ni mínimo distinto de cero).
  definition result.transport_pass_expenses equals $0.01
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $0.01
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Cap_Under:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Cap_Under:
  # u - 0,01 del techo: 49,99 < 50,00 -> 49,99.
  definition result.transport_pass_expenses equals $49.99
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $49.99
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Cap_At:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Cap_At:
  # u del techo: 50,00 -> 50,00, sin recorte.
  definition result.transport_pass_expenses equals $50.00
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Cap_Over:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Cap_Over:
  # u + 0,01: 50,01 y el límite devuelve 50,00 (el céntimo de exceso no entra).
  definition result.transport_pass_expenses equals $50.01
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Cap_Bites:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Cap_Bites:
  # Techo mordiendo: 1.000,00 de gasto -> 50,00.
  definition result.transport_pass_expenses equals $1,000.00
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Not_In_Force:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Not_In_Force:
  # Párrafo segundo del art. 110-20: sin reglamento en vigor la deducción no se
  # aplica, aunque el gasto esté acreditado -> 0,00 con 30,00 de gasto.
  definition result.transport_pass_expenses equals $30.00
  definition result.deduction_in_force equals false
  assertion result.transport_pass_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Not_In_Force_Above_Cap:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Not_In_Force_Above_Cap:
  # La falta de vigencia no es un recorte del importe: con 1.000,00 de gasto y
  # deduction_in_force a false el resultado es 0,00 y no 50,00.
  definition result.transport_pass_expenses equals $1,000.00
  definition result.deduction_in_force equals false
  assertion result.transport_pass_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Negative_Floor:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Negative_Floor:
  # Clase negative_money: gasto -10,00 es fuera de dominio y una deducción en
  # cuota nunca es negativa (ADR 003 §4.1); min(-10,00; 50,00) = -10,00 se acota
  # en 0,00.
  definition result.transport_pass_expenses equals -$10.00
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR10_Pass_Negative_Floor_One_Cent:
  output result scope Aragon_senior_and_transport_deductions.AragonTransportPassDeduction
scope Test_Oracle_Aragon_W2AR10_Pass_Negative_Floor_One_Cent:
  # Frontera del suelo por abajo: gasto -0,01 -> 0,00, no -0,01.
  definition result.transport_pass_expenses equals -$0.01
  definition result.deduction_in_force equals true
  assertion result.transport_pass_deduction = $0.00
```

## 10. Lo que este ticket no tiene

- **No hay escala autonómica en juego.** El art. 110-14 concede una cuantía fija y el art. 110-20 el
  importe de un gasto con techo: los dos restan de la cuota íntegra autonómica sin pasar por la base
  liquidable ni por los tramos del art. 2 del Decreto Legislativo 1/2005, así que la frontera «el
  límite es del tramo inferior» (ADR 003 §1.2) y la coherencia de la columna «cuota íntegra» del
  cuadro del BOE se prueban en el ticket de la escala (`W2-AR-01`, `Aragon_scale`), no aquí.
- **No hay divisores, ni porcentajes, ni fracciones que prorrateen** en ninguna de las dos
  interfaces: la clase `zero_divisor` no aplica y el ticket no declara ningún
  `zero_divisor_fields`. No hay ninguna lista en el contrato, así que `empty_and_singleton_list`
  tampoco aplica; el cierre JSON lo documenta.
- **No hay `label` ni `exception`**: los requisitos de las letras a) y b) y la vigencia del
  reglamento son condiciones acumulativas, y §5 fija que ninguna prevalece sobre otra.
- **No hay importes que redondear** (ADR 003 §3.d no llega a actuar): la cuantía fija de 75,00 y el
  techo de 50,00 son exactos al céntimo, de modo que un módulo que redondease o truncase no se
  detectaría por aquí y tampoco puede fallar por aquí.
- Las dos entradas de dinero de `AragonOver70Deduction` se prueban con importes negativos (§7) y las
  dos del scope de transportes con gasto negativo (§9.9 y §9.10), que es la evidencia de
  `negative_money`; `boundary_dates` se acredita con los devengos en fin de mes y en 29 de febrero
  bisiesto de §4.5 a §4.8.
