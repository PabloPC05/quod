> Module Asturias_emancipation_and_vital_expenses_deductions
> Using Fiscal_types

# W2-AS-15 — Emancipación de jóvenes y gastos vitales de los contribuyentes de hasta 35 años (arts. 14 terdecies y 14 sexdecies)

Las dos deducciones de la cuota íntegra autonómica asturiana que se dirigen al contribuyente joven:
la emancipación (art. 14 terdecies) y los gastos vitales (art. 14 sexdecies) del Decreto
Legislativo 2/2014. Cada `scope` calcula y publica su propio importe; la aplicación a la cuota
líquida autonómica, las incompatibilidades y su suma son del ticket de cierre `W2-AS-20` (ADR 004
§2).

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md` (norma
`CCAA_ASTURIAS` del `sources/MANIFEST.json`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`).

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **La edad se mide a la fecha de la emancipación, no a la del devengo.** El art. 14 terdecies.1
   habla de «contribuyentes de hasta 35 años de edad que se emancipen durante el ejercicio
   impositivo» y el Manual práctico de Renta 2025 precisa que la deducción se aplica también en el
   ejercicio en que se cumplen los 36 años si la emancipación y los gastos son anteriores a esa
   edad. El contrato congelado recibe por eso `taxpayer_age_at_emancipation`, que el llamador
   calcula con `Fiscal_types.CompletedAge` a la fecha del hecho (ADR 003 §1.3).
2. **«De hasta N años» es `<= N`.** El techo de 35 años entra y el de 36 queda fuera (ADR 002 y
   ADR 003 §1.3). La frontera se prueba en 34, 35 y 36 años cumplidos.
3. **La base imponible es la suma de las dos bases con su signo.** «Base imponible» es la suma de
   la base imponible general y de la del ahorro (arts. 48.a y 50.3 LIRPF) y una base general
   negativa se conserva para comparar (ADR 003 §4.1). «No resulte superior a» y «no resulte
   superior a 28.000 euros anuales» son `<=` (ADR 003 §1.1): el importe exacto conserva el derecho
   y el céntimo siguiente lo retira.
4. **El art. 14 terdecies tiene un umbral por modalidad y el art. 14 sexdecies uno solo por
   declaración.** El primero fija 35.000 euros en tributación individual y 45.000 en conjunta; el
   segundo no distingue modalidades y el Manual práctico de Renta 2025 confirma que los 28.000 se
   miden sobre «la suma de las bases imponibles general y del ahorro, casillas [0435] y [0460] de la
   declaración», esto es, una vez por declaración (ADR 007 §7). La consecuencia se acepta: en
   tributación conjunta la unidad familiar puede perder la deducción por la base agregada de uno
   solo de sus miembros.
5. **El tope de los gastos vitales es por contribuyente, no por declaración.** El mismo apartado del
   Manual precisa que en la conjunta «el límite anterior se aplicará para cada uno de ellos y no por
   declaración»; el `scope` modela a un contribuyente, así que su tope se aplica una vez por
   contribuyente por construcción.
6. **Los tramos de edad del art. 14 sexdecies.2 son hasta 25, de 26 a 30 y de 31 a 35 años.** El
   texto solapa el año 30 («entre los 26 y los 30» y «entre los 30 y los 35») y el Manual práctico de
   Renta 2025 resuelve el solape y la movilidad de tramos dentro del ejercicio: el año 30 se queda en
   el tramo inferior y quien atraviesa dos tramos aplica el importe máximo de mayor cuantía. Las dos
   precisiones se satisfacen recibiendo la menor edad cumplida del contribuyente en el período
   (`youngest_completed_age_in_period`), que ya trae el tramo más favorable.
7. **El art. 14 terdecies solo dice «una deducción de hasta 1.000 euros».** El Manual práctico de
   Renta 2025 concreta que es el 100 por cien de los gastos directamente vinculados a la emancipación
   —mobiliario, transporte, arrendamiento o adquisición de vivienda— con un máximo de 1.000 euros por
   contribuyente; sin esa lectura el `scope` no tendría base a la que aplicar el tope. Los gastos
   llegan ya depurados por el llamador y la deducción es el importe satisfecho acotado por arriba al
   tope legal y por abajo a `$0`, con un solo `Money.min` sobre céntimos exactos y un solo suelo
   (ADR 003 §3.d.1 y §4.1).
