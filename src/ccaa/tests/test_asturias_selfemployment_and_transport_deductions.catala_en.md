> Using Asturias_selfemployment_and_transport_deductions
> Using Fiscal_types

# Tests (Coder) — W2-AS-12 Establecimiento como autónomos y gastos de transporte público en concejos en riesgo de despoblamiento (arts. 14 quinquies y 14 sexies)

Los umbrales en dinero del ticket se prueban en `u - 0,01`, `u` y `u + 0,01`, cada punto con su
importe literal en los bloques `catala` de abajo:

| Umbral | Precepto | Casos |
| :--- | :--- | :--- |
| `$35,000.00` | art. 14 quinquies.5 y 14 sexies.5, tributación individual | `$34,999.99`, `$35,000.00`, `$35,000.01` |
| `$45,000.00` | art. 14 quinquies.5 y 14 sexies.5, tributación conjunta | `$44,999.99`, `$45,000.00`, `$45,000.01` |
| `$100.00` | art. 14 sexies.1, «con el límite de 100 euros» | `$99.99`, `$100.00`, `$100.01` |
| `$300.00` | art. 14 sexies.2, «con el límite de 300 euros» por descendiente | `$299.99`, `$300.00`, `$300.01` |
| `10 %` | art. 14 sexies.2, «el 10 por ciento de los gastos de transporte originados» | `$1,000.00` de gasto dan `$100.00` |

El importe de `$1,000.00` del art. 14 quinquies.1 no es un umbral sino la cuantía fija: se prueba en
`$0.00` (sin contribuyentes con derecho) y `$1,000.00`, y se multiplica por el número de
contribuyentes en la conjunta (`$2,000.00` con dos). Los dos límites de renta se miden sobre la
**suma** de las bases imponibles general y del ahorro y con el operador `<=` (ADR 003 §1.1), así que
sus tres fronteras se prueban con la base general sola y con las dos bases repartidas, y se comprueba
además que el umbral de 35.000 no se aplica en conjunta ni el de 45.000 en individual. El importe
`$0` se prueba en `$0` y en `$0.01`.

El tope de 100 euros del art. 14 sexies.1 tiene además una frontera propia que no es la del importe
literal: en tributación conjunta el límite se multiplica por el número de contribuyentes con derecho
(art. 14 sexies.2, cuarto párrafo), de modo que con dos contribuyentes el límite es de 200,00 euros y
la deducción es el mínimo entre ese límite y los gastos efectivos. El tope de 300 euros del art. 14
sexies.2 es **por descendiente** y no de la suma, así que su frontera superior `$300.01` solo se
alcanza sumando dos descendientes que no agotan el suyo (`$300.00` + `$0.01`).

Las clases de entrada del ticket se cubren así: `empty_and_singleton_list` con la lista vacía
(`$0.00` de deducción) y con listas de un solo descendiente; `negative_money` con un gasto de abonos
negativo, con un gasto de descendiente negativo —que el `Decimal.max` deja en `0,00` en lugar de
restar de los demás— y con una base imponible general negativa, que se conserva con su signo y no
retira el derecho (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1); y `zero_divisor` con las bases imponibles
a `$0.00` y con `entitled_taxpayers = 0`, que es el contador del artículo —el módulo no divide por él,
solo lo multiplica— y que aporta `$0.00`.

Los importes esperados están calculados a mano desde los dos artículos, sin ejecutar el módulo. Toda
la cadena del art. 14 sexies se compone en `decimal` y se convierte a `money` una sola vez (ADR 003
§3.d.1), de modo que el 10 % de un gasto con fracción de céntimo se redondea al céntimo más próximo,
medio céntimo al alza.

