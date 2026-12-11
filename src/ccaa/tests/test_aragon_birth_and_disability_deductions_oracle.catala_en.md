> Using Aragon_birth_and_disability_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-AR-02 Deducciones por nacimiento o adopción del tercer hijo y por discapacidad de los hijos

Oracle ciego del ticket `W2-AR-02` (arts. 110-2 y 110-3 del texto refundido de las Cortes de Aragón,
Decreto Legislativo 1/2005, y arts. 160-1 y 160-2 de la misma norma). Los valores esperados de este
fichero están deducidos **a mano** del texto fijado, con la aritmética escrita junto a cada caso, y no
proceden de ninguna ejecución del módulo (`AGENTS.md` §5.2). Texto fijado:
`sources/ccaa/2026/aragon/BOA-d-2005-90006.md` (BOA-d-2005-90006, commit
`b1bac943f0e5c237717b8bf1bf0cedca6b958352`), artículos 110-2, 110-3 y 160-2.1 y 160-2.2, más los
arts. 57 y 58 LIRPF de `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md` (BOE-A-2006-20764). La
interfaz que se prueba es la `catala-metadata` congelada en `docs/wave2_backlog/aragon.json`, con
huella `4688210cb5ee9aea6d93a6c11ff0684f7bbce2ca824e4f55be909fac882f2314`.

## 1. El texto que fija las cuantías

### Artículo 110-2. Deducciones de la cuota íntegra autonómica del impuesto por nacimiento o adopción del tercer hijo o sucesivos.

El nacimiento o adopción del tercer hijo o sucesivos otorgará el derecho a una deducción sobre la cuota íntegra autonómica del Impuesto sobre la Renta de las Personas Físicas, en los siguientes términos:

a) La deducción será de 500 euros por cada nacimiento o adopción del tercer o sucesivos hijos, aplicándose únicamente en el período impositivo en que dicho nacimiento o adopción se produzca.

b) No obstante, esta deducción será de 600 euros cuando la cantidad resultante de la suma de la base imponible general y la base imponible del ahorro, menos el mínimo del contribuyente y el mínimo por descendientes, no sea superior a 35.000 euros en declaración conjunta y 21.000 euros en declaración individual.

c) La deducción corresponderá al contribuyente con quien convivan los hijos que den derecho a la deducción.

Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

### Artículo 110-3. Deducción de la cuota íntegra autonómica del impuesto en atención al grado de discapacidad de alguno de los hijos.

El nacimiento o adopción de un hijo con un grado de discapacidad igual o superior al 33 por 100 otorgará el derecho a una deducción de 200 euros, compatible con la prevista en el artículo anterior.

El grado de discapacidad deberá estar referido a la fecha de devengo del impuesto y reconocido mediante resolución expedida por el órgano competente en materia de servicios sociales.

Cuando los hijos que den derecho a la deducción convivan con más de un contribuyente, el importe de la deducción se prorrateará por partes iguales.

### Artículo 160-2. Beneficios fiscales en el Impuesto sobre la Renta de las Personas Físicas.

1\. Deducción de la cuota íntegra autonómica del impuesto por nacimiento o adopción del tercer hijo o sucesivos.

La deducción prevista en el artículo 110-2 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

2\. Deducción de la cuota íntegra autonómica del impuesto en atención al grado de discapacidad de alguno de los hijos.

La deducción prevista en el artículo 110-3 de este texto refundido se incrementará un 20 por 100 cuando resulte aplicable el régimen de fiscalidad diferenciada.

### Artículo 57. Mínimo del contribuyente.

1\. El mínimo del contribuyente será, con carácter general, de 5.550 euros anuales.

### Artículo 58. Mínimo por descendientes.

1\. El mínimo por descendientes será, por cada uno de ellos menor de veinticinco años o con discapacidad cualquiera que sea su edad, siempre que conviva con el contribuyente y no tenga rentas anuales, excluidas las exentas, superiores a 8.000 euros, de:

2.400 euros anuales por el primero.

2.700 euros anuales por el segundo.

4.000 euros anuales por el tercero.

4.500 euros anuales por el cuarto y siguientes.

