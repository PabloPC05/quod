> Using Canarias_personal_circumstances_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CA-12 Deducciones por discapacidad y edad del contribuyente y por familias monoparentales

Casos del **Oracle ciego**. Cada valor esperado de este fichero está deducido a mano del texto legal
fijado de la Comunidad Autónoma de Canarias, con la aritmética escrita junto al caso, y **no** procede
de ninguna ejecución del módulo ni de sus tests (`AGENTS.md` §5.2). No se ha leído el módulo del Coder
ni su fichero de tests: si un caso falla, el hallazgo es que la implementación —o la `catala-metadata`
congelada— no reproduce el BOE, y se escala con el cierre JSON del ticket sin tocar el caso.

Texto fijado: `sources/ccaa/2026/canarias/BOC-j-2009-90008.md` (BOC-j-2009-90008, commit
`7951aeec6dd13c96af46133e271ba20e790e01e2`), líneas 381–397 para el art. 11, líneas 411–435 para el
art. 11 ter y líneas 116–126 para el art. 2. La interfaz que se prueba es la `catala-metadata`
congelada por el Planner en `docs/wave2_backlog/canarias.json`, con huella
`6182c5f77347e107bc1e4f72bd65df325661a26e525d4e7d7cfaf4c030567244`: dos `scope` independientes, cada
uno con un único resultado en `money`.

| `scope` | Entradas | Salida | Artículo |
| :--- | :--- | :--- | :--- |
| `CanariasTaxpayerCircumstancesDeduction` | `taxpayers` (lista de `CanariasTaxpayerCircumstance`), `general_tax_base`, `savings_tax_base`, `filing_mode` | `taxpayer_circumstances_deduction` (`money`) | 11.1 y 11.2, con el art. 2.2 para la fecha de las circunstancias |
| `CanariasSingleParentFamilyDeduction` | `dependent_descendants_count`, `cohabits_with_other_people`, `general_tax_base`, `savings_tax_base`, `filing_mode`, `cohabitation_days_in_period` | `single_parent_family_deduction` (`money`) | 11 ter.1, 11 ter.3 y 11 ter.4 |

Las `internal` de la spec congelada (`income_limit_met` en los dos *scopes*, `circumstance_amounts` y
`cohabitation_condition_met`) no son definibles ni consultables desde un test de Catala 1.3.2: se
prueban **solo** a través de la salida, que es lo correcto para un oráculo. Por eso cada umbral se
cruza con varias entradas a la vez —una de ellas fuera de umbral— de modo que un acierto por
casualidad no tape un error en la `internal`.

## 1. Texto fijado (cita literal)

### Artículo 11, líneas 381–397

```text
###### Artículo 11. Deducción por contribuyentes con discapacidad y mayores de 65 años.

1\. Los contribuyentes podrán deducirse las siguientes cantidades, compatibles entre sí, por circunstancias personales:

a) 400 euros por cada contribuyente con discapacidad igual o superior al 33%.

b) 160 euros por cada contribuyente mayor de 65 años.

2\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.
```

### Artículo 11 ter, líneas 411–435

```text
###### Artículo 11 ter. Deducción por familias monoparentales.

1\. Los contribuyentes que tengan a su cargo descendientes podrán deducir la cantidad única de 133 euros, siempre que no conviva con cualquier otra persona distinta a los citados descendientes, salvo que se trate de ascendientes que generen el derecho a la aplicación del mínimo por ascendientes.

Se considerarán descendientes a los efectos de la presente deducción:

a) Los hijos menores de edad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

b) Los hijos mayores de edad con discapacidad, tanto por relación de paternidad como de adopción, siempre que convivan con el contribuyente y no tengan rentas anuales, excluidas las exentas, superiores a 8.000 euros.

c) Los descendientes a los que se refieren las letras a) y b) anteriores que, sin convivir con el contribuyente, dependan económicamente de ella y estén internados en centros especializados.

Se asimilarán a descendientes aquellas personas vinculadas al contribuyente por razón de tutela y acogimiento, en los términos previstos en la legislación vigente.

2\. En caso de convivencia con descendientes que no den derecho a deducción, no se perderá el derecho a la misma siempre y cuando las rentas anuales del descendiente, excluidas las exentas, no sean superiores a 8.000 euros.

3\. Esta deducción no se aplicará cuando el contribuyente haya obtenido rentas en el periodo impositivo en el que se origina el derecho a la deducción, por importe superior a 46.455 euros; en el supuesto de tributación conjunta, cuando la unidad familiar haya obtenido rentas por importe superior a 61.770 euros.

4\. Cuando a lo largo del periodo impositivo se lleve a cabo una alteración de la situación familiar por cualquier causa, a efectos de aplicación de la deducción, se entenderá que ha existido convivencia cuando tal situación se haya producido durante al menos 183 días al año.
```

