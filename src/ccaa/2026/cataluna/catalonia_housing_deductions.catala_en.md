> Module Catalonia_housing_deductions
> Using Fiscal_types

# W2-CT-06 — Deducciones de vivienda habitual: rehabilitación y tramo autonómico de la inversión (arts. 612-4 y 613-1)

Las dos deducciones de la cuota íntegra autonómica catalana que giran sobre la vivienda habitual: la
rehabilitación del art. 612-4 —el 1,5 % de las cantidades satisfechas, con base máxima de 9.040
euros anuales— y el tramo autonómico de la deducción por inversión en la vivienda habitual del
régimen transitorio de la disposición transitoria decimoctava LIRPF (art. 613-1), con sus tres
porcentajes: el 7,5 % general, el 15 % de las obras de adecuación para personas con discapacidad y el
9 % de quien adquirió la vivienda antes del 30 de julio de 2011 y se encuentra en alguna de las
situaciones del apartado 2. Cada `scope` publica su propio importe; la aplicación de los dos a la
cuota líquida autonómica del art. 77 LIRPF y su suma son del ticket de cierre de la tanda.

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 312 y 314 para el art. 612-4 y 462 a 478 para el art. 613-1. Se transcriben los dos apartados
del art. 612-4 y los dos del art. 613-1, con las cuatro letras del apartado 2 y su párrafo final, y
se omiten las notas `<small>` de consolidación (historial de reformas) y el rótulo `######` con el
que el BOE encabeza cada precepto, que sustituye el encabezado de cada sección de este fichero. La
nota «Téngase en cuenta» de las líneas 452 a 456 pertenece al art. 612-14 y no a estos preceptos, y
la redacción transcrita es la vigente en el ejercicio 2026.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Las dos deducciones son compatibles y no se suman dentro de un `scope`.** El art. 612-4.1 lo
   dice expresamente («sin perjuicio de la aplicación del tramo autonómico de la deducción por
   inversión en la vivienda habitual»), así que no hay incompatibilidad que modelar: cada `scope`
   devuelve su importe y la suma del art. 77.1.b) LIRPF la hace el cierre de la tanda.
2. **El tope de 9.040 euros es de la base, no del resultado.** El art. 612-4.2 limita «la base
   máxima de la deducción», de modo que `Money.min` se aplica sobre las cantidades satisfechas antes
   del producto (ADR 003 §3.b). El suelo en `$0` impide que un importe satisfecho negativo del
   llamador produzca una deducción negativa (ADR 003 §4.1).
3. **Una sola conversión a `money` (ADR 003 §3.c.1 y §3.d.1).** El producto del 1,5 % se compone en
   `decimal` sobre la base ya topada y la conversión a `money` es única, en el último paso; lo mismo
   con los dos sumandos del art. 613-1, que se suman en `decimal` y se convierten una sola vez.
4. **El 9 % sustituye al 7,5 % y no se le suma (ADR 005 §7).** El apartado 2 dice «se aplican el
   porcentaje del 9 %», así que las dos reglas van con `label` y `exception` encadenada —general
   primero, 9 % después— y la salida se calcula una sola vez, sin condición negativa en la regla
   general (`AGENTS.md` §1.2 y ADR 003 §4.3).
5. **El 15 % de las obras de adecuación tiene base propia (ADR 005 §7).** El art. 613-1.1.b) remite
   al art. 68.1.4 LIRPF, cuya base son las cantidades satisfechas en esas obras, así que no compite
   con el 9 % ni con el 7,5 %: el contrato recibe las dos bases por separado
   (`housing_investment_amounts_paid` y `disability_adaptation_works_amounts_paid`), cada una con su
   porcentaje, y el reparto de los justificantes entre las dos bases es del llamador.
6. **El límite de 30.000 euros condiciona solo el 9 %.** El párrafo final del apartado 2 empieza con
   «Para poder disfrutar de este porcentaje de deducción», que es el del 9 %: el 7,5 % general del
   apartado 1 y el 15 % de las obras de adecuación no están sujetos a ese límite de renta.