A diferencia de otras deducciones autonómicas ya cerradas (por ejemplo la de Galicia), estos dos
artículos **no tienen escala**: ni el art. 110-2 ni el art. 110-3 traen tramos, tipos ni columna
«cuota íntegra» que contrastar. Sus cuantías son importes fijos con un único umbral de renta, así que
la comprobación de la columna «cuota íntegra» del cuadro del BOE (ADR 003 §1.2) **no se aplica** a
este ticket y en su lugar se comprueban los tres puntos de cada umbral y el cierre exacto de cada
importe (500 / 600 / 720 / 200 / 240 euros).

## 2. Reglas de traducción aplicadas (ADR 003, ADR 006 y convenciones del fragmento)

| Fórmula del BOE | Operador | Fuente |
| :--- | :--- | :--- |
| «500 euros por cada nacimiento o adopción» (art. 110-2.a) | cuantía fija por elemento de la lista | lectura literal |
| «no sea superior a … 35.000 … y 21.000 euros» (art. 110-2.b) | `net <= 35,000.00` en conjunta, `net <= 21,000.00` en individual | ADR 003 §1.1, fila «no supere U»: **el valor exacto queda dentro** |
| «la suma de la base imponible general y la base imponible del ahorro, menos el mínimo del contribuyente y el mínimo por descendientes» | `net = general + ahorro − minimo_contribuyente − minimo_descendientes` | lectura literal con las casillas [0511] y [0513] del Manual |
| «se incrementará un 20 por 100» (art. 160-2.1 y 160-2.2) | `× 1,2` sobre la cuantía por hijo | lectura literal |
| «igual o superior al 33 por 100» (art. 110-3) | `Between33And65` y `AtLeast65` cumplen; `None` no | ADR 003 §1.1, fila «igual o superior a U» |
| «se prorrateará por partes iguales» (arts. 110-2.c y 110-3) | división por `taxpayers_sharing_deduction` | lectura literal, redondeo de `money` (§4 de `src/core/fiscal_types.catala_en.md`) |
| `taxpayers_sharing_deduction` = 0 (fuera de dominio) | divisor protegido a 1 (`Integer.max of …, 1`) | ADR 003 §3.e.2 y convención del fragmento (`zero_divisor_fields: []`) |
| toda deducción en cuota | suelo en `$0`, sumando a sumando | ADR 003 §4.1 |

Convenciones que fijan los esperados:

- **`net` (renta computable del 110-2.b) es una resta, no un tramo.** El umbral se compara con
  `general_tax_base + savings_tax_base − taxpayer_personal_allowance − descendants_allowance`, y el
  resultado puede ser negativo: el precepto solo pone un techo («no sea superior a»), de modo que una
  renta negativa **cumple** el límite y cobra los 600 euros.
- **El límite pertenece a la cuantía de 600.** «No sea superior a 21.000 euros» alcanza al valor
  exacto: `$21,000.00` cobra 600 y `$21,000.01` cae en la regla general de 500. Lo mismo con
  `$35,000.00` / `$35,000.01` en conjunta.
- **Cada modalidad tiene su umbral, y solo el suyo.** El art. 110-2.b) dice «35.000 euros en
  declaración conjunta y 21.000 euros en declaración individual»: en individual los 35.000 euros no
  existen y en conjunta la cuantía no baja a 500 hasta pasar de 35.000.
- **El 20 por 100 es un incremento, no un tramo.** Se aplica sobre la cuantía ya seleccionada por el
  límite de renta: 500 → 600 y 600 → 720 en el art. 110-2; 200 → 240 en el art. 110-3.
- **El art. 110-2 no se duplica por discapacidad.** La discapacidad de un hijo del art. 110-2 no
  altera su cuantía: el art. 110-3 es una deducción **distinta y acumulable** («compatible con la
  prevista en el artículo anterior»), que se calcula en su propio *scope*. Por eso el campo
  `disability_level` de `AragonBornOrAdoptedChild` no interviene en
  `AragonThirdOrLaterChildDeduction`, y el caso `Third_Discounted_Child_Does_Not_Double` lo deja
  fijado.
