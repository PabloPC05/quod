> Module Canarias_deduction_limits
> Using Fiscal_types

# W2-CA-03 — Normas comunes de las deducciones: concepto de renta, minoración por ayudas públicas y límite conjunto

Texto literal copiado sin modificar de `sources/ccaa/2026/canarias/BOC-j-2009-90008.md`
(`BOC-j-2009-90008`, commit `7951aeec6dd13c96af46133e271ba20e790e01e2`, fijado en
`sources/MANIFEST.json`): Decreto-Legislativo 1/2009, de 21 de abril, por el que se aprueba el Texto
Refundido de las disposiciones legales vigentes dictadas por la Comunidad Autónoma de Canarias en
materia de tributos cedidos. Se transcriben los cinco bloques que el ticket fija para este módulo
—los artículos 2, 17 y 18 del texto refundido y, como respaldo de los umbrales de renta que el
módulo publica, los artículos 10 y 15— con la redacción vigente en 2026 y se omiten las notas
`<small>` de consolidación del BOE, que no forman parte del texto articulado y que se resumen aquí:
el art. 2.3 se debe al art. 4.1 de la Ley 9/2014, de 6 de noviembre; el art. 10, con efectos desde el
1 de enero de 2025 a la disposición final 11.5 de la Ley 9/2025, de 23 de diciembre, desde el 1 de
enero de 2024 a la disposición final 10.5 de la Ley 5/2024, de 26 de diciembre, y al art. 45.5 de la
Ley 4/2012, de 25 de junio; el art. 15, con efectos desde el 1 de enero de 2025 a la disposición
final 11.12 de la Ley 9/2025, desde el 1 de enero de 2024 a la disposición final 10.14 de la Ley
5/2024, desde el 1 de enero de 2023 el último párrafo de su apartado 1 a la disposición final 10.3 de
la Ley 7/2023, de 27 de diciembre, al art. 1.2 de la Ley 4/2018, de 30 de noviembre, y al art. 45.9
de la Ley 4/2012; el art. 17, con efectos desde el 1 de enero de 2017, a la disposición final 8.15 de
la Ley 7/2017, de 27 de diciembre; y el art. 18, con efectos desde el 1 de enero de 2024, al art. 1.4
del Decreto-ley 1/2025, de 3 de febrero y a la disposición final 10.22 de la Ley 5/2024, y al art.
45.11 de la Ley 4/2012. La norma no tiene redacción con efectos 1 de enero de 2027 en el cuerpo:
`source_effective_date` es 2026-01-01 y la última actualización del `MANIFEST` es de 2026-08-14.

Los tres *scopes* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/canarias.json`, ticket `W2-CA-03`; artículos: Canarias 2, Canarias 17, Canarias
18; huella `b80d81a572636954fa3407609cf34ee956adb00ef3984fdeb3c39fc9d00a4b54`) y se reproducen aquí
sin cambios:

```catala-metadata
declaration scope CanariasDeductionIncomeLimit:
  # Art. 17: «las referencias contenidas a la expresión "renta" en las normas reguladoras de
  # las mismas deberán entenderse hechas a la base imponible general y del ahorro». Arts. 48
  # y 49 LIRPF.
  input general_tax_base content money
  input savings_tax_base content money
  # Art. 2.3: en tributación conjunta las deducciones son las de cada contribuyente, pero los
  # límites se refieren a la cuota íntegra autonómica conjunta; el umbral de renta de las
  # deducciones que lo fijan es 46.455 euros en individual y 61.770 en conjunta.
  input filing_mode content Fiscal_types.FilingMode
  internal contributor_tax_base content money
  internal income_threshold content money
  output income_limit_met content boolean

declaration scope CanariasAidReducedDeductionBase:
  # Art. 18.3: «Las bases de las deducciones a la cuota íntegra autonómica reguladas en el
  # presente texto refundido, se minorarán en el importe de las ayudas concedidas por las
  # Administraciones Públicas en el periodo impositivo de que se trate, que cubran la
  # totalidad o parte de los gastos que dan derecho a la deducción».
  input gross_deductible_expenses content money
  input exempt_public_aid_covering_expenses content money
  output deductible_base content money

