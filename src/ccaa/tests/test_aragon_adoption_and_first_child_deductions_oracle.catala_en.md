> Using Aragon_adoption_and_first_child_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AR-03 Deducciones por adopción internacional (art. 110-4) y por el primer y segundo hijo en municipios de menos de 10.000 habitantes (art. 110-16)

**Oracle ciego.** Cada valor esperado de este fichero está deducido a mano del texto legal fijado, con
la aritmética escrita al lado del caso, y no procede de ninguna ejecución del módulo (`AGENTS.md`
§5.2). No se ha leído el módulo del Coder ni sus tests: si un caso falla, el hallazgo es que el módulo
o la `catala-metadata` congelada están mal, y se escala con el cierre JSON del ticket.

Texto fijado: `sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículo 110-4 (líneas 214-237), artículo 110-16
(líneas 460-479) y artículo 160-2 (líneas 1833-1876). La interfaz que se prueba es la
`catala-metadata` congelada por el Planner en `docs/wave2_backlog/aragon.json`, con huella
`5852d42801090bfe1e1d1e834087de9a007c788815a05b9fa30dcd91a7f4c452`.

## 0. Texto fijado (cita literal)

### Artículo 110-4

###### Artículo 110-4. Deducción de la cuota íntegra autonómica del impuesto por adopción internacional de niños.

1\. En el supuesto de adopción internacional, formalizada en los términos regulados en la legislación vigente y de acuerdo con los Tratados y Convenios internacionales suscritos por España, los contribuyentes podrán deducir 600 euros por cada hijo adoptado en el período impositivo.

Se entenderá que la adopción tiene lugar en el período impositivo correspondiente al momento en que se dicte resolución judicial constituyendo la adopción.

2\. Esta deducción es compatible con la deducción por nacimiento o adopción de hijos a que se refieren los artículos 110-2, 110-3 y 110-16.

3\. Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

- <small>Se modifica el apartado 3 por el art. 1.4 de la Ley 14/2014, de 30 de diciembre. [Ref. BOE-A-2015-950](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-950).</small>

- <small>Se modifica el apartado 2 por el art. 1.2 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

- <small>Se renumera por el art. 1.3 de la Ley 12/2010, de 29 de diciembre. [Ref. BOE-A-2011-3639](https://www.boe.es/buscar/doc.php?id=BOE-A-2011-3639).</small>

- <small>Su anterior numeración era art. 110-3.</small>

- <small>Se modifica por el art. 1.2 de la Ley 8/2007, de 29 de diciembre. [Ref. BOE-A-2008-3309](https://www.boe.es/buscar/doc.php?id=BOE-A-2008-3309).</small>

- <small>Esta modificación es también aplicable al periodo impositivo correspondiente al ejercicio 2007, según establece el art.1.3 de la citada ley.</small>

- <small>Se añade por el art. 2 de la Ley 13/2005, de 30 de diciembre. [Ref. BOA-d-2005-90009](https://www.boe.es/buscar/doc.php?id=BOA-d-2005-90009).</small>

### Artículo 110-16

###### Artículo 110-16. Deducción de la cuota íntegra autonómica por nacimiento o adopción del primer y/o segundo hijo.

1\. El nacimiento o adopción del primer y/o segundo hijo de los contribuyentes residentes en los municipios de la Comunidad Autónoma de Aragón señalados en el apartado 2 otorgará el derecho a una deducción sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, en los siguientes términos:

a) La deducción será de 100 euros por el nacimiento o adopción del primer hijo y de 150 euros por el segundo, aplicándose únicamente en el período impositivo en que dicho nacimiento o adopción se produzca.

No obstante, esta deducción será de 200 y 300 euros, respectivamente, cuando la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro no sea superior a 35.000 euros en declaración conjunta y 23.000 euros en declaración individual.

b) La deducción corresponderá al contribuyente con quien convivan los hijos que den derecho a la deducción.

Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

2\. La deducción solo podrá aplicarse por aquellos contribuyentes que hayan residido en el año del nacimiento y en el anterior en municipios aragoneses cuya población de derecho sea inferior a 10.000 habitantes.

3\. Esta deducción será incompatible con la deducción del artículo 110-3, cuando se trate del mismo hijo.

- <small>Se modifica el apartado 3 por el art. 1.9 de la Ley 14/2014, de 30 de diciembre. [Ref. BOE-A-2015-950](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-950).</small>

- <small>Se añade por el art. 1.13 de la Ley 2/2014, de 23 de enero. [Ref. BOE-A-2014-1510](https://www.boe.es/buscar/doc.php?id=BOE-A-2014-1510).</small>

### Artículo 160-2 (solo los apartados que tocan estos dos artículos)

###### Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

3\. Deducción de la cuota íntegra autonómica para las adopciones internacionales.

La deducción prevista en el artículo 110-4 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

## 1. Interfaz congelada que se prueba

| *Scope* | Entrada | Tipo | Uso en el cálculo |
| :--- | :--- | :--- | :--- |
| `AragonInternationalAdoptionDeduction` | `adopted_children` | `list of AragonBirthOrAdoptionChild` | art. 110-4.1: un sumando por hijo; art. 110-4.3: divisor `taxpayers_sharing_deduction` de cada hijo |
| | `differentiated_taxation_regime` | `boolean` | art. 160-2.3: +20 % sobre los 600 del art. 110-4.1 |
| | salida `international_adoption_deduction` | `money` | suma de los sumandos |
| `AragonFirstAndSecondChildRuralDeduction` | `born_or_adopted_children` | `list of AragonBirthOrAdoptionChild` | art. 110-16.1.a): `birth_ordinal` 1 → 100/200, 2 → 150/300; art. 110-16.1.b): divisor por hijo |
| | `resided_in_small_municipality` | `boolean` | art. 110-16.2: condición de derecho |
| | `general_tax_base`, `savings_tax_base` | `money` | art. 110-16.1.a), párrafo segundo: la suma decide 100/150 o 200/300 |
| | `filing_mode` | `Fiscal_types.FilingMode` | elige el umbral: 23.000 individual, 35.000 conjunta |
| | salida `first_and_second_child_rural_deduction` | `money` | suma de los sumandos |

`AragonBirthOrAdoptionChild` solo lleva dos campos, `birth_ordinal` y `taxpayers_sharing_deduction`;
ni el art. 110-4 ni el art. 110-16 aportan otro dato al cálculo (la resolución judicial constitutiva
del art. 110-4.1, párrafo segundo, y la residencia del art. 110-16.2 entran como hechos del llamador).

## 2. Reglas de traducción aplicadas (ADR 003 y convenciones del fragmento)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «600 euros por cada hijo adoptado» (art. 110-4.1) | un sumando de 600,00 por cada elemento de la lista | lectura literal |
| «se incrementará un 20 por 100» (art. 160-2.3) | 600 × 1,20 = 720, calculado en `decimal` | lectura literal + ADR 003 §3.c.1 |
| «no sea superior a 35.000 euros (…) y 23.000 euros» (art. 110-16.1.a) | `suma <= umbral`: el valor exacto **cumple** | ADR 003 §1.1, fila «no supere U» |
| «por partes iguales» (arts. 110-4.3 y 110-16.1.b) | cada sumando se divide en `decimal` por su propio divisor | lectura literal |
| deducción en cuota | suelo en `$0` en el total y en cada sumando | ADR 003 §4.1 |
| divisor `taxpayers_sharing_deduction` = 0 o negativo | divistor protegido a 1 (`Integer.max of (n, 1)`) | convención del fragmento (`zero_divisor` del ticket) |
| prorrateo con fracción de céntimo | la cadena entera se arrastra en `decimal` y se convierte a `money` **una sola vez**, al final | ADR 003 §3.d.1 y `AGENTS.md` §5.4 |
| art. 110-16.3 (incompatibilidad con el art. 110-3) | fuera de los *scopes*: el llamador entrega `$0` en la que no aplique | ADR 004 §2 |

### 2.1 Cómo se compone cada salida

**Adopción internacional (art. 110-4 + art. 160-2.3).** El importe por hijo es 600,00 en el régimen
general y 720,00 con el régimen de fiscalidad diferenciada. El art. 110-4 **no distingue por orden de
nacimiento**: dice «por cada hijo adoptado» a secas, así que `birth_ordinal` no interviene en esta
salida (un tercer hijo adoptado en el ámbito internacional sigue aportando 600,00 aquí; el art. 160-2.1
solo incrementa el art. 110-2, que es otra deducción). Cada hijo aporta su importe dividido por sus
propios `taxpayers_sharing_deduction`; el total es la suma de los sumandos.

**Primer y segundo hijo (art. 110-16).** Tres condiciones encadenadas:

1. **Art. 110-16.2 — condición de derecho:** si el contribuyente no residió en el año del nacimiento y
   en el anterior en un municipio aragonés de población de derecho inferior a 10.000 habitantes, la
   deducción es `$0.00` aunque haya hijos y la renta cumpla. Es un hecho del llamador: el umbral de
   10.000 habitantes **no** es un `input` del *scope*, así que no se puede tantear al habitante desde
   este fichero (§6).
2. **Art. 110-16.1.a) — importe por hijo, que depende del orden y de la renta:** 100,00 por el primer
   hijo y 150,00 por el segundo; 200,00 y 300,00 cuando la suma de las bases imponibles general y del
   ahorro **no sea superior** a 23.000 euros en declaración individual o 35.000 euros en conjunta. El
   umbral lo elige la modalidad de declaración, no el importe. Los órdenes tercero y sucesivos no
   figuran en el art. 110-16 (son el art. 110-2), así que no aportan sumando aquí.
3. **Art. 110-16.1.b) — prorrateo por partes iguales** entre los contribuyentes con quienes convive
   cada hijo, con el divisor de ese hijo.

## 3. Cuentas a mano — art. 110-4 (adopción internacional)

### 3.1 Importe por hijo adoptado

| Régimen | Importe por hijo | Cadena exacta |
| :--- | ---: | :--- |
| General | $600.00 | 600 (art. 110-4.1) |
| Fiscalidad diferenciada | $720.00 | 600 × 1,20 (art. 160-2.3) |

### 3.2 Total por declaración

| Hijos adoptados | Divisores `n` | Régimen | Cadena exacta | Esperado |
| --- | :--- | :--- | :--- | ---: |
| 0 | — | cualquiera | sin sumandos | $0.00 |
| 1 | 1 | general | 600,00 ÷ 1 | $600.00 |
| 1 | 1 | diferenciada | 720,00 ÷ 1 | $720.00 |
| 2 | 1, 1 | general | 600,00 × 2 | $1,200.00 |
| 3 | 1, 1, 1 | diferenciada | 720,00 × 3 | $2,160.00 |
| 4 | 1, 1, 1, 1 | diferenciada | 720,00 × 4 | $2,880.00 |
| 1 | 2 | general | 600,00 ÷ 2 | $300.00 |
| 1 | 3 | diferenciada | 720,00 ÷ 3 | $240.00 |
| 1 | 4 | diferenciada | 720,00 ÷ 4 | $180.00 |
| 1 | 7 | general | 600,00 ÷ 7 = 85,714285… | $85.71 |
| 2 | 2 y 1 | diferenciada | 720,00 ÷ 2 + 720,00 ÷ 1 = 360,00 + 720,00 | $1,080.00 |
| 2 | 7 y 7 | general | 1.200,00 ÷ 7 = 171,428571… | $171.43 |
| 1 (tercer hijo adoptado) | 1 | general | 600,00 ÷ 1 (el art. 110-4 no mira el orden) | $600.00 |

La fila de dos hijos con divisor 7 es el discriminador de redondeo de este *scope*: 600,00 ÷ 7 =
85,714285… por hijo; sumar los cocientes exactos y redondear una vez da 171,428571… → **$171.43**,
mientras que redondear cada hijo (85,71) y sumar da 171,42 (ADR 003 §3.d.1 prohíbe lo segundo). Queda
anotada como duda de redondeo en el cierre JSON, porque la nota del fragmento («la suma se hace en
`money`») admitiría la otra lectura; manda ADR 003 §3.d.

## 4. Cuentas a mano — art. 110-16 (primer y segundo hijo)

### 4.1 Importe por hijo antes de repartir

| `birth_ordinal` | Suma de bases ≤ umbral | Suma de bases > umbral |
| ---: | ---: | ---: |
| 1 | $200.00 (art. 110-16.1.a), párrafo segundo) | $100.00 (art. 110-16.1.a), párrafo primero) |
| 2 | $300.00 (art. 110-16.1.a), párrafo segundo) | $150.00 (art. 110-16.1.a), párrafo primero) |
| 3 o más | $0.00 — es el art. 110-2, no este precepto | $0.00 |

### 4.2 Umbrales de renta (art. 110-16.1.a, párrafo segundo)

| Modalidad | Base general | Base del ahorro | Suma | Umbral | ¿Cumple? | Primer hijo | Segundo hijo |
| :--- | ---: | ---: | ---: | ---: | :--- | ---: | ---: |
| Individual | 20.000,00 | 2.999,99 | 22.999,99 | 23.000,00 | sí (u − 0,01) | $200.00 | $300.00 |
| Individual | 20.000,00 | 3.000,00 | 23.000,00 | 23.000,00 | sí (u) | $200.00 | $300.00 |
| Individual | 20.000,00 | 3.000,01 | 23.000,01 | 23.000,00 | no (u + 0,01) | $100.00 | $150.00 |
| Conjunta | 30.000,00 | 4.999,99 | 34.999,99 | 35.000,00 | sí (u − 0,01) | $200.00 | $300.00 |
| Conjunta | 30.000,00 | 5.000,00 | 35.000,00 | 35.000,00 | sí (u) | $200.00 | $300.00 |
| Conjunta | 30.000,00 | 5.000,01 | 35.000,01 | 35.000,00 | no (u + 0,01) | $100.00 | $150.00 |
| Individual | 30.000,00 | 0,00 | 30.000,00 | 23.000,00 | no | $100.00 | $150.00 |
| Conjunta | 30.000,00 | 0,00 | 30.000,00 | 35.000,00 | sí | $200.00 | $300.00 |
| Individual | 0,00 | 23.000,00 | 23.000,00 | 23.000,00 | sí (todo en la base del ahorro) | $200.00 | $300.00 |
| Individual | 0,00 | 23.000,01 | 23.000,01 | 23.000,00 | no | $100.00 | $150.00 |
| Individual | 30.000,00 | 0,00 | 30.000,00 | 35.000,00 | no (el umbral de la conjunta no se aplica) | $100.00 | $150.00 |
| Conjunta | 20.000,00 | 5.000,00 | 25.000,00 | 35.000,00 | sí (el umbral de la individual no se aplica) | $200.00 | $300.00 |

Las dos últimas filas son las que prueban que el umbral lo elige la **modalidad**: 30.000,00 incumple
en individual (23.000) y cumpliría en conjunta (35.000); 25.000,00 cumple en conjunta y no en
individual.

### 4.3 Reparto entre contribuyentes (art. 110-16.1.b)

| Hijos | Divisores `n` | Suma de bases | Total exacto | Esperado |
| :--- | :--- | :--- | :--- | ---: |
| 1.º | 2 | cumple | 200,00 ÷ 2 = 100,00 | $100.00 |
| 1.º y 2.º | 2 y 2 | cumple | 200,00 ÷ 2 + 300,00 ÷ 2 = 100,00 + 150,00 | $250.00 |
| 1.º | 3 | cumple | 200,00 ÷ 3 = 66,666667… | $66.67 |
| 1.º y 2.º | 3 y 3 | cumple | 500,00 ÷ 3 = 166,666667… | $166.67 |
| 1.º y 2.º | 7 y 7 | cumple | 500,00 ÷ 7 = 71,428571… | $71.43 |
| 1.º y 2.º | 1 y 2 | no cumple | 100,00 ÷ 1 + 150,00 ÷ 2 = 100,00 + 75,00 | $175.00 |

En las filas 4 y 5 las dos lecturas del redondeo coinciden (66,67 + 100,00 = 166,67 y 28,57 + 42,86 =
71,43), así que el reparto del art. 110-16 no arrastra la ambigüedad del discriminador del §3.2.

## 5. Fronteras y clases de entrada cubiertas

| Frontera del ticket | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| $23,000.00 (art. 110-16.1.a, individual) | 22.999,99 → cumple (200,00 / 100,00…) | 23.000,00 → **cumple** (200,00) | 23.000,01 → no cumple (100,00) |
| $35,000.00 (art. 110-16.1.a, conjunta) | 34.999,99 → cumple (200,00) | 35.000,00 → **cumple** (200,00) | 35.000,01 → no cumple (100,00) |
| 0 hijos (art. 110-4.1) | — | lista vacía → $0.00 | — |
| 0 hijos (art. 110-16.1.a) | — | lista vacía → $0.00 | — |
| orden de nacimiento (art. 110-16.1.a) | `birth_ordinal` 0 → $0.00 | 1 → 100,00 / 200,00 | 2 → 150,00 / 300,00; 3 → $0.00 |
| $0.00 en las bases (art. 110-16.1.a) | $0.00 → cumple | $0.01 → cumple | — |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` (declarada) | `general_tax_base = -$500.00` y `-$2,000.00`, y `savings_tax_base = -$500.00`: la suma baja, el umbral se cumple igual y el importe es el del párrafo segundo (200,00) |
| `empty_and_singleton_list` (declarada) | lista vacía en los dos *scopes* ($0.00) y lista de un solo hijo en los dos ($600.00 / $200.00) |
| `zero_divisor` (declarada) | `taxpayers_sharing_deduction = 0` en los dos *scopes*: el divisor se protege a 1 y el importe es el íntegro ($600.00, $720.00 en la adopción; $200.00, $300.00 en el art. 110-16) |
| `boundary_dates` (no declarada) | no aplica: el contrato congelado no tiene ninguna entrada de fecha; la resolución judicial constitutiva (art. 110-4.1) y la residencia de los dos años (art. 110-16.2) entran como hechos del llamador |