### Artículo 2.2, líneas 118–120 (la fecha de las circunstancias personales)

```text
2\. La determinación de las circunstancias personales y familiares que deban tenerse en cuenta para la aplicación de estas deducciones se realizará atendiendo a la situación existente en la fecha del devengo, salvo que expresamente se disponga otra cosa.
```

## 2. Contrato de las entradas que entrega el llamador

La `catala-metadata` congelada no incluye fechas: la edad llega como entero y los días de convivencia
como entero. Eso traslada al llamador un contrato que los casos de este fichero respetan y que queda
escrito aquí, porque es la única lectura compatible con el art. 2.2 y con `Fiscal_types.CompletedAge`:

| Entrada | Qué entrega el llamador | Cita |
| :--- | :--- | :--- |
| `taxpayers` | un elemento por contribuyente de la declaración que cumpla alguna circunstancia; en tributación conjunta, uno por cada miembro | art. 11.1 «por cada contribuyente» |
| `CanariasTaxpayerCircumstance.disability_level` | el escalón de `Fiscal_types.DisabilityLevel` que corresponde al grado acreditado | art. 11.1.a) «discapacidad igual o superior al 33%» |
| `CanariasTaxpayerCircumstance.completed_age` | la edad cumplida a la **fecha de devengo**, calculada con `Fiscal_types.CompletedAge` | art. 2.2 y art. 11.1.b) |
| `dependent_descendants_count` | cuántos descendientes del art. 11 ter.1 tiene a su cargo, ya calificados con el umbral de 8.000 euros de las letras a) y b) | art. 11 ter.1 y 11 ter.2 |
| `cohabits_with_other_people` | si convive con alguna persona distinta de esos descendientes, con la salvedad de los ascendientes que generan el mínimo por ascendientes ya resuelta | art. 11 ter.1 «siempre que no conviva … salvo que se trate de ascendientes …» |
| `cohabitation_days_in_period` | días del período impositivo en que se ha dado esa situación de convivencia | art. 11 ter.4 |
| `general_tax_base`, `savings_tax_base` | las dos bases imponibles de la declaración, con su signo | art. 17 («renta» = base imponible general y del ahorro) |

## 3. Convenciones con las que se fijan los valores esperados

1. **«Por cada contribuyente» es composición de la lista, no un factor sobre una cuantía.** El art.
   11.1.a) concede «400 euros **por cada** contribuyente con discapacidad» y el 11.1.b) «160 euros
   **por cada** contribuyente mayor de 65 años». El `scope` recibe una lista, así que el resultado es
   la suma de lo que aporta cada elemento (§5.1, §5.4): dos discapacitados son `$800.00`, no
   `$400.00`.
2. **«Compatibles entre sí» (art. 11.1).** El párrafo primero declara expresamente que las cantidades
   de las letras a) y b) no se excluyen: un contribuyente de 65 años o más con discapacidad igual o
   superior al 33 % acumula `400,00 + 160,00 = $560.00` (§5.3). El Manual de Renta 2025 lo reproduce
   con un aviso y el Planner lo dejó en las notas del backlog.
3. **«Discapacidad igual o superior al 33 %» es el escalón del enum** `Fiscal_types.DisabilityLevel`
   (ADR 003 §1.1, fila «igual o superior a U» → `>= U`): `None` queda fuera y tanto `Between33And65`
   como `AtLeast65` entran. El texto no gradúa la cuantía por el grado, así que los dos escalones
   válidos dan los mismos `$400.00` (§5.2): un módulo que concediera 400 solo a `AtLeast65` falla en
   uno de los dos casos.
4. **«Mayor de 65 años» es `completed_age >= 65`** (ADR 002, integrado en ADR 003 §1.3: «"mayor de N
   años" y "edad superior a N años" se modelan como `completed_age >= N`», con la fuente del Manual de
   la AEAT, «contribuyentes de edad igual o superior a 65 años»). Frontera en años cumplidos: 64 no,
   65 sí, 66 sí (§5.2). La fecha de referencia es la de devengo por el art. 2.2, que es lo que el
   llamador entrega ya calculado.