declaration scope CanariasDeductionsTotalLimit:
  # Art. 18.1: «La suma de las deducciones previstas en este capítulo aplicadas sobre la
  # cuota íntegra autonómica en ningún caso podrá superar el importe de la misma».
  input regional_deductions content list of money
  input regional_gross_tax content money
  internal regional_deductions_sum content decimal
  internal deductions_limit content money
  output applied_regional_deductions_total content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Art. 17: «renta» es la base imponible general más la del ahorro, y ese es el único concepto que
   el módulo mide.** El precepto no define la magnitud con una cifra nueva sino que remite: la
   expresión «renta» de las normas reguladoras de las deducciones se entiende hecha a «la base
   imponible general y del ahorro definida en la Ley 35/2006». Por eso `contributor_tax_base` es la
   suma de `general_tax_base` y `savings_tax_base`, que llegan ya formadas del cálculo estatal
   (W1-13) y no se recalculan aquí. La suma se hace en `money`, que es exacta al céntimo (ADR 003
   §3.b): no hay porcentaje que comparar ni cadena que redondear en este *scope*.
2. **Un solo umbral por modalidad, y el de la conjunta se compone con el incremento que el texto
   escribe.** El art. 10.2 fija dos cantidades —46.455 euros para el contribuyente y 61.770 para la
   unidad familiar en tributación conjunta— y el art. 15.1.a) explica de dónde sale la segunda:
   «Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación
   conjunta». 46.455,00 + 15.315,00 son exactamente 61.770,00, así que el módulo publica un umbral
   por modalidad y deja el incremento a la vista en lugar de escribir una cifra suelta que nadie
   puede comprobar. Todos los preceptos del capítulo que imponen el límite de renta repiten el mismo
   par —arts. 7.3.c), 7 bis.1, 8.4, 10.2, 11.2, 11 ter.3, 12.2, 15.1.a), 15 bis, 16 ter.4 y
   16 quater.2—, de modo que un solo *scope* sirve a todos y ninguno lo reinterpreta.
3. **«No hayan obtenido rentas … por importe superior a 46.455 euros» es `<=` (ADR 003 §1.1).** El
   art. 10.2 y el art. 15.1.a) expresan el límite como exclusión de quien supera el importe, es
   decir, con la fórmula «superior a U» de la tabla del ADR 003, que se traduce como `>` para la
   exclusión y, por tanto, como `<= U` para el derecho: quien obtiene exactamente 46.455,00 euros
   conserva la deducción y el céntimo de más la pierde. La frontera se prueba en `u - 0,01`, `u` y
   `u + 0,01` en las dos modalidades.
4. **Art. 2.3: en tributación conjunta el umbral se refiere a la unidad familiar, no a cada
   cónyuge.** El apartado dice que las deducciones que se imputan a la unidad familiar son «aquellas
   que le hubieran correspondido a cada contribuyente si hubieran optado por la tributación
   individual», pero que «los límites que en las mismas se contemplan se referirán a la cuota íntegra
   autonómica correspondiente a la tributación conjunta». Con ese criterio, y con el art. 10.2 en la
   mano, la base que se compara en conjunta es la de la declaración conjunta —el mismo dato que el
   llamador entrega en `general_tax_base` y `savings_tax_base`— y el umbral es el de 61.770 euros,
   no dos veces el individual. La deducción resultante se prorratea después en cada módulo de
   deducción (art. 10.1.c) y otros), que es donde el texto lo manda.
5. **Arts. 2.1 a 2.4: el módulo no reparte ni personaliza el derecho.** El art.
   2.2 fija las circunstancias personales y familiares a la fecha del devengo y el art. 2.4 exige
   que el miembro residente en Canarias tenga la mayor base liquidable para aplicar el texto
   autonómico en una unidad familiar con residentes en otras comunidades. Son precondiciones del
   llamador —llegan ya resueltas en los datos de familia y en las bases— y no producen ningún
   importe: el *scope* no las reconstruye ni las convierte en entradas inventadas (ADR 003 §4.4).
