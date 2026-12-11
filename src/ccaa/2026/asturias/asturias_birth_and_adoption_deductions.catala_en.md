> Module Asturias_birth_and_adoption_deductions
> Using Fiscal_types

# W2-AS-08 — Adopción internacional, partos múltiples y nacimiento de segundo y sucesivos hijos en concejos (arts. 9, 10 y 14 quáter)

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md`
(`BOE-A-2015-945`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, fijado en
`sources/MANIFEST.json`): Decreto Legislativo 2/2014, de 22 de octubre, por el que se aprueba el texto
refundido de las disposiciones legales del Principado de Asturias en materia de tributos cedidos por
el Estado. Se copia la redacción vigente en 2026 —con la rúbrica y el apartado 1 del art. 14 quáter
según el art. 39.5 a 7 de la Ley 5/2025, de 31 de diciembre— y se excluyen las notas `<small>` de
consolidación, que no forman parte del texto articulado (`sources/README.md`); el fichero está
consolidado a 2026-01-01 y ninguna de las tres rúbricas trae redacción con efectos 1 de enero de
2027.

Los tres *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-08`, huella
`6e29158a711b2c466ecf10ad924da74b7380dfa72f345a71bba761a902aaedec`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AsturiasInternationalAdoptionDeduction:
  # Art. 9.1: 1.500 euros por cada hijo adoptado en el período impositivo, en los supuestos
  # de adopción internacional de la Ley 54/2007, siempre que el menor conviva con el
  # declarante. Art. 9.2: la adopción se entiende realizada en el ejercicio de la
  # inscripción en el Registro Civil español o, si no es necesaria, de la resolución
  # judicial o administrativa; ese hecho lo resuelve el llamador.
  # Art. 9.3: prorrateo por partes iguales en la declaración de cada contribuyente con
  # derecho que tribute individualmente.
  input internationally_adopted_children content integer
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output international_adoption_deduction content money

declaration scope AsturiasMultipleBirthDeduction:
  # Art. 10.1: 1.000 euros por hijo nacido o adoptado en el período impositivo en que se
  # lleve a cabo el nacimiento o la adopción, como consecuencia de partos múltiples o de
  # dos o más adopciones constituidas en la misma fecha. Art. 10.3: el menor ha de convivir
  # con el progenitor o adoptante y, en matrimonios o uniones de hecho, la deducción se
  # prorratea por partes iguales cuando se presenta declaración individual. Las
  # circunstancias se entienden referidas a la fecha de devengo.
  input multiple_birth_children content integer
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope AsturiasDepopulationBirthDeduction:
  # Art. 14 quáter.1: 300 euros por cada segundo hijo y sucesivos nacido o adoptado en el
  # período impositivo, siempre que el menor conviva con el declarante y este tenga su
  # residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica
  # según el Decreto 83/2025. Art. 14 quáter.2: prorrateo por partes iguales en la
  # declaración de cada contribuyente con derecho que tribute individualmente.
  # Art. 14 quáter.3: base imponible no superior a 35.000 euros en individual ni a 45.000 en
  # conjunta. Art. 14 quáter.4 está suprimido.
  input second_and_later_children_born content integer
  input residence_in_depopulation_risk_council content boolean
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output depopulation_birth_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **Los hechos de los arts. 9.1, 9.2, 10.1 y 14 quáter.1 llegan ya resueltos por el llamador.**
   La convivencia del menor con el declarante o con el progenitor o adoptante, la calificación de
   la adopción como internacional conforme a la Ley 54/2007, de 28 de diciembre, y el momento en que
   se entiende realizada la adopción —la inscripción en el Registro Civil español o, cuando no es
   necesaria, la resolución judicial o administrativa (arts. 9.2 y 10.2)— dependen de hechos que no
   están en `sources/` ni en el contrato congelado. Entran resueltos: el llamador solo entrega el
   número de hijos **con derecho** del período y no se le pide ningún dato de fecha (ADR 003 §4.2 y
   §4.4). El art. 10.3 añade que las circunstancias se entienden referidas a la fecha de devengo del
   impuesto, y por eso la comprobación de la convivencia se hace también fuera del módulo.

2. **El prorrateo de los arts. 9.3 y 10.3 solo opera en declaración individual.** Los dos apartados
   dicen «cuando éstos realicen declaración individual del impuesto», de modo que el *scope* recibe
   `taxpayers_sharing_deduction` y el llamador entrega `1` cuando no hay concurrencia de
   contribuyentes con derecho o cuando la declaración es conjunta. El módulo no recibe `filing_mode`
   en los arts. 9 y 10 porque la ley solo lo usa para decidir si hay reparto y ese dato ya lo aplica
   quien cuenta a los contribuyentes con derecho (nota del Planner en
   `docs/wave2_backlog/asturias.json`).