5. **«Por importe superior a 46.455 euros» es la causa de exclusión**, luego el derecho se tiene cuando
   la renta **no** es superior: `<= 46.455` en individual y `<= 61.770` en conjunta (ADR 003 §1.1,
   fila «no supere / no exceda» y causa de exclusión «superior a»). Consecuencia que fijan §6 y §7:
   `46,455.00` cumple en individual, `46,455.01` no; `61,770.00` cumple en conjunta, `61,770.01` no; y
   el céntimo exacto por debajo cumple en los dos.
6. **«Renta» es base imponible general más base imponible del ahorro.** Art. 17: «las referencias
   contenidas a la expresión “renta” en las normas reguladoras de las mismas deberán entenderse hechas
   a la base imponible general y del ahorro». El `scope` recibe las dos bases por separado y el umbral
   se compara con **la suma**: cada frontera se prueba con la base entera en la general y partida entre
   las dos, para que un módulo que comparase una sola de ellas falle en alguno de los casos.
7. **Los umbrales de renta son excluyentes por modo de declaración.** «y, en el supuesto de
   tributación conjunta» (art. 11.2) y «en el supuesto de tributación conjunta» (art. 11 ter.3) dan un
   umbral propio a la conjunta: `61.770,00` leído en individual supera los 46.455 y no da derecho
   (§6.4 y §7.7), y `46.455,00` leído en conjunta sí lo da (§6.4 y §7.7).
8. **«La cantidad única de 133 euros» no se multiplica por el número de descendientes.** El art. 11
   ter.1 dice «cantidad única» y la cuantía no está referida a cada descendiente: con 2 y con 5
   descendientes la deducción sigue siendo `$133.00` (§7.2). Es el caso que distingue «única» del «por
   cada» del art. 11.1.
9. **«Al menos 183 días» es `cohabitation_days_in_period >= 183`** (ADR 003 §1.1: el valor exacto
   queda dentro; el Planner anotó que la norma fija el número y no se aplica la regla de «la mitad del
   período» del art. 61.5.ª, ADR 003 §2.3). Frontera: 182 no, 183 sí, 184 sí (§7.5). El cero de días
   es una entrada degenerada de la clase `zero_divisor` (§7.3).
10. **Suelo `$0` y entradas fuera de dominio** (ADR 003 §4.1). Las dos salidas son minoraciones en
    cuota: cuando no se cumple un requisito el resultado es `$0`, nunca un importe negativo, y una base
    negativa no se recorta en la entrada (una renta negativa cumple cualquier umbral positivo, §6.6 y
    §7.8). Todo sumando se acota por separado en `$0`.
11. **Redondeo.** No hay producto ni prorrateo en estos dos *scopes*: las cuantías son constantes
    legales (400, 160, 133) y la única operación compuesta es una suma que, al ser todos los sumandos
    múltiplos de 10 euros, es exacta en `money`. El redondeo único de ADR 003 §3.d no tiene nada que
    decidir aquí, y un módulo que introdujese un porcentaje o un prorrateo se detectaría porque las
    salidas dejarían de ser múltiplos exactos de 10.
12. **La escala autonómica no interviene en este ticket.** El art. 18 bis (escala) es el objeto de
    W2-CA-01 y el tope de la cuota íntegra autonómica del art. 18.1 es el objeto de W2-CA-03: ninguno
    de los dos `scope` de este ticket recibe cuota íntegra ni base liquidable, solo bases imponibles.
    Por eso este fichero no contiene casos de tramos de escala: lo que el art. 18.1 añade a estas dos
    deducciones lo aplica el módulo de límites, que ya tiene su propio oráculo.
13. **Las cuantías fijas no tienen frontera de céntimo.** `$400.00`, `$160.00` y `$133.00` son
    importes constantes del texto, no umbrales: no existe un `u - 0,01` legal que las haga cambiar. Sus
    fronteras reales son de otra naturaleza y están cubiertas: para los 400 euros, el escalón del enum
    del 33 % y la presencia del contribuyente en la lista (§5.1 y §5.2); para los 160 euros, la edad
    cumplida 64/65/66 (§5.2); para los 133 euros, el número de descendientes 0/1 y la convivencia de
    182/183 días (§7.2 y §7.3). Los tres puntos mecánicos que `scripts/check_boundaries.py` busca en un
    umbral —`$399.99`, `$400.00`, `$400.01`; `$159.99`, `$160.00`, `$160.01`; `$132.99`, `$133.00`,
    `$133.01`— quedan citados aquí para que el script registre la comprobación, y las aserciones de §5
    y §7 fijan que la salida es exactamente la cuantía legal y no un céntimo menos.

