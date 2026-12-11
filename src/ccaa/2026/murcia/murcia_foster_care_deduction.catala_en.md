> Module Murcia_foster_care_deduction
> Using Fiscal_types

# W2-MU-13 — Deducción por acogimiento no remunerado de mayores de 65 años y personas con discapacidad

Texto literal copiado sin modificar de `sources/ccaa/2026/murcia/BOE-A-2011-10542.md` (Decreto
Legislativo 1/2010, de 5 de noviembre, por el que se aprueba el Texto Refundido de las disposiciones
legales vigentes en la Región de Murcia en materia de tributos cedidos; norma `CCAA_MURCIA` del
`sources/MANIFEST.json`, commit `902fb303105ff498f4a69fb57d09f814e1c0e1d5`): art. 1.Doce completo,
líneas 421 a 430 del fichero. La redacción transcrita es la vigente en 2026: la norma está consolidada
a 2025-07-25 y no tiene reformas con efectos 2026 (`sources/README.md`), de modo que el apdo. Doce no
lleva nota de consolidación que copiar. La `catala-metadata` de abajo es la congelada por el Planner
(`docs/wave2_backlog/murcia.json`, ticket `W2-MU-13`, huella
`525423d8752bbe5535cc4c94a717d88c2575d769e896b980adf9d085cc10bc49`) y se reproduce sin cambios.