7. **Las cuatro situaciones del apartado 2 son alternativas.** El apartado dice «alguna de les
   situaciones» —así, con la forma catalana, en el texto consolidado—, de modo que basta una y no se
   acumulan en un importe mayor.
8. **Los umbrales se leen con la desigualdad del BOE (ADR 003 §1.1).** «Treinta y dos años o menos»
   es `taxpayer_age <= 32`, «ciento ochenta y tres días o más» es `>= 183`, «grado de discapacidad
   igual o superior al 65 %» es `Fiscal_types.DisabilityLevel` `AtLeast65` —el grado del art. 60.3
   LIRPF, no un porcentaje suelto— y «no exceda de 30.000 euros» es `<= $30,000`.
9. **La edad se computa a la fecha de devengo.** La letra a) del apartado 2 la ancla «en la fecha de
   devengo del impuesto» y el art. 61.3.ª LIRPF la toma como referencia de las circunstancias
   personales; el `scope` recibe las dos fechas y calcula la edad con `Fiscal_types.CompletedAge`
   (ADR 001 y ADR 003 §1.3).
10. **La fecha de 30 de julio de 2011 no se recalcula.** El apartado 2 la usa como dato de la
    adquisición o de los pagos para la construcción, y el módulo lo recibe ya depurado en
    `acquisition_or_payments_before_30_july_2011`. El derecho al régimen transitorio de la
    disposición transitoria decimoctava LIRPF es precondición del llamador: el `scope` solo se
    invoca para contribuyentes a los que ese régimen es aplicable (art. 613-1.1).
11. **La base imponible menos el mínimo entra ya calculada.** El párrafo final del apartado 2 suma
    la base imponible general y la del ahorro y resta el mínimo personal y familiar, y en
    tributación conjunta ordena computar el límite «de modo individual para cada uno de los
    contribuyentes que tenga derecho»: el reparto entre los miembros de la unidad familiar es del
    llamador y el módulo recibe el importe de cada contribuyente (ADR 003 §4.2).
12. **Nada que la norma no define se calcula.** El concepto de rehabilitación de la disposición
    transitoria decimoctava LIRPF, el grado de discapacidad del art. 68.1.4 LIRPF, el mínimo
    personal y familiar y los días en paro entran como datos del llamador (ADR 003 §4.2).
13. **La deducción nunca es negativa (ADR 003 §4.1).** Una cantidad satisfecha o una base negativas
    son un dato fuera de dominio del llamador, pero el importe de una deducción en cuota es una
    minoración: cada sumando del art. 613-1 se acota en `0.0` antes de la conversión única y la
    clase de entrada `negative_money` lo fija con tests.
14. **Las dos bases del art. 613-1 entran ya calculadas bajo el régimen transitorio (ADR 003
    §4.2).** El art. 613-1 no fija base máxima propia: sus porcentajes se aplican a las cantidades
    satisfechas por la inversión y por las obras de adecuación tal como resultan del régimen
    transitorio de la disposición transitoria decimoctava LIRPF, que es el que limita la base anual
    del art. 68.1 en su redacción a 31 de diciembre de 2012, y ese cálculo es del llamador. Por eso
    el tope de 9.040 euros aparece solo en el art. 612-4.2, que sí lo impone a su propia deducción,
    y no se repite aquí: el texto del tramo autonómico no lo contiene.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, huella
`6f9a833401e7d42a2b8d8c869d66a6c261e25ff6b8ee05a473dd4c5172f46290`). No se modifica sin pasar por el
Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CataloniaRehabilitationDeduction:
  # Art. 612-4.1 del Decreto Legislativo 1/2024: deducción del 1,5 % de las cantidades
  # satisfechas en el período impositivo por la rehabilitación de la vivienda habitual, sin
  # perjuicio del tramo autonómico de la deducción por inversión en la vivienda habitual.
  # Art. 612-4.2: la base máxima de la deducción es de 9.040 euros anuales.
  input rehabilitation_amounts_paid content money
  internal deduction_base content money
  internal deduction_amount content decimal
  output rehabilitation_deduction content money

