> Module Catalonia_rent_deductions
> Using Fiscal_types

# W2-CT-05 — Deducciones por alquiler de la vivienda habitual: regla general y víctimas de violencia machista (arts. 612-3 y 612-11)

Las dos deducciones de la cuota íntegra autonómica catalana que se calculan sobre el alquiler de la
vivienda habitual: la regla general del art. 612-3, con las circunstancias de la letra a) y el
límite de renta de la letra b), y la deducción reforzada del art. 612-11 para la víctima de
violencia machista. Cada `scope` calcula y publica su propio importe; la aplicación de las dos a la
cuota líquida autonómica del art. 77 LIRPF y su suma son del ticket de cierre `W2-CT-13`
(ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/cataluna/BOE-A-2024-6951.md` (norma
`CCAA_CATALUNA` del `sources/MANIFEST.json`, commit `af00db0c3136bc6b6758ca2cd20807994b70f6c2`),
líneas 276 a 304 para el art. 612-3 y 388 a 394 para el art. 612-11. Se transcriben los nueve
apartados del art. 612-3 —incluidos los requisitos de acreditación de los apartados 7, 8 y 9, que
no generan cálculo— y los dos del art. 612-11, y se omiten las notas `<small>` de consolidación
(historial de reformas), que no forman parte del texto articulado: los dos artículos vienen de la
Ley 8/2025, de 30 de julio, y del Decreto-ley 5/2025, de 25 de marzo, con efectos desde el 1 de
enero de 2025, y son la redacción vigente en el ejercicio 2026.

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Los requisitos son derecho a la deducción, no datos del cálculo.** Las cuatro circunstancias
   de la letra a) del art. 612-3.1 y la pertenencia a familia numerosa o monoparental del
   apartado 2 abren el derecho; no modulan un tramo de su importe. Se modelan con una regla
   general de `$0` y una cadena de `exception` encadenadas —apartado 1, apartado 2 y apartado 3—
   en el orden de prelación del texto, sin condiciones negativas en la regla general
   (`AGENTS.md` §1.2 y ADR 003 §4.3). El apartado 3 se encadena en último lugar porque solo
   añade un tope y un límite de renta más altos a los dos anteriores.
2. **Las cuatro circunstancias de la letra a) son alternativas y no se acumulan.** El apartado 4
   lo dice expresamente («con independencia de que en un mismo sujeto pasivo puedan concurrir más
   de una circunstancia»): una sola condición disyuntiva las agrupa y nada se suma por cumplir
   dos.
3. **Orden de las tres operaciones del apartado 5.** El dividendo es
   `min(10 % × gasto total de la vivienda; 1.000 euros)`, se reparte entre los declarantes con
   derecho y **después** se aplica el tope individual del apartado 1 (500 euros) o del apartado 2
   (1.000 euros) sobre la parte de cada uno (ADR 005 §4). Meter el reparto dentro del porcentaje
   dejaría a cada cotitular un tope entero y la vivienda podría deducir el doble de su límite. La
   entrada del alquiler es el gasto **total** de la vivienda, no lo que satisface cada declarante;
   con un único declarante los dos importes coinciden. Caso de control (ADR 005 §4): dos
   declarantes del apartado 1 con 6.000 euros de gasto total dan 300,00 euros cada uno, no 250,00.
4. **Una sola conversión a `money` (ADR 003 §3.c.1 y §3.d.1).** El dividendo, el reparto y el
   tope se componen en `decimal` —también el tope de 1.000 euros del dividendo, para no redondear
   dos veces— y la conversión a `money` es única, en el último paso. El único importe legal en
   `money` es el tope del contribuyente (500, 1.000 y 1.200 euros).
5. **El tope de 1.000 euros de la tributación conjunta es de la declaración, no del declarante.**
   El art. 612-3.3 fija «el importe máximo de la deducción» en 1.000 euros y el apartado 4 ordena
   que la deducción «solo puede aplicarse una vez» (ADR 005 §5): en tributación conjunta no se
   reparte entre los miembros de la unidad familiar. El apartado 5 divide entre declaraciones
   («cada uno de ellos podrá aplicar **en su declaración**»), así que el llamador pasa
   `taxpayers_with_right_for_same_dwelling = 1` en la declaración conjunta. El número de
   declarantes sigue siendo su precondición y el módulo acota el divisor a 1 para no dividir por
   cero (ADR 003 §4.4).
6. **Una sola vivienda habitual por declaración.** El caso de dos viviendas en la misma
   declaración queda fuera del dominio del `scope`: el reparto del apartado 5 presupone que todos
   los declarantes con derecho comparten la vivienda (ADR 005 §5, precondición documentada).
7. **Los umbrales se leen con la desigualdad del BOE (ADR 003 §1.1).** «35 años o menos» es
   `taxpayer_age <= 35`, «183 días o más» es `>= 183`, «grado de discapacidad igual o superior al
   65 %» es `Fiscal_types.DisabilityLevel` `AtLeast65` —el grado del art. 60.3 LIRPF, no un
   porcentaje suelto—, «no sea superior a 30.000 euros» y «de 45.000 euros» son `<=`, y «como
   máximo durante tres ejercicios consecutivos» es `years_applying_deduction <= 3`, contando el
   ejercicio de la propia declaración.
8. **La edad se computa a la fecha de devengo.** La letra a) del art. 612-3.1 ancla la edad «en la
   fecha de devengo del impuesto» y el art. 61.3.ª LIRPF la toma como referencia de las
   circunstancias personales; el `scope` recibe las dos fechas y calcula la edad con
   `Fiscal_types.CompletedAge` (ADR 001 y ADR 003 §1.3). «Ser viudo o viuda y tener 65 años o más»
   entra como hecho ya depurado por el llamador, porque exige la concurrencia de la viudedad y de
   la edad.
9. **La deducción nunca es negativa (ADR 003 §4.1).** Un gasto o una cantidad satisfecha negativos
   son un dato fuera de dominio del llamador, pero el importe de una deducción en cuota es una
   minoración: la cadena se acota en `0.0` antes de convertir a `money` y la clase de entrada
   `negative_money` lo fija con tests.
10. **Nada que la norma no define se calcula.** La condición de familia numerosa (Ley 40/2003) o
    monoparental, los 183 días en paro, la acreditación de la violencia machista por los medios de
    la Ley 5/2008, la identificación del arrendador y la justificación documental de los
    apartados 7 a 9 entran como datos del llamador (ADR 003 §4.2).
11. **Sin incompatibilidad entre las dos deducciones.** Ni el texto ni el Manual práctico de Renta
    2025 las declaran incompatibles, así que no se inventa una (ADR 005 §6): el llamador puede
    sumar las dos si el contribuyente cumple los dos supuestos. El reparto por vivienda que el
    Manual añade al art. 612-11 tampoco se modela, porque los apartados 1 y 2 del texto fijado no
    lo contienen (`AGENTS.md` §1.1); queda como deuda documentada del ticket (ADR 005 §6).
12. **La elevación del art. 612-11 va con `label`/`exception`.** El párrafo segundo eleva el
    porcentaje y el tope a la vez, de modo que cada uno lleva su regla general y su excepción
    encadenada y la salida se calcula una sola vez: duplicar la salida por rama obligaría a
    mantener dos cadenas idénticas.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/cataluna.json`, huella
`bdf7530b0ddcf6d2dc3ea578047258bd99437c55f48a2ffab67608e217b1310b`). No se modifica sin pasar por
el Planner, y el Coder la reproduce completa y sin cambios.

