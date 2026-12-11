> Using CastileLaMancha_education_deductions
> Using Fiscal_types

# Tests (Oracle) — W2-CM-03 Deducciones por gastos educativos y por gastos de guardería (arts. 3 y 3 bis)

Casos del **Oracle ciego**: cada valor esperado está calculado a mano desde el texto legal fijado de
Castilla-La Mancha (`sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`, norma
`BOE-A-2014-1368`, commit `48d5294f256160c6c3bca73b014a17696f623da0`, artículos 3 y 3 bis y apartado 2
del artículo 13) y desde la `catala-metadata` congelada (huella
`7cab0255a49923085276cabbe1fdf02fdba6695c8372afdc9de75ebc09b044ca`). No se ha leído ni ejecutado el
módulo del Coder ni sus tests: si un caso falla, el hallazgo es que la implementación o la spec no
reproducen el BOE, y se escala con el cierre JSON.

## Texto de partida (cita literal)

- Art. 3.1.a): «Los contribuyentes podrán deducirse de la cuota íntegra autonómica las cantidades
  satisfechas por los gastos destinados a la adquisición de libros de texto editados para las
  enseñanzas que ofrece el sistema educativo conforme al artículo 3.2 de la Ley Orgánica 2/2006, de 3
  de mayo, de Educación, o norma que la sustituya.»
- Art. 3.1.b): «Los contribuyentes podrán deducirse el 15 por ciento de las cantidades satisfechas
  durante el período impositivo, por cada una de las actividades que se relacionan a continuación,
  desarrolladas por sus hijos o descendientes durante las etapas correspondientes a las enseñanzas que
  ofrece el sistema educativo conforme al artículo 3.2 de la Ley Orgánica 2/2006, de 3 de mayo, o norma
  que la sustituya:»
- Art. 3.2: «La cantidad total a deducir por los gastos señalados en el apartado anterior no excederá
  de las cuantías máximas que se indican a continuación:» y, en cada letra, «la cantidad resultante de
  la suma de la base imponible general y de la base imponible del ahorro menos el mínimo por
  descendientes se encuentre comprendida en los tramos que se indican a continuación».
- Art. 3.2.a).1.º: «Hasta 12.000,00 euros: 200 euros por hijo.» / «Entre 12.000,01 y 20.000,00 euros:
  100 euros por hijo.» / «Entre 20.000,01 y 25.000,00 euros: 75 euros por hijo.»
- Art. 3.2.a).2.º: «Hasta 40.000 euros: 300 euros por hijo.»
- Art. 3.2.b).1.º: «Hasta 6.500 euros: 100 euros por hijo.» / «Entre 6.500,01 y 10.000,00 euros: 75
  euros por hijo.» / «Entre 10.000,01 y 12.500,00 euros: 50 euros por hijo.»
- Art. 3.2.b).2.º: «Hasta 30.000 euros: 150 euros por hijo.»
- Art. 3.3: «Las deducciones resultantes de la aplicación de los apartados anteriores se minorarán en
  el importe de las becas y ayudas concedidas en el periodo impositivo de que se trate por la
  Administración de la Junta de Comunidades de Castilla-La Mancha, o por cualquier otra Administración
  Pública, que cubran la totalidad o parte de los gastos señalados en el apartado 1 del presente
  artículo.»
- Art. 3.4: «A los efectos de la aplicación de estas deducciones, sólo tendrán derecho a practicar la
  deducción los padres o ascendientes respecto de aquellos hijos o descendientes escolarizados que den
  derecho a la reducción prevista, en concepto de mínimo por descendientes, en el artículo 58 de la Ley
  35/2006, de 28 de noviembre.»
- Art. 3 bis.1, párrafo primero: «Los contribuyentes podrán deducirse de la cuota íntegra autonómica el
  30 por ciento de las cantidades satisfechas en el periodo impositivo por los gastos de custodia de
  hijas o hijos menores de 3 años en guarderías o centros de educación infantil, con un máximo de 500
  euros por cada hija o hijo inscrito en dichas guarderías o centros.»
- Art. 3 bis.1, párrafo tercero: «De las cantidades satisfechas se deben minorar el importe de las
  becas o ayudas obtenidas de cualquier Administración Pública que cubran todos o parte de los gastos
  de custodia. Esta minoración se aplicará de forma individual para cada hija o hijo que se beneficie
  de las becas o ayudas.»
- Art. 3 bis.2: «Cuando las hijas o los hijos que den derecho a la deducción convivan con más de un
  contribuyente, el importe de la deducción se prorrateará conforme al hecho de que aquellas o aquellos
  den derecho al mínimo por descendientes a más de un contribuyente.»
- Art. 3 bis.3: «El límite de la misma, en el período impositivo en el que la hija o el hijo cumpla los
  3 años de edad, será de 250 euros.»
- Art. 13.2: «La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4, 5
  y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo
  como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en
  tributación individual o a 36.000 euros en tributación conjunta.»