8. **Sin derecho, importe cero y ninguna condición negativa.** Cada deducción se modela con una regla
   base de `$0` y la concesión como `exception` bajo una condición positiva, sin ningún `not` en
   `under condition` (AGENTS.md §1.2).
9. **Los requisitos que el módulo no puede comprobar son hechos del llamador.** Que la emancipación
   se haya producido en el ejercicio, que sea la primera, que el contribuyente no haya retornado al
   hogar familiar antes de tres años (art. 14 terdecies.2 y .3), que los gastos vitales sean de las
   letras a) a f) del art. 14 sexdecies.1 y su acreditación documental (art. 14 terdecies.5 y 14
   sexdecies.3) entran como datos ya resueltos (ADR 003 §4.2).

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/asturias.json`, huella
`133e7b8c6c5d2f59f5d4c96b1e93663c87d0f046c3dfc6c1441c29ee146918f9`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration scope AsturiasEmancipationDeduction:
  # Art. 14 terdecies.1: los contribuyentes de hasta 35 años que se emancipen durante el
  # ejercicio pueden aplicar una deducción de hasta 1.000 euros. El Manual práctico de Renta
  # 2025 concreta la lectura: es el 100 por ciento de los gastos directamente vinculados a
  # la emancipación —mobiliario, transporte, arrendamiento o adquisición de vivienda—, con
  # un importe máximo de 1.000 euros por contribuyente, y se aplica también en el ejercicio
  # en que se cumplen los 36 años si la emancipación y los gastos son anteriores al
  # cumplimiento de esa edad, de modo que la condición de edad se mide a la fecha de la
  # emancipación (`taxpayer_age_at_emancipation`). Art. 14 terdecies.3: se aplica una única
  # vez, en el ejercicio de la primera emancipación. Art. 14 terdecies.4: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta.
  input emancipation_expenses content money
  input taxpayer_age_at_emancipation content integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal annual_cap content money
  output emancipation_deduction content money

declaration scope AsturiasVitalExpensesDeduction:
  # Art. 14 sexdecies.1: el importe de las cantidades satisfechas en el ejercicio en
  # concepto de gastos de vivienda y suministros, educativos, de transporte y movilidad, en
  # tecnología, deportivos y culturales, para los contribuyentes de hasta 35 años cuya base
  # imponible no resulte superior a 28.000 euros anuales. Art. 14 sexdecies.2: el importe
  # máximo es de 2.000 euros hasta 25 años, 1.500 entre 26 y 30 años y 1.000 entre 30 y 35
  # años. El Manual práctico de Renta 2025 resuelve el solape del tramo de 30 años y la
  # movilidad de tramos dentro del ejercicio: el requisito de edad se refiere a la fecha del
  # hecho que da derecho a la deducción, quien se encuentre en dos tramos durante el
  # ejercicio aplica el importe máximo de mayor cuantía y en tributación conjunta el límite
  # se aplica a cada contribuyente y no por declaración. Las tres precisiones se satisfacen
  # recibiendo la menor edad cumplida del contribuyente en el período.
  input vital_expenses content money
  input youngest_completed_age_in_period content integer
  input general_tax_base content money
  input savings_tax_base content money
  internal income_limit_met content boolean
  internal maximum_deduction content money
  output vital_expenses_deduction content money
```

## Artículo 14 terdecies. Deducción por emancipación de jóvenes de hasta 35 años de edad

###### Artículo 14 terdecies. Deducción por emancipación de jóvenes de hasta 35 años de edad.

1\. Los contribuyentes de hasta 35 años de edad que se emancipen durante el ejercicio impositivo podrán aplicar una deducción de hasta 1.000 euros.