```catala-metadata
declaration structure MurciaFosterCarePerson:
  # Art. 1.Doce.1: persona mayor de sesenta y cinco años o con un grado de discapacidad
  # igual o superior al 33 por 100, que conviva con el contribuyente «durante más de
  # ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación».
  data age content integer
  data disability_level content Fiscal_types.DisabilityLevel
  data cohabitation_days content integer
  # Art. 1.Doce.1 y 2: el acogimiento no puede dar lugar a ayudas o subvenciones de la
  # Comunidad Autónoma y, para los mayores de 65 años, no puede haber vínculo de parentesco
  # de consanguinidad o afinidad de grado igual o inferior al cuarto.
  data received_regional_subsidies content boolean
  data fourth_degree_or_closer_kinship content boolean
  # Art. 1.Doce.3: número de contribuyentes con derecho a la deducción por esa persona, que
  # prorratean el importe por partes iguales si tributan individualmente.
  data taxpayers_sharing_deduction content integer

declaration scope MurciaUnpaidFosterCareDeduction:
  # Art. 1.Doce.1: «podrán deducir 600 euros por cada persona mayor de sesenta y cinco años
  # o con discapacidad igual o superior al 33 por 100» acogida en las condiciones del
  # apartado.
  input fostered_persons content list of MurciaFosterCarePerson
  internal maximum_deduction_per_person content money
  internal amount_per_person content list of decimal
  output unpaid_foster_care_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **«Mayor de sesenta y cinco años» es edad cumplida `>= 65`.** El art. 1.Doce.1 y el 1.Doce.2
   escriben el umbral como «mayor de sesenta y cinco años»; `docs/ADR/002-umbrales-de-edad.md`,
   integrado en `docs/ADR/003-convenciones-de-modelado.md` §1.3, fija que esa redacción se modela con
   la edad cumplida mayor o igual al umbral, de modo que 65 años exactos sí dan derecho. La edad llega
   como entero porque la `catala-metadata` congelada no recibe la fecha de nacimiento: la calcula el
   llamador con `Fiscal_types.CompletedAge` a la fecha de devengo (art. 61.3.ª LIRPF y ADR 001).
2. **«Durante más de ciento ochenta y tres días al año» es `cohabitation_days > 183`.** La fórmula
   «más de» se traduce a `>` en la tabla §1.1 de `docs/ADR/003-convenciones-de-modelado.md`, así que
   los 183 días exactos no generan la deducción. Un contador de días negativo o menor que 184 deja a
   la persona fuera sin que el *scope* lo recorte: es un dato del llamador (ADR 003 §4.4).
3. **«Discapacidad igual o superior al 33 por 100» es `DisabilityLevel` distinto de `None`.** Es la
   lectura que fija el art. 60.3 LIRPF y la que ya usan `Minimo_personal` y los mínimos autonómicos:
   el grado acreditado entra con la enumeración de `Fiscal_types` (los tres constructores son los tres
   puntos de la frontera del 33 por 100), no con un porcentaje suelto, porque la `catala-metadata`
   congelada no tiene campo de porcentaje.
4. **La exclusión del art. 1.Doce.2 solo alcanza a los mayores de 65 años ligados por parentesco de
   grado igual o inferior al cuarto.** «No se podrá practicar la presente deducción en el supuesto de
   acogimiento de mayores de sesenta y cinco años, cuando el acogido esté ligado al contribuyente por
   un vínculo de parentesco de consanguinidad o de afinidad de grado igual o inferior al cuarto» se
   aplica como condición del perímetro de personas con derecho: una persona con discapacidad menor de
   65 años ligada por parentesco de grado igual o inferior al cuarto **sí** genera derecho, porque el
   precepto limita la exclusión al supuesto de acogimiento de mayores de 65 años. El grado llega
   resuelto en `fourth_degree_or_closer_kinship` (precondición del llamador, ADR 003 §4.4).
5. **Las dos condiciones negativas del art. 1.Doce.1 y 2 son literales del precepto y no silencian
   ningún `Conflict`.** «cuando no diera lugar a la obtención de ayudas o subvenciones de la Comunidad
   de Autónoma de la Región de Murcia» y «No se podrá practicar la presente deducción en el supuesto
   de acogimiento de mayores de sesenta y cinco años, cuando el acogido esté ligado …» delimitan qué
   personas están dentro del art. 1.Doce; el artículo no tiene dos reglas que concedan la misma
   deducción, así que no hay `label`/`exception` enfrentadas que esquivar (`AGENTS.md` §1.2). El
   certificado del órgano regional y el de empadronamiento que exige el apdo. Doce, párrafo segundo,
   son requisitos formales de acreditación, no datos del cálculo (ADR 003 §4.4).
6. **El prorrateo del art. 1.Doce.3 es un dato del llamador y se blinda el divisor.** El precepto
   reparte el importe «por partes iguales en la declaración de cada uno de ellos si optaran por
   tributación individual»; la `catala-metadata` congelada no recibe `filing_mode`, así que el número
   de contribuyentes con derecho entra ya resuelto en `taxpayers_sharing_deduction`, que vale 1 cuando
   no hay prorrateo. La división se protege con `Integer.max of (…, 1)` para que un valor fuera de
   contrato (cero o negativo) no lleve el cero al denominador (clase `zero_divisor` del ticket y
   ADR 003 §4.4).
7. **Un solo redondeo (ADR 003 §3.d).** La cuantía de 600 euros y su prorrateo se componen en
   `decimal` en el interno `amount_per_person` y la deducción se convierte a `money` una sola vez con
   `$1.00 * (Decimal.sum of …)`. Dos divisiones encadenadas sobre `money` redondearían por persona y
   se apartarían del céntimo.
8. **La lista vacía da `$0.00` sin regla aparte.** `Decimal.sum` de una lista vacía es cero, de modo
   que no hace falta un supuesto de «ninguna persona acogida»: una lista de un solo elemento que
   cumpla los requisitos da exactamente los 600 euros de su cuantía.

## Artículo 1.Doce. Deducción por acogimiento no remunerado de mayores de sesenta y cinco años y/o personas con discapacidad.

Doce. Deducción por acogimiento no remunerado de mayores de sesenta y cinco años y/o personas con discapacidad.

1\. Los contribuyentes podrán deducir 600 euros por cada persona mayor de sesenta y cinco años o con discapacidad igual o superior al 33 por 100, que conviva con el contribuyente durante más de ciento ochenta y tres días al año en régimen de acogimiento sin contraprestación, cuando no diera lugar a la obtención de ayudas o subvenciones de la Comunidad de Autónoma de la Región de Murcia.

2\. No se podrá practicar la presente deducción en el supuesto de acogimiento de mayores de sesenta y cinco años, cuando el acogido esté ligado al contribuyente por un vínculo de parentesco de consanguinidad o de afinidad de grado igual o inferior al cuarto.

3\. Cuando la persona acogida genere el derecho a la deducción para más de un contribuyente simultáneamente, el importe de la misma se prorrateará por partes iguales en la declaración de cada uno de ellos si optaran por tributación individual.

El contribuyente que desee gozar de la deducción deberá obtener certificado expedido por el órgano competente de la Administración regional acreditativo de que ni el contribuyente ni la persona acogida, han recibido ayudas de la Comunidad de Murcia vinculadas al acogimiento, y acreditar la convivencia en el domicilio de las personas acogidas mediante el correspondiente certificado de empadronamiento.

El art. 1.Doce concede 600 euros por cada persona acogida que cumpla las condiciones del apartado 1 y
prorratea el importe entre los contribuyentes con derecho del apartado 3. El *scope* recibe la lista
de personas acogidas ya construida por el llamador, con los dos hechos que el precepto exige y que no
son magnitudes calculables —la percepción de ayudas o subvenciones de la Comunidad y el vínculo de
parentesco de grado igual o inferior al cuarto—, y devuelve la suma de las cuantías que resultan tras
aplicar el filtro del apartado 1, la exclusión del apartado 2 y el prorrateo del apartado 3.

```catala
scope MurciaUnpaidFosterCareDeduction:
  # Art. 1.Doce.1: «podrán deducir 600 euros por cada persona mayor de sesenta y cinco
  # años o con discapacidad igual o superior al 33 por 100». La cuantía es un importe legal
  # fijo por persona acogida, no una magnitud que dependa de ninguna base.
  definition maximum_deduction_per_person equals $600.00

  # Art. 1.Doce.1: personas acogidas con derecho a la deducción. Conviven con el
  # contribuyente «durante más de ciento ochenta y tres días al año» («más de» es `>`,
  # ADR 003 §1.1: los 183 exactos quedan fuera), son mayores de 65 años —edad cumplida
  # `>= 65`, ADR 002 y ADR 003 §1.3— o tienen una discapacidad igual o superior al 33 por
  # 100 (`DisabilityLevel` distinto de `None`, art. 60.3 LIRPF), y su acogimiento no ha
  # dado lugar a ayudas o subvenciones de la Comunidad Autónoma.
  #
  # Art. 1.Doce.2: la exclusión del acogido ligado al contribuyente por consanguinidad o
  # afinidad de grado igual o inferior al cuarto alcanza solo al supuesto de acogimiento de
  # mayores de 65 años, de modo que una persona con discapacidad menor de 65 años ligada
  # por ese parentesco sí genera derecho.
  #
  # Las dos condiciones negativas son literales del precepto —«cuando no diera lugar a la
  # obtención de ayudas o subvenciones de la Comunidad de Autónoma de la Región de Murcia»
  # y «No se podrá practicar la presente deducción en el supuesto de acogimiento de mayores
  # de sesenta y cinco años, cuando el acogido esté ligado …»— y no silencian ningún
  # `Conflict`: delimitan el perímetro de personas con derecho del art. 1.Doce (AGENTS.md
  # §1.2).
  #
  # Contrato de las entradas de cada persona acogida, que entrega el llamador:
  # -- age: edad cumplida a la fecha de devengo (Fiscal_types.CompletedAge, art. 61.3.ª
  #    LIRPF); 64, 65 y 66 son los tres puntos del umbral del art. 1.Doce.1.
  # -- disability_level: grado acreditado del art. 60.3 LIRPF (None por debajo del 33 por
  #    100, Between33And65 en el 33 por 100, AtLeast65 por encima).
  # -- cohabitation_days: días de convivencia en acogimiento durante el año; 182, 183 y 184
  #    son los tres puntos del umbral «más de ciento ochenta y tres días» del art. 1.Doce.1.
  # -- received_regional_subsidies: true si el acogimiento ha dado lugar a ayudas o
  #    subvenciones de la Comunidad Autónoma de la Región de Murcia (art. 1.Doce.1 y
  #    certificado del párrafo segundo).
  # -- fourth_degree_or_closer_kinship: true si el acogido está ligado al contribuyente por
  #    consanguinidad o afinidad de grado igual o inferior al cuarto (art. 1.Doce.2).
  # -- taxpayers_sharing_deduction: contribuyentes con derecho a la deducción por esa
  #    persona (entero >= 1; el apdo. 3 lo usa como divisor del prorrateo).
  definition amount_per_person equals
    let qualifying_persons equals
      list of person among fostered_persons such that
        person.cohabitation_days > 183
        and (person.age >= 65 or person.disability_level != None)
        and not (person.received_regional_subsidies)
        and (person.age < 65 or not (person.fourth_degree_or_closer_kinship))
    in
    # Art. 1.Doce.1 y 3: 600 euros por persona acogida, prorrateados por partes iguales
    # entre los contribuyentes con derecho, con el divisor acotado a 1 para que un valor
    # fuera de contrato no divida por cero. La cadena se lleva en `decimal` y la conversión
    # a `money` es única, al final (ADR 003 §3.d).
    map each person among qualifying_persons to
      (decimal of maximum_deduction_per_person)
      / (decimal of (Integer.max of (person.taxpayers_sharing_deduction, 1)))

  # Art. 1.Doce.1 y 3: la deducción es la suma de las cuantías de las personas con derecho,
  # con un solo redondeo al céntimo (ADR 003 §3.d). Una lista vacía da $0.00 sin regla
  # aparte.
  definition unpaid_foster_care_deduction equals
    $1.00 * (Decimal.sum of amount_per_person)
```