- **La cuantía es por hijo, porque el prorrateo es por hijo.** El art. 110-2.c) reparte «el importe de
  la deducción» de los hijos que convivan con más de un contribuyente; la lista trae un elemento por
  hijo y cada elemento lleva su propio `taxpayers_sharing_deduction` (`rounding_notes` del fragmento
  congelado, ADR 004 §8). Un hijo compartido por dos y otro por cuatro no llevan el mismo divisor.
- **Cadena de redondeo del fragmento congelado:** la cuantía por hijo se compone en `decimal` (importe
  base × 1,2 si procede) y se convierte a `money` **una sola vez**; el prorrateo se aplica al producto
  ya redondeado y la suma se hace en `money` (ADR 003 §3.d.1). Como los importes base son 500, 600 y
  200 euros, el producto siempre es exacto en céntimos, y el único redondeo con pérdida está en la
  división por el número de cotitulares: 500 ÷ 3 = 166,666… → **166,67** y 600 ÷ 7 = 85,714… → **85,71**
  (§4 de `src/core/fiscal_types.catala_en.md`: `money` redondea a céntimos alejándose de cero en cada
  operación). Consecuencia asumida por esa convención: dos hijos con 500 euros compartidos por tres
  contribuyentes dan 2 × 166,67 = **333,34**, un céntimo por encima de 1.000 ÷ 3 (caso
  `Third_Two_Children_Shared_By_Three`).
- **Los `internal` no son asertables.** `clerk typecheck` rechaza `result.income_limit_met` con
  «is not a declared output», así que el límite de renta del art. 110-2.b) se comprueba solo por el
  importe: 600 cuando se cumple y 500 cuando no, en los tres puntos de cada umbral. `deduction_per_child`
  tampoco se aserta: la spec congela el nombre, pero no si ya lleva el 20 por 100 ni si ya está
  prorrateado, de modo que una discrepancia ahí no sería un hallazgo legal.
  `deduction_per_child` **no** se aserta: la spec congela el nombre, pero no si ya lleva el 20 por 100
  ni si ya está prorrateado, así que una discrepancia ahí no sería un hallazgo legal sino una lectura
  distinta de un nombre interno.

## 3. Cuentas a mano — cuantía por hijo antes de prorratear

| Régimen (art. 160-2.1 y 160-2.2) | ¿`net` ≤ umbral? | Cuantía por hijo | Cadena exacta |
| :--- | :--- | ---: | :--- |
| General | sí | $600.00 | 600 (art. 110-2.b) |
| General | no | $500.00 | 500 (art. 110-2.a) |
| Fiscalidad diferenciada | sí | $720.00 | 600 × 1,20 (arts. 110-2.b y 160-2.1) |
| Fiscalidad diferenciada | no | $600.00 | 500 × 1,20 (arts. 110-2.a y 160-2.1) |
| Discapacidad, general | — | $200.00 | 200 (art. 110-3) |
| Discapacidad, fiscalidad diferenciada | — | $240.00 | 200 × 1,20 (arts. 110-3 y 160-2.2) |

Coincide con las `fixed_amounts` del fragmento congelado (`$500.00`, `$600.00`, `$720.00`, `$200.00`,
`$240.00`) y con el cuadro del Manual práctico de Renta 2025 para Aragón («500 y 600 euros en régimen
general y 600 y 720 en el régimen diferenciado», «Ambas cuantías son incompatibles entre sí»).

## 4. Fronteras del ticket

| Frontera | `u − 0,01` | `u` | `u + 0,01` |
| :--- | :--- | :--- | :--- |
| $21,000.00 (art. 110-2.b, individual) | 20.999,99 → cumple ($600.00) | 21.000,00 → cumple ($600.00) | 21.000,01 → no cumple ($500.00) |
| $35,000.00 (art. 110-2.b, conjunta) | 34.999,99 → cumple ($600.00) | 35.000,00 → cumple ($600.00) | 35.000,01 → no cumple ($500.00) |
| 33 % (art. 110-3) | no es un importe: la frontera se prueba en los valores del enumerado `DisabilityLevel` (`None` frente a `Between33And65`), y el 65 % no añade escalón (`Between33And65` y `AtLeast65` cobran los mismos 200 euros) | | |
| $0 / $0.01 | 0,00 → cumple ($600.00) | — | 0,01 → cumple ($600.00) |