El art. 3.1.a) no fija un porcentaje; la especificación congelada toma el «100 por 100» del Manual de
Renta 2025, que es la lectura literal de «podrán deducirse … las cantidades satisfechas». El art. 13.2
no menciona el art. 3 (solo los arts. 1, 2, 2 bis, 3 bis, 4, 5 y 6), así que el límite de bases
27.000/36.000 **no** alcanza a la deducción por gastos educativos y sí a la de guardería.

## Cuentas a mano

### Art. 3 — composición antes del tope

La deducción bruta es `100 % × libros de texto + 15 % × actividades`, una sola conversión a `money`
(ADR 003 §3.c.1). Con el tope por hijo muy alto (10 hijos en el tramo de 200 dan un tope agregado de
2.000,00) la salida muestra la composición desnuda:

| Libros | Actividades | Cadena exacta | `money` |
| ---: | ---: | :--- | ---: |
| 0,01 | 0,00 | 1,00 × 0,01 | $0.01 |
| 1.000,00 | 0,00 | 1,00 × 1.000,00 | $1,000.00 |
| 0,00 | 1.000,00 | 0,15 × 1.000,00 = 150,00 | $150.00 |
| 1.000,00 | 1.000,00 | 1.000,00 + 150,00 | $1,150.00 |
| 0,00 | 0,01 | 0,0015 | $0.00 |
| 0,00 | 0,09 | 0,0135 | $0.01 |
| 0,00 | 0,10 | 0,0150 (mitad exacta, al alza) | $0.02 |
| 0,00 | 0,11 | 0,0165 | $0.02 |

### Art. 3.2 — la base de comparación y los siete tramos

La base es `base imponible general + base imponible del ahorro − mínimo por descendientes`. Se prueba
que se suman y se restan las tres entradas: 15.000,00 + 3.000,00 − 6.000,00 = 12.000,00 cae justo en el
límite del tramo de 200 por hijo. El límite pertenece al tramo inferior (ADR 003 §1.2), así que
12.000,00 da 200 y 12.000,01 da 100.

| Rama | Base | Tope por hijo | > límite superior |
| :--- | :--- | ---: | :--- |
| Conjunta, no familia numerosa | hasta 12.000,00 | 200 | 12.000,01 a 20.000,00: 100 |
| Conjunta, no familia numerosa | 20.000,01 a 25.000,00 | 75 | más de 25.000,00: sin deducción |
| Conjunta, familia numerosa | hasta 40.000,00 | 300 | más de 40.000,00: sin deducción |
| Individual, no familia numerosa | hasta 6.500,00 | 100 | 6.500,01 a 10.000,00: 75 |
| Individual, no familia numerosa | 10.000,01 a 12.500,00 | 50 | más de 12.500,00: sin deducción |
| Individual, familia numerosa | hasta 30.000,00 | 150 | más de 30.000,00: sin deducción |

En todos los casos de frontera se usan 10.000,00 de libros de texto y un hijo, de modo que la
deducción bruta (10.000,00) supera cualquier tope y la salida **es** el tope del tramo: 200,00 / 100,00
/ 75,00 / 300,00 / 100,00 / 75,00 / 50,00 / 150,00, y 0,00 al pasar el último límite de cada rama.

### Art. 3.2 — el tope es por hijo y se agrega

«200 euros por hijo» multiplica por el número de hijos con derecho (art. 3.4) y el producto se aplica
al total de todos ellos:

| Hijos | Rama | Tope por hijo | Tope agregado | Gasto | Salida |
| ---: | :--- | ---: | ---: | ---: | ---: |
| 2 | conjunta, base 0 | 200 | 400 | 500,00 | $400.00 |
| 3 | individual, base 0 | 100 | 300 | 500,00 | $300.00 |
| 10 | conjunta, base 20.000,01 | 75 | 750 | 1.000,00 | $750.00 |
| 0 | cualquiera | — | 0 | 1.000,00 | $0.00 |
| −2 | cualquiera | — | 0 | 1.000,00 | $0.00 |

### Art. 3.3 — becas y suelo en $0

El art. 3.3 minora «las deducciones resultantes de la aplicación de los apartados anteriores», es
decir la deducción ya topada por el 3.2: `max(0, min(bruta, tope agregado) − becas)`. Con el tope sin
aplicar (10 hijos, base 0, tope 2.000): 1.000,00 − 300,00 = 700,00; 1.000,00 − 1.000,00 = 0; 1.000,00
− 1.500,00 = 0 por el suelo de ADR 003 §4.1, nunca −500,00. Los importes negativos (`negative_money`)
se neutralizan con el mismo suelo: −100,00 de libros y −100,00 de actividades dan −115,00 → $0.00.

### Art. 3 bis — guardería

`max(0, 30 % × (gastos − becas))` por el total de los hijos, con dos topes por hijo: 500 y, en el
período en que el hijo cumple 3 años, 250 (art. 3 bis.3). El tope agregado es
`500 × (hijos − hijos_que_cumplen_3) + 250 × hijos_que_cumplen_3`, y después se prorratea
(art. 3 bis.2) con `1 / max(contribuyentes, 1)`.