```catala-metadata
declaration scope CataloniaPrimaryResidenceRentDeduction:
  # Art. 612-3.1: 10 %, hasta un máximo de 500 euros anuales, de las cantidades satisfechas
  # por el alquiler de la vivienda habitual, con las circunstancias de la letra a) y el
  # límite de renta de la letra b). Art. 612-3.2: 10 %, hasta 1.000 euros, para familias
  # numerosas o monoparentales a la fecha de devengo. Art. 612-3.3: en tributación conjunta
  # el importe máximo de la deducción es de 1.000 euros y el de la suma de la base imponible
  # general y del ahorro, menos el mínimo personal y familiar, de la unidad familiar es de
  # 45.000 euros. Art. 612-3.4: la deducción se aplica una sola vez.
  # Art. 612-3.5: «el importe que se obtenga de dividir la cantidad resultante de la
  # aplicación del 10 % del gasto total o el límite máximo de 1.000 euros, si procede, por el
  # número de declarantes con derecho a la deducción». El dividendo es
  # min(10 % × gasto total de la vivienda; 1.000 euros) y se reparte entre los declarantes
  # con derecho; el tope individual del apartado 1 (500 euros) o del apartado 2 (1.000 euros)
  # se aplica después, sobre la parte de cada uno (ADR 005 §4). Caso de control: dos
  # declarantes del apartado 1 con 6.000 euros de gasto total dan 300,00 euros cada uno.
  # La entrada del alquiler es el gasto total de la vivienda, no lo que satisface cada
  # declarante; con un único declarante los dos importes coinciden (ADR 005 §4).
  # Precondición: los declarantes con derecho comparten una única vivienda habitual; el caso
  # de dos viviendas en una misma declaración queda fuera del dominio del scope (ADR 005 §5).
  input total_dwelling_rent_expenditure content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayer_birth_date content date
  # Art. 612-3.1.a): «en la fecha de devengo del impuesto».
  input accrual_date content date
  # Art. 612-3.1.a): «Haber estado en paro 183 días o más durante el ejercicio».
  input days_registered_as_unemployed content integer
  input disability_level content Fiscal_types.DisabilityLevel
  # Art. 612-3.1.a): «Ser viudo o viuda y tener 65 años o más».
  input widow_or_widower_aged_65_or_over content boolean
  # Art. 612-3.1.b) y 3: suma de la base imponible general y del ahorro menos el mínimo
  # personal y familiar, del contribuyente y de la unidad familiar en tributación conjunta.
  input taxpayer_income_minus_allowance content money
  input family_unit_income_minus_allowance content money
  # Art. 612-3.2 y 6: familia numerosa (Ley 40/2003) o monoparental a la fecha de devengo.
  input large_or_single_parent_family content boolean
  # Art. 612-3.5: número de declarantes con derecho a la deducción por la misma vivienda.
  # Precondición del llamador: >= 1, porque es el divisor del reparto.
  input taxpayers_with_right_for_same_dwelling content integer
  internal taxpayer_age content integer
  internal circumstances_of_letter_a_met content boolean
  internal income_limit_met content boolean
  # Art. 612-3.5: min(10 % × gasto total de la vivienda; 1.000 euros), el dividendo que se
  # reparte entre los declarantes con derecho (ADR 005 §4).
  internal dwelling_dividend content decimal
  # Art. 612-3.5: dividendo / número de declarantes con derecho, en `decimal` y con un único
  # redondeo al céntimo al pasar a `money` (ADR 003 §3.c.1 y §3.d.1).
  internal prorated_deduction content decimal
  # Art. 612-3.1 (500 euros), 612-3.2 (1.000 euros) y 612-3.3 (1.000 euros en tributación
  # conjunta, un solo tope para toda la declaración: ADR 005 §5).
  internal applicable_cap content money
  output primary_residence_rent_deduction content money

declaration scope CataloniaGenderViolenceRentDeduction:
  # Art. 612-11.1: 20 %, hasta un máximo de 1.000 euros anuales, de las cantidades
  # satisfechas por el alquiler de la vivienda habitual de la víctima de violencia
  # machista; el porcentaje y el tope se elevan al 25 % y 1.200 euros si además tiene una
  # discapacidad igual o superior al 65 % o algún hijo o hija menor de edad a cargo.
  input rent_amounts_paid content money
  # Art. 612-11.1 y 2: condición acreditada por los medios de la Ley 5/2008.
  input gender_violence_victim_accredited content boolean
  input disability_level content Fiscal_types.DisabilityLevel
  input has_dependent_minor_child content boolean
  # Art. 612-11.1: «siempre que su base imponible total, menos el mínimo personal y
  # familiar no sea superior a 30.000 euros anuales».
  input taxpayer_income_minus_allowance content money
  # Art. 612-11.1, párrafo tercero: máximo tres ejercicios consecutivos.
  input years_applying_deduction content integer
  internal enhanced_percentage_and_cap content boolean
  internal applicable_percentage content decimal
  internal applicable_cap content money
  internal deduction_after_income_limit content decimal
  output gender_violence_rent_deduction content money

```