## Art. 14 quinquies.5 — el límite de 35.000 euros en tributación individual

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Individual_34_999_99:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Individual_34_999_99:
  # Frontera inferior del límite individual: 34.999,99 euros de base imponible están un céntimo por
  # debajo de los 35.000 del art. 14 quinquies.5 y la deducción se practica entera.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $34,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Individual_35_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Individual_35_000_00:
  # El límite exacto: «no resulte superior a 35.000 euros» es `<=` (ADR 003 §1.1), así que 35.000,00
  # euros de base imponible dan derecho.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Individual_35_000_01:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Individual_35_000_01:
  # Frontera superior del límite individual: con 35.000,01 euros de base imponible se pierde el
  # derecho y la deducción es cero, aunque se cumplan los requisitos del apartado 1.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Individual_Suma_De_Las_Dos_Bases:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Individual_Suma_De_Las_Dos_Bases:
  # Lo que se compara con el umbral es la suma de las dos bases imponibles (ADR 007 §7): 20.000,00 +
  # 15.000,00 son los 35.000,00 del límite y la deducción se practica. Con la base general sola
  # (20.000,00) el caso no discriminaría.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $15,000.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Individual_No_Aplica_El_Limite_Conjunto:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Individual_No_Aplica_El_Limite_Conjunto:
  # El precepto fija dos umbrales, uno por modalidad: en individual, 45.000,00 euros de base imponible
  # superan los 35.000 y no dan derecho, aunque estén justo en el umbral de la conjunta.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $45,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $0.00
```

## Art. 14 quinquies.5 — el límite de 45.000 euros en tributación conjunta y la multiplicación

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Conjunta_44_999_99:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Conjunta_44_999_99:
  # Frontera inferior del límite conjunto con dos contribuyentes con derecho: 44.999,99 euros dan
  # derecho y el importe se multiplica por dos (art. 14 quinquies.5), 2.000,00 euros.
  definition result.entitled_taxpayers equals 2
  definition result.general_tax_base equals $44,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Conjunta_45_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Conjunta_45_000_00:
  # El límite exacto en conjunta con las dos bases repartidas: 22.500,00 + 22.500,00 son los 45.000,00
  # del límite y hay derecho.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $22,500.00
  definition result.savings_tax_base equals $22,500.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Conjunta_45_000_01:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Conjunta_45_000_01:
  # Frontera superior del límite conjunto: con 45.000,01 euros no hay deducción.
  definition result.entitled_taxpayers equals 2
  definition result.general_tax_base equals $45,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Conjunta_No_Aplica_El_Limite_Individual:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Conjunta_No_Aplica_El_Limite_Individual:
  # El mismo caso que en individual se pierde el derecho, en conjunta lo conserva: 35.000,01 euros
  # están por debajo de los 45.000 del umbral conjunto. Prueba que el umbral depende de
  # `filing_mode` y que no se aplica un único tope por declaración.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Multiplicacion_Por_Contribuyente:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Multiplicacion_Por_Contribuyente:
  # Art. 14 quinquies.5: «el importe de la misma será el resultado de multiplicar la deducción de
  # 1.000 euros por el número de contribuyentes con derecho a deducción». Con dos contribuyentes son
  # 2.000,00 euros y no 500,00: es una multiplicación, no un prorrateo.
  definition result.entitled_taxpayers equals 2
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $2,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Sin_Contribuyentes_Con_Derecho:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Sin_Contribuyentes_Con_Derecho:
  # Clase `zero_divisor`: `entitled_taxpayers` es el contador del artículo y no un divisor, así que
  # un 0 no rompe nada, pero tampoco puede producir 1.000 euros. Extremo inferior del importe.
  definition result.entitled_taxpayers equals 0
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.new_self_employment_deduction = $0.00
```

## Art. 14 quinquies — extremos del importe y entradas fuera de dominio

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Base_Cero:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Base_Cero:
  # Clase `zero_divisor`: base imponible de 0,00 euros. El límite de renta se cumple de sobra y la
  # deducción es la cuantía entera; el cero no divide nada porque el artículo no prorratea.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Primer_Centimo:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Primer_Centimo:
  # El escalón inmediatamente superior al cero: 0,01 euros de base imponible no cambian el importe, que
  # depende del número de contribuyentes y no de la base.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals $0.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Quinquies5_Base_Negativa:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasNewSelfEmploymentDeduction
scope Test_W2AS12_Art14Quinquies5_Base_Negativa:
  # Clase `negative_money` en las bases: una base imponible general negativa se conserva con su signo
  # (arts. 48.a y 50.3 LIRPF, ADR 003 §4.1) y el límite se cumple igual, así que el derecho a la
  # deducción se mantiene y el importe no se recorta por la base.
  definition result.entitled_taxpayers equals 1
  definition result.general_tax_base equals -$1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.new_self_employment_deduction = $1,000.00