| Gastos | Becas | Hijos | Cumplen 3 | Contribuyentes | Cadena | Salida |
| ---: | ---: | ---: | ---: | ---: | :--- | ---: |
| 1.000,00 | 0,00 | 1 | 0 | 1 | 0,30 × 1.000,00 = 300,00 | $300.00 |
| 1.600,00 | 0,00 | 1 | 0 | 1 | 480,00 | $480.00 |
| 1.666,66 | 0,00 | 1 | 0 | 1 | 499,998 < 500, al céntimo da 500,00 | $500.00 |
| 1.666,67 | 0,00 | 1 | 0 | 1 | 500,001 → tope 500 | $500.00 |
| 800,00 | 0,00 | 1 | 1 | 1 | 240,00 | $240.00 |
| 833,33 | 0,00 | 1 | 1 | 1 | 249,999 → 250,00 | $250.00 |
| 833,34 | 0,00 | 1 | 1 | 1 | 250,002 → tope 250 | $250.00 |
| 3.000,00 | 0,00 | 2 | 1 | 1 | 900,00 → tope 500 + 250 = 750 | $750.00 |
| 2.000,00 | 0,00 | 2 | 2 | 1 | 600,00 → tope 250 × 2 = 500 | $500.00 |
| 1.000,00 | 200,00 | 1 | 0 | 1 | 0,30 × 800,00 = 240,00 | $240.00 |
| 1.000,00 | 200,00 | 1 | 0 | 2 | 240,00 ÷ 2 | $120.00 |
| 1.000,00 | 0,00 | 1 | 0 | 7 | 300,00 ÷ 7 = 42,857142… | $42.86 |
| 10.000,00 | 0,00 | 1 | 0 | 2 | 3.000,00 → tope 500 → ÷ 2 | $250.00 |
| 1.000,00 | 0,00 | 1 | 0 | 0 | divisor blindado a 1 | $300.00 |
| 1.000,00 | 0,00 | 1 | 0 | −1 | divisor blindado a 1 | $300.00 |

Fronteras del 30 %: 0,01 → 0,003 → $0.00; 0,05 → 0,015 → $0.02; 0,10 → 0,03 → $0.03; 0,11 → 0,033 →
$0.03.

El tope de 500 por hijo no es alcanzable exactamente con un gasto de dos decimales (500 ÷ 0,30 =
1.666,666…), así que su frontera se prueba en el céntimo donde el producto deja de estar por debajo:
1.666,66 da 499,998 y 1.666,67 da 500,001. Con el tope de 250 la frontera es 833,33/833,34 por la misma
razón (250 ÷ 0,30 = 833,333…).

### Art. 13.2 — el límite de bases de la guardería

La base es la suma de las dos bases imponibles, **sin** restar el mínimo por descendientes (no dice
«menos el mínimo», a diferencia del art. 3.2), y el límite es «no sea superior a»: 27.000,00 en
individual y 36.000,00 en conjunta quedan dentro, y 27.000,01 o 36.000,01 quedan fuera. El límite no
depende del número de hijos ni del importe: sólo cierra la deducción a $0.00.

## Fronteras de los umbrales del backlog

| Umbral | `u−0,01` | `u` | `u+0,01` |
| :--- | :--- | :--- | :--- |
| $12,000.00 | base 11.999,99 → 200 por hijo | base 12.000,00 → 200 por hijo | base 12.000,01 → 100 por hijo |
| $20,000.00 | base 19.999,99 → 100 por hijo | base 20.000,00 → 100 por hijo | base 20.000,01 → 75 por hijo |
| $25,000.00 | base 24.999,99 → 75 por hijo | base 25.000,00 → 75 por hijo | base 25.000,01 → $0.00 |
| $40,000.00 | base 39.999,99 → 300 por hijo (conjunta FN) | base 40.000,00 → 300 por hijo | base 40.000,01 → $0.00 |
| $6,500.00 | base 6.499,99 → 100 por hijo | base 6.500,00 → 100 por hijo | base 6.500,01 → 75 por hijo |
| $10,000.00 | base 9.999,99 → 75 por hijo | base 10.000,00 → 75 por hijo | base 10.000,01 → 50 por hijo |
| $12,500.00 | base 12.499,99 → 50 por hijo | base 12.500,00 → 50 por hijo | base 12.500,01 → $0.00 |
| $30,000.00 | base 29.999,99 → 150 por hijo (individual FN) | base 30.000,00 → 150 por hijo | base 30.000,01 → $0.00 |
| $27,000.00 | base 26.999,99 → 300,00 (guardería) | base 27.000,00 → 300,00 | base 27.000,01 → $0.00 |
| $36,000.00 | base 35.999,99 → 300,00 (guardería conjunta) | base 36.000,00 → 300,00 | base 36.000,01 → $0.00 |
| $200.00 | libros 199,99 → $199.99 | libros 200,00 → $200.00 | libros 200,01 → $200.00 |
| $100.00 | tope del tramo de 12.000,01 a 20.000,00: 100,01 → $100.00 | — | — |
| $75.00 | tope del tramo de 20.000,01 a 25.000,00: 75,01 → $75.00 | — | — |
| $300.00 | tope de la rama conjunta FN: 300,01 → $300.00 | — | — |
| $50.00 | tope del tramo individual de 10.000,01 a 12.500,00: 50,01 → $50.00 | — | — |
| $150.00 | tope de la rama individual FN: 150,01 → $150.00 | — | — |
| $500.00 | gastos 1.666,66 → 499,998 → $500.00 | gastos 1.666,67 → 500,001 → $500.00 | gastos 2.000,00 → 600,00 → $500.00 |
| $250.00 | gastos 833,33 → 249,999 → $250.00 | gastos 833,34 → 250,002 → $250.00 | gastos 2.000,00 → 600,00 → $250.00 |
| 100 % | libros 0,01 → $0.01 | libros 1.000,00 con tope alto → $1,000.00 | — |
| 15 % | actividades 0,09 → 0,0135 → $0.01 | actividades 0,10 → 0,0150 → $0.02 | actividades 0,11 → 0,0165 → $0.02 |
| 30 % | gastos 0,01 → 0,003 → $0.00 | gastos 0,05 → 0,015 → $0.02 | gastos 0,11 → 0,033 → $0.03 |
| 3 años | hijo que cumple 3 años con 833,33 de gasto → $250.00 | hijo que cumple 3 años con 833,34 → $250.00 | dos hijos, uno de 3 años, 3.000,00 → $750.00 |