## 6. Qué **no** se puede probar con esta interfaz (y por qué)

1. **La escala autonómica y la columna «cuota íntegra» del cuadro del BOE.** El ticket W2-AR-03 no
   modela ninguna escala: la `catala-metadata` congelada declara dos *scopes* de deducción, sin
   entradas de base liquidable ni tramos. La escala aragonesa es el ticket de `Aragon_scale` y allí se
   prueban sus límites con el ADR 003 §1.2; aquí no hay ningún tramo que frontera.
2. **El umbral de 10.000 habitantes del art. 110-16.2.** La relación de municipios no está en
   `sources/` y el contrato lo resuelve con `resided_in_small_municipality: boolean`, así que se prueba
   la condición de derecho (verdadero → deducción, falso → $0.00), no el número de habitantes.
3. **La residencia en el año del nacimiento y en el anterior** (art. 110-16.2) llega agregada en ese
   mismo booleano: no hay dos ejercicios en el contrato.
4. **La incompatibilidad del art. 110-16.3 con el art. 110-3** y la **compatibilidad del art. 110-4.2**
   con los arts. 110-2, 110-3 y 110-16 no viven en ningún *scope* (ADR 004 §2): el llamador entrega
   `$0` en la deducción que no aplique. Este fichero prueba que cada salida publica su importe íntegro
   sin anularse con la otra.