```

## Art. 14 sexies.1 — el límite de 100 euros de los abonos

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies1_Abonos_99_99:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies1_Abonos_99_99:
  # Frontera inferior del límite de 100 euros: los gastos efectivos (99,99) están por debajo del
  # límite y se deducen enteros, sin descendientes.
  definition result.transport_pass_expenses equals $99.99
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $99.99
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies1_Abonos_100_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies1_Abonos_100_00:
  # El límite exacto: 100,00 euros de gasto son los 100 del art. 14 sexies.1 y se deducen enteros.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies1_Abonos_100_01:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies1_Abonos_100_01:
  # Frontera superior del límite en tributación individual: un céntimo más de gasto ya no se deduce,
  # porque el límite es de 100 euros por contribuyente y en individual hay uno.
  definition result.transport_pass_expenses equals $100.01
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies1_Conjunta_Dos_Contribuyentes:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies1_Conjunta_Dos_Contribuyentes:
  # Art. 14 sexies.2, cuarto párrafo: en tributación conjunta el límite de 100 euros se multiplica por
  # el número de contribuyentes con derecho. Con dos contribuyentes el límite es de 200,00 euros y
  # 250,00 de gasto se recortan a ese límite.
  definition result.transport_pass_expenses equals $250.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies1_Conjunta_Limite_De_Gastos_Efectivos:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies1_Conjunta_Limite_De_Gastos_Efectivos:
  # «Siempre con el límite de los gastos efectivos en los que se haya incurrido» (art. 14 sexies.2,
  # cuarto párrafo): con dos contribuyentes el límite es de 200,00 euros, pero solo se han gastado
  # 150,00 y se deducen 150,00, no los 200 del límite.
  definition result.transport_pass_expenses equals $150.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies1_Conjunta_Un_Solo_Contribuyente:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies1_Conjunta_Un_Solo_Contribuyente:
  # La multiplicación del cuarto párrafo opera «si más de un contribuyente de la unidad familiar
  # cumpliese los requisitos»: con un solo contribuyente con derecho en la conjunta el límite sigue
  # siendo de 100,00 euros aunque se tribute conjuntamente.
  definition result.transport_pass_expenses equals $250.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $100.00
```

## Art. 14 sexies.2 — el 10 % de los gastos de cada descendiente y su tope de 300 euros

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Descendiente_299_99:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Descendiente_299_99:
  # Frontera inferior del tope de 300 euros: el 10 % de 2.999,90 euros son 299,99 y el tope todavía
  # no muerde.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$2,999.90]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $299.99
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Descendiente_300_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Descendiente_300_00:
  # El tope exacto: el 10 % de 3.000,00 euros son los 300,00 del art. 14 sexies.2 y no se recortan.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,000.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Descendiente_Tope_Muerde:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Descendiente_Tope_Muerde:
  # Un céntimo más de gasto ya no cambia la deducción: el 10 % de 3.000,10 euros son 300,01, que el
  # tope del apartado 2 deja en 300,00. El incremento de un descendiente nunca pasa de 300,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,000.10]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $300.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Tope_Por_Descendiente_No_Por_Deduccion:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Tope_Por_Descendiente_No_Por_Deduccion:
  # Frontera superior del tope: 300,01 euros de incremento no los da un solo descendiente —el tope lo
  # impide—, pero sí la suma de dos que no agotan el suyo: 300,00 + 10 % de 0,10 (0,01). El tope es de
  # cada descendiente y no de la deducción entera.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,000.00; $0.10]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $300.01
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Diez_Por_Ciento:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Diez_Por_Ciento:
  # El tipo del art. 14 sexies.2: el 10 por ciento de 1.000,00 euros de gasto son 100,00 euros, muy por
  # debajo del tope de 300. Fija el porcentaje sin que el límite lo enmascare.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,000.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Dos_Descendientes:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Dos_Descendientes:
  # Cada descendiente aporta su 10 %: 100,00 por el primero y 50,00 por el segundo suman 150,00. El
  # tope de 300 es de cada uno y no de la suma.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,000.00; $500.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Redondeo_Unico_Al_Centimo:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Redondeo_Unico_Al_Centimo:
  # El 10 % de 1.234,56 euros es 123,456: la cadena se arrastra en `decimal` y se redondea una sola vez
  # al céntimo más próximo, medio céntimo al alza, así que la deducción es 123,46 (ADR 003 §3.d.1).
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,234.56]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $123.46
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies2_Abonos_Mas_Descendientes:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies2_Abonos_Mas_Descendientes:
  # Los dos sumandos del precepto: los 100,00 euros de los abonos del apartado 1 —aquí en su límite—
  # más los 300,00 del descendiente que agota el tope del apartado 2 suman 400,00. La deducción no
  # está topada en 300 ni en 100: cada sumando tiene su propio límite.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$3,000.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $400.00