Los tres porcentajes no son umbrales en euros y se prueban en el céntimo donde el producto cambia de
valor redondeado, que es su frontera real. El umbral «3 años» no llega al contrato como edad: la spec
congelada lo entrega ya resuelto como `children_reaching_three_years`, así que aquí se prueba su
efecto monetario (el límite de 250 y su combinación con el de 500).

## Clases de entrada del ticket

| Clase declarada | Evidencia en este fichero |
| :--- | :--- |
| `negative_money` | `-$100.00` y `-$1,000.00` en las cantidades satisfechas de los dos `scope`: `Negative_Textbook`, `Negative_Activities`, `Negative_Both_Components` y `Negative_Expenses`. |
| `zero_divisor` | `taxpayers_sharing_deduction` a `0` y a `-1` (`Share_Zero_Divisor`, `Share_Negative_Divisor`, divisor del art. 3 bis.2 blindado con `Integer.max of (n, 1)`); `children_in_childcare` a `0` (`No_Children`) y `children_reaching_three_years` a `0` en todos los casos con 500. |

`edge_classes_strict: true` y el ticket solo declara esas dos clases; `empty_and_singleton_list` y
`boundary_dates` no se inventan: el contrato congelado de los dos `scope` no recibe ninguna lista ni
ninguna fecha (doce entradas en el primero y ocho en el segundo, todas `money`, `integer`, `boolean` o
`Fiscal_types.FilingMode`).

## Cadena de excepciones y prelación

La `catala-metadata` congelada no declara ningún `label`: los dos artículos no tienen supuestos
excluyentes que un `Conflict` pudiera hacer saltar, sino puertas y topes que se aplican en un orden que
el texto impone y que los casos fijan:

1. **Art. 13.2 (puerta de fuera, solo guardería):** por encima de 27.000,00 individual o 36.000,00
   conjunta no hay deducción aunque haya gasto y haya hijos. `Income_27000_Above` y
   `Joint_36000_Above` la fijan, y `Income_27000_Above_Joint_Allowed` demuestra que el umbral lo elige
   `filing_mode` y no es único.
2. **Art. 3.4 (segunda puerta, solo gastos educativos):** sin hijos con derecho al mínimo por
   descendientes no hay deducción: `No_Children` y `Negative_Children`.
3. **Rama de familia numerosa frente a la tabla de tres tramos (art. 3.2.a).2.º y b).2.º):** la
   condición de familia numerosa **sustituye** el cuadro, no se suma a él. `Joint_Large_Overrides_Medium_Tier`
   la fija: con base 12.000,00 y el título, la salida es 300 por hijo y no 200.
4. **Art. 3 bis.3 frente al máximo de 500:** el límite de 250 del período en que el hijo cumple 3 años
   sustituye al de 500 para ese hijo, no se acumula con él ni rebaja el de los demás:
   `Cap_250_Wide` (600,00 de 30 % recortados a 250,00) y `Cap_Mixed_Two_Children` (750,00 = 500 + 250).
5. **Art. 3.3 y 3 bis.1 (becas):** minoran después del tope de cada artículo, y el suelo en $0 se aplica
   al final (`Scholarship_Exceeds`, `Scholarship_No_Expenses`).
6. **Art. 3 bis.2 (prorrateo):** se aplica al importe ya topado. `Share_After_Cap` lo fija: 3.000,00 de
   30 % sobre 10.000,00 se recortan a 500,00 y luego se dividen entre dos, $250.00; prorratear antes del
   tope daría $500.00.
7. **Suelo en $0 (ADR 003 §4.1):** ninguna deducción en cuota es negativa; se aplica al final, sobre la
   deducción ya compuesta.

## Escala autonómica y columna «cuota íntegra»