## Artículo 612-3. Deducción por alquiler de la vivienda habitual

1\. Los contribuyentes pueden deducir el 10 %, hasta un máximo de 500 euros anuales, de las cantidades satisfechas en el período impositivo en concepto de alquiler de la vivienda habitual, siempre que cumplan los siguientes requisitos:

a) Que se encuentren en alguna de las siguientes situaciones:

– Tener 35 años o menos en la fecha de devengo del impuesto.

– Haber estado en paro 183 días o más durante el ejercicio.

– Tener un grado de discapacidad igual o superior al 65 %.

– Ser viudo o viuda y tener 65 años o más.

b) Que la suma de su base imponible general y del ahorro, menos el mínimo personal y familiar, no sea superior a 30.000 euros anuales.

2\. Los contribuyentes pueden deducir el 10 %, hasta un máximo de 1.000 euros anuales, de las cantidades satisfechas en el período impositivo en concepto de alquiler de la vivienda habitual, siempre que en la fecha de devengo pertenezcan a una familia numerosa o monoparental y cumplan el requisito establecido por la letra b del apartado 1.

3\. En el caso de tributación conjunta, si alguno de los declarantes se encuentra en alguna de las circunstancias especificadas por la letra a del apartado 1 y por el apartado 2, el importe máximo de la deducción es de 1.000 euros y el de la suma de la base imponible general y del ahorro, menos el mínimo personal y familiar, de la unidad familiar es de 45.000 euros.