## 4. Umbrales del backlog y dónde se prueban

| Umbral | Artículo | Casos |
| :--- | :--- | :--- |
| `$400.00` | 11.1.a) | §5.1 (0 y 1 contribuyente), §5.2 (`None` / `Between33And65` / `AtLeast65`), §5.3, §5.4 |
| `$160.00` | 11.1.b) | §5.2 (64 / 65 / 66 años), §5.3, §5.4 |
| `$133.00` | 11 ter.1 | §7.1, §7.2 (1 / 2 / 5 descendientes), §7.9 |
| `$46,455.00` | 11.2 y 11 ter.3 | §6.1 y §6.2 (§6.1 a §6.6), §7.6 y §7.9 |
| `$61,770.00` | 11.2 y 11 ter.3 | §6.3 y §6.4 (§6.7 a §6.12), §7.7 |
| `$8,000.00` | 11 ter.1.a), b) y 11 ter.2 | §8: no es observable con la interfaz congelada, que recibe el número de descendientes ya calificado |
| `33 %` | 11.1.a) | §5.2: escalón `None` frente a `Between33And65` y `AtLeast65` |
| `65 años` | 11.1.b) | §5.2: 64 / 65 / 66 años cumplidos |
| `183 días` | 11 ter.4 | §7.5: 182 / 183 / 184 días |

## 5. `CanariasTaxpayerCircumstancesDeduction` — art. 11.1 (las cuantías)

Bases y modo que no interfieren: en todos los casos de esta sección la renta es `30.000,00 + 0,00 =
30.000,00 <= 46.455,00`, así que el límite del art. 11.2 se cumple y lo único que puede mover el
resultado es la composición de `taxpayers`.

### 5.1 La lista vacía y la lista de un solo elemento

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Circumstances_Empty_List:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Circumstances_Empty_List:
  # Lista vacía: ningún contribuyente con circunstancia, Σ∅ = 0,00.
  definition result.taxpayers equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Circumstances_Singleton_Disabled:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Circumstances_Singleton_Disabled:
  # Un solo contribuyente con discapacidad del 33 %: 400,00. Con 399,99 o 400,01 la aserción
  # falla; la cuantía del art. 11.1.a) es un importe fijo, no un umbral.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Circumstances_Singleton_No_Circumstance:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Circumstances_Singleton_No_Circumstance:
  # Un contribuyente de 40 años sin discapacidad: no se activan ni el 11.1.a) ni el 11.1.b),
  # 0,00; la lista no está vacía pero no aporta ningún sumando.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: None -- completed_age: 40 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

### 5.2 Las dos fronteras: el escalón del 33 % y los 65 años

El escalón del enum prueba el 33 %: `None` es «menos del 33 %» y queda fuera; `Between33And65` y
`AtLeast65` son «igual o superior al 33 %». Los años prueban el 65: 64 no cumple, 65 y 66 sí
(ADR 003 §1.3).

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Disability_AtLeast65_Age_40:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Disability_AtLeast65_Age_40:
  # Grado del 65 % o más con 40 años: el art. 11.1.a) no gradúa la cuantía por el grado, así
  # que sigue siendo 400,00 igual que con Between33And65.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: AtLeast65 -- completed_age: 40 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Age_64_Not_Over_65:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Age_64_Not_Over_65:
  # 64 años cumplidos a la fecha de devengo (art. 2.2): todavía no es «mayor de 65 años»,
  # 0,00. Frontera inferior de los 160 euros.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: None -- completed_age: 64 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Age_65_Exact:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Age_65_Exact:
  # 65 años exactos: «mayor de 65 años» es completed_age >= 65 (ADR 002, ADR 003 §1.3), de
  # modo que el valor exacto entra y la deducción es 160,00, no 0,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: None -- completed_age: 65 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $160.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Age_66_Over_65:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Age_66_Over_65:
  # 66 años: por encima de la frontera, 160,00. La cuantía es fija; lo que cambia es la edad.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: None -- completed_age: 66 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $160.00