3. **El reparto es por partes iguales y la fracción vive en `[0, 1]` (ADR 003 §3.e.2).** La parte de
   cada contribuyente es `1 / n`, con el divisor blindado con `Integer.max of (…, 1)` para que un
   valor fuera de contrato —`taxpayers_sharing_deduction` es una precondición entero ≥ 1— no divida
   por cero (clase `zero_divisor` del ticket). El módulo no inventa un resultado para el cero.

4. **La base imponible del art. 14 quáter.3 es la suma de las dos bases imponibles.** El apartado
   dice «cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000
   euros en tributación conjunta»: la base imponible del Impuesto es la suma de la base imponible
   general y de la del ahorro (arts. 48 y 49 LIRPF), y el Manual práctico de Renta 2025 lo confirma
   al remitirse a las casillas [0435] y [0460] de la declaración. «No resulte superior» es `<=`
   (ADR 003 §1.1), así que 35.000,00 euros exactos en individual y 45.000,00 en conjunta dan derecho
   y el céntimo siguiente no. Una base negativa se conserva con su signo (arts. 48.a y 50.3 LIRPF,
   ADR 003 §4.1): el límite se cumple igual y no se recorta.

5. **El apartado 4 del art. 14 quáter está suprimido y no se modela.** La Ley 5/2025, de 31 de
   diciembre, suprime el apartado 4; el cuerpo consolidado conserva la rúbrica «**(Suprimido)**», que
   se transcribe para que la ausencia quede documentada. La deducción no tiene por tanto ningún tope
   adicional por declaración ni por hijo: solo los 300 euros por hijo y los límites del apartado 3.

6. **El divisor del art. 14 quáter.2 es el número de contribuyentes que cumplen los requisitos.** El
   apartado prorratea «por partes iguales en la declaración de cada uno de ellos aplicándose a
   aquellos que cumplan los requisitos para aplicarse el beneficio fiscal», de modo que
   `taxpayers_sharing_deduction` cuenta solo a los contribuyentes con derecho que además satisfacen
   la residencia en concejo y el límite del apartado 3. Es la lectura literal del inciso final y no
   la del art. 11.3, donde el Manual práctico precisa que el divisor es el número de contribuyentes
   con derecho con independencia de sus bases: los dos preceptos lo dicen de forma distinta y aquí
   manda el texto del art. 14 quáter.2 (duda abierta de severidad baja en el cierre del ticket).

7. **Sin derecho, importe cero: regla base y excepción positiva, nunca un `not`.** Las tres
   deducciones se modelan con una regla base de importe `$0` —el supuesto en que falta el hecho que
   abre el derecho— y la concesión como excepción encadenada de la anterior, bajo una condición
   positiva (`AGENTS.md` §1.2 y `docs/CATALA_1X_SPEC.md` §3.3). El resultado se acota además con
   `Money.max of $0, …` porque ninguna deducción en cuota puede ser negativa (ADR 003 §4.1), y el
   suelo se aplica al importe entero, no a cada sumando de una suma.

8. **Redondeo único (ADR 003 §3.c.1, §3.d.1 y `AGENTS.md` §5.4).** El número de hijos, el importe
   unitario y la parte de cada contribuyente se componen en `decimal` y el único producto sobre
   `money` convierte a céntimos una sola vez: 1.500,00 euros entre tres contribuyentes son 500,00 y
   1.000,00 entre tres son 333,33, no 333,34, que es lo que daría repartir un importe ya redondeado.
   Los importes de 1.500, 1.000 y 300 euros son cuantías legales y se escriben como `money`.

9. **La incompatibilidad entre deducciones se declara fuera del módulo.** Los arts. 9 y 10 son
   compatibles entre sí y el art. 14 quáter no declara incompatibilidad con ninguno de los dos; cada
   *scope* calcula la suya y el llamador entrega `$0` en las que no apliquen (ADR 004 §2). El módulo
   no añade ninguna exclusión que los preceptos no contengan.

## Artículo 9. Deducción por adopción internacional de menores.

1\. En los supuestos de adopción internacional de menores, en los términos establecidos en la Ley 54/2007, de 28 de diciembre, de Adopción internacional, el contribuyente podrá practicar una deducción de 1.500 euros por cada hijo adoptado en el período impositivo, siempre que el menor conviva con el declarante.

2\. La adopción se entenderá realizada en el ejercicio impositivo en que se lleve a cabo la inscripción en el Registro Civil español. Cuando la inscripción no sea necesaria, se atenderá al período impositivo en que se produzca la resolución judicial o administrativa correspondiente.