5. **El prorrateo con más de dos contribuyentes** no está limitado por el texto («más de un
   contribuyente»), por eso se prueban divisores 2, 3, 4 y 7 sin acotar a dos.

## 7. Casos

Los literales de la estructura se escriben cualificados con el módulo, como el resto de ficheros de
prueba del repositorio: `Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild` con
sus dos campos (`birth_ordinal`, `taxpayers_sharing_deduction`).

### 7.1 Art. 110-4 — lista vacía y un solo hijo

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Empty_General_0_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Empty_General_0_00:
  # empty_and_singleton_list: «600 euros por cada hijo adoptado». Sin hijos adoptados no hay sumando:
  # 0 × 600,00 = 0,00.
  definition result.adopted_children equals []
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Empty_Differentiated_0_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Empty_Differentiated_0_00:
  # La lista vacía anula también el incremento del art. 160-2.3: 0 × 720,00 = 0,00.
  definition result.adopted_children equals []
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Single_600_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Single_600_00:
  # empty_and_singleton_list: un hijo adoptado, convivencia con un solo contribuyente.
  # Art. 110-4.1: 600,00 ÷ 1 = 600,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Single_Differentiated_720_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Single_Differentiated_720_00:
  # Art. 160-2.3: 600,00 × 1,20 = 720,00, incremento del 20 por 100 sobre el importe del art. 110-4.1
  # (no 600,00 + 20,00).
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $720.00
```

### 7.2 Art. 110-4 — «por cada hijo adoptado»

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Two_1200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Two_1200_00:
  # Dos hijos adoptados, cada uno con un solo contribuyente: 600,00 × 2 = 1.200,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Three_Differentiated_2160_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Three_Differentiated_2160_00:
  # Tres hijos adoptados con el régimen de fiscalidad diferenciada: 720,00 × 3 = 2.160,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $2,160.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Four_Differentiated_2880_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Four_Differentiated_2880_00:
  # Cuatro hijos adoptados en el mismo período: 720,00 × 4 = 2.880,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 4 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $2,880.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Third_Child_Still_600_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Third_Child_Still_600_00:
  # El art. 110-4.1 dice «por cada hijo adoptado», sin mirar el orden de nacimiento: un tercer hijo
  # adoptado en el ámbito internacional aporta 600,00 aquí. El art. 160-2.1 incrementa el art. 110-2,
  # que es otro precepto; el 160-2.3 es el único que toca el art. 110-4 y solo con el régimen
  # diferenciado.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $600.00
```