| Clase de entrada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `general_tax_base = -$1,234.56` (caso `Third_Negative_General_Base`) y renta computable negativa por mínimos que exceden la base (caso `Third_Allowances_Exceed_Base`, 10.000,00 − 5.550,00 − 8.000,00 = −3.550,00) |
| `zero_divisor` | `-- taxpayers_sharing_deduction: 0` en los dos *scope* (casos `Third_Zero_Sharing_Taxpayers`, `Third_Zero_Sharing_Taxpayers_Limit_Exceeded` y `Disabled_Zero_Sharing_Taxpayers`): el divisor se blinda a 1 y la cuantía legal no se reduce |
| `empty_and_singleton_list` | lista vacía `[]` en `Third_Empty_List_Limit_Met`, `Third_Empty_List_Limit_Exceeded` y `Disabled_Empty_List`; lista de un solo elemento en `Third_Singleton_Zero_Base` y siguientes |

## 5. Lista de hijos: los dos extremos del recorrido

La deducción del art. 110-2 es «por cada nacimiento o adopción» de un hijo tercero o sucesivo, así
que con cero hijos la deducción no existe, y con uno solo se cobra una cuantía. La lista vacía se
prueba con el límite de renta cumplido y sin cumplir, para que el cero no dependa del umbral.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Empty_List_Limit_Met:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Empty_List_Limit_Met:
  # empty_and_singleton_list: ningún hijo tercero. net = 0,00 + 0,00 − 0,00 − 0,00 = 0,00 ≤
  # 21.000,00 (individual) → el límite se cumple, pero no hay hijo que lo cobre → $0.00.
  definition result.children_from_third_onward equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Empty_List_Limit_Exceeded:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Empty_List_Limit_Exceeded:
  # empty_and_singleton_list: net = 30.000,00 − 0,00 = 30.000,00 > 21.000,00 → 500 euros por hijo,
  # pero no hay hijos → $0.00.
  definition result.children_from_third_onward equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Singleton_Zero_Base:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Singleton_Zero_Base:
  # empty_and_singleton_list (un elemento) y frontera de $0: net = 0,00 ≤ 21.000,00 → 600 por el
  # tercer hijo, sin cotitulares que repartir → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Singleton_One_Cent_Base:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Singleton_One_Cent_Base:
  # Frontera de $0 en su segundo punto: net = 0,00 + 0,01 = 0,01 ≤ 21.000,00 → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.01
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

## 6. Art. 110-2.b) — frontera de 21.000 euros en declaración individual

Tres puntos del umbral con un solo hijo y sin mínimos que restar, de modo que `net` es exactamente la
base imponible general. El caso de `$21,000.00` es el que fija la frontera: «no sea superior» incluye
el valor exacto y se cobra la cuantía del apartado b), no la del a.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Individual_20999_99:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Individual_20999_99:
  # u − 0,01 del umbral de 21.000: net = 20.999,99 ≤ 21.000,00 → art. 110-2.b) → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,999.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Individual_21000_00:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Individual_21000_00:
  # u del umbral: «no sea superior a 21.000 euros en declaración individual» → 21.000,00 **sí** es
  # «no superior» → art. 110-2.b) → $600.00 (y no 500).
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Individual_21000_01:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Individual_21000_01:
  # u + 0,01: net = 21.000,01 es superior a 21.000 → no se aplica el apartado b) y rige la regla
  # general del apartado a) → $500.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Individual_At_Joint_Threshold:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Individual_At_Joint_Threshold:
  # Los 35.000 euros del art. 110-2.b) son del supuesto conjunta: en individual, con net =
  # 35.000,00, el límite aplicable sigue siendo 21.000 → $500.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```

## 7. Art. 110-2.b) — frontera de 35.000 euros en declaración conjunta, y composición de la resta