3\. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y éstos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos.

El apartado 1 fija la cuantía —1.500 euros por cada hijo adoptado en el período impositivo, en los
supuestos de adopción internacional de la Ley 54/2007 y con convivencia del menor—; el apartado 2
resuelve el período impositivo de la adopción por la inscripción en el Registro Civil español o, si
no es necesaria, por la resolución judicial o administrativa, un hecho que aporta el llamador; y el
apartado 3 reparte el importe por partes iguales entre los contribuyentes con derecho que tributan
individualmente. El artículo no tiene límite de base imponible, así que el *scope* no recibe bases.

```catala
scope AsturiasInternationalAdoptionDeduction:
  # Art. 9.3: «la deducción se prorrateará por partes iguales en la declaración de cada uno de
  # ellos». Fracción en `[0, 1]` por construcción (ADR 003 §3.e.2) y divisor a salvo de cero con
  # `Integer.max` (clase `zero_divisor` del ticket): con un contribuyente la parte es 1,0 y con
  # cuatro es 0,25.
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 9.1: sin hijos adoptados en el ámbito internacional en el período no hay deducción. Es la
  # regla base, un importe cero, no una condición negativa (AGENTS.md §1.2).
  label no_international_adoption_deduction_art_9
  definition international_adoption_deduction equals $0

  # Art. 9.1 y 9.3: 1.500 euros por cada hijo adoptado en el período impositivo, repartidos por
  # partes iguales. El número de hijos se acota en 0 (precondición entero ≥ 0) y el único producto
  # sobre `money` lleva la parte de cada contribuyente ya compuesta en `decimal` (ADR 003 §3.c.1 y
  # §3.d.1); el resultado se acota en $0 (ADR 003 §4.1).
  label international_adoption_deduction_art_9_1
  exception no_international_adoption_deduction_art_9
  definition international_adoption_deduction
  under condition internationally_adopted_children >= 1
  consequence equals
    Money.max of $0,
      ($1,500.00
       * (decimal of (Integer.max of (internationally_adopted_children, 0))
          * sharing_share))
```

## Artículo 10. Deducción por partos múltiples.

1\. Como consecuencia de partos múltiples o de dos o más adopciones constituidas en la misma fecha, los contribuyentes tendrán derecho a la aplicación de una deducción de 1.000 euros por hijo nacido o adoptado en el período impositivo en que se lleve a cabo el nacimiento o adopción.

2\. La adopción se entenderá realizada en el ejercicio impositivo en que se lleve a cabo la inscripción en el Registro Civil español. Cuando la inscripción no sea necesaria, se atenderá al período impositivo en que se produzca la resolución judicial o administrativa correspondiente.

3\. Esta deducción únicamente será de aplicación cuando el menor conviva con el progenitor o adoptante. En el supuesto de matrimonios o uniones de hecho la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos cuando éstos opten por la presentación de declaración individual. Las anteriores circunstancias se entenderán referidas a la fecha de devengo del impuesto.

El apartado 1 fija la cuantía —1.000 euros por hijo nacido o adoptado en el período en que se lleva a
cabo el nacimiento o la adopción, como consecuencia de partos múltiples o de dos o más adopciones
constituidas en la misma fecha—; el apartado 2 resuelve el período impositivo de la adopción igual
que el art. 9.2; y el apartado 3 exige convivencia del menor con el progenitor o adoptante a la fecha
de devengo y reparte el importe por partes iguales en matrimonios o uniones de hecho que presentan
declaración individual. Tampoco este artículo tiene límite de base imponible. La deducción no es un
tope por parto: se aplica por cada hijo, de modo que unos gemelos dan 2.000 euros.

```catala
scope AsturiasMultipleBirthDeduction:
  # Art. 10.3: mismo reparto por partes iguales que el art. 9.3, con la misma fracción en `[0, 1]`
  # (ADR 003 §3.e.2) y el mismo divisor blindado con `Integer.max` (clase `zero_divisor`).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 10.1: sin hijos nacidos o adoptados en el período a consecuencia de un parto múltiple o de
  # dos o más adopciones de la misma fecha no hay deducción. Regla base de importe cero.
  label no_multiple_birth_deduction_art_10
  definition multiple_birth_deduction equals $0

  # Art. 10.1 y 10.3: 1.000 euros por hijo, por partes iguales. El contador se acota en 0
  # (precondición entero ≥ 0) y el único producto sobre `money` convierte a céntimos una sola vez
  # (ADR 003 §3.c.1 y §3.d.1); el suelo `$0` cubre el importe entero (ADR 003 §4.1).
  label multiple_birth_deduction_art_10_1
  exception no_multiple_birth_deduction_art_10
  definition multiple_birth_deduction
  under condition multiple_birth_children >= 1
  consequence equals
    Money.max of $0,
      ($1,000.00
       * (decimal of (Integer.max of (multiple_birth_children, 0))
          * sharing_share))
```