```

## Art. 14 sexies — clases de entrada y extremos del importe

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies_Lista_Vacia:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies_Lista_Vacia:
  # Clase `empty_and_singleton_list`: sin descendientes que cursen estudios fuera del concejo la lista
  # llega vacía y solo cuenta el sumando de los abonos, aquí nulo. Suma de lista vacía es 0,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies_Lista_De_Un_Elemento:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies_Lista_De_Un_Elemento:
  # Clase `empty_and_singleton_list`, extremo superior con un solo descendiente: 10 % de 500,00 son
  # 50,00, sin llegar al tope de 300.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$500.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $50.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies_Abonos_Cero:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies_Abonos_Cero:
  # Extremo inferior del importe: sin gasto en abonos y sin descendientes la deducción es 0,00. El
  # escalón siguiente se prueba en 0,01.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies_Primer_Centimo:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies_Primer_Centimo:
  # El primer céntimo de deducción: 0,01 euros de gasto en abonos, por debajo del límite de 100, se
  # deducen enteros.
  definition result.transport_pass_expenses equals $0.01
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.01
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies_Abonos_Negativos_Acotados_En_Cero:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies_Abonos_Negativos_Acotados_En_Cero:
  # Clase `negative_money`: un gasto de abonos negativo es una entrada fuera de dominio y aporta 0,00
  # en lugar de restar del incremento del descendiente, que aporta sus 100,00 (ADR 003 §4.1).
  definition result.transport_pass_expenses equals -$50.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,000.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies_Descendiente_Negativo_Acotado_En_Cero:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies_Descendiente_Negativo_Acotado_En_Cero:
  # Clase `negative_money`: un gasto de descendiente negativo aporta 0,00 —el suelo se aplica a cada
  # sumando por separado (ADR 003 §4.1)— y el otro descendiente aporta sus 100,00.
  definition result.transport_pass_expenses equals $0.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [-$100.00; $1,000.00]
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies_Base_Cero:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies_Base_Cero:
  # Clase `zero_divisor`: base imponible de 0,00 euros. El límite de renta del art. 14 sexies.5 se
  # cumple y la deducción se practica entera.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```

## Art. 14 sexies.5 — el límite de renta

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies5_Individual_35_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies5_Individual_35_000_00:
  # El límite individual del art. 14 sexies.5, en el valor exacto: 35.000,00 euros de suma de bases dan
  # derecho a la deducción de los abonos.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $35,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies5_Individual_35_000_01:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies5_Individual_35_000_01:
  # Un céntimo por encima del límite individual retira el derecho a la deducción entera, también a la
  # de los descendientes.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals [$1,000.00]
  definition result.general_tax_base equals $35,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.public_transport_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies5_Conjunta_45_000_00:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies5_Conjunta_45_000_00:
  # El límite conjunto en el valor exacto, con las dos bases repartidas: 40.000,00 + 5.000,00 son los
  # 45.000,00 del art. 14 sexies.5 y hay derecho.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 1
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.00
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $100.00
```

```catala
#[test]
declaration scope Test_W2AS12_Art14Sexies5_Conjunta_45_000_01:
  output result scope Asturias_selfemployment_and_transport_deductions.AsturiasPublicTransportDeduction
scope Test_W2AS12_Art14Sexies5_Conjunta_45_000_01:
  # Frontera superior del límite conjunto: con 45.000,01 euros de suma no hay deducción.
  definition result.transport_pass_expenses equals $100.00
  definition result.entitled_taxpayers equals 2
  definition result.descendants_studying_outside_council_expenses equals []
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $5,000.01
  definition result.filing_mode equals Joint
  assertion result.public_transport_deduction = $0.00
```