### 7.3 Art. 110-4.3 — prorrateo por partes iguales

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Two_300_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Two_300_00:
  # Art. 110-4.3: convivencia con dos contribuyentes. 600,00 ÷ 2 = 300,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 2 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Three_Differentiated_240_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Three_Differentiated_240_00:
  # 720,00 ÷ 3 = 240,00. El texto no limita el reparto a dos contribuyentes.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 3 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Four_Differentiated_180_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Four_Differentiated_180_00:
  # 720,00 ÷ 4 = 180,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 4 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $180.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Seven_85_71:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Sharing_Seven_85_71:
  # 600,00 ÷ 7 = 85,7142857… → 85,71 (redondeo al céntimo más próximo en una sola conversión).
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 7 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Two_Mixed_Sharing_1080_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Two_Mixed_Sharing_1080_00:
  # Cada hijo lleva su propio divisor: 720,00 ÷ 2 + 720,00 ÷ 1 = 360,00 + 720,00 = 1.080,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 2 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $1,080.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Two_Shared_Seven_171_43:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Two_Shared_Seven_171_43:
  # Discriminador de redondeo (ADR 003 §3.d.1): 600,00 ÷ 7 + 600,00 ÷ 7 = 1.200,00 ÷ 7 =
  # 171,428571… → 171,43. Redondear cada hijo (85,71) y sumar daría 171,42.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 7 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 7 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $171.43