Los tres puntos del umbral conjunto y los casos que aíslan cada uno de los cuatro sumandos de la resta
del precepto («la suma de la base imponible general y la base imponible del ahorro, menos el mínimo del
contribuyente y el mínimo por descendientes»). Un módulo que ignorase el mínimo por descendientes, el
mínimo del contribuyente o la base del ahorro acertaría en los casos de base desnuda y fallaría en
estos.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Joint_34999_99:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Joint_34999_99:
  # u − 0,01 del umbral conjunto: net = 34.999,99 ≤ 35.000,00 → art. 110-2.b) → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Joint_35000_00:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Joint_35000_00:
  # u del umbral conjunto: «no sea superior a 35.000 euros en declaración conjunta» → el valor exacto
  # cumple → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Joint_35000_01:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Joint_35000_01:
  # u + 0,01: net = 35.000,01 es superior a 35.000 → regla general del apartado a) → $500.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Joint_21000_01:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Joint_21000_01:
  # En conjunta el techo es 35.000: net = 21.000,01 (que en individual daría 500) sigue cumpliendo
  # → $600.00. Prueba que la modalidad selecciona el umbral y no se mezclan.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Personal_Allowance_Reaches_Threshold:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Personal_Allowance_Reaches_Threshold:
  # Mínimo del contribuyente del art. 57.1 LIRPF restado: 26.550,00 − 5.550,00 = 21.000,00 ≤
  # 21.000,00 → $600.00. Sin restar el mínimo serían 26.550,00 > 21.000 y daría 500.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Personal_Allowance_Over_Threshold:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Personal_Allowance_Over_Threshold:
  # El céntimo que pasa el umbral después de restar el mínimo: 26.550,01 − 5.550,00 = 21.000,01 >
  # 21.000,00 → $500.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $26,550.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Descendants_Allowance_Reaches_Threshold:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Descendants_Allowance_Reaches_Threshold:
  # Mínimo del contribuyente (5.550,00) y mínimo por descendientes del art. 58.1 (4.000,00, tercer
  # hijo): 30.550,00 − 5.550,00 − 4.000,00 = 21.000,00 ≤ 21.000,00 → $600.00. Sin restar el mínimo
  # por descendientes serían 25.000,00 > 21.000 → 500.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $30,550.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Descendants_Allowance_Over_Threshold:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Descendants_Allowance_Over_Threshold:
  # 30.550,01 − 5.550,00 − 4.000,00 = 21.000,01 > 21.000,00 → $500.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $30,550.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $4,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Savings_Base_Counts:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Savings_Base_Counts:
  # La base del ahorro suma: 20.000,00 + 1.000,00 = 21.000,00 ≤ 21.000,00 → $600.00. Si se ignorase
  # la base del ahorro, 20.000,00 también cumpliría; el caso que discrimina es el siguiente.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Savings_Base_Over_Threshold:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Savings_Base_Over_Threshold:
  # 20.000,00 + 1.000,01 = 21.000,01 > 21.000,00 → $500.00. Ignorando la base del ahorro daría
  # 600, así que este caso aísla el sumando.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $1,000.01
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Discounted_Child_Does_Not_Double:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Discounted_Child_Does_Not_Double:
  # El art. 110-2 no duplica por discapacidad: la discapacidad del hijo se cobra en el art. 110-3,
  # «compatible con la prevista en el artículo anterior». Hijo con grado ≥ 65 %, net = 21.000,00 ≤
  # 21.000,00 → $600.00 (no 1.200,00).
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

## 8. `negative_money` — renta computable negativa

