> Module Asturias_subsidy_and_celiac_deductions
> Using Fiscal_types

# W2-AS-16 — Ayudas a enfermos de ELA y gastos de la enfermedad celíaca (arts. 14 quaterdecies y 14 novodecies)

Texto literal copiado sin modificar de `sources/ccaa/2026/asturias/BOE-A-2015-945.md`
(`BOE-A-2015-945`, commit `f5bc52e42410dd553485148208fe2b952c8d15cc`, fijado en
`sources/MANIFEST.json`): Ley del Principado de Asturias 6/2015, de 28 de diciembre, de medidas
fiscales, administrativas y de organización de la Administración. El art. 14 quaterdecies se añade
por el art. 39.11 de la Ley 4/2023, de 29 de diciembre, y el art. 14 novodecies por el art. 39.17 de
la Ley 5/2025, de 31 de diciembre.

Se omiten las dos notas `<small>` de consolidación que acompañan a los preceptos en la fuente: son
comentarios del editor y no texto articulado, y su forma de cita Markdown (`> <small>…`) choca con la
directiva `>` con que Catala marca el módulo y sus dependencias, igual que en
`Andalucia_family_deductions` y `Aragon_adoption_and_first_child_deductions`. El cuerpo de los
artículos se copia byte a byte; las notas se citan aquí: el art. 14 quaterdecies «se añade por el art.
39.11 de la Ley 4/2023, de 29 de diciembre» (`BOE-A-2024-1776`) y el art. 14 novodecies «se añade por
el art. 39.17 de la Ley 5/2025, de 31 de diciembre» (`BOE-A-2026-2888`).

Los dos *scope* del módulo son la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/asturias.json`, ticket `W2-AS-16`, huella
`e8b08b1a517ae9d024ed006fb8f2cf1f35e2f6f4bf30f70cede192f051e70680`) y se reproducen aquí sin
cambios:

```catala-metadata
declaration scope AsturiasAlsSubsidyDeduction:
  # Art. 14 quaterdecies: cuando el contribuyente haya integrado en la base imponible
  # general una subvención o ayuda pública del Principado a enfermos de esclerosis lateral
  # amiotrófica, la deducción es el importe que resulte de aplicar los tipos medios de
  # gravamen a la cuantía que se integre en la base liquidable.
  # El art. 2 no aprueba escala para la base del ahorro, así que el tipo medio que se aplica
  # es el general autonómico del art. 74.2 LIRPF que publica W2-AS-01, devuelto como
  # fracción en [0, 1] y `Absent` si la base liquidable general es cero (ADR 003 §3.e.2 y
  # §3.e.4). Lectura de precedente: ADR 005 §9 para el art. 612-13 de Cataluña.
  input subsidy_integrated_in_general_base content money
  input regional_general_average_tax_rate content optional of decimal
  internal applicable_rate content decimal
  output als_subsidy_deduction content money

declaration scope AsturiasCeliacDeduction:
  # Art. 14 novodecies.1: 100 euros por los gastos asociados a la enfermedad celíaca
  # diagnosticada por cada miembro de la unidad familiar diagnosticado. Art. 14
  # novodecies.2: a estos efectos son miembros de la unidad familiar el propio
  # contribuyente, su cónyuge en los casos de declaración conjunta y las personas que
  # generen derecho al mínimo por ascendientes o descendientes de la normativa estatal.
  # Art. 14 novodecies.3: prorrateo por partes iguales entre los contribuyentes con derecho
  # por los mismos ascendientes o descendientes. Art. 14 novodecies.5: base imponible no
  # superior a 35.000 euros en individual ni a 45.000 en conjunta.
  input celiac_family_members content integer
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  input taxpayers_sharing_deduction content integer
  internal income_limit_met content boolean
  internal sharing_share content decimal
  output celiac_deduction content money