```

### 7.4 `zero_divisor` — divisor a 0 en el art. 110-4

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Zero_Divisor_600_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Zero_Divisor_600_00:
  # zero_divisor: el art. 110-4.3 presupone «más de un contribuyente», así que 0 está fuera de
  # dominio; el divisor se protege a 1 (Integer.max of (n, 1)) y el importe es el íntegro: 600,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 0 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_Zero_Divisor_Differentiated_720_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_Zero_Divisor_Differentiated_720_00:
  # El mismo suelo del divisor con el incremento del art. 160-2.3: 720,00 ÷ 1 = 720,00.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 0 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.international_adoption_deduction = $720.00
```

### 7.5 Art. 110-16 — frontera inferior del umbral individual ($23,000.00)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Individual_22999_99_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Individual_22999_99_200_00:
  # u − 0,01 del umbral individual: 20.000,00 + 2.999,99 = 22.999,99 ≤ 23.000,00 → cumple.
  # Art. 110-16.1.a), párrafo segundo: 200,00 por el primer hijo.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $2,999.99
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Individual_23000_00_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Individual_23000_00_200_00:
  # u: 20.000,00 + 3.000,00 = 23.000,00 «no sea superior a 23.000 euros» → cumple (ADR 003 §1.1).
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Individual_23000_01_100_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Individual_23000_01_100_00:
  # u + 0,01: 20.000,00 + 3.000,01 = 23.000,01 > 23.000,00 → no cumple. Vuelve el párrafo primero:
  # 100,00 por el primer hijo.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $3,000.01
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```

### 7.6 Art. 110-16 — frontera del umbral conjunto ($35,000.00)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Joint_34999_99_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Joint_34999_99_200_00:
  # u − 0,01 del umbral conjunto: 30.000,00 + 4.999,99 = 34.999,99 ≤ 35.000,00 → cumple: 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $4,999.99
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Joint_35000_00_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Joint_35000_00_200_00:
  # u del umbral conjunto: 30.000,00 + 5.000,00 = 35.000,00 → cumple: 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Joint_35000_01_100_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Joint_35000_01_100_00:
  # u + 0,01: 30.000,00 + 5.000,01 = 35.000,01 > 35.000,00 → no cumple: 100,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $100.00
```