declaration scope CataloniaPrimaryResidenceInvestmentDeduction:
  # Art. 613-1.1.a): «Con carácter general, el 7,5 %» de las cantidades satisfechas por la
  # inversión en la vivienda habitual. Art. 613-1.1.b): «El 15 % si se trata de las obras de
  # adecuación de la vivienda habitual de personas con discapacidad a las que se refiere el
  # número 4 del artículo 68.1» de la Ley 35/2006. Art. 613-1.2: «Los contribuyentes que han
  # adquirido la vivienda habitual antes del 30 de julio de 2011, o han satisfecho antes de
  # esta fecha cantidades para la construcción de la vivienda habitual y tengan derecho a la
  # deducción por inversión en la vivienda, se aplican el porcentaje del 9 %» si están en
  # alguna de las situaciones de las letras a) a d), con el límite de 30.000 euros.
  # ADR 005 §7: el 9 % sustituye al 7,5 % —no se suman— y el 15 % de las obras de adecuación
  # tiene base propia, las cantidades de esas obras (art. 68.1.4 LIRPF), así que no compite
  # con el 9 %: son dos bases y cada una lleva su porcentaje.
  # Base del 7,5 % o del 9 %: cantidades satisfechas por la inversión en la vivienda habitual.
  input housing_investment_amounts_paid content money
  # Base del 15 %: cantidades satisfechas en las obras de adecuación de la vivienda habitual
  # de personas con discapacidad del art. 68.1.4 LIRPF (ADR 005 §7).
  input disability_adaptation_works_amounts_paid content money
  # Art. 613-1.2: «han adquirido la vivienda habitual antes del 30 de julio de 2011, o han
  # satisfecho antes de esta fecha cantidades para la construcción».
  input acquisition_or_payments_before_30_july_2011 content boolean
  input taxpayer_birth_date content date
  input accrual_date content date
  input days_registered_as_unemployed content integer
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 613-1.2.d): «Formar parte de una unidad familiar que incluya por lo menos un hijo
  # en la fecha de devengo del impuesto».
  input family_unit_includes_at_least_one_child content boolean
  # Art. 613-1.2, párrafo final: base imponible general más ahorro menos el mínimo personal y
  # familiar de cada contribuyente con derecho; en tributación conjunta se computa de modo
  # individual para cada uno.
  input taxpayer_income_minus_allowance content money
  internal taxpayer_age content integer
  internal circumstances_of_section_2_met content boolean
  internal income_limit_met content boolean
  # Art. 613-1.1.a) y 613-1.2: 7,5 % con carácter general y 9 % —en lugar del 7,5 %— para
  # quien está en alguna de las situaciones del apartado 2 y no excede los 30.000 euros
  # (ADR 005 §7: el 9 % sustituye al 7,5 %, no se suma).
  internal applicable_percentage content decimal
  # Art. 613-1.1.a) y 613-1.2: el porcentaje que corresponda sobre la base de la inversión, en
  # `decimal` y sin redondear.
  internal investment_deduction content decimal
  # Art. 613-1.1.b) y art. 68.1.4 LIRPF: el 15 % sobre su propia base, la de las obras de
  # adecuación (ADR 005 §7).
  internal adaptation_works_deduction content decimal
  output primary_residence_investment_deduction content money