La escala del art. 13 bis no pertenece a este ticket: su módulo es `CastileLaMancha_scale` y su ticket
`W2-CM-01`, donde están los casos de los cinco tramos en sus límites y la comprobación de la columna
«Cuota íntegra». Aquí no se duplica ni se inventa: los arts. 3 y 3 bis no contienen escala ni cuota
íntegra, solo porcentajes de gastos y topes en euros. Como comprobación de coherencia del cuadro del
BOE, y sin escribir ningún caso, la columna cierra con la suma acumulada: 12.450,00 × 9,50 % =
1.182,75; 1.182,75 + 7.750,00 × 12,00 % = 2.112,75; 2.112,75 + 15.000,00 × 15,00 % = 4.362,75;
4.362,75 + 24.800,00 × 18,50 % = 8.950,75.

Los `internal` de la spec (`income_after_descendants_allowance`, `per_child_limit`, `aggregate_limit`,
`deduction_coefficient`, `gross_deduction`, `net_deduction`, `income_limit_met`, `net_expenses`,
`sharing_share`, `deduction_before_limit`) no son aseverables desde un scope de test, así que los
topes, los porcentajes, el reparto y las puertas se fijan por la **salida** de cada escenario.

## Casos — Art. 3 (CastileLaManchaEducationExpensesDeduction)

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_All_Zero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_All_Zero:
  # Todo a cero: no hay base, ni tope, ni beca; el suelo en $0 (ADR 003 §4.1) cierra el caso.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Textbook_One_Cent:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Textbook_One_Cent:
  # Art. 3.1.a): el 100 % de un céntimo es un céntimo, y el tope de 200 no aplica.
  definition result.textbook_amounts_paid equals $0.01
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Textbook_Hundred_Percent:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Textbook_Hundred_Percent:
  # Art. 3.1.a) (Manual de Renta 2025): 100 % de 1.000,00. Tope conjunto del tramo de 0 a 12.000: 200 por hijo x 10 hijos = 2.000, no aplica.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $1,000.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activities_Fifteen_Percent:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activities_Fifteen_Percent:
  # Art. 3.1.b): 15 % de 1.000,00 = 150,00. Tope 200 x 10 = 2.000, no aplica.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals $1,000.00
  definition result.children_generating_deduction equals 10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Both_Components:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Both_Components:
  # Art. 3.1.a) y b): 1.000,00 + 15 % x 1.000,00 = 1.000,00 + 150,00 = 1.150,00. Tope 200 x 10 = 2.000, no aplica.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $1,000.00
  definition result.children_generating_deduction equals 10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $1,150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Subcent:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Subcent:
  # 15 % de 0,01 = 0,0015, por debajo del céntimo: $0.00.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals $0.01
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Below:
  # Frontera del 15 %: 0,09 x 0,15 = 0,0135 -> $0.01.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals $0.09
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.01
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Half:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Half:
  # Frontera del 15 %: 0,10 x 0,15 = 0,0150, mitad exacta al alza -> $0.02.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals $0.10
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Activity_Cent_Above:
  # Frontera del 15 %: 0,11 x 0,15 = 0,0165 -> $0.02.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals $0.11
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_12000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_12000_Below:
  # u-0,01 del umbral de 12.000,00 en conjunta sin familia numerosa: base 11.999,99, tramo 200 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $11,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_12000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_12000_Exact:
  # u del umbral de 12.000,00: el límite pertenece al tramo inferior (ADR 003 §1.2), 200 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_12000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_12000_Above:
  # u+0,01 del umbral de 12.000,00: base 12.000,01, tramo 100 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_20000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_20000_Below:
  # u-0,01 del umbral de 20.000,00: base 19.999,99, tramo 100 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $19,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_20000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_20000_Exact:
  # u del umbral de 20.000,00: base 20.000,00, tramo 100 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_20000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_20000_Above:
  # u+0,01 del umbral de 20.000,00: base 20.000,01, tramo 75 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_25000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_25000_Below:
  # u-0,01 del umbral de 25.000,00: base 24.999,99, tramo 75 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $24,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_25000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_25000_Exact:
  # u del umbral de 25.000,00: base 25.000,00, tramo 75 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_25000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_25000_Above:
  # u+0,01 del umbral de 25.000,00: el art. 3.2.a).1.º no tiene cuarto tramo, no hay deducción: $0.00.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $25,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Income_Net_Of_Allowance:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Income_Net_Of_Allowance:
  # Art. 3.2: la base es la suma de las dos bases menos el mínimo por descendientes. 15.000,00 + 3.000,00 - 6.000,00 = 12.000,00, exactamente el límite del tramo de 200.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $3,000.00
  definition result.descendants_allowance equals $6,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Income_Negative_After_Allowance:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Income_Negative_After_Allowance:
  # La resta deja la base en -4.000,00: sigue por debajo de 12.000,00, tramo de 200 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $1,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $5,000.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_40000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_40000_Below:
  # u-0,01 del umbral de 40.000,00 en conjunta con familia numerosa: base 39.999,99, 300 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $39,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_40000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_40000_Exact:
  # u del umbral de 40.000,00: base 40.000,00, 300 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $40,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_40000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_40000_Above:
  # u+0,01 del umbral de 40.000,00: el art. 3.2.a).2.º tiene un solo tramo, no hay deducción: $0.00.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $40,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_Overrides_Medium_Tier:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_Overrides_Medium_Tier:
  # La familia numerosa sustituye la tabla de tres tramos, no se acumula: con base 12.000,00 la salida es 300 por hijo y no 200.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_No_Art_13_2_Limit:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Joint_Large_No_Art_13_2_Limit:
  # El art. 13.2 (27.000 individual / 36.000 conjunta) no cita el art. 3, solo los arts. 1, 2, 2 bis, 3 bis, 4, 5 y 6: con base 38.000,00 la deducción del art. 3 sigue siendo 300 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $38,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_6500_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_6500_Below:
  # u-0,01 del umbral de 6.500,00 en individual sin familia numerosa: base 6.499,99, 100 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $6,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_6500_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_6500_Exact:
  # u del umbral de 6.500,00: base 6.500,00, 100 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $6,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_6500_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_6500_Above:
  # u+0,01 del umbral de 6.500,00: base 6.500,01, 75 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $6,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_10000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_10000_Below:
  # u-0,01 del umbral de 10.000,00: base 9.999,99, 75 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $9,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_10000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_10000_Exact:
  # u del umbral de 10.000,00: base 10.000,00, 75 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_10000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_10000_Above:
  # u+0,01 del umbral de 10.000,00: base 10.000,01, 50 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $10,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_12500_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_12500_Below:
  # u-0,01 del umbral de 12.500,00: base 12.499,99, 50 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,499.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_12500_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_12500_Exact:
  # u del umbral de 12.500,00: base 12.500,00, 50 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,500.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_12500_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_12500_Above:
  # u+0,01 del umbral de 12.500,00: el art. 3.2.b).1.º no tiene cuarto tramo, no hay deducción: $0.00.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,500.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_Large_30000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_Large_30000_Below:
  # u-0,01 del umbral de 30.000,00 en individual con familia numerosa: base 29.999,99, 150 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $29,999.99
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_Large_30000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_Large_30000_Exact:
  # u del umbral de 30.000,00: base 30.000,00, 150 por hijo.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_Large_30000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Individual_Large_30000_Above:
  # u+0,01 del umbral de 30.000,00: el art. 3.2.b).2.º tiene un solo tramo, no hay deducción: $0.00.
  definition result.textbook_amounts_paid equals $10,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $30,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_200_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_200_Below:
  # Tope de 200 por hijo, u-0,01 por el lado del gasto: 199,99 < 200, se deduce el gasto íntegro.
  definition result.textbook_amounts_paid equals $199.99
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $199.99
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_200_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_200_Exact:
  # Tope de 200 por hijo, u exacto: 200,00 de libros de texto, la deducción llega justo al tope.
  definition result.textbook_amounts_paid equals $200.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_200_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_200_Above:
  # Tope de 200 por hijo, u+0,01: 200,01 de gasto recortado a 200,00.
  definition result.textbook_amounts_paid equals $200.01
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $200.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_100:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_100:
  # Tope de 100 por hijo en el tramo conjunto de 12.000,01 a 20.000,00: 100,01 recortado a 100,00.
  definition result.textbook_amounts_paid equals $100.01
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $15,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_75:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_75:
  # Tope de 75 por hijo en el tramo conjunto de 20.000,01 a 25.000,00: 75,01 recortado a 75,00.
  definition result.textbook_amounts_paid equals $75.01
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $22,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $75.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_300:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_300:
  # Tope de 300 por hijo en el tramo conjunto de familia numerosa: 300,01 recortado a 300,00.
  definition result.textbook_amounts_paid equals $300.01
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $30,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_50:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_50:
  # Tope de 50 por hijo en el tramo individual de 10.000,01 a 12.500,00: 50,01 recortado a 50,00.
  definition result.textbook_amounts_paid equals $50.01
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $12,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $50.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_150:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_150:
  # Tope de 150 por hijo en el tramo individual de familia numerosa: 150,01 recortado a 150,00.
  definition result.textbook_amounts_paid equals $150.01
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $25,000.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals true
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_Two_Children:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_Two_Children:
  # El tope del art. 3.2 es por hijo y se multiplica por el número de hijos con derecho: 200 x 2 = 400; 500,00 de gasto recortados a 400,00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_Three_Children_Individual:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_Three_Children_Individual:
  # Tope individual de 100 por hijo x 3 hijos = 300; 500,00 recortados a 300,00.
  definition result.textbook_amounts_paid equals $500.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 3
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Individual
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_Ten_Children_Middle_Tier:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Cap_Ten_Children_Middle_Tier:
  # Tope de 75 por hijo en el tramo conjunto de 20.000,01 a 25.000,00 x 10 hijos = 750; 1.000,00 recortados a 750,00.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 10
  definition result.general_tax_base equals $20,000.01
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_No_Children:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_No_Children:
  # Art. 3.4: sin hijos o descendientes con derecho al mínimo no hay deducción aunque haya gasto: tope 0.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Children:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Children:
  # Un número de hijos negativo es un dato fuera de dominio: el tope resultante se acota en 0 y la deducción es $0.00.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals -2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_Partial:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_Partial:
  # Art. 3.3: la beca minora la deducción. Tope 200 x 10 = 2.000 no aplica; 1.000,00 - 300,00 = 700,00.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $300.00
  assertion result.education_expenses_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_Equal:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_Equal:
  # Art. 3.3: la beca cubre todo el gasto, 1.000,00 - 1.000,00 = 0.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $1,000.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_Exceeds:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_Exceeds:
  # Art. 3.3: la beca supera el gasto; el suelo en $0 impide una deducción negativa que aumentaría la cuota.
  definition result.textbook_amounts_paid equals $1,000.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 10
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $1,500.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_No_Expenses:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Scholarship_No_Expenses:
  # Art. 3.3: hay beca pero no hay gasto; la deducción es $0.00 y nunca negativa.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $500.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Textbook:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Textbook:
  # negative_money: una cantidad satisfecha negativa no genera deducción; el suelo en $0 la neutraliza.
  definition result.textbook_amounts_paid equals -$100.00
  definition result.educational_activity_amounts_paid equals $0.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Activities:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Activities:
  # negative_money: 15 % de -100,00 = -15,00, acotado en $0.
  definition result.textbook_amounts_paid equals $0.00
  definition result.educational_activity_amounts_paid equals -$100.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Both_Components:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaEducationExpensesDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Edu_Negative_Both_Components:
  # negative_money: libros -100,00 y actividades -100,00 dan -100,00 + (-15,00) = -115,00, acotado en $0.
  definition result.textbook_amounts_paid equals -$100.00
  definition result.educational_activity_amounts_paid equals -$100.00
  definition result.children_generating_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.descendants_allowance equals $0.00
  definition result.filing_mode equals Joint
  definition result.large_family_title equals false
  definition result.scholarships_and_grants_received equals $0.00
  assertion result.education_expenses_deduction = $0.00