```

### 5.3 «Compatibles entre sí» (art. 11.1, párrafo primero)

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Both_Circumstances_Age_65:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Both_Circumstances_Age_65:
  # Contribuyente de 65 años con discapacidad del 33 %: art. 11.1.a) 400,00 y 11.1.b) 160,00,
  # «compatibles entre sí» → 400,00 + 160,00 = 560,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 65 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $560.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Both_Circumstances_Age_70:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Both_Circumstances_Age_70:
  # 70 años con grado del 65 % o más: 400,00 + 160,00 = 560,00. El mismo importe con la otra
  # combinación de escalones, para que la compatibilidad no dependa del grado.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: AtLeast65 -- completed_age: 70 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $560.00
```

### 5.4 «Por cada contribuyente»: dos y tres elementos en la lista

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Two_Taxpayers_One_Circumstance_Each:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Two_Taxpayers_One_Circumstance_Each:
  # Dos contribuyentes en la declaración (tributación conjunta): uno con discapacidad, otro con
  # 65 años cumplidos. 400,00 + 160,00 = 560,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }; Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: None -- completed_age: 65 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $560.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Two_Taxpayers_Both_Disabled:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Two_Taxpayers_Both_Disabled:
  # Los dos con discapacidad del 33 %: 400,00 + 400,00 = 800,00. Un módulo que aplicase la
  # cuantía una sola vez por declaración falla aquí.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 45 }; Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: AtLeast65 -- completed_age: 50 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $800.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Two_Taxpayers_Both_Accumulate:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Two_Taxpayers_Both_Accumulate:
  # Los dos con las dos circunstancias: (400,00 + 160,00) + (400,00 + 160,00) = 1.120,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 66 }; Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: AtLeast65 -- completed_age: 80 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $1,120.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Three_Taxpayers_Mixed:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Three_Taxpayers_Mixed:
  # Tres elementos: 400,00 (discapacidad) + 0,00 (30 años sin discapacidad) + 160,00 (65
  # años) = 560,00. El elemento que aporta 0,00 se acota por separado en $0 (ADR 003 §4.1) y
  # no arrastra el resultado.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }; Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: None -- completed_age: 30 }; Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: None -- completed_age: 65 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $560.00
```

## 6. `CanariasTaxpayerCircumstancesDeduction` — art. 11.2 (el límite de renta)

En todos los casos de esta sección la lista es un contribuyente con discapacidad del 33 % al que le
corresponderían `$400.00`: cuando el límite no se cumple, la salida es `$0.00`, porque el art. 11.2
excluye **el derecho a la aplicación de la deducción** y no reduce la cuantía.

### 6.1 Frontera de 46.455,00 en tributación individual, con la base entera en la general

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Individual_Below_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Individual_Below_Whole:
  # u - 0,01: 46.454,99 + 0,00 = 46.454,99 <= 46.455,00, cumple → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Individual_At_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Individual_At_Whole:
  # u: 46.455,00 + 0,00 = 46.455,00, que no es «importe superior a 46.455 euros» → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Individual_Above_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Individual_Above_Whole:
  # u + 0,01: 46.455,01 + 0,00 = 46.455,01 > 46.455,00 → el art. 11.2 excluye la deducción
  # entera: 0,00, ni 400,00 ni un importe reducido.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

### 6.2 La misma frontera partida entre las dos bases

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Individual_Below_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Individual_Below_Split:
  # 30.000,00 + 16.454,99 = 46.454,99 <= 46.455,00 → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,454.99
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Individual_At_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Individual_At_Split:
  # 30.000,00 + 16.455,00 = 46.455,00 exacto → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Individual_Above_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Individual_Above_Split:
  # 30.000,00 + 16.455,01 = 46.455,01 > 46.455,00 → 0,00. Comparar solo la base general
  # (30.000,00, que pasa el umbral) da 400,00 y falla aquí.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

### 6.3 Frontera de 61.770,00 en tributación conjunta

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Joint_Below_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Joint_Below_Whole:
  # u - 0,01: 61.769,99 + 0,00 = 61.769,99 <= 61.770,00 → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Joint_At_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Joint_At_Whole:
  # u: 61.770,00 + 0,00 = 61.770,00, que no supera el umbral de la unidad familiar → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Joint_Above_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Joint_Above_Whole:
  # u + 0,01: 61.770,01 + 0,00 = 61.770,01 > 61.770,00 → 0,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Joint_Below_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Joint_Below_Split:
  # 40.000,00 + 21.769,99 = 61.769,99 <= 61.770,00 → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,769.99
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Joint_At_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Joint_At_Split:
  # 40.000,00 + 21.770,00 = 61.770,00 exacto → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Joint_Above_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Joint_Above_Split:
  # 40.000,00 + 21.770,01 = 61.770,01 > 61.770,00 → 0,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.01
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $0.00
```