6. **Art. 18.3: la minoración se aplica sobre la base de cada deducción, y solo con ayudas que sean
   renta exenta.** El precepto minora «las bases de las deducciones» en «el importe de las ayudas
   concedidas por las Administraciones Públicas … que cubran la totalidad o parte de los gastos que
   dan derecho a la deducción», y su párrafo segundo limita la regla a las ayudas «que tenga[n] la
   consideración de renta exenta». La segunda condición no se modela como cálculo: el nombre de la
   entrada —`exempt_public_aid_covering_expenses`— la incorpora al contrato, de modo que el llamador
   entrega solo la ayuda exenta que cubre esos gastos y no la que tribute (ADR 003 §4.4). La
   deducción del art. 18.3 es una minoración de base y nunca puede dejar una base negativa: si la
   ayuda supera el gasto, la base queda en `$0` (ADR 003 §4.1).
7. **Art. 18.1: el límite es la cuota íntegra autonómica y el *scope* publica la suma ya acotada, no
   un reparto.** «La suma de las deducciones … aplicadas sobre la cuota íntegra autonómica en ningún
   caso podrá superar el importe de la misma»: si la suma supera la cuota, la minoración practicada
   es la cuota y punto; el precepto no ordena prorratear el exceso entre deducciones ni reordenar
   los sumandos, así que `applied_regional_deductions_total` es el importe que se resta y cada módulo
   de deducción conserva su propio importe. `deductions_limit` recibe la cuota íntegra autonómica ya
   calculada por `Canarias_scale` (W2-CA-18 se la pasa a este *scope* como sub-*scope*) y se acota en
   `$0` porque una cuota negativa no deja nada que minorar y la deducción en cuota nunca es negativa
   (ADR 003 §4.1).
8. **Cada sumando se acota en `$0` por separado antes de sumar.** El art. 18.1 suma deducciones, y
   una deducción en cuota es una minoración que no puede ser negativa: si un llamador entregara un
   importe negativo —dato fuera de dominio—, ese sumando valdría `$0` y no restaría del resto
   (ADR 003 §4.1, «suelo en cada sumando por separado»). La suma se arrastra en `decimal`, como pide
   la spec congelada, y se convierte a `money` una sola vez (ADR 003 §3.c.1 y §3.d): al ser todos
   los sumandos céntimos exactos, la conversión no redondea nada.
9. **La lista vacía es el caso legítimo de «ninguna deducción aplicable».** `Money.sum` de una lista
   vacía es `Decimal.sum` de una lista vacía, que vale `0.0`; la salida es `$0.00` sin regla aparte y sin `Conflict`. Es la clase
   `empty_and_singleton_list` del ticket, junto con la lista de un solo importe.
10. **El módulo no lleva `label` ni `exception`.** No hay aquí dos supuestos legales que puedan
    concurrir sobre una misma definición: los tres resultados son operaciones aritméticas sobre
    datos ya formados, la modalidad de tributación es un dato del contribuyente (`filing_mode`) y no
    una excepción, y las incompatibilidades del art. 18.2 y las que cada deducción declara se
    resuelven en el llamador porque afectan a deducciones de tickets distintos (ADR 004 §2 y ADR 006
    §3, que declara compatibles las dos deducciones del 20 % sobre las cuotas de la Seguridad Social
    del empleado del hogar: cada una lleva su propio tope y su suma queda sujeta al art. 18.1, que es
    el único límite conjunto del capítulo). Sin supuestos alternativos no hay cadena de prelación que
    declarar y no hace falta ninguna condición negativa (AGENTS.md §1.2 y ADR 003 §4.3).

## Artículo 2. Deducciones en el tramo autonómico del Impuesto sobre la Renta de las Personas Físicas.

1\. Los contribuyentes del Impuesto sobre la Renta de las Personas Físicas que residan habitualmente en la Comunidad Autónoma de Canarias podrán practicar las deducciones autonómicas que se regulan en este Texto Refundido, en los términos establecidos en los artículos siguientes. A estos efectos, se estará al concepto de residencia habitual recogido en la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas.