El art. 110-2.b) solo pone un techo, así que una renta computable negativa lo cumple y cobra la
cuantía de 600 euros por hijo. El suelo en `$0` de ADR 003 §4.1 no interviene aquí porque el importe
legal no es negativo; sí intervendría si el contenido de la letra b) se restara de la deducción, que
no es lo que dice el texto.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Negative_General_Base:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Negative_General_Base:
  # negative_money: net = -1.234,56, que no es «superior a 21.000 euros» → art. 110-2.b) → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals -$1,234.56
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Allowances_Exceed_Base:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Allowances_Exceed_Base:
  # negative_money por la resta: 10.000,00 − 5.550,00 − 8.000,00 = -3.550,00 → sigue cumpliendo el
  # techo del art. 110-2.b) → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $5,550.00
  definition result.descendants_allowance equals $8,000.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```

## 9. Art. 160-2.1 — el incremento del 20 por 100 por fiscalidad diferenciada

El incremento «se incrementará un 20 por 100» se aplica sobre la cuantía que ya seleccionó el art.
110-2.b): 600 → 720 y 500 → 600, que son los importes que publica el Manual (y las `fixed_amounts` del
fragmento). Ambos casos se prueban en la frontera del umbral, para que el 20 por 100 no cambie la
selección de la letra.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Limit_Met:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Limit_Met:
  # net = 21.000,00 ≤ 21.000,00 → 600; art. 160-2.1 → 600 × 1,20 = 720 → $720.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $720.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Limit_Exceeded:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Limit_Exceeded:
  # net = 21.000,01 > 21.000,00 → 500; art. 160-2.1 → 500 × 1,20 = 600 → $600.00. El 20 por 100 no
  # convierte los 500 en la cuantía del apartado b): son incompatibles entre sí.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Joint_Two_Children:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Joint_Two_Children:
  # Conjunta en el valor exacto del umbral (35.000,00 ≤ 35.000,00) y dos hijos tercero y cuarto:
  # (600 × 1,20) × 2 = 720 × 2 = 1.440 → $1,440.00.
  definition result.children_from_third_onward equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $1,440.00
```

## 10. Art. 110-2.a) — «por cada nacimiento o adopción»: varios hijos

Dos hijos tercero y cuarto suman dos cuantías, no una: el precepto dice «500 euros por cada nacimiento
o adopción del tercer o sucesivos hijos» y el Manual publica la cuantía por hijo. Un parto múltiple
que aporta dos hijos tercero y cuarto cae aquí sin necesidad de ninguna bandera de parto múltiple: la
lista trae un elemento por hijo.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Two_Children_Limit_Met:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Two_Children_Limit_Met:
  # net = 0,00 ≤ 21.000,00 → 600 por hijo. Dos hijos no compartidos: 600 + 600 = 1.200 → $1,200.00.
  definition result.children_from_third_onward equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Three_Children_Limit_Exceeded:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Three_Children_Limit_Exceeded:
  # net = 21.000,01 > 21.000,00 → 500 por hijo. Tres hijos no compartidos: 500 × 3 = 1.500 →
  # $1,500.00.
  definition result.children_from_third_onward equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $1,500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Mixed_Sharing:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Mixed_Sharing:
  # Un hijo no compartido y otro compartido por cuatro contribuyentes, net = 21.000,00 → 600:
  # 600 ÷ 1 = 600,00; 600 ÷ 4 = 150,00; total 600,00 + 150,00 = 750 → $750.00. Con un solo divisor
  # para toda la lista daría 600 ÷ 4 = 150 por hijo, que el texto no autoriza.
  definition result.children_from_third_onward equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 4 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $750.00