### 7.7 Art. 110-16 — el umbral lo elige la modalidad, no la suma

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Same_Sum_Individual_250_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Same_Sum_Individual_250_00:
  # Suma 30.000,00 en individual: supera los 23.000,00 → 100,00 + 150,00 = 250,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Same_Sum_Joint_500_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Same_Sum_Joint_500_00:
  # La misma suma de 30.000,00 en conjunta: no supera los 35.000,00 → 200,00 + 300,00 = 500,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Joint_25000_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Joint_25000_200_00:
  # 20.000,00 + 5.000,00 = 25.000,00 en conjunta: cumple el umbral de 35.000,00 (no el de 23.000,00
  # de la individual): 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Individual_25000_100_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Individual_25000_100_00:
  # 25.000,00 en individual: supera los 23.000,00 → 100,00. Es el par del caso anterior: la misma
  # suma cambia de resultado con la modalidad.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sum_Only_Savings_At_Threshold_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sum_Only_Savings_At_Threshold_200_00:
  # La suma incluye la base del ahorro: 0,00 + 23.000,00 = 23.000,00 → cumple, 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $23,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sum_Only_Savings_Over_Threshold_100_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sum_Only_Savings_Over_Threshold_100_00:
  # 0,00 + 23.000,01 = 23.000,01 > 23.000,00 → 100,00. Si el módulo mirara solo la base general
  # (0,00), daría 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $23,000.01
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Zero_Bases_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Zero_Bases_200_00:
  # Bases a $0,00: la suma 0,00 no es superior a 23.000,00 → cumple, 200,00 por el primer hijo.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Two_Bases_Zero_Point_Zero_One_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Two_Bases_Zero_Point_Zero_One_200_00:
  # Suelo del umbral en $0,01: 0,00 + 0,01 = 0,01 ≤ 23.000,00 → cumple, 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