2\. La determinación de las circunstancias personales y familiares que deban tenerse en cuenta para la aplicación de estas deducciones se realizará atendiendo a la situación existente en la fecha del devengo, salvo que expresamente se disponga otra cosa.

3\. Cuando las personas a que se refiere el apartado 1, integradas en una unidad familiar, opten por tributar conjuntamente en los términos de la normativa estatal reguladora del Impuesto sobre la Renta de las Personas Físicas, las deducciones autonómicas previstas en este texto refundido que se imputarán a la unidad familiar serán aquellas que le hubieran correspondido a cada contribuyente si hubieran optado por la tributación individual, si bien los límites que en las mismas se contemplan se referirán a la cuota íntegra autonómica correspondiente a la tributación conjunta.

4\. En el caso de que los contribuyentes que formen parte de una unidad familiar opten por la tributación conjunta y alguno de ellos resida en otra comunidad autónoma distinta de la Comunidad Autónoma de Canarias, será de aplicación lo dispuesto en este Texto Refundido siempre que el miembro de la misma residente habitualmente en la Comunidad Autónoma de Canarias tenga la mayor base liquidable, de conformidad con las normas de individualización del impuesto.

## Artículo 10. Deducciones por nacimiento o adopción de hijos.

1\. Los contribuyentes podrán deducirse la cantidad que en cada caso corresponda de las siguientes:

a) Por cada hijo nacido o adoptado en el periodo impositivo que conviva con el contribuyente:

– 265 euros, cuando se trate del primer o segundo hijo.

– 530 euros, cuando se trate del tercero.

– 796 euros, cuando se trate del cuarto.

– 928 euros, cuando se trate del quinto o sucesivos.

b) En caso de que el hijo o hija nacido o adoptado tenga una minusvalía física, psíquica o sensorial igual o superior al 65 %, siempre que dicho hijo o hija haya convivido con el contribuyente ininterrumpidamente desde su nacimiento o adopción hasta el final del periodo impositivo, la cantidad a deducir será la que proceda de entre las siguientes, además de la que proceda por la aplicación del apartado a) anterior:

– 600 euros, cuando se trate del primer o segundo hijo que padezca dicha discapacidad.

– 1.100 euros, cuando se trate del tercer o posterior hijo que padezca dicha discapacidad, siempre que sobrevivan los anteriores discapacitados.

c) Cuando ambos progenitores o adoptantes tengan derecho a la deducción y no opten por la tributación conjunta, su importe se prorrateará entre ellos por partes iguales.

d) Para determinar el número de orden del hijo nacido o adoptado se atenderá a los hijos que convivan con el contribuyente a la fecha de devengo del impuesto, computándose a dichos efectos tanto los hijos naturales como los adoptivos.

e) A los efectos previstos en el presente artículo, se considerará que conviven con el contribuyente, entre otros, los hijos nacidos o adoptados que, dependiendo de este, estén internados en centros especializados.

2\. Solo tendrán derecho a la aplicación de esta deducción los contribuyentes que no hayan obtenido rentas en el periodo impositivo en que se origina el derecho a la deducción por importe superior a 46.455 euros; y, en el supuesto de tributación conjunta, cuando la unidad familiar no haya obtenido rentas por importe superior a 61.770 euros.

## Artículo 15. Deducción por alquiler de vivienda habitual.

1\. Los contribuyentes podrán deducirse el 24% de las cantidades satisfechas en el periodo impositivo, con un máximo de 740 euros anuales, por el alquiler de su vivienda habitual, siempre que concurran los siguientes requisitos:

a) Que no hayan obtenido rentas superiores a 46.455 euros en el periodo impositivo.

Este importe se incrementará en 15.315 euros en el supuesto de opción por la tributación conjunta.

b) Que las cantidades satisfechas en concepto de alquiler excedan del 10% de las rentas obtenidas en el periodo impositivo, que a estos efectos se descontará, si lo hubiere, en el importe de las subvenciones que por este concepto hubiera percibido el arrendatario.

El importe de la deducción prevista tendrá un máximo de 760 euros anuales si el contribuyente tiene una edad inferior a 40 años o una edad igual o superior a 75 años y cumple los anteriores requisitos.