```

## Artículo 612-4. Deducción por rehabilitación de la vivienda habitual

1\. Sin perjuicio de la aplicación del tramo autonómico de la deducción por inversión en la vivienda habitual, de acuerdo con lo que dispone el artículo 78.2 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, en los términos establecidos en la disposición transitoria decimoctava de la misma Ley, se establece una deducción del 1,5 % de las cantidades satisfechas en el periodo impositivo por la rehabilitación de la vivienda que constituya o deba constituir la vivienda habitual de los contribuyentes.

2\. La base máxima de la deducción es de 9.040 euros anuales.

El 1,5 % de las cantidades satisfechas por la rehabilitación de la vivienda habitual, con la base de
la deducción limitada a 9.040 euros anuales. El tope se aplica sobre la base, antes del producto
(nota 2), y la deducción se convierte a `money` una sola vez (nota 3). El `scope` no define qué es
rehabilitación: el art. 612-4.1 remite a la disposición transitoria decimoctava LIRPF y la base entra
ya calificada por el llamador (nota 12). No hay excepción legal que encadenar, así que las dos
definiciones van sin `label`.

```catala
scope CataloniaRehabilitationDeduction:
  # Art. 612-4.2: «La base máxima de la deducción es de 9.040 euros anuales». El tope se aplica
  # sobre la base y antes del producto, en `money` (nota 2 y ADR 003 §3.b), y el suelo en `$0` evita
  # que una cantidad satisfecha negativa —dato fuera de dominio del llamador— devuelva una deducción
  # negativa (nota 13 y ADR 003 §4.1). El segundo argumento de `Money.max` va entre paréntesis por
  # la precedencia de estas funciones (docs/CATALA_1X_SPEC.md §6).
  definition deduction_base equals
    Money.max of $0, (Money.min of $9,040, rehabilitation_amounts_paid)

  # Art. 612-4.1: «se establece una deducción del 1,5 % de las cantidades satisfechas en el periodo
  # impositivo por la rehabilitación de la vivienda». El producto se compone en `decimal`, sobre la
  # base ya topada, y no redondea (nota 3 y ADR 003 §3.c.1).
  definition deduction_amount equals (decimal of deduction_base) * 1.5%

  # Conversión única a `money` de la magnitud del art. 612-4.1: el único redondeo al céntimo de toda
  # la cadena (nota 3 y ADR 003 §3.d.1).
  definition rehabilitation_deduction equals $1.00 * deduction_amount