4\. Esta deducción solo puede aplicarse una vez, con independencia de que en un mismo sujeto pasivo puedan concurrir más de una circunstancia de las establecidas por la letra a del apartado 1.

5\. Una misma vivienda no puede dar lugar a la aplicación de un importe de deducción superior a 1.000 euros. De acuerdo con esto, si en relación con una misma vivienda resulta que más de un contribuyente tiene derecho a la deducción conforme a este precepto, cada uno de ellos podrá aplicar en su declaración una deducción por este concepto por el importe que se obtenga de dividir la cantidad resultante de la aplicación del 10 % del gasto total o el límite máximo de 1.000 euros, si procede, por el número de declarantes con derecho a la deducción.

6\. A efectos de la aplicación de esta deducción, son familias numerosas las que define la Ley 40/2003, de 18 de noviembre, de protección a las familias numerosas.

7\. Los contribuyentes deben identificar al arrendador o arrendadora de la vivienda haciendo constar su número de identificación fiscal en la declaración-liquidación correspondiente.

8\. A efectos de la aplicación de esta deducción, y de conformidad con el artículo 94 de la Ley general tributaria, las entidades gestoras de la Seguridad Social deben facilitar la información relativa a las personas que han estado en paro más de 183 días durante el ejercicio.

9\. Esta deducción queda condicionada a la justificación documental adecuada y suficiente de los presupuestos de hecho y de los requisitos que determinan su aplicabilidad.