A estos efectos, se entiende por vivienda habitual aquella en la que resida el contribuyente por un plazo superior a un año.

2\. La aplicación de la presente deducción queda condicionada a la declaración por parte del contribuyente del número de identificación fiscal del arrendador, de la identificación catastral de la vivienda habitual y del canon arrendaticio anual.

## Artículo 17. Referencia normativa.

A los efectos de la aplicación de las deducciones autonómicas de la Comunidad Autónoma de Canarias en el impuesto sobre la renta de las personas físicas, las referencias contenidas a la expresión “renta” en las normas reguladoras de las mismas deberán entenderse hechas a la base imponible general y del ahorro definida en la Ley 35/2006, de 28 de noviembre, del Impuesto sobre la Renta de las Personas Físicas y de modificación parcial de las Leyes de los Impuestos sobre Sociedades, sobre la Renta de no Residentes y sobre el Patrimonio, o en el texto legal que lo sustituya.

## Artículo 18. Límites.

1\. La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota íntegra autonómica en ningún caso podrá superar el importe de la misma.

2\. Sobre un mismo bien, por parte de un mismo contribuyente, no se podrá aplicar más de una de las deducciones previstas en el presente capítulo.

3\. Las bases de las deducciones a la cuota íntegra autonómica reguladas en el presente texto refundido, se minorarán en el importe de las ayudas concedidas por las Administraciones Públicas en el periodo impositivo de que se trate, que cubran la totalidad o parte de los gastos que dan derecho a la deducción.

Lo establecido en este apartado será aplicable cuando la ayuda tenga la consideración de renta exenta a los efectos del Impuesto sobre la Renta de las Personas Físicas.

### Cómo se leen los tres resultados

El art. 17 no calcula nada: dice qué significa «renta» cada vez que una deducción del capítulo pone
un límite de renta. Por eso `CanariasDeductionIncomeLimit` no publica un importe sino un booleano,
`income_limit_met`, que responde a la única pregunta que el capítulo repite: si la base imponible
general más la del ahorro del contribuyente no pasa del umbral de su modalidad. El umbral es
46.455,00 euros en tributación individual y 61.770,00 en conjunta —los 46.455,00 del art. 10.2 y del
art. 15.1.a) incrementados en los 15.315,00 que el propio art. 15.1.a) añade para la conjunta—, y el
límite se entiende cumplido en el importe exacto.

El art. 18.3 tampoco calcula una deducción: rebaja la base de cada deducción del capítulo en las
ayudas públicas que cubren los gastos que la generan, y solo cuando esas ayudas son renta exenta.
`CanariasAidReducedDeductionBase` aplica esa resta a los dos datos que el llamador entrega y no deja
la base por debajo de cero.

El art. 18.1 es el único límite conjunto del capítulo: la suma de todas las deducciones autonómicas
aplicadas no puede superar la cuota íntegra autonómica. `CanariasDeductionsTotalLimit` suma la lista
que el llamador ya trae con las incompatibilidades resueltas, acota cada sumando en cero y devuelve el
importe que de verdad se resta de la cuota: la suma si cabe, la cuota si no cabe.

Las cuatro fronteras del ticket se prueban con sus tres puntos: 46.455,00 con 46.454,99 y 46.455,01;
61.770,00 con 61.769,99 y 61.770,01; el incremento de 15.315,00 del art. 15.1.a) en 15.314,99, en
15.315,00 y en 15.315,01 sumado a los 46.455,00 del umbral individual, que es la forma en que el texto
compone los 61.770,00 de la conjunta; y el suelo del art. 18.1 en `$0` y en `$0.01`, tanto en la cuota
íntegra autonómica como en cada deducción.