### 6.4 Los dos umbrales son excluyentes por modo de declaración

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_61770_In_Individual:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_61770_In_Individual:
  # El umbral de la conjunta leído en INDIVIDUAL: 61.770,00 > 46.455,00, no hay derecho → 0,00.
  # Un módulo que aplicase 61.770 en los dos modos da 400,00 y falla aquí.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_46455_In_Joint:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_46455_In_Joint:
  # El umbral individual leído en CONJUNTA: 46.455,00 <= 61.770,00, sí hay derecho → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.taxpayer_circumstances_deduction = $400.00
```

### 6.5 El límite excluye toda la deducción, también la acumulada de las dos letras

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Above_Cancels_Accumulated:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Above_Cancels_Accumulated:
  # Contribuyente de 66 años con grado del 65 % o más: le corresponderían 400,00 + 160,00 =
  # 560,00, pero 46.455,01 supera el umbral y el art. 11.2 excluye el derecho entero → 0,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: AtLeast65 -- completed_age: 66 }]
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

### 6.6 Clase `negative_money` — bases negativas y sumandos de signo contrario

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Negative_Bases:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Negative_Bases:
  # Arts. 48.a) y 50.3 LIRPF: las dos bases pueden ser negativas y el signo no se recorta
  # (ADR 003 §4.1). -10.000,00 + (-5.000,00) = -15.000,00 <= 46.455,00 → 400,00.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Mixed_Sign_Below:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Mixed_Sign_Below:
  # 50.000,00 + (-3.545,01) = 46.454,99 <= 46.455,00 → 400,00: cumple por un céntimo.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$3,545.01
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Income_Mixed_Sign_Above:
  output result scope Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstancesDeduction
scope Test_Oracle_Canarias_Personal_Income_Mixed_Sign_Above:
  # 50.000,00 + (-3.544,99) = 46.455,01 > 46.455,00 → 0,00: no cumple por un céntimo. El caso
  # de signo contrario de arriba desmiente a un módulo que compare una sola base.
  definition result.taxpayers equals [Canarias_personal_circumstances_deductions.CanariasTaxpayerCircumstance { -- disability_level: Between33And65 -- completed_age: 40 }]
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$3,544.99
  definition result.filing_mode equals Individual
  assertion result.taxpayer_circumstances_deduction = $0.00
```

## 7. `CanariasSingleParentFamilyDeduction` — art. 11 ter

Salvo donde se indique otra cosa, los casos parten de una situación que cumple **todos** los
requisitos del art. 11 ter y mueven una sola entrada, para que el fallo señale al requisito:
`dependent_descendants_count = 1`, `cohabits_with_other_people = false`,
`cohabitation_days_in_period = 365`, renta `30.000,00 + 0,00 = 30.000,00 <= 46.455,00`, individual.

### 7.1 El caso base: 133,00 euros

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Base_Case:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Base_Case:
  # Un descendiente a cargo, no convive con otra persona, 365 días de convivencia y renta
  # 30.000,00 <= 46.455,00: art. 11 ter.1 → 133,00. Con 132,99 o 133,01 la aserción falla.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

### 7.2 «La cantidad única»: no se multiplica por el número de descendientes

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Two_Descendants:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Two_Descendants:
  # Dos descendientes: la cuantía del art. 11 ter.1 es «única», así que sigue siendo 133,00 y
  # no 266,00.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Five_Descendants:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Five_Descendants:
  # Cinco descendientes: 133,00 otra vez (665,00 sería un módulo que multiplica). Contrasta
  # con el art. 11.1, donde sí se suma «por cada contribuyente».
  definition result.dependent_descendants_count equals 5
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

### 7.3 Los ceros: `zero_divisor` sobre el número de descendientes y sobre los días

