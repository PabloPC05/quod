> Module Valencia_family_structure_deductions
> Using Fiscal_types

# Ley 13/1997 (Comunitat Valenciana) — Artículo 4.Uno.b), c) y d). Deducciones por nacimiento o adopción múltiples, por discapacidad del nacido y por familia numerosa o monoparental

Tres deducciones de cuantía fija de la cuota íntegra autonómica valenciana que comparten el perímetro
de renta del párrafo primero del apartado cuatro y la minoración proporcional del apartado cinco,
pero no el presupuesto de hecho: la letra b) retribuye el parto múltiple o las dos o más adopciones
constituidas en la misma fecha con 246 euros; la letra c) retribuye el nacimiento, adopción,
acogimiento o delegación de guarda de una persona con un grado de discapacidad igual o superior al 65
%, o un grado de discapacidad intelectual o mental igual o superior al 33 %, con 246 euros si es la
única persona con derecho y 303 euros si convive con otra; y la letra d) retribuye la condición de
familia numerosa o monoparental con 330 euros en la categoría general y 660 en la especial, cada una
con su propio límite de renta.

El precepto declara las tres compatibles entre sí y con la letra a) («La aplicación de esta deducción
resultará compatible con la de las recogidas en las letras a), c) y d) de este apartado Uno», y así
en las tres), de modo que no hay incompatibilidad que modelar ni elección que resolver aquí: cada
`scope` publica su importe sin condicionarlo a las demás y el llamador los suma (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/comunitat_valenciana/BOE-A-1998-8202.md`
(norma `CCAA_COMUNITAT_VALENCIANA` del `sources/MANIFEST.json`, commit
`fe91e63d31181f172770bac1a8323c7060837d8b`): líneas 300 a 304 para la letra b), 306 a 314 para la
letra c), 316 a 324 para la letra d), 812 a 814 para el apartado Cuatro y 816 a 830 para el apartado
Cinco. Las notas de consolidación del artículo uno no alcanzan a estas tres letras y la nota de
redacción 2027 de la ley afecta al artículo 2 (la escala), no al artículo 4, así que no hay redacción
posterior que excluir.

## Artículo 4.Uno.b) — nacimiento o adopción múltiples

b) Por nacimiento o adopción múltiples, durante el período impositivo, como consecuencia de parto múltiple o de dos o más adopciones constituidas en la misma fecha: 246 euros, siempre que los hijos nacidos o adoptados cumplan, a su vez, los demás requisitos que den derecho a la aplicación del correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del impuesto, y que la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo.

Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción, su importe se prorrateará entre ellos por partes iguales.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras a), c) y d) de este apartado Uno.

## Artículo 4.Uno.c) — discapacidad del nacido, adoptado, acogido o guardado

c) Por nacimiento, adopción, acogimiento o delegación de guarda, durante el período impositivo, de una persona con un grado de discapacidad igual o superior al 65 %, o un grado de discapacidad intelectual o mental igual o superior al 33 %, siempre que la misma cumpla, a su vez, los demás requisitos que den derecho a la aplicación del correspondiente mínimo por descendientes establecido por la normativa estatal reguladora del impuesto, y que la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo, la cantidad que proceda de entre las siguientes.

– 246 euros, cuando sea el único hijo o hija, o persona menor de edad acogida o con delegación de guarda con fines de adopción por el contribuyente que padezca dicha discapacidad.

– 303 euros, cuando conviva con otra persona que dé derecho a la aplicación de esta deducción.

Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción su importe se prorrateará entre ellos por partes iguales.

La aplicación de esta deducción resultará compatible con la de las recogidas en las letras a, b y d de este apartado Uno.

## Artículo 4.Uno.d) — familia numerosa o monoparental

d) Por ostentar, a la fecha del devengo del impuesto, la condición de familia numerosa o monoparental, siempre que la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente no sea superior a los límites establecidos en el párrafo primero del apartado cuatro de este artículo, cuando sea miembro de una familia numerosa o monoparental de categoría general, o, en el párrafo segundo del citado apartado cuatro, si lo es de una de categoría especial, la cantidad que proceda de entre las siguientes:

– 330 euros, cuando se trate de familia numerosa o monoparental de categoría general.

– 660 euros, cuando se trate de familia numerosa o monoparental de categoría especial.

Las condiciones necesarias para la consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a lo establecido en la Ley 40/2003, de 18 de noviembre, de Protección a las Familias Numerosas. En el caso de las familias monoparentales se hará de acuerdo con lo que establece el Decreto 19/2018, de 9 de marzo, del Consell, por el que se regula el reconocimiento de la condición de familia monoparental en la Comunitat Valenciana. Esta deducción se practicará por el contribuyente con quien convivan los restantes miembros de la familia que originen el derecho a la deducción. Cuando más de un contribuyente declarante del impuesto tenga derecho a la aplicación de esta deducción, su importe se prorrateará entre ellos por partes iguales.

La aplicación de esta deducción resulta compatible con la de las recogidas en las letras a, b y c de este apartado uno.

## Artículo 4.Cuatro — los dos límites de renta a los que remiten las tres letras

El párrafo primero fija el techo de las letras b), c) y d) de categoría general y el párrafo segundo el
de la letra d) de categoría especial. El módulo no recibe bases liquidables: los hechos entran como
`general_income_limit_met` y `special_category_income_limit_met`, que publica el ticket W2-CV-03.

Cuatro. A los efectos de lo dispuesto en los subapartados 1 y 2 del párrafo primero de la letra a), en el párrafo primero de la letra b), en el párrafo primero de la letra c), en el párrafo primero de la letra d), cuando el contribuyente pertenezca a una familia numerosa o monoparental de categoría general; en el punto 2 del párrafo segundo de la letra e), en el punto 3 del párrafo segundo de la letra f), en el párrafo primero de la letra g), en el párrafo primero de la letra h), en el párrafo sexto de la letra i), en el segundo párrafo de las letras k) y l), en el punto 4.º del párrafo segundo de la letra n), en el punto 3.º del párrafo segundo de la letra ñ), el cuarto párrafo de la letra u, en el punto 3 del párrafo segundo de la letra v), en el párrafo segundo de la letra w), en el párrafo primero de la letra y) y en el párrafo segundo de la letra Ab del apartado uno del artículo cuarto de esta ley la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a los 30.000 euros, en tributación individual, o a 47.000 euros, en tributación conjunta.

A los efectos de lo dispuesto en el párrafo primero de la letra d del apartado uno del artículo cuarto de esta ley, cuando el contribuyente pertenezca a una familia numerosa o monoparental de categoría especial, la suma de la base liquidable general y de la base liquidable del ahorro no podrá ser superior a 35.000 euros, en tributación individual, o a 58.000 euros, en tributación conjunta.

## Artículo 4.Cinco — minoración proporcional de los importes

Para las deducciones de cuantía fija el coeficiente multiplica el importe de la deducción, no un límite
en euros (ADR 005 §12). El apartado 1 rige la categoría general de la letra d) y la letra b); el
apartado 2, la categoría especial de la letra d). El módulo recibe los dos coeficientes ya calculados
—`deduction_amount_coefficient` y `special_category_deduction_coefficient`— del ticket W2-CV-03 y no
rehace la fórmula del apartado. La letra c) no está en ninguna de las dos enumeraciones del apartado
cinco, pero la remisión del párrafo primero del apartado cuatro sí la alcanza, de modo que su importe
se minora con el coeficiente general, que es el único que el apartado publica para ella.

Cinco. 1. En los supuestos a los que se refiere el párrafo primero del apartado cuatro de este artículo, los importes y límites de deducción se aplicarán a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 27.000 euros, en tributación individual, o inferior a 44.000 euros, en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 27.000 y 30.000 euros, en tributación individual, o entre 44.000 y 47.000 euros, en tributación conjunta, los importes y límites de deducción serán los siguientes:

a) En tributación individual, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 27.000).

b) En tributación conjunta, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 3.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 44.000).

2\. En el supuesto al que se refiere el párrafo segundo del apartado cuatro de este artículo, el importe de deducción se aplicará a los contribuyentes cuya suma de la base liquidable general y de la base liquidable del ahorro sea inferior a 31.000 euros, en tributación individual, o inferior a 54.000 euros, en tributación conjunta.

Cuando la suma de la base liquidable general y de la base liquidable del ahorro del contribuyente esté comprendida entre 31.000 y 35.000 euros, en tributación individual, o entre 54.000 y 58.000 euros, en tributación conjunta, los importes y límites de deducción serán los siguientes:

a) En tributación individual, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 4.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 31.000).

b) En tributación conjunta, el resultado de multiplicar el importe o límite de deducción por un porcentaje obtenido de la aplicación de la siguiente fórmula: 100 × (1 – el coeficiente resultante de dividir por 4.000 la diferencia entre la suma de la base liquidable general y del ahorro del contribuyente y 54.000).

## Decisiones de modelado

1. **Un `scope` por letra del apartado uno.** Las tres letras devengan por hechos distintos —parto
   múltiple o adopciones de la misma fecha, discapacidad de la persona nacida o acogida, y título de
   familia numerosa o monoparental—, y las tres son compatibles entre sí por mandato expreso del
   propio apartado, de modo que quien las suma es el llamador y no el módulo (ADR 004 §2). El
   contrato congelado recoge exactamente esa separación.
2. **El importe de la letra b) no se multiplica por el número de eventos.** El precepto fija «durante
   el período impositivo … 246 euros» como cuantía única del hecho, sin la fórmula distributiva «por
   cada» que sí usan otras letras de la misma ley. `multiple_birth_or_adoption_events` cuenta los
   nacimientos o adopciones múltiples del período —1 o más—, de modo que el importe es el mismo con
   un parto múltiple que con dos en el mismo ejercicio, y con cero eventos no hay deducción. Queda
   como duda abierta si dos hechos en el mismo período duplican la cuantía.
3. **La letra c) recibe el hecho de la segunda cuantía, no lo deriva del recuento.** El precepto
   distingue 246 euros «cuando sea el único hijo o hija, o persona menor de edad acogida o con
   delegación de guarda con fines de adopción … que padezca dicha discapacidad» y 303 euros «cuando
   conviva con otra persona que dé derecho a la aplicación de esta deducción», y no define quién es
   «otra persona que dé derecho»: por eso el hecho entra como
   `another_person_generating_the_deduction` (nota del Planner) y el módulo no lo deduce de
   `disabled_children_count`. El recuento es la precondición de que exista al menos una persona con
   el grado exigido en el período: con cero no hay deducción.
4. **El grado de discapacidad del 65 % y del 33 % es un hecho del llamador.** La `catala-metadata`
   congelada no recibe el grado: la letra c) exige «un grado de discapacidad igual o superior al 65
   %, o un grado de discapacidad intelectual o mental igual o superior al 33 %», y ese dato —con las
   dos escalas que el precepto separa— lo contrasta el llamador al contar los hijos o menores con
   derecho, igual que los «demás requisitos que den derecho a la aplicación del correspondiente
   mínimo por descendientes». El módulo no recibe el grado ni lo reinterpreta.
5. **La letra d) tiene dos límites de renta y dos coeficientes.** La categoría general usa el
   párrafo primero del apartado cuatro (30.000/47.000) y el coeficiente del Cinco.1; la especial usa
   el párrafo segundo (35.000/58.000) y el coeficiente del Cinco.2. El escalón especial es el más
   específico y se modela como `exception` del general, no como excepción hermana: con un dato
   coherente del llamador los dos supuestos pueden cumplirse a la vez —el límite especial de 35.000
   euros es más alto que el general de 30.000—, y la cadena evita el `Conflict` sin condiciones
   negativas (AGENTS.md §1.2, ADR 003 §4.3).
6. **La «categoría» y el «título» no se reinterpretan.** «Las condiciones necesarias para la
   consideración de familia numerosa y su clasificación por categorías se determinarán con arreglo a
   lo establecido en la Ley 40/2003» y, para las monoparentales, con el Decreto 19/2018 del Consell.
   Ni la Ley 40/2003 ni el Decreto están en `sources/`, así que el título y la categoría entran como
   datos (`large_or_single_parent_family_title` y `special_category`), y la exigencia de que la
   deducción la practique «el contribuyente con quien convivan los restantes miembros de la familia»
   es un requisito de hecho del llamador (ADR 003 §4.2).
7. **Prorrateo entre declarantes por partes iguales.** Las tres letras dicen «su importe se
   prorrateará entre ellos por partes iguales» cuando más de un contribuyente declarante tiene
   derecho. El reparto se arrastra en `decimal` y el divisor se acota a 1, porque un cero es un dato
   fuera de la precondición «>= 1» del contrato y no puede llegar al denominador (ADR 003 §4.4).
8. **Redondeo único y suelo en cero (ADR 003 §3.d.1).** Las tres cuantías son fijas y lo único que
   las compone son dos productos —el coeficiente del apartado cinco— y una división —el reparto—, así
   que toda la cadena se hace en `decimal` y se convierte a `money` una sola vez con `$1.00 * (…)`:
   nunca hay dos productos ni dos divisiones encadenados sobre `money`. El resultado se acota en cero
   porque una deducción en cuota es una minoración y su importe no es negativo (ADR 003 §4.1).
9. **No hay deducción sin el hecho ni fuera del límite de renta.** Es la regla general de cada
   `scope` y el único supuesto que devenga es su `exception`, siempre con condición positiva: aquí no
   hay una regla que niegue a otra ni un `Conflict` que silenciar (AGENTS.md §1.2).

## El `scope` del ticket

La `catala-metadata` congelada por el Planner para `docs/wave2_backlog/comunitat_valenciana.json`
(ticket `W2-CV-05`, huella `45cb5cb06d0875c774edcd2766bbce67a37cce3d1897745e48cd8b33715418c2`) se
reproduce completa y sin cambios:

```catala-metadata
declaration scope ValenciaMultipleBirthDeduction:
  # Art. 4.Uno.b): «Por nacimiento o adopción múltiples ... como consecuencia de parto múltiple
  # o de dos o más adopciones constituidas en la misma fecha: 246 euros».
  input multiple_birth_or_adoption_events content integer
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  # «Cuando más de un contribuyente declarante tenga derecho a la aplicación de esta deducción,
  # su importe se prorrateará entre ellos por partes iguales». Precondición: >= 1.
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output multiple_birth_deduction content money

declaration scope ValenciaDisabledChildBirthDeduction:
  # Art. 4.Uno.c): «246 euros, cuando sea el único hijo o hija, o persona menor de edad acogida o
  # con delegación de guarda con fines de adopción por el contribuyente que padezca dicha
  # discapacidad» y «303 euros, cuando conviva con otra persona que dé derecho a la aplicación de
  # esta deducción».
  input disabled_children_count content integer
  input another_person_generating_the_deduction content boolean
  input general_income_limit_met content boolean
  input deduction_amount_coefficient content decimal
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output disabled_child_birth_deduction content money

declaration scope ValenciaLargeOrSingleParentFamilyDeduction:
  # Art. 4.Uno.d): «330 euros, cuando se trate de familia numerosa o monoparental de categoría
  # general» y «660 euros, cuando se trate de ... categoría especial». Párrafo primero del
  # apartado cuatro para la general y párrafo segundo para la especial.
  input large_or_single_parent_family_title content boolean
  input special_category content boolean
  input general_income_limit_met content boolean
  input special_category_income_limit_met content boolean
  # Art. 4.Cinco.1 para la categoría general y Cinco.2 para la especial.
  input deduction_amount_coefficient content decimal
  input special_category_deduction_coefficient content decimal
  # «Cuando más de un contribuyente declarante del impuesto tenga derecho a la aplicación de
  # esta deducción, su importe se prorrateará entre ellos por partes iguales».
  input taxpayers_sharing_deduction content integer
  internal sharing_share content decimal
  output large_or_single_parent_family_deduction content money
```

## Reglas de los `scope`

Las tres salidas son cuantías de la cuota íntegra autonómica y nunca son negativas. La regla general de
cada `scope` es el caso sin deducción —el hecho no existe o el límite de renta del art. 4.Cuatro no se
cumple—, y el derecho es su `exception` encadenada, siempre con condición positiva: no hay aquí una
regla que niegue a otra ni un `Conflict` que silenciar (`AGENTS.md` §1.2).

```catala
scope ValenciaMultipleBirthDeduction:
  # Art. 4.Uno.b), párrafo segundo: «su importe se prorrateará entre ellos por partes iguales». Va en
  # `decimal` para poder arrastrarlo hasta el único redondeo de la cadena, y el divisor se acota a 1
  # porque el reparto del dato es una precondición del llamador (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.Uno.b): sin parto múltiple ni dos o más adopciones constituidas en la misma fecha durante
  # el período impositivo no hay deducción. Es la regla general del `scope`; el derecho es la única
  # `exception` y lleva condición positiva (AGENTS.md §1.2).
  label no_multiple_birth_or_adoption_art_4_uno_b
  definition multiple_birth_deduction equals $0

  # Art. 4.Uno.b): «como consecuencia de parto múltiple o de dos o más adopciones constituidas en la
  # misma fecha: 246 euros», con el límite de renta del párrafo primero del apartado cuatro.
  # ADR 005 §12: en las cuantías fijas el coeficiente del art. 4.Cinco minora el importe. ADR 003
  # §3.d.1: el producto y el reparto se hacen en `decimal` y la conversión a `money` es única, al
  # final; el suelo en cero cubre un coeficiente negativo fuera de dominio (ADR 003 §4.1).
  label multiple_birth_deduction_art_4_uno_b
  exception no_multiple_birth_or_adoption_art_4_uno_b
  definition multiple_birth_deduction
  under condition multiple_birth_or_adoption_events >= 1
                and general_income_limit_met
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       (246.00 * deduction_amount_coefficient * sharing_share))
```

```catala
scope ValenciaDisabledChildBirthDeduction:
  # Art. 4.Uno.c), párrafo tercero: «su importe se prorrateará entre ellos por partes iguales», en
  # `decimal` y con el divisor acotado a 1 (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.Uno.c): sin ninguna persona con el grado de discapacidad exigido —el hecho entra en el
  # recuento que entrega el llamador— o fuera del límite de renta del párrafo primero del apartado
  # cuatro no hay deducción (AGENTS.md §1.2).
  label no_disabled_child_birth_art_4_uno_c
  definition disabled_child_birth_deduction equals $0

  # Art. 4.Uno.c): «246 euros, cuando sea el único hijo o hija, o persona menor de edad acogida o con
  # delegación de guarda con fines de adopción por el contribuyente que padezca dicha
  # discapacidad» y «303 euros, cuando conviva con otra persona que dé derecho a la aplicación de
  # esta deducción». ADR 005 §12: el coeficiente del art. 4.Cinco minora el importe. ADR 003 §3.d.1:
  # un solo redondeo al final de la cadena y suelo en cero (ADR 003 §4.1).
  label disabled_child_birth_deduction_art_4_uno_c
  exception no_disabled_child_birth_art_4_uno_c
  definition disabled_child_birth_deduction
  under condition disabled_children_count >= 1
                and general_income_limit_met
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       ((if another_person_generating_the_deduction then 303.00 else 246.00)
        * deduction_amount_coefficient
        * sharing_share))