El 10 % del gasto total de la vivienda habitual —hasta un máximo de 500 euros anuales, y de 1.000
si a la fecha de devengo se pertenece a una familia numerosa o monoparental— con las cuatro
circunstancias alternativas de la letra a), el límite de renta de la letra b) —30.000 euros, que
pasan a 45.000 en tributación conjunta— y el reparto del apartado 5 entre los declarantes con
derecho por la misma vivienda. El tope de 1.000 euros del dividendo, el reparto y el tope del
contribuyente se aplican en ese orden (nota 3), y la cadena se resuelve en `decimal` con una sola
conversión a `money` (nota 4).

```catala
scope CataloniaPrimaryResidenceRentDeduction:
  # Art. 612-3.1.a), primer guion: «Tener 35 años o menos en la fecha de devengo del impuesto». La
  # edad se computa en años cumplidos a la fecha de devengo (art. 61.3.ª LIRPF, ADR 001 y ADR 003
  # §1.3).
  definition taxpayer_age equals
    (output of Fiscal_types.CompletedAge with {
      -- birth_date: taxpayer_birth_date
      -- reference_date: accrual_date
    }).completed_age

  # Art. 612-3.1.a): las cuatro circunstancias son alternativas y no se acumulan —apartado 4:
  # «Esta deducción solo puede aplicarse una vez, con independencia de que en un mismo sujeto
  # pasivo puedan concurrir más de una circunstancia»—, así que basta una para abrir el apartado
  # 1. «183 días o más» es `>= 183` y «grado de discapacidad igual o superior al 65 %» es el grado
  # del art. 60.3 LIRPF, `AtLeast65` (nota 7). «Ser viudo o viuda y tener 65 años o más» entra como
  # hecho ya depurado por el llamador (nota 8).
  definition circumstances_of_letter_a_met equals
    taxpayer_age <= 35
    or days_registered_as_unemployed >= 183
    or disability_level = AtLeast65
    or widow_or_widower_aged_65_or_over

  # Art. 612-3.1.b): «no sea superior a 30.000 euros anuales», que es `<=` (nota 7). Art. 612-3.3:
  # en tributación conjunta el límite es el de la suma de la base imponible general y del ahorro
  # menos el mínimo personal y familiar de la unidad familiar, 45.000 euros. El apartado 3 solo
  # actúa cuando algún declarante está en las circunstancias de la letra a) o en el apartado 2, y
  # en los demás casos no hay deducción por falta de derecho, así que la rama de la conjunta no
  # necesita condición propia.
  definition income_limit_met equals
    if filing_mode = Individual
    then taxpayer_income_minus_allowance <= $30,000
    else family_unit_income_minus_allowance <= $45,000

  # Art. 612-3.5: el dividendo del reparto es «la cantidad resultante de la aplicación del 10 % del
  # gasto total o el límite máximo de 1.000 euros, si procede» (nota 3). Los dos sumandos del
  # mínimo se quedan en `decimal`, también el tope, para que la conversión a `money` sea única
  # (nota 4 y ADR 003 §3.d.1).
  definition dwelling_dividend equals
    Decimal.min of ((decimal of total_dwelling_rent_expenditure) * 10%,
                    1000.0)

  # Art. 612-3.5: el dividendo se divide «por el número de declarantes con derecho a la deducción»
  # por la misma vivienda. El divisor se acota a 1 porque el llamador garantiza `>= 1`
  # (precondición del contrato) y un dato fuera de dominio no debe dividir por cero (ADR 003 §4.4).
  definition prorated_deduction equals
    dwelling_dividend / (decimal of (Integer.max of (taxpayers_with_right_for_same_dwelling, 1)))

  # Art. 612-3.1 (500 euros), 612-3.2 (1.000 euros) y 612-3.3: en tributación conjunta el tope es de
  # 1.000 euros para toda la declaración y no se repite por declarante (nota 5 y ADR 005 §5).
  definition applicable_cap equals
    if filing_mode = Individual
    then (if large_or_single_parent_family then $1,000 else $500)
    else $1,000

  # Art. 612-3.1, 2 y 4: sin circunstancia de la letra a) ni familia numerosa o monoparental no hay
  # deducción (nota 1).
  label no_right_to_rent_deduction_art_612_3
  definition primary_residence_rent_deduction equals $0

  # Art. 612-3.1 y 4: 10 % del gasto con el tope de 500 euros —1.000 en tributación conjunta—
  # cuando concurre una de las cuatro circunstancias de la letra a) y se cumple el límite de renta
  # de la letra b). Las tres ramas de la cadena comparten la misma expresión porque la única
  # diferencia legal entre los apartados 1, 2 y 3 es el tope, que fija `applicable_cap` en el mismo
  # orden de prelación (nota 1).
  label rent_deduction_art_612_3_1
  exception no_right_to_rent_deduction_art_612_3
  definition primary_residence_rent_deduction
  under condition circumstances_of_letter_a_met and income_limit_met
  # La parte del declarante se topa con el límite legal y el suelo en `0.0` impide que un gasto
  # negativo del llamador produzca una deducción negativa (nota 9 y ADR 003 §4.1). La conversión a
  # `money` con `$1.00 *` es el único redondeo de toda la cadena (nota 4 y ADR 003 §3.d.1).
  consequence equals
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of ((decimal of applicable_cap), prorated_deduction)))

  # Art. 612-3.2 y 6: familia numerosa según la Ley 40/2003 o familia monoparental a la fecha de
  # devengo, con el mismo límite de renta de la letra b). El tope pasa a 1.000 euros.
  label rent_deduction_art_612_3_2
  exception rent_deduction_art_612_3_1
  definition primary_residence_rent_deduction
  under condition large_or_single_parent_family and income_limit_met
  consequence equals
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of ((decimal of applicable_cap), prorated_deduction)))

  # Art. 612-3.3: en tributación conjunta, si algún declarante está en alguna de las circunstancias
  # de la letra a) del apartado 1 o en el apartado 2, el tope es de 1.000 euros y el límite de
  # renta de la unidad familiar de 45.000. Se encadena el último porque solo eleva los dos límites
  # de los apartados anteriores (nota 1).
  label rent_deduction_art_612_3_3
  exception rent_deduction_art_612_3_2
  definition primary_residence_rent_deduction
  under condition
    filing_mode = Joint
    and income_limit_met
    and (circumstances_of_letter_a_met or large_or_single_parent_family)
  consequence equals
    $1.00 * (Decimal.max of
               (0.0, Decimal.min of ((decimal of applicable_cap), prorated_deduction)))
```