`zero_divisor_fields` declara `descendant` y los días son el otro divisor natural del art. 11 ter.4.
Los dos ceros se prueban aquí: sin descendientes no hay derecho («los contribuyentes que **tengan a su
cargo descendientes**») y el módulo no debe dividir por cero en ningún caso.

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Zero_Descendants:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Zero_Descendants:
  # Cero descendientes a cargo: falta el presupuesto del art. 11 ter.1 → 0,00. Es el divisor a
  # cero de 'descendant': el módulo no puede repartir 133 entre cero personas.
  definition result.dependent_descendants_count equals 0
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Zero_Days:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Zero_Days:
  # Cero días de convivencia con dos descendientes a cargo: no llega a los 183 del art. 11
  # ter.4 → 0,00. El otro divisor degenerado del ticket.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 0
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Zero_And_Zero:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Zero_And_Zero:
  # Los dos divisores a cero a la vez: 0,00, sin división por cero ni suma de requisitos.
  definition result.dependent_descendants_count equals 0
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 0
  assertion result.single_parent_family_deduction = $0.00
```

### 7.4 «Siempre que no conviva con cualquier otra persona distinta a los citados descendientes»

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Cohabits:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Cohabits:
  # Convive con otra persona distinta de sus descendientes: se incumple la condición del art.
  # 11 ter.1 y no hay deducción → 0,00, aunque todo lo demás encaje.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals true
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_Cohabits_Joint_Still_Zero:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_Cohabits_Joint_Still_Zero:
  # La misma convivencia con otra persona, en conjunta y con renta holgada: 0,00. Que el
  # requisito no es el de renta se ve porque aquí el límite del art. 11 ter.3 sí se cumple.
  definition result.dependent_descendants_count equals 3
  definition result.cohabits_with_other_people equals true
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

### 7.5 Frontera de los 183 días (art. 11 ter.4)

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_182_Days:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_182_Days:
  # 182 días: no llega a «al menos 183 días al año» → 0,00. Frontera inferior.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 182
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_183_Days:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_183_Days:
  # 183 días exactos: «al menos 183 días» incluye el valor exacto, así que entra → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 183
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Parent_184_Days:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Parent_184_Days:
  # 184 días: por encima de la frontera → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 184
  assertion result.single_parent_family_deduction = $133.00
```

### 7.6 Frontera de 46.455,00 en tributación individual (art. 11 ter.3)

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Below_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Below_Whole:
  # u - 0,01: 46.454,99 + 0,00 = 46.454,99 <= 46.455,00 → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $46,454.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Individual_At_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Individual_At_Whole:
  # u: 46.455,00 + 0,00 = 46.455,00, que no es «importe superior a 46.455 euros» → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Above_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Above_Whole:
  # u + 0,01: 46.455,01 + 0,00 = 46.455,01 > 46.455,00 → 0,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Below_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Below_Split:
  # 30.000,00 + 16.454,99 = 46.454,99 <= 46.455,00 → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,454.99
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Individual_At_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Individual_At_Split:
  # 30.000,00 + 16.455,00 = 46.455,00 exacto → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Above_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Individual_Above_Split:
  # 30.000,00 + 16.455,01 = 46.455,01 > 46.455,00 → 0,00. Mirar solo la base general da
  # 133,00 y falla.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $16,455.01
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

### 7.7 Frontera de 61.770,00 en tributación conjunta (art. 11 ter.3)

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Below_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Below_Whole:
  # u - 0,01: 61.769,99 + 0,00 = 61.769,99 <= 61.770,00 → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $61,769.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Joint_At_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Joint_At_Whole:
  # u: 61.770,00 + 0,00 = 61.770,00, que no supera el umbral de la unidad familiar → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Above_Whole:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Above_Whole:
  # u + 0,01: 61.770,01 + 0,00 = 61.770,01 > 61.770,00 → 0,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $61,770.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Below_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Below_Split:
  # 40.000,00 + 21.769,99 = 61.769,99 <= 61.770,00 → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,769.99
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Joint_At_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Joint_At_Split:
  # 40.000,00 + 21.770,00 = 61.770,00 exacto → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.00
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Above_Split:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Joint_Above_Split:
  # 40.000,00 + 21.770,01 = 61.770,01 > 61.770,00 → 0,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $21,770.01
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_61770_In_Individual:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_61770_In_Individual:
  # El umbral de la conjunta leído en INDIVIDUAL: 61.770,00 > 46.455,00 → 0,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $61,770.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_46455_In_Joint:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_46455_In_Joint:
  # El umbral individual leído en CONJUNTA: 46.455,00 <= 61.770,00 → 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