```

## 11. Art. 110-2.c) — «se prorrateará por partes iguales» y `zero_divisor`

El único cociente del módulo es el prorrateo del apartado c). Se prueba en el divisor 0 (blindado a 1:
cero cotitulares no reducen la cuantía legal), en los divisores exactos (2 y 4) y en los que no lo son
(3 y 7), donde el céntimo depende de que el reparto se haga con el redondeo de `money` documentado en
`src/core/fiscal_types.catala_en.md` §4.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Two_Limit_Met:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Two_Limit_Met:
  # Hijo compartido por dos contribuyentes, net = 21.000,00 → 600 ÷ 2 = 300 → $300.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $300.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Two_Limit_Exceeded:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Two_Limit_Exceeded:
  # net = 21.000,01 → 500 ÷ 2 = 250 → $250.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 2 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $250.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Shared_By_Four:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Differentiated_Shared_By_Four:
  # net = 21.000,00 → 600; art. 160-2.1 → 600 × 1,20 = 720; 720 ÷ 4 = 180 → $180.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 4 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals true
  assertion result.third_or_later_child_deduction = $180.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Three_Not_Exact:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Three_Not_Exact:
  # net = 21.000,01 → 500; 500 ÷ 3 = 166,666… → redondeo de money a céntimos alejándose de cero →
  # 166,67 → $166.67.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $166.67
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Seven_Not_Exact:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Shared_By_Seven_Not_Exact:
  # net = 21.000,00 → 600; 600 ÷ 7 = 85,714285… → 85,71 → $85.71.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 7 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $85.71
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Zero_Sharing_Taxpayers:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Zero_Sharing_Taxpayers:
  # zero_divisor: cero contribuyentes con derecho al hijo (fuera del dominio del apartado c), que
  # presupone al menos uno). El divisor se blinda a 1 y la cuantía legal no se toca: 600 ÷ 1 → $600.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $21,000.00
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $600.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Zero_Sharing_Taxpayers_Limit_Exceeded:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Zero_Sharing_Taxpayers_Limit_Exceeded:
  # zero_divisor en la otra cuantía: net = 21.000,01 → 500; 500 ÷ 1 → $500.00.
  definition result.children_from_third_onward equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 0 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $500.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Third_Two_Children_Shared_By_Three:
  output result scope Aragon_birth_and_disability_deductions.AragonThirdOrLaterChildDeduction
scope Test_Oracle_Aragon_W2AR02_Third_Two_Children_Shared_By_Three:
  # La suma se hace en money, con cada hijo ya prorrateado (`rounding_notes` del fragmento y ADR 003
  # §3.d.1): net = 21.000,01 → 500 por hijo; 500 ÷ 3 = 166,67 cada uno; 166,67 × 2 = 333,34 →
  # $333.34. Repartiendo el total en decimal (1.000 ÷ 3) daría 333,33: la diferencia es la convención
  # congelada, no el BOE.
  definition result.children_from_third_onward equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 3 }]
  definition result.general_tax_base equals $21,000.01
  definition result.savings_tax_base equals $0.00
  definition result.taxpayer_personal_allowance equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.differentiated_taxation_regime equals false
  assertion result.third_or_later_child_deduction = $333.34
```

## 12. Art. 110-3 — 200 euros por cada hijo con discapacidad igual o superior al 33 por 100

La frontera del 33 % se prueba con el enumerado `Fiscal_types.DisabilityLevel`: `Between33And65` y
`AtLeast65` cumplen «igual o superior al 33 por 100» y cobran la misma cuantía; el 65 % no añade
escalón, a diferencia de la duplicación gallega ya cerrada, y `None` queda por debajo del umbral y no
devenga los 200 euros, porque el precepto los liga a «un hijo con un grado de discapacidad igual o
superior al 33 por 100». El art. 160-2.2 incrementa la cuantía un 20 por 100 (240 euros) con el
régimen de fiscalidad diferenciada.