```

Decisiones de modelado que la letra de la ley no cierra y que se aplican aquí:

1. **El «tipo medio de gravamen» es el general autonómico del art. 74.2 LIRPF, y llega ya
   calculado.** El art. 14 quaterdecies deduce «en la cuota íntegra» el resultado de aplicar «los
   tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base
   liquidable»; el tipo que mide la carga de esa cuota sobre la base liquidable general es el que
   publica `Asturias_scale.AsturiasGeneralScale` en `regional_general_average_tax_rate` (art. 74.2
   LIRPF), como fracción en `[0, 1]` y con dos decimales de porcentaje (ADR 003 §3.e.2). El módulo
   no reconstruye el tipo —lo recibe como entrada— para que su único redondeo legal sea el del
   art. 74.2. Es la lectura que el ADR 005 §9 fijó para el art. 612-13 de Cataluña y la que el
   backlog congela para este ticket.
2. **El plural «tipos medios» no obliga a componer un tipo por cada base.** El art. 2 de la Ley
   6/2015 no aprueba escala para la base liquidable del ahorro, así que la comunidad no tiene un
   tipo medio propio del ahorro que aplicar; el único tipo medio autonómico existente es el general.
   El tipo medio **estatal** no se suma porque la deducción minora la cuota íntegra autonómica, que
   es la única que la comunidad puede reducir (art. 77.1.b) LIRPF). La alternativa de sumar el tipo
   estatal queda registrada como duda abierta en el cierre del ticket.
3. **Un tipo medio `Absent` da una deducción de `$0`.** El tipo medio general autonómico no existe
   cuando la base liquidable general es cero o negativa, y `Asturias_scale` devuelve entonces
   `Absent` en lugar de inventar un tipo cero (ADR 003 §3.e.4, divergencia D-5). Sin base liquidable
   general no hay cuota íntegra autonómica sobre la que la ayuda haya tributado ni que devolver, de
   modo que la deducción es `$0`: el cero no es un tipo inventado, es el suelo de la propia deducción
   (ADR 003 §4.1).
4. **El suelo `$0` y un solo redondeo.** La deducción es un producto único del importe de la ayuda
   por el tipo medio, acotado en `$0` porque una minoración nunca puede ser negativa (ADR 003 §4.1);
   la cadena no tiene más que un producto, así que la conversión a `money` redondea una sola vez
   (ADR 003 §3.d.1). Una ayuda integrada negativa es un dato fuera de dominio del llamador y su
   efecto no puede ser una deducción negativa.
5. **El tipo medio se acota en `[0, 1]`.** La entrada llega del llamador y ADR 003 §3.e.2 fija que un
   tipo es una fracción en `[0, 1]`; el `internal applicable_rate` materializa esa cota para que un
   valor fuera de contrato no convierta la deducción en una minoración mayor que la ayuda. Con un
   tipo dentro del dominio la cota es inocua.
6. **El límite de base imponible del art. 14 novodecies.5 es `<=` y depende de la modalidad.** «No
   resulte superior a» es `<=` (ADR 003 §1.1): 35.000,00 euros exactos en tributación individual y
   45.000,00 en conjunta dan derecho, y el céntimo siguiente lo quita. Se mide sobre la suma de las
   bases imponibles general y del ahorro con el signo que traigan (arts. 48.a y 50.3 LIRPF, ADR 003
   §4.1): una base general negativa se conserva y el límite se cumple igual. Los dos umbrales no se
   sustituyen por un tope único porque el precepto fija uno por modalidad.
7. **Los 100 euros son por persona de la unidad familiar con enfermedad celíaca diagnosticada, no por
   declaración, y el reparto del art. 14 novodecies.3 se compone en `decimal`.** El importe de 100
   euros se multiplica por el número de miembros diagnosticados y por la parte de cada contribuyente
   en un único producto sobre `money`, que redondea una sola vez al céntimo (ADR 003 §3.c.1 y §3.d.1):
   100 euros con un contribuyente, 50,00 con dos por el mismo miembro y 33,33 entre tres. El
   contador de contribuyentes se blinda con `Integer.max of (…, 1)` para que un valor fuera de
   contrato no divida por cero (clase `zero_divisor` del ticket) y el de miembros de la unidad
   familiar se acota en 0.
8. **Sin derecho no hay deducción, y la concesión es una `exception` con condición positiva.** La
   regla base del *scope* es `$0` y la deducción se concede bajo la condición positiva
   `income_limit_met and (celiac_family_members > 0)`, sin ningún `not` (`AGENTS.md` §1.2).
9. **Los hechos acreditados llegan del llamador (ADR 003 §4.2).** El diagnóstico definitivo con
   informe médico oficial del art. 14 novodecies.4 —emitido por profesionales del Servicio de Salud
   del Principado o del SNS, o por los de la entidad aseguradora privada con su número de
   colegiado—, la composición de la unidad familiar del art. 14 novodecies.2, la condición de enfermo
   de ELA del art. 14 quaterdecies y las dos bases imponibles son entradas ya calificadas; el módulo
   no las comprueba ni las recalcula.

## Artículo 14 quaterdecies. Deducción por la obtención de ayudas o subvenciones otorgadas por el Principado de Asturias a enfermos de Esclerosis Lateral Amiotrófica.

###### Artículo 14 quaterdecies. Deducción por la obtención de ayudas o subvenciones otorgadas por el Principado de Asturias a enfermos de Esclerosis Lateral Amiotrófica.

Cuando el contribuyente hubiese integrado en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública otorgada por el Principado de Asturias a enfermos de Esclerosis Lateral Amiotrófica, podrá aplicar una deducción en la cuota íntegra por el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

El precepto no fija cuantía ni tope: la deducción es exactamente el tipo medio general autonómico
por el importe de la ayuda que llega a la base liquidable (notas 1 a 5). La ayuda del Principado a los
enfermos de ELA entra como hecho acreditado del llamador (nota 9).

```catala
scope AsturiasAlsSubsidyDeduction:
  # Art. 74.2 LIRPF y ADR 003 §3.e.2 y §3.e.4: el tipo medio general autonómico es una fracción en
  # `[0, 1]` y no existe cuando la base liquidable general es cero o negativa, en cuyo caso llega
  # `Absent`. Sin tipo medio no hay cuota íntegra autonómica que devolver, de modo que el tipo que se
  # aplica es cero y la deducción sale `$0` (nota 3). La cota de `[0, 1]` materializa el contrato de
  # la entrada y es inocua para un valor dentro del dominio (nota 5).
  definition applicable_rate equals
    match regional_general_average_tax_rate with pattern
    -- Absent: 0.0
    -- Present content average_tax_rate: Decimal.max of (0.0, (Decimal.min of (1.0, average_tax_rate)))

  # Art. 14 quaterdecies: «el importe que resulte de aplicar los tipos medios de gravamen a la cuantía
  # de la subvención o ayuda que se integre en la base liquidable». Un solo producto del tipo medio
  # general autonómico por la ayuda integrada en la base liquidable, convertido a céntimos una única
  # vez (nota 4), y acotado en `$0` porque la deducción es una minoración que nunca puede ser
  # negativa (ADR 003 §4.1).
  definition als_subsidy_deduction equals
    Money.max of $0, (subsidy_integrated_in_general_base * applicable_rate)