### 7.8 Clase `negative_money` en el segundo `scope`

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Negative_Bases:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Negative_Bases:
  # -10.000,00 + (-5.000,00) = -15.000,00 <= 46.455,00 → 133,00: una renta negativa cumple
  # cualquier umbral positivo y las bases no se recortan en la entrada.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals -$10,000.00
  definition result.savings_tax_base equals -$5,000.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Mixed_Sign_Below:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Mixed_Sign_Below:
  # 50.000,00 + (-3.545,01) = 46.454,99 <= 46.455,00 → 133,00: cumple por un céntimo.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$3,545.01
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Income_Mixed_Sign_Above:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Income_Mixed_Sign_Above:
  # 50.000,00 + (-3.544,99) = 46.455,01 > 46.455,00 → 0,00: no cumple por un céntimo. Con la
  # suma en valor absoluto el resultado sería 133,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $50,000.00
  definition result.savings_tax_base equals -$3,544.99
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $0.00
```

### 7.9 Todos los requisitos a la vez

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_All_Requirements_At_Boundary:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_All_Requirements_At_Boundary:
  # Todo exactamente en la frontera: 1 descendiente, 183 días justos, sin convivencia con
  # terceros y renta 46.455,00 exactos en individual → 133,00. Si el módulo usara «>» en vez
  # de «>=» en cualquiera de los tres umbrales, aquí sale 0,00.
  definition result.dependent_descendants_count equals 1
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals $46,455.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 183
  assertion result.single_parent_family_deduction = $133.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Each_Requirement_Fails:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Each_Requirement_Fails:
  # Los cuatro requisitos incumplidos a la vez (0 descendientes, convivencia con terceros,
  # 182 días y renta 46.455,01): 0,00. Un módulo que uniera los requisitos con «or» en lugar
  # de con «and» daría 133,00.
  definition result.dependent_descendants_count equals 0
  definition result.cohabits_with_other_people equals true
  definition result.general_tax_base equals $46,455.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 182
  assertion result.single_parent_family_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Canarias_Personal_Single_Long_Cohabitation_Still_133:
  output result scope Canarias_personal_circumstances_deductions.CanariasSingleParentFamilyDeduction
scope Test_Oracle_Canarias_Personal_Single_Long_Cohabitation_Still_133:
  # Un año completo de convivencia (365 días, el máximo de 2026, que no es bisiesto) con dos
  # descendientes y renta negativa: 133,00. La deducción no crece con los días ni con la
  # capacidad económica.
  definition result.dependent_descendants_count equals 2
  definition result.cohabits_with_other_people equals false
  definition result.general_tax_base equals -$2,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  definition result.cohabitation_days_in_period equals 365
  assertion result.single_parent_family_deduction = $133.00
```

## 8. Lo que la interfaz congelada no permite observar

Dos umbrales del texto fijado no son entradas de ninguno de los dos `scope` y por tanto **no** se
prueban aquí; se dejan anotados, porque la cobertura no se puede fingir con un caso inventado:

1. **Los 8.000 euros del art. 11 ter.1.a), b) y del art. 11 ter.2.** Son un requisito de renta **del
   descendiente**, y la `catala-metadata` congelada no recibe ninguna renta de descendientes: recibe
   `dependent_descendants_count` ya calificado. Las fronteras `$7,999.99`, `$8,000.00` y `$8,000.01`
   caen del lado del llamador, y el Planner lo dejó escrito en las notas del backlog («la lista de
   descendientes … es una calificación del llamador: el módulo recibe su número y el dato de
   convivencia»). Un caso con esos importes en este fichero estaría probando una entrada que no
   existe.
2. **La salvedad de los ascendientes del art. 11 ter.1** («salvo que se trate de ascendientes que
   generen el derecho a la aplicación del mínimo por ascendientes»). Es la única excepción del texto de
   estos dos artículos y el módulo no la recibe como tal: `cohabits_with_other_people` ya la trae
   resuelta por el llamador. No hay por tanto ninguna cadena de `label` / `exception` que probar
   dentro de estos dos `scope`; lo que sí se prueba es el booleano en los dos sentidos (§7.4).

Ninguna de las dos es una contradicción con el BOE: son recortes de interfaz que el Planner congeló y
que quedan anotados como dudas de severidad baja en `docs/ticket_reports/W2-CA-12__oracle.json`.