```catala
scope CanariasDeductionIncomeLimit:
  # Art. 17: «las referencias contenidas a la expresión “renta” en las normas reguladoras de las
  # mismas deberán entenderse hechas a la base imponible general y del ahorro definida en la Ley
  # 35/2006». La suma de dos `money` es exacta al céntimo, así que la comparación del art. 10.2 se
  # hace en `money` contra el umbral legal (ADR 003 §3.b). Las bases llegan de W1-13 (arts. 48 y 49
  # LIRPF) con su signo y no se recortan: una base negativa cumple el límite y la ley no manda
  # acotarla (ADR 003 §4.1).
  definition contributor_tax_base equals
    general_tax_base + savings_tax_base

  # Art. 10.2 y art. 15.1.a): «no hayan obtenido rentas … por importe superior a 46.455 euros» y,
  # «en el supuesto de opción por la tributación conjunta», «este importe se incrementará en 15.315
  # euros». El umbral de la conjunta se compone con las dos cifras del texto —46.455,00 + 15.315,00 =
  # 61.770,00, el importe que repite el art. 10.2—, y la suma es exacta porque los dos sumandos son
  # euros enteros (ADR 003 §3.b). En tributación conjunta el límite se refiere a la unidad familiar
  # (art. 2.3), de modo que la base comparada es la de la declaración conjunta, que es la que el
  # llamador entrega.
  definition income_threshold equals
    if filing_mode = Individual then $46,455.00 else ($46,455.00 + $15,315.00)

  # Art. 10.2 y art. 15.1.a): el límite excluye a quien «haya obtenido rentas por importe superior
  # a», así que el derecho se conserva hasta el importe exacto y el céntimo de más queda fuera
  # (ADR 003 §1.1: «superior a U» es `> U`, luego el derecho es `<= U`).
  definition income_limit_met equals
    contributor_tax_base <= income_threshold

scope CanariasAidReducedDeductionBase:
  # Art. 18.3: «Las bases de las deducciones a la cuota íntegra autonómica reguladas en el presente
  # texto refundido, se minorarán en el importe de las ayudas concedidas por las Administraciones
  # Públicas en el periodo impositivo de que se trate, que cubran la totalidad o parte de los gastos
  # que dan derecho a la deducción». La ayuda que se resta es la que el párrafo segundo declara
  # exenta y por eso entra como `exempt_public_aid_covering_expenses`: la condición de renta exenta
  # es del llamador y no se recalcula aquí (ADR 003 §4.4). La base de una deducción no puede ser
  # negativa: si la ayuda excede del gasto, la base es `$0` y no un importe con signo (ADR 003 §4.1).
  definition deductible_base equals
    Money.max of $0, (gross_deductible_expenses - exempt_public_aid_covering_expenses)

scope CanariasDeductionsTotalLimit:
  # Art. 18.1: «La suma de las deducciones previstas en este capítulo aplicadas sobre la cuota
  # íntegra autonómica». Cada sumando se acota en `$0` por separado antes de sumar, porque una
  # deducción en cuota es una minoración que nunca es negativa y un importe fuera de dominio no debe
  # restar del resto (ADR 003 §4.1). El agregado se arrastra en `decimal`, como pide la spec
  # congelada, y no redondea: los sumandos ya son céntimos exactos. `Decimal.sum` de una lista vacía
  # —contribuyente que no aplica ninguna deducción— vale `0.0` (clase `empty_and_singleton_list`).
  definition regional_deductions_sum equals
    Decimal.sum of (map each amount among regional_deductions to
      (decimal of (Money.max of $0, amount)))

  # Art. 18.1: «en ningún caso podrá superar el importe de la misma», es decir, el de la cuota
  # íntegra autonómica. Una cuota negativa no deja nada que minorar, así que el tope se acota en `$0`
  # por la misma regla de las deducciones (ADR 003 §4.1); el importe llega ya calculado por
  # `Canarias_scale` (W2-CA-18 se lo pasa a este *scope* como sub-*scope*).
  definition deductions_limit equals
    Money.max of $0, regional_gross_tax

  # Art. 18.1: la suma y el tope se comparan en `money` (ADR 003 §3.b) y la conversión de la suma a
  # `money` es única y no redondea, porque los sumandos son céntimos exactos (ADR 003 §3.c.1 y §3.d).
  # El precepto limita la suma, no reparte el exceso entre deducciones: la salida es el importe que se
  # resta de la cuota y cada módulo de deducción conserva el suyo.
  definition applied_regional_deductions_total equals
    Money.min of deductions_limit, ($1.00 * regional_deductions_sum)
```