## Artículo 612-11. Deducción por alquiler de la vivienda habitual de víctimas de violencia machista

1\. La contribuyente que acredite tener la condición de víctima de violencia machista de acuerdo con la Ley 5/2008, de 24 de abril, del derecho de las mujeres a erradicar la violencia machista, puede deducir el 20 %, hasta un máximo de 1.000 euros anuales, de las cantidades satisfechas en el periodo impositivo en concepto de alquiler de la vivienda habitual, siempre que su base imponible total, menos el mínimo personal y familiar no sea superior a 30.000 euros anuales.

El porcentaje y el importe máximo de deducción se elevan hasta el 25 % y los 1.200 euros, si, además, la persona contribuyente tiene una discapacidad igual o superior al 65 % o si tiene algún hijo o hija menor de edad a cargo.

Esta deducción se puede disfrutar como máximo durante tres ejercicios consecutivos.

2\. La condición de víctima de violencia machista se acredita por alguno de los medios de prueba establecidos a la Ley 5/2008, de 24 de abril, del derecho de las mujeres a erradicar la violencia machista.

El 20 % de las cantidades satisfechas por el alquiler de la vivienda habitual de la víctima de
violencia machista, con el máximo de 1.000 euros anuales, elevado al 25 % y 1.200 euros si además
tiene una discapacidad igual o superior al 65 % o algún hijo o hija menor de edad a cargo. La
deducción exige la condición acreditada por los medios de la Ley 5/2008, que la suma de la base
imponible general y del ahorro menos el mínimo personal y familiar no supere 30.000 euros anuales y
no se haya disfrutado en más de tres ejercicios consecutivos. El límite de renta y la elevación se
condicionan con `label`/`exception` y la cadena se resuelve en `decimal` con una sola conversión a
`money` (notas 4, 7 y 12).