```

## Artículo 613-1. Deducción por inversión en la vivienda habitual

1\. Para los contribuyentes a los que sea aplicable el régimen transitorio de la deducción por inversión en la vivienda habitual regulada en la disposición transitoria decimoctava de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio, los porcentajes de deducción por inversión en vivienda habitual en el tramo autonómico son los siguientes:

a) Con carácter general, el 7,5 %.

b) El 15 % si se trata de las obras de adecuación de la vivienda habitual de personas con discapacidad a las que se refiere el número 4 del artículo 68.1 de la Ley 35/2006, de 28 de noviembre, del impuesto sobre la renta de las personas físicas y de modificación parcial de las leyes de los impuestos sobre sociedades, sobre la renta de no residentes y sobre el patrimonio.

2\. Los contribuyentes que han adquirido la vivienda habitual antes del 30 de julio de 2011, o han satisfecho antes de esta fecha cantidades para la construcción de la vivienda habitual y tengan derecho a la deducción por inversión en la vivienda, se aplican el porcentaje del 9 % cuando se encuentren en alguna de les situaciones siguientes:

a) Tener treinta y dos años o menos en la fecha de devengo del impuesto.

b) Haber estado en el paro durante ciento ochenta y tres días o más durante el ejercicio.

c) Tener un grado de discapacidad igual o superior al 65 %.

d) Formar parte de una unidad familiar que incluya por lo menos un hijo en la fecha de devengo del impuesto.

Para poder disfrutar de este porcentaje de deducción, es necesario que la suma de la base imponible general y del ahorro, menos el mínimo personal y familiar, en la declaración del impuesto sobre la renta de las personas físicas del contribuyente correspondiente al ejercicio en el que se aplica la deducción no exceda de 30.000 euros. En el caso de tributación conjunta, este límite se computa de modo individual para cada uno de los contribuyentes que tenga derecho a la deducción por haber realizado inversiones en la vivienda habitual durante el ejercicio.

El 7,5 % general sobre las cantidades satisfechas por la inversión en la vivienda habitual, el 15 %
sobre su propia base —las cantidades de las obras de adecuación del art. 68.1.4 LIRPF— y el 9 % que
sustituye al 7,5 % para quien adquirió la vivienda antes del 30 de julio de 2011 y está en alguna de
las cuatro situaciones del apartado 2 sin exceder los 30.000 euros. Los dos sumandos se componen y se
suman en `decimal` y se convierten a `money` una sola vez (notas 3 a 7), y cada uno se acota en `0.0`
para que la deducción no sea negativa (nota 13). Las dos bases llegan calculadas bajo el régimen
transitorio, con los límites de su propia base ya aplicados por el llamador (nota 14).

```catala
scope CataloniaPrimaryResidenceInvestmentDeduction:
  # Art. 613-1.2.a): «Tener treinta y dos años o menos en la fecha de devengo del impuesto». La edad
  # se computa en años completos a la fecha de devengo (art. 61.3.ª LIRPF, ADR 001 y ADR 003 §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 613-1.2: «cuando se encuentren en alguna de les situaciones siguientes», que son las de las
  # letras a) a d) y alternativas entre sí (nota 7). «treinta y dos años o menos» es `<= 32`,
  # «ciento ochenta y tres días o más» es `>= 183` y «grado de discapacidad igual o superior al
  # 65 %» es el grado del art. 60.3 LIRPF, `AtLeast65` (nota 8 y ADR 003 §1.1).
  definition circumstances_of_section_2_met equals
    taxpayer_age <= 32
    or days_registered_as_unemployed >= 183
    or disability_level = AtLeast65
    or family_unit_includes_at_least_one_child

  # Art. 613-1.2, párrafo final: «es necesario que la suma de la base imponible general y del ahorro,
  # menos el mínimo personal y familiar, [...] no exceda de 30.000 euros», que es `<=` (nota 8 y
  # ADR 003 §1.1). El importe llega ya calculado y, en tributación conjunta, ya repartido por el
  # llamador (nota 11).
  definition income_limit_met equals
    taxpayer_income_minus_allowance <= $30,000

  # Art. 613-1.1.a): «Con carácter general, el 7,5 %». Es la regla general del porcentaje y la
  # modifican los dos supuestos siguientes (nota 4 y ADR 003 §4.3).
  label general_percentage_art_613_1_1_a
  definition applicable_percentage equals 7.5%

  # Art. 613-1.2: quien adquirió la vivienda habitual antes del 30 de julio de 2011 —o satisfizo
  # antes de esa fecha cantidades para su construcción— y está en alguna de las situaciones del
  # apartado 2 «se aplican el porcentaje del 9 %», siempre que la base imponible menos el mínimo no
  # exceda de 30.000 euros. El 9 % sustituye al 7,5 % y no se le suma (nota 4 y ADR 005 §7).
  label reduced_percentage_art_613_1_2
  exception general_percentage_art_613_1_1_a
  definition applicable_percentage
  under condition
    acquisition_or_payments_before_30_july_2011
    and circumstances_of_section_2_met
    and income_limit_met
  consequence equals 9%

  # Art. 613-1.1.a) y 1.2: el porcentaje que corresponda sobre las cantidades satisfechas por la
  # inversión en la vivienda habitual, en `decimal` y sin redondear (nota 3). El suelo en `0.0`
  # acota el sumando de una base negativa fuera de dominio (nota 13 y ADR 003 §4.1).
  definition investment_deduction equals
    Decimal.max of (0.0, ((decimal of housing_investment_amounts_paid) * applicable_percentage))

  # Art. 613-1.1.b): «El 15 % si se trata de las obras de adecuación de la vivienda habitual de
  # personas con discapacidad a las que se refiere el número 4 del artículo 68.1» de la Ley 35/2006.
  # La base es la de esas obras, distinta de la de la inversión (nota 5 y ADR 005 §7), y el sumando
  # se acota en `0.0` por el mismo motivo (nota 13).
  definition adaptation_works_deduction equals
    Decimal.max of (0.0,
                    ((decimal of disability_adaptation_works_amounts_paid) * 15%))

  # Art. 613-1: suma de los dos sumandos en `decimal` y conversión única a `money`, que es el único
  # redondeo al céntimo de toda la cadena (nota 3 y ADR 003 §3.d.1).
  definition primary_residence_investment_deduction equals
    $1.00 * (investment_deduction + adaptation_works_deduction)
```