2\. Se entenderá que se lleva a cabo la emancipación en el ejercicio en que el contribuyente deja de convivir con sus ascendientes y traslada su domicilio a una nueva vivienda habitual situada en el Principado de Asturias que ocupará en régimen de propiedad o arrendamiento. Se perderá el derecho de deducción en el supuesto en el que el contribuyente retorne al hogar familiar antes de que transcurran tres años.

3\. La deducción podrá aplicarse una única vez en el ejercicio en que se lleve a cabo la primera emancipación.

4\. Sólo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

5\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

- <small>Se añade por el art. 38.18 de la Ley 10/2022, de 30 de diciembre. [Ref. BOE-A-2023-3293](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-3293)</small>

## Artículo 14 sexdecies. Deducción por los gastos vitales en que incurran los contribuyentes de hasta 35 años

###### Artículo 14 sexdecies. Deducción por los gastos vitales en que incurran los contribuyentes de hasta 35 años.

1\. Los contribuyentes de hasta 35 años de edad cuya base imponible no resulte superior a 28.000 euros anuales, podrán deducirse el importe de las cantidades satisfechas en concepto de:

a) Gastos de vivienda y suministros asociados a la misma.

b) Gastos educativos.

c) Gastos de transporte y movilidad.

d) Gastos en tecnología.

e) Gastos deportivos.

f) Gastos culturales.

2\. El importe máximo de la deducción será de:

2.000 euros para los contribuyentes de hasta 25 años.

1.500 euros para los contribuyentes con edades comprendidas entre los 26 y los 30 años.

1.000 euros para los contribuyentes con edades comprendidas entre los 30 y los 35 años.

3\. En su caso, la acreditación documental de los gastos que generen derecho a deducción deberá realizarse mediante factura o cualquier otro medio del tráfico jurídico o económico admitido en Derecho.

- <small>Se añade por el 39.6 de la Ley 8/2024, de 27 de diciembre. [Ref. BOE-A-2025-3124](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-3124)</small>