### 7.8 Art. 110-16.1.a) — el orden de nacimiento fija el importe

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Second_Only_300_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Second_Only_300_00:
  # El ordinal es absoluto: el segundo hijo aporta 300,00 aunque el primero no esté en la lista
  # (no nació en el período impositivo). Si el módulo contara posiciones en la lista, daría 200,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Second_Only_Over_Threshold_150_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Second_Only_Over_Threshold_150_00:
  # 25.000,00 en individual → párrafo primero: 150,00 por el segundo hijo.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $150.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Third_Ordinal_0_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Third_Ordinal_0_00:
  # El art. 110-16 solo alcanza al primer y al segundo hijo; el tercero es el art. 110-2 (art. 160-2.1
  # lo incrementa). Aquí no aporta sumando: 0,00 aunque la renta cumpla y haya residencia.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Ordinals_One_Two_Three_500_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Ordinals_One_Two_Three_500_00:
  # Los tres hijos en la lista, con la renta bajo el umbral conjunto: 200,00 (primero) + 300,00
  # (segundo) + 0,00 (tercero, que no es de este precepto) = 500,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 3 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $10,000.00
  definition result.filing_mode equals Joint
  assertion result.first_and_second_child_rural_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Ordinal_Zero_0_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Ordinal_Zero_0_00:
  # Entrada fuera de dominio: el texto numera a partir del primer hijo, así que un ordinal 0 no es
  # ni el primero ni el segundo y no aporta sumando: 0,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 0 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```

### 7.9 Art. 110-16.1.b) — prorrateo por partes iguales

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Two_100_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Two_100_00:
  # 200,00 ÷ 2 = 100,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 2 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Two_Two_250_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Two_Two_250_00:
  # Cada hijo con su divisor: 200,00 ÷ 2 + 300,00 ÷ 2 = 100,00 + 150,00 = 250,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 2 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 2 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Mixed_Sizes_350_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Mixed_Sizes_350_00:
  # Divisores distintos por hijo: 200,00 ÷ 1 + 300,00 ÷ 2 = 200,00 + 150,00 = 350,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 2 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $350.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Three_66_67:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Three_66_67:
  # 200,00 ÷ 3 = 66,6666667… → 66,67.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 3 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Three_Three_166_67:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Three_Three_166_67:
  # 200,00 ÷ 3 + 300,00 ÷ 3 = 500,00 ÷ 3 = 166,6666667… → 166,67. Las dos lecturas del redondeo
  # coinciden aquí (66,67 + 100,00 = 166,67).
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 3 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 3 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Seven_Seven_71_43:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Seven_Seven_71_43:
  # 200,00 ÷ 7 + 300,00 ÷ 7 = 500,00 ÷ 7 = 71,4285714… → 71,43 (28,57 + 42,86 = 71,43: las dos
  # lecturas coinciden).
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 7 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 7 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $71.43
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Over_Threshold_175_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Sharing_Over_Threshold_175_00:
  # Con la renta por encima del umbral individual: 100,00 ÷ 1 + 150,00 ÷ 2 = 100,00 + 75,00 = 175,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 2 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $175.00