```

## Casos — Art. 3 bis (CastileLaManchaChildcareDeduction)

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_All_Zero:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_All_Zero:
  # Todo a cero: el suelo en $0 cierra el caso.
  definition result.childcare_expenses_paid equals $0.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Thirty_Percent:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Thirty_Percent:
  # Art. 3 bis.1: 30 % de 1.000,00 = 300,00, por debajo del máximo de 500 por hijo.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_Subcent:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_Subcent:
  # 30 % de 0,01 = 0,003, por debajo del céntimo: $0.00.
  definition result.childcare_expenses_paid equals $0.01
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_One:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_One:
  # Frontera del 30 %: 0,10 x 0,30 = 0,03 -> $0.03.
  definition result.childcare_expenses_paid equals $0.10
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_Half:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_Half:
  # Frontera del 30 %: 0,05 x 0,30 = 0,0150, mitad exacta al alza -> $0.02.
  definition result.childcare_expenses_paid equals $0.05
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.02
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cent_Above:
  # Frontera del 30 %: 0,11 x 0,30 = 0,033 -> $0.03.
  definition result.childcare_expenses_paid equals $0.11
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.03
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Below:
  # Art. 13.2 en individual: u-0,01 del límite de 27.000,00 (26.999,99) deja aplicar la deducción.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $26,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Exact:
  # Art. 13.2: «no sea superior a 27.000 euros»; 27.000,00 exactos siguen dentro.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $27,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Above:
  # Art. 13.2 individual: 27.000,01 supera el límite y deja la deducción en $0.00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_Is_Sum_Of_Bases:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_Is_Sum_Of_Bases:
  # Art. 13.2: la base es la suma de la general y la del ahorro, sin restar mínimos. 20.000,00 + 7.000,00 = 27.000,00, dentro del límite.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $20,000.00
  definition result.savings_tax_base equals $7,000.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Above_Joint_Allowed:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Income_27000_Above_Joint_Allowed:
  # Art. 13.2: en conjunta el límite es 36.000,00, así que 27.000,01 de base no cierra la deducción.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $27,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Joint_36000_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Joint_36000_Below:
  # Art. 13.2 en conjunta: u-0,01 del límite de 36.000,00 (35.999,99) deja aplicar la deducción.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $35,999.99
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Joint_36000_Exact:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Joint_36000_Exact:
  # Art. 13.2: 36.000,00 exactos siguen dentro del límite conjunto.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $36,000.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Joint_36000_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Joint_36000_Above:
  # Art. 13.2 conjunta: 36.000,01 supera el límite y deja la deducción en $0.00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $36,000.01
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Joint
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Below:
  # Máximo de 500 por hijo, por debajo: 1.600,00 x 30 % = 480,00.
  definition result.childcare_expenses_paid equals $1,600.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $480.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Rounding_Reaches:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Rounding_Reaches:
  # Máximo de 500 por hijo: 1.666,66 x 30 % = 499,998; exactamente por debajo de 500, pero al céntimo da $500.00.
  definition result.childcare_expenses_paid equals $1,666.66
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Above:
  # Máximo de 500 por hijo, u+0,01: 1.666,67 x 30 % = 500,001, recortado a 500,00.
  definition result.childcare_expenses_paid equals $1,666.67
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Wide:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_500_Wide:
  # Máximo de 500 por hijo muy superado: 2.000,00 x 30 % = 600,00 recortado a 500,00.
  definition result.childcare_expenses_paid equals $2,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Below:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Below:
  # Art. 3 bis.3: hijo que cumple 3 años, 800,00 x 30 % = 240,00, por debajo del límite de 250.
  definition result.childcare_expenses_paid equals $800.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $240.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Near:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Near:
  # Art. 3 bis.3 al céntimo: 833,33 x 30 % = 249,999, que al céntimo es el límite de 250,00.
  definition result.childcare_expenses_paid equals $833.33
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Above:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Above:
  # Art. 3 bis.3 u+0,01 por el lado del gasto: 833,34 x 30 % = 250,002, recortado a 250,00.
  definition result.childcare_expenses_paid equals $833.34
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Wide:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_250_Wide:
  # Art. 3 bis.3 muy superado: 2.000,00 x 30 % = 600,00 recortado a 250,00 (y no a 500,00).
  definition result.childcare_expenses_paid equals $2,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_Mixed_Two_Children:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_Mixed_Two_Children:
  # Art. 3 bis.1 y 3 bis.3: dos hijos, uno de ellos cumple 3 años; el máximo agregado es 500 + 250 = 750 y 3.000,00 x 30 % = 900,00 queda recortado a 750,00.
  definition result.childcare_expenses_paid equals $3,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 2
  definition result.children_reaching_three_years equals 1
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $750.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_Mixed_All_Three_Years:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Cap_Mixed_All_Three_Years:
  # Art. 3 bis.3: dos hijos que cumplen 3 años, máximo agregado 250 x 2 = 500; 2.000,00 x 30 % = 600,00 recortado a 500,00.
  definition result.childcare_expenses_paid equals $2,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 2
  definition result.children_reaching_three_years equals 2
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $500.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_No_Children:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_No_Children:
  # Sin hijos inscritos no hay deducción: el máximo agregado es 0 y el gasto no se computa.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 0
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Negative_Children:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Negative_Children:
  # Un número de hijos negativo es un dato fuera de dominio: el máximo agregado se acota en 0 y la deducción es $0.00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals -1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Two:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Two:
  # Art. 3 bis.2: dos contribuyentes con derecho al mínimo, 300,00 / 2 = 150,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $150.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Three:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Three:
  # Art. 3 bis.2: tres contribuyentes, 300,00 / 3 = 100,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 3
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $100.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Seven:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Seven:
  # Art. 3 bis.2: siete contribuyentes, 300,00 / 7 = 42,857142..., un solo redondeo -> $42.86.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 7
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $42.86
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Zero_Divisor:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Zero_Divisor:
  # zero_divisor: el divisor del art. 3 bis.2 se blinda con Integer.max of (n, 1); con 0 el importe es el íntegro del hijo, $300.00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 0
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Negative_Divisor:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_Negative_Divisor:
  # zero_divisor: un divisor negativo también se blinda a 1; el importe es el íntegro del hijo, $300.00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals -1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $300.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_After_Cap:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Share_After_Cap:
  # El art. 3 bis.2 prorratea «el importe de la deducción», es decir el ya topado: máximo 500,00 y 500,00 / 2 = 250,00 (prorratear antes del tope daría 500,00).
  definition result.childcare_expenses_paid equals $10,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $250.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_Partial:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_Partial:
  # Art. 3 bis.1: las becas minoran las cantidades satisfechas. (1.000,00 - 200,00) x 30 % = 240,00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $200.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $240.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_Equal:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_Equal:
  # Art. 3 bis.1: la beca cubre todo el gasto; 0 x 30 % = 0.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $1,000.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_Exceeds:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_Exceeds:
  # Art. 3 bis.1: la beca supera el gasto; el suelo en $0 impide una deducción negativa.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $1,500.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_With_Share:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Scholarship_With_Share:
  # Art. 3 bis.1 y 3 bis.2 en cadena: (1.000,00 - 200,00) x 30 % = 240,00, entre dos contribuyentes -> $120.00.
  definition result.childcare_expenses_paid equals $1,000.00
  definition result.childcare_scholarships_received equals $200.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 2
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $120.00
```

```catala
#[test]
declaration scope Test_Oracle_CastileLaMancha_W2CM03_Care_Negative_Expenses:
  output result scope CastileLaMancha_education_deductions.CastileLaManchaChildcareDeduction
scope Test_Oracle_CastileLaMancha_W2CM03_Care_Negative_Expenses:
  # negative_money: unas cantidades satisfechas negativas no generan deducción; el suelo en $0 las neutraliza.
  definition result.childcare_expenses_paid equals -$1,000.00
  definition result.childcare_scholarships_received equals $0.00
  definition result.children_in_childcare equals 1
  definition result.children_reaching_three_years equals 0
  definition result.taxpayers_sharing_deduction equals 1
  definition result.general_tax_base equals $0.00
  definition result.savings_tax_base equals $0.00
  definition result.filing_mode equals Individual
  assertion result.childcare_deduction = $0.00
```

## Cierre

94 escenarios: 57 del art. 3 y 37 del art. 3 bis. `clerk typecheck` es la puerta de este rol; no se ha
ejecutado `clerk test` porque el módulo se escribe en paralelo y las aserciones fallarían por
construcción. El cruce contra la implementación corresponde a la auditoría *streaming*.