```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Empty_List:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Empty_List:
  # empty_and_singleton_list: ningún hijo con discapacidad → $0.00, con y sin régimen
  # diferenciado. Aquí, sin régimen.
  definition result.children_with_disability equals []
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Singleton_Between_33_And_65:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Singleton_Between_33_And_65:
  # empty_and_singleton_list (un elemento) y frontera del 33 % cumplida: grado entre 33 y 65 por
  # 100 → 200 ÷ 1 → $200.00.
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Singleton_At_Least_65:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Singleton_At_Least_65:
  # Por encima del 33 %: el art. 110-3 no gradúa la cuantía por el 65 por 100, así que sigue siendo
  # 200 ÷ 1 → $200.00 (no 400 ni 300).
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Differentiated:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Differentiated:
  # Art. 160-2.2: 200 × 1,20 = 240 → $240.00.
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.disabled_child_birth_deduction = $240.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Differentiated_Two_Children:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Differentiated_Two_Children:
  # Dos hijos con discapacidad en régimen diferenciado, no compartidos:
  # (200 × 1,20) × 2 = 240 × 2 = 480 → $480.00.
  definition result.children_with_disability equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.disabled_child_birth_deduction = $480.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Two_Children:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Two_Children:
  # Régimen general, dos hijos no compartidos: 200 × 2 = 400 → $400.00.
  definition result.children_with_disability equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Shared_By_Two:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Shared_By_Two:
  # Párrafo tercero del art. 110-3: 200 ÷ 2 = 100 → $100.00.
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 2 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $100.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Shared_By_Four:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Shared_By_Four:
  # 200 ÷ 4 = 50 → $50.00.
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 4 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $50.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Shared_By_Three_Not_Exact:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Shared_By_Three_Not_Exact:
  # 200 ÷ 3 = 66,666… → 66,67 → $66.67.
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 3 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $66.67
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Differentiated_Shared_By_Two:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Differentiated_Shared_By_Two:
  # (200 × 1,20) ÷ 2 = 240 ÷ 2 = 120 → $120.00.
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 2 }]
  definition result.differentiated_taxation_regime equals true
  assertion result.disabled_child_birth_deduction = $120.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Mixed_Sharing:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Mixed_Sharing:
  # Tres hijos, uno no compartido y dos compartidos por dos: 200 ÷ 1 = 200,00; 200 ÷ 2 = 100,00
  # (dos veces); total 200,00 + 100,00 + 100,00 = 400 → $400.00.
  definition result.children_with_disability equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: AtLeast65 -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 2 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 2 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $400.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_Zero_Sharing_Taxpayers:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_Zero_Sharing_Taxpayers:
  # zero_divisor: divisor 0 blindado a 1 → 200 ÷ 1 = 200 → $200.00.
  definition result.children_with_disability equals [Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 0 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $200.00
```
```catala
#[test]
declaration scope Test_Oracle_Aragon_W2AR02_Disabled_None_Level_In_List:
  output result scope Aragon_birth_and_disability_deductions.AragonDisabledChildBirthDeduction
scope Test_Oracle_Aragon_W2AR02_Disabled_None_Level_In_List:
  # Frontera del 33 % por abajo. El art. 110-3 otorga la deducción por «un hijo con un grado de
  # discapacidad igual o superior al 33 por 100», así que el hijo sin grado reconocido no devenga
  # nada y el que sí lo tiene devenga su cuantía: 200 ÷ 1 = 200 → $200.00 (no 400,00). La lista
  # trae a propósito un hijo sin grado junto al que lo tiene: si el módulo pagase por el primero,
  # duplicaría una deducción que el texto no concede. Queda como duda de cierre el contrato de
  # `children_with_disability` (si llega filtrada por el llamador, ADR 003 §4.4), pero no el
  # importe: para este hecho el BOE da 200 euros.
  definition result.children_with_disability equals [
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: Between33And65 -- taxpayers_sharing_deduction: 1 };
              Aragon_birth_and_disability_deductions.AragonBornOrAdoptedChild { -- disability_level: None -- taxpayers_sharing_deduction: 1 }]
  definition result.differentiated_taxation_regime equals false
  assertion result.disabled_child_birth_deduction = $200.00
```

## 13. Compatibilidad de los dos artículos

El art. 110-3 se declara «compatible con la prevista en el artículo anterior», así que el mismo
contribuyente con un hijo tercero con discapacidad cobra las dos deducciones en *scopes* distintos, sin
que una minore la otra. Como la `catala-metadata` congelada no publica un *scope* de compatibilidad, la
compatibilidad se comprueba por composición: el caso `Third_Discounted_Child_Does_Not_Double` da
600,00 en `AragonThirdOrLaterChildDeduction` y el caso `Disabled_Singleton_At_Least_65` da 200,00 en
`AragonDisabledChildBirthDeduction` con las mismas circunstancias personales; la suma (800,00) es la cuota autonómica que ambas minoran, y ninguna de las dos aparece
reducida por la existencia de la otra.

## 14. La cadena de excepciones del art. 110-2.b)

El precepto encadena la cuantía de 600 euros al apartado a) con «No obstante»: la regla general es 500
y la excepción es 600 cuando se cumple el límite de renta. La cadena se prueba en los dos sentidos en
cada umbral y en cada modalidad (casos 6.1 a 6.4 y 7.1 a 7.4), de modo que una `label`/`exception`
invertida —o un `not (cond)` que silencie el conflicto en lugar de declararlo— produce un importe
distinto en los puntos `u` y `u + 0.01`. El Manual añade que «ambas cuantías son incompatibles entre
sí», y esa incompatibilidad la resuelve el límite de renta: no hay ningún caso en que las dos letras
puedan reclamarse a la vez, porque `<= 21.000` y `> 21.000` son exhaustivas y excluyentes.