```

### 7.10 `zero_divisor` en el art. 110-16

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Zero_Divisor_First_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Zero_Divisor_First_200_00:
  # zero_divisor: el art. 110-16.1.b) presupone «más de un contribuyente»; con 0 el divisor se
  # protege a 1 y el primer hijo aporta sus 200,00 íntegros.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 0 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Zero_Divisor_Second_300_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Zero_Divisor_Second_300_00:
  # El mismo suelo con el segundo hijo: 300,00 ÷ 1 = 300,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 0 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $300.00
```

### 7.11 `negative_money` — bases negativas (art. 110-16.1.a, párrafo segundo)

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Negative_General_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Negative_General_200_00:
  # negative_money: base general −500,00 y base del ahorro 0,00 → suma −500,00, que no es superior a
  # 23.000,00 → cumple, 200,00. El suelo en $0 del ADR 003 §4.1 es de la deducción, no de la base.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals -$500.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Negative_General_Offsets_Savings_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Negative_General_Offsets_Savings_200_00:
  # −2.000,00 + 24.000,00 = 22.000,00 ≤ 23.000,00 → cumple, 200,00 aunque la base del ahorro sola
  # supere el umbral (24.000,00 > 23.000,00): lo que cuenta es la suma.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $24,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Negative_Savings_200_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Negative_Savings_200_00:
  # negative_money en la base del ahorro: 23.000,50 + (−0,50) = 23.000,00 → cumple por 0,00 exactos,
  # 200,00. Sin sumar la base negativa daría 100,00.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $23,000.50
  definition result.savings_tax_base equals -$0.50
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $200.00
```

### 7.12 Art. 110-16.2 — condición de residencia y lista vacía

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_Empty_List_0_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_Empty_List_0_00:
  # empty_and_singleton_list: sin hijos nacidos o adoptados en el período no hay sumando, aunque la
  # residencia y la renta cumplan: 0,00.
  definition result.born_or_adopted_children equals []
  definition result.resided_in_small_municipality equals true
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_No_Small_Municipality_0_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_No_Small_Municipality_0_00:
  # Art. 110-16.2: sin residencia en el año del nacimiento y en el anterior en un municipio de menos
  # de 10.000 habitantes, la deducción no se aplica: 0,00 aunque haya dos hijos y la renta cumpla.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 };
       Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 2 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals false
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Rural_No_Small_Municipality_Over_Threshold_0_00:
  output result scope Aragon_adoption_and_first_child_deductions.AragonFirstAndSecondChildRuralDeduction
scope Test_Oracle_Aragon_W2AR03_Rural_No_Small_Municipality_Over_Threshold_0_00:
  # La condición del art. 110-16.2 se aplica antes que la escala de importes del art. 110-16.1.a):
  # sin residencia tampoco se cobran los 100,00 del párrafo primero.
  definition result.born_or_adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.resided_in_small_municipality equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Individual
  assertion result.first_and_second_child_rural_deduction = $0.00
```

### 7.13 Compatibilidad del art. 110-4.2 — las dos salidas no se anulan

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR03_Intl_And_Rural_Both_Published:
  output result scope Aragon_adoption_and_first_child_deductions.AragonInternationalAdoptionDeduction
scope Test_Oracle_Aragon_W2AR03_Intl_And_Rural_Both_Published:
  # Art. 110-4.2: la deducción por adopción internacional es compatible con la del art. 110-16. El
  # *scope* publica su importe íntegro (600,00) sin descontar nada: la incompatibilidad del
  # art. 110-16.3 con el art. 110-3, y esta compatibilidad, las resuelve el llamador.
  definition result.adopted_children equals
      [Aragon_adoption_and_first_child_deductions.AragonBirthOrAdoptionChild { -- birth_ordinal: 1 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.international_adoption_deduction = $600.00
```