```catala
scope AsturiasEmancipationDeduction:
  # -- emancipation_expenses: gastos directamente vinculados a la emancipación del art. 14
  #    terdecies.1 en la lectura del Manual práctico de Renta 2025 (mobiliario, transporte,
  #    arrendamiento o adquisición de la vivienda), ya depurados por el llamador.
  # -- taxpayer_age_at_emancipation: edad cumplida del contribuyente a la fecha de la emancipación,
  #    calculada por el llamador con `Fiscal_types.CompletedAge` (ADR 003 §1.3).
  # -- general_tax_base y savings_tax_base: bases imponibles general y del ahorro del período
  #    (arts. 48.a y 50.3 LIRPF, W1-13), con su signo.
  # -- filing_mode: modalidad de la declaración (`Individual` o `Joint`), que elige el umbral del
  #    art. 14 terdecies.4.

  # Art. 14 terdecies.4: «cuya base imponible no resulte superior a 35.000 euros en tributación
  # individual ni a 45.000 euros en tributación conjunta». La base imponible es la suma de la general
  # y la del ahorro, que se conservan con su signo (ADR 003 §4.1), y «no resulte superior a» es `<=`
  # (ADR 003 §1.1): el importe exacto conserva el derecho y el céntimo siguiente lo retira.
  definition income_limit_met equals
    (general_tax_base + savings_tax_base) <= (if filing_mode = Individual then $35,000 else $45,000)

  # Art. 14 terdecies.1: «una deducción de hasta 1.000 euros», que el Manual práctico de Renta 2025
  # concreta como máximo de 1.000 euros por contribuyente (nota 7).
  definition annual_cap equals $1,000

  # Regla general del art. 14 terdecies: sin emancipación de un contribuyente de hasta 35 años con
  # la base imponible dentro del límite del apartado 4 no hay deducción.
  label no_right_to_emancipation_deduction_art_14_terdecies
  definition emancipation_deduction equals $0

  # Art. 14 terdecies.1 y .4: el 100 por cien de los gastos, con el tope de 1.000 euros, para el
  # contribuyente de hasta 35 años en la fecha de la emancipación cuya base imponible no supera el
  # umbral de su modalidad. La edad entra como `<= 35` (ADR 002 y ADR 003 §1.3), de modo que el
  # ejercicio en que se cumplen los 36 años sigue teniendo derecho si la emancipación fue anterior.
  # El importe es el gasto acotado al tope y con suelo `$0`: la deducción en cuota nunca es negativa
  # aunque el llamador entregue un gasto negativo, y el suelo no vence al tope positivo (ADR 003
  # §4.1). Un solo `Money.min` sobre céntimos exactos, sin productos ni divisiones (ADR 003 §3.d.1).
  label emancipation_deduction_art_14_terdecies
  exception no_right_to_emancipation_deduction_art_14_terdecies
  definition emancipation_deduction
  under condition
    taxpayer_age_at_emancipation <= 35
    and income_limit_met
  consequence equals
    Money.max of $0, (Money.min of (emancipation_expenses, annual_cap))

scope AsturiasVitalExpensesDeduction:
  # -- vital_expenses: cantidades satisfechas en el ejercicio por los gastos de las letras a) a f)
  #    del art. 14 sexdecies.1 (vivienda y suministros, educativos, transporte y movilidad,
  #    tecnología, deportivos y culturales), ya depuradas por el llamador.
  # -- youngest_completed_age_in_period: menor edad cumplida del contribuyente en el período, que
  #    fija el tramo del art. 14 sexdecies.2 y satisface las precisiones del Manual (nota 6).
  # -- general_tax_base y savings_tax_base: bases imponibles general y del ahorro de la declaración
  #    (arts. 48.a y 50.3 LIRPF, W1-13), con su signo.

  # Art. 14 sexdecies.1 y ADR 007 §7: «cuya base imponible no resulte superior a 28.000 euros
  # anuales» es un umbral único por declaración, medido sobre la suma de la base imponible general y
  # la del ahorro (casillas [0435] y [0460] del Manual práctico de Renta 2025), sin umbral distinto
  # en la conjunta. «No resulte superior a» es `<=` (ADR 003 §1.1).
  definition income_limit_met equals
    (general_tax_base + savings_tax_base) <= $28,000

  # Art. 14 sexdecies.2 con el Manual práctico de Renta 2025 (nota 6): 2.000 euros de hasta 25 años,
  # 1.500 de 26 a 30 —el año 30 se queda aquí, que es el tramo de mayor cuantía del solape— y 1.000
  # de 31 a 35; por encima de 35 años no hay tramo porque el art. 14 sexdecies.1 no alcanza a esos
  # contribuyentes. Los tramos son de años enteros, así que van cerrados por los dos extremos (ADR
  # 003 §1.2).
  definition maximum_deduction equals
    if youngest_completed_age_in_period <= 25 then $2,000
    else if youngest_completed_age_in_period <= 30 then $1,500
    else if youngest_completed_age_in_period <= 35 then $1,000
    else $0

  # Regla general del art. 14 sexdecies: sin gastos vitales de un contribuyente de hasta 35 años con
  # la base imponible dentro de los 28.000 euros no hay deducción.
  label no_right_to_vital_expenses_deduction_art_14_sexdecies
  definition vital_expenses_deduction equals $0

  # Art. 14 sexdecies.1 y .2: el importe de las cantidades satisfechas, acotado por arriba al máximo
  # del tramo de edad y por abajo a `$0`, para el contribuyente de hasta 35 años en la fecha del
  # hecho que da derecho a la deducción (nota 6) y con la base imponible de la declaración sin pasar
  # de 28.000 euros. El suelo `$0` es el de ADR 003 §4.1: un gasto negativo del llamador no resta ni
  # vence al tope positivo. Un solo `Money.min` sobre céntimos exactos, sin productos ni divisiones
  # (ADR 003 §3.d.1).
  label vital_expenses_deduction_art_14_sexdecies
  exception no_right_to_vital_expenses_deduction_art_14_sexdecies
  definition vital_expenses_deduction
  under condition
    youngest_completed_age_in_period <= 35
    and income_limit_met
  consequence equals
    Money.max of $0, (Money.min of (vital_expenses, maximum_deduction))
```