```catala
scope CataloniaGenderViolenceRentDeduction:
  # Art. 612-11.1, párrafo segundo: «si, además, la persona contribuyente tiene una discapacidad
  # igual o superior al 65 % o si tiene algún hijo o hija menor de edad a cargo». Las dos
  # circunstancias son alternativas: basta una para elevar el porcentaje y el tope.
  definition enhanced_percentage_and_cap equals
    disability_level = AtLeast65 or has_dependent_minor_child

  # Art. 612-11.1, párrafo primero: «puede deducir el 20 %». El porcentaje se queda en `decimal`
  # hasta la conversión final a `money` (nota 4 y ADR 003 §3.c.1).
  label default_percentage_art_612_11
  definition applicable_percentage equals 20%

  # Art. 612-11.1, párrafo segundo: «El porcentaje [...] se eleva hasta el 25 %».
  label enhanced_percentage_art_612_11
  exception default_percentage_art_612_11
  definition applicable_percentage
  under condition enhanced_percentage_and_cap
  consequence equals 25%

  # Art. 612-11.1, párrafo primero: «hasta un máximo de 1.000 euros anuales».
  label default_cap_art_612_11
  definition applicable_cap equals $1,000

  # Art. 612-11.1, párrafo segundo: «el importe máximo de deducción se eleva [...] a los 1.200
  # euros».
  label enhanced_cap_art_612_11
  exception default_cap_art_612_11
  definition applicable_cap
  under condition enhanced_percentage_and_cap
  consequence equals $1,200

  # Art. 612-11.1, párrafo primero: sin acreditar la condición de víctima, por encima del límite de
  # renta o a partir del cuarto ejercicio consecutivo no hay deducción.
  label no_right_to_gender_violence_rent_deduction_art_612_11
  definition deduction_after_income_limit equals 0.0

  # Art. 612-11.1 y 2: la condición de víctima acreditada por los medios de la Ley 5/2008, «su base
  # imponible total, menos el mínimo personal y familiar no sea superior a 30.000 euros anuales»
  # —`<=`, nota 7— y «como máximo durante tres ejercicios consecutivos», que se cuentan con el
  # ejercicio de la propia declaración incluido (nota 7). La cantidad satisfecha se multiplica por
  # el porcentaje en `decimal` y se topa con el máximo legal; el suelo en `0.0` impide una deducción
  # negativa (nota 9 y ADR 003 §4.1).
  label gender_violence_rent_deduction_art_612_11
  exception no_right_to_gender_violence_rent_deduction_art_612_11
  definition deduction_after_income_limit
  under condition
    gender_violence_victim_accredited
    and taxpayer_income_minus_allowance <= $30,000
    and years_applying_deduction <= 3
  consequence equals
    Decimal.max of
      (0.0, Decimal.min of ((decimal of applicable_cap),
                            (decimal of rent_amounts_paid) * applicable_percentage))

  # Conversión única a `money` del importe que la ley calcula como porcentaje de las cantidades
  # satisfechas (nota 4 y ADR 003 §3.d.1).
  definition gender_violence_rent_deduction equals $1.00 * deduction_after_income_limit
```