```

## Artículo 14 novodecies. Deducción por gastos derivados de la enfermedad celíaca diagnosticada.

###### Artículo 14 novodecies. Deducción por gastos derivados de la enfermedad celíaca diagnosticada.

1\. Los contribuyentes podrán aplicar una deducción de 100 euros por los gastos en que incurran asociados a la enfermedad celíaca por cada miembro de la unidad familiar diagnosticado con la citada enfermedad.

2\. A los exclusivos efectos de esta deducción, se considerarán personas integrantes de la unidad familiar del contribuyente al propio contribuyente, su cónyuge en los casos de declaración conjunta y aquellas personas que generen el derecho a la aplicación del mínimo por ascendientes o descendientes regulado en la normativa estatal del impuesto sobre la renta de las personas físicas.

3\. Cuando dos o más contribuyentes tengan derecho a la aplicación de esta deducción respecto de los mismos ascendientes o descendientes para un mismo período impositivo, el importe máximo de la deducción se prorrateará entre ellos por partes iguales.

4\. La condición de enfermedad celíaca deberá acreditarse mediante informe médico oficial que recoja el diagnóstico definitivo conforme a los criterios reconocidos por la comunidad científica. Dicho informe deberá ser emitido:

a) Por profesionales en ejercicio en el Servicio de Salud del Principado de Asturias o en otros servicios de salud públicos integrados en el Sistema Nacional de Salud (SNS), debidamente identificados mediante su Código Numérico Personal (CNP) o el homólogo que corresponda en cada Comunidad Autónoma.

b) En el caso de pacientes con aseguramiento sanitario privado, por profesionales adscritos a la entidad aseguradora correspondiente, debidamente identificados mediante su número de colegiado.

5\. Sólo tendrán derecho a esta deducción los contribuyentes cuya base imponible no resulte superior a 35.000 en tributación individual y 45.000 euros en tributación conjunta.

El apartado 1 concede 100 euros por cada miembro de la unidad familiar con enfermedad celíaca
diagnosticada; el apartado 2 define esa unidad familiar a los solos efectos de la deducción; el
apartado 3 prorratea el importe por partes iguales entre los contribuyentes con derecho por los
mismos ascendientes o descendientes; el apartado 4 impone el informe médico oficial como medio de
acreditación; y el apartado 5 limita el derecho según la base imponible y la modalidad. El diagnóstico
acreditado y la composición de la unidad familiar son hechos del llamador (nota 9).

```catala
scope AsturiasCeliacDeduction:
  # Art. 14 novodecies.5: «cuya base imponible no resulte superior a 35.000 en tributación individual y
  # 45.000 euros en tributación conjunta». «No resulte superior» es `<=` (ADR 003 §1.1): el valor
  # exacto del umbral da derecho y el céntimo siguiente lo quita. Las dos bases se suman con el signo
  # que traigan (ADR 003 §4.1) y el umbral se elige por `filing_mode` porque el precepto fija uno por
  # modalidad (nota 6).
  definition income_limit_met equals
    if filing_mode = Individual
    then (general_tax_base + savings_tax_base) <= $35,000.00
    else (general_tax_base + savings_tax_base) <= $45,000.00

  # Art. 14 novodecies.3: «el importe máximo de la deducción se prorrateará entre ellos por partes
  # iguales». La parte se compone en `decimal` para no redondear dos veces (ADR 003 §3.c.1) y el
  # número de contribuyentes es una precondición (entero >= 1) que se blinda con `Integer.max of (…, 1)`
  # para que el valor fuera de contrato 0 no divida por cero (clase `zero_divisor` del ticket).
  definition sharing_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_deduction, 1)))

  # Arts. 14 novodecies.3 y 14 novodecies.5: sin base imponible dentro del límite de la modalidad no
  # hay derecho a la deducción. Es la regla general del `scope`; la concesión es la única `exception` y
  # lleva condición positiva, sin ningún `not` (`AGENTS.md` §1.2, nota 8).
  label no_right_to_celiac_deduction_art_14_novodecies
  definition celiac_deduction equals $0

  # Art. 14 novodecies.1: «una deducción de 100 euros por los gastos en que incurran asociados a la
  # enfermedad celíaca por cada miembro de la unidad familiar diagnosticado». Es una cuantía legal en
  # `money`, y la `catala-metadata` congelada no declara una `internal` para ella, así que el literal
  # va en la consecuencia. Art. 14 novodecies.3: los 100 euros por miembro se reparten por partes
  # iguales. El número de miembros es un contador que se acota en 0 y la cadena se compone en `decimal`
  # para que el único producto sobre `money` redondee una sola vez al céntimo (ADR 003 §3.c.1 y
  # §3.d.1): 100 euros entre tres contribuyentes dan 33,33. La deducción nunca es negativa (ADR 003
  # §4.1).
  label celiac_deduction_art_14_novodecies_1
  exception no_right_to_celiac_deduction_art_14_novodecies
  definition celiac_deduction
  under condition income_limit_met and (celiac_family_members > 0)
  consequence equals
    Money.max of $0,
      ($100.00 * ((decimal of (Integer.max of (celiac_family_members, 0))) * sharing_share))
```