## Artículo 14 quáter. Deducción por nacimiento o adopción de segundo y sucesivos hijos en concejos en riesgo de despoblamiento o en crisis demográfica.

1\. El contribuyente podrá practicar una deducción de 300 euros por cada segundo hijo y sucesivos, nacido o adoptado en el período impositivo, siempre que el menor conviva con el declarante y que el mismo tenga su residencia habitual en concejos en riesgo de despoblamiento o en crisis demográfica, así clasificados según lo dispuesto en el Decreto 83/2025, de 23 de junio, por el que establece la zonificación demográfica y se regula el Indicador Sintético de Estado Demográfico del Principado de Asturias.

2\. La deducción únicamente resultará aplicable en los supuestos de convivencia del contribuyente con el resto de la unidad familiar. Cuando exista más de un contribuyente con derecho a la aplicación de la deducción y estos realicen declaración individual del impuesto, la deducción se prorrateará por partes iguales en la declaración de cada uno de ellos aplicándose a aquellos que cumplan los requisitos para aplicarse el beneficio fiscal. Las anteriores circunstancias se entenderán referidas a la fecha de devengo del impuesto.

3\. Solo tendrá derecho a esta deducción el contribuyente cuya base imponible no resulte superior a 35.000 euros en tributación individual ni a 45.000 euros en tributación conjunta.

4\. **(Suprimido)**

El apartado 1 fija la cuantía —300 euros por cada segundo hijo y sucesivos nacido o adoptado en el
período— y los dos requisitos que la abren: convivencia del menor con el declarante y residencia
habitual de este en concejos en riesgo de despoblamiento o en crisis demográfica según el Decreto
83/2025, que no está en `sources/MANIFEST.json` y llega como hecho del llamador. El apartado 2 añade
la convivencia del contribuyente con el resto de la unidad familiar, reparte la deducción por partes
iguales entre los contribuyentes con derecho que tributan individualmente y refiere las
circunstancias a la fecha de devengo. El apartado 3 es el único límite de base imponible de los tres
artículos del ticket: 35.000 euros en tributación individual y 45.000 en conjunta. El apartado 4 está
suprimido y se transcribe tal cual, sin modelarse.

```catala
scope AsturiasDepopulationBirthDeduction:
  # Art. 14 quáter.3: «cuya base imponible no resulte superior a 35.000 euros en tributación
  # individual ni a 45.000 euros en tributación conjunta». La base imponible es la suma de las bases
  # general y del ahorro (arts. 48 y 49 LIRPF; el Manual práctico de Renta 2025 cita las casillas
  # [0435] y [0460]) y «no resulte superior» es `<=` (ADR 003 §1.1): 35.000,00 euros exactos dan
  # derecho en individual y 45.000,00 en conjunta. Una base negativa se conserva con su signo
  # (ADR 003 §4.1) y el límite se cumple igual.
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 14 quáter.2: reparto por partes iguales entre los contribuyentes con derecho que cumplen
  # los requisitos (nota 6). Fracción en `[0, 1]` (ADR 003 §3.e.2) y divisor blindado con
  # `Integer.max` (clase `zero_divisor`).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 14 quáter.1: sin segundos hijos ni sucesivos con derecho, sin residencia en concejo en
  # riesgo de despoblamiento o sin base imponible dentro del límite, no hay deducción. Regla base de
  # importe cero; los tres requisitos entran como condición positiva de la excepción, nunca como
  # condiciones negativas (AGENTS.md §1.2).
  label no_depopulation_birth_deduction_art_14_quater
  definition depopulation_birth_deduction equals $0

  # Art. 14 quáter.1, 14 quáter.2 y 14 quáter.3: 300 euros por cada segundo hijo y sucesivos, por
  # partes iguales. El contador llega con los hijos que conviven ya depurados y se acota en 0
  # (precondición entero ≥ 0); el único producto sobre `money` convierte a céntimos una sola vez
  # (ADR 003 §3.c.1 y §3.d.1) y el suelo `$0` cubre el importe entero (ADR 003 §4.1).
  label depopulation_birth_deduction_art_14_quater_1
  exception no_depopulation_birth_deduction_art_14_quater
  definition depopulation_birth_deduction
  under condition residence_in_depopulation_risk_council
    and income_limit_met
    and second_and_later_children_born >= 1
  consequence equals
    Money.max of $0,
      ($300.00
       * (decimal of (Integer.max of (second_and_later_children_born, 0))
          * sharing_share))
```