```

```catala
scope ValenciaLargeOrSingleParentFamilyDeduction:
  # Art. 4.Uno.d), último párrafo: «su importe se prorrateará entre ellos por partes iguales», en
  # `decimal` y con el divisor acotado a 1 (ADR 003 §4.4).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Art. 4.Uno.d): «Por ostentar, a la fecha del devengo del impuesto, la condición de familia
  # numerosa o monoparental» es la precondición del derecho; sin el título, o fuera del límite de
  # renta que corresponda a la categoría, no hay deducción. Es la regla general del `scope`
  # (AGENTS.md §1.2).
  label no_large_or_single_parent_family_title_art_4_uno_d
  definition large_or_single_parent_family_deduction equals $0

  # Art. 4.Uno.d) con el párrafo primero del apartado cuatro y el Cinco.1: «330 euros, cuando se
  # trate de familia numerosa o monoparental de categoría general», minorados por el coeficiente
  # general. ADR 003 §3.d.1: un solo redondeo al final y suelo en cero (ADR 003 §4.1).
  label general_category_deduction_art_4_uno_d
  exception no_large_or_single_parent_family_title_art_4_uno_d
  definition large_or_single_parent_family_deduction
  under condition large_or_single_parent_family_title
                and general_income_limit_met
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       (330.00 * deduction_amount_coefficient * sharing_share))

  # Art. 4.Uno.d) con el párrafo segundo del apartado cuatro y el Cinco.2: «660 euros, cuando se
  # trate de familia numerosa o monoparental de categoría especial», con su propio límite de renta
  # (35.000 euros individual y 58.000 conjunta) y su propio coeficiente. Se encadena como `exception`
  # del escalón general porque es el supuesto más específico, y los dos límites pueden cumplirse a la
  # vez —35.000 es más alto que 30.000—, de modo que la cadena evita el `Conflict` sin condiciones
  # negativas (AGENTS.md §1.2, ADR 003 §4.3).
  # Art. 4.Uno.d) y apartado Cuatro, párrafo segundo: a la familia de categoría especial la rige
  # su propio límite («si lo es de una de categoría especial»); el importe de 330 euros es solo
  # «cuando se trate de familia numerosa o monoparental de categoría general». Sin ese límite no
  # hay deducción, aunque se cumpla el del párrafo primero (Integrador, cruce W2-CV-05).
  label special_category_without_limit_art_4_uno_d
  exception general_category_deduction_art_4_uno_d
  definition large_or_single_parent_family_deduction
  under condition large_or_single_parent_family_title
                and special_category
  consequence equals $0

  label special_category_deduction_art_4_uno_d
  exception special_category_without_limit_art_4_uno_d
  definition large_or_single_parent_family_deduction
  under condition large_or_single_parent_family_title
                and special_category
                and special_category_income_limit_met
  consequence equals
    $1.00 *
      (Decimal.max of 0.0,
       (660.00 * special_category_deduction_coefficient * sharing_share))
```
