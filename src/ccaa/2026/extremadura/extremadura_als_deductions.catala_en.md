> Module Extremadura_als_deductions
> Using Fiscal_types

# Ley 6/2010, de 16 de diciembre (Extremadura) — Artículos 11 septies y 11 octies: deducciones por
# las ayudas a los enfermos de esclerosis lateral amiotrófica y para los enfermos de ELA y sus
# familiares

Las dos deducciones de la cuota íntegra autonómica extremeña que la Ley 1/2025, de 3 de abril, y el
Decreto-ley 1/2025, de 23 de enero, añadieron al texto refundido de las disposiciones legales de la
Comunidad Autónoma de Extremadura en materia de tributos cedidos: la que devuelve el importe de la
ayuda pública autonómica a los enfermos de ELA que se integra en la base liquidable (art. 11 septies)
y la cuantía fija de 4.000 euros por contribuyente diagnosticado y por familiar diagnosticado con
prorrateo entre los cotitulares del derecho (art. 11 octies). Cada `scope` publica el importe de su
deducción; la aplicación a la cuota líquida autonómica, las incompatibilidades y la suma de todas las
deducciones del artículo son del ticket de cierre de la comunidad (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/extremadura/BOE-A-2018-8159.md` (norma
`CCAA_EXTREMADURA` del `sources/MANIFEST.json`, commit
`63d32a0bcea7b274aeb235759cbe7879c99d2eb1`): Decreto Legislativo 1/2018, de 20 de febrero, por el que
se aprueba el texto refundido de las disposiciones legales de la Comunidad Autónoma de Extremadura en
materia de tributos cedidos por el Estado. Se copia la redacción vigente en 2026 —la del apartado 1 del
art. 11 octies es la de la disposición final 2.13 de la Ley 2/2026, de 3 de agosto, con efectos desde el
1 de enero de 2026— y las notas de consolidación se transcriben sin el `>` inicial, porque Catala lee
cualquier `>` a principio de línea como directiva de módulo.

Decisiones de modelado que la letra de los dos artículos no cierra y que se aplican aquí:

1. **El «tipo medio de gravamen» del art. 11 septies es el general autonómico del art. 74.2 LIRPF**
   (ADR 007 §1). La deducción se practica «de la cuota íntegra» y, en una ley de tributos cedidos, esa
   es la cuota íntegra autonómica: el tipo que mide la carga que la ayuda soporta en la cuota que se
   minora es el del art. 74.2, sobre la base imponible general en la que el propio precepto integra la
   ayuda. El plural «los tipos medios de gravamen» admite además la lectura de sumar el tipo medio
   general estatal; se descarta porque ningún precepto del tramo autonómico permite minorar la cuota
   autonómica con un tipo estatal, y la alternativa queda registrada como duda abierta en el cierre.
   El módulo no reconstruye el tipo —lo recibe ya calculado, como fija la `rounding_notes` del
   backlog— para que su único redondeo legal sea el del art. 74.2.
2. **La base de la deducción es la cuantía de la ayuda que llega a la base liquidable, no el total
   percibido.** La letra dice «la cuantía de la subvención o ayuda que se integre en la base
   liquidable»: si la ayuda entra en la base imponible general y las reducciones de los arts. 48 y 50
   LIRPF no la trasladan entera, la deducción se calcula solo sobre la parte que sí llega a la base
   liquidable. `als_subsidy_in_taxable_base` es ese importe ya determinado por el llamador (ADR 003
   §4.2): el módulo no lo reconstruye ni lo prorratea.
3. **Un tipo medio `Absent` da una deducción de `$0`.** El tipo medio general autonómico no existe
   cuando la base liquidable general es cero, y la escala devuelve entonces `Absent` en lugar de
   inventar un tipo cero (ADR 003 §3.e.4, divergencia D-5). Sin base liquidable general no hay cuota
   íntegra autonómica sobre la que la ayuda haya tributado ni que devolver, de modo que la deducción es
   `$0`: el cero no es un tipo inventado, es el suelo de la propia deducción (ADR 003 §4.1).
4. **Redondeo único (ADR 003 §3.c.1, §3.d.1 y §3.e.3).** La deducción del art. 11 septies es un solo
   producto —el tipo medio, fracción en `[0, 1]`, por la cuantía de la ayuda— y se convierte a `money`
   una única vez, al final; no hay ninguna cadena de dos productos o divisiones que arrastrar. En el
   art. 11 octies, el prorrateo se compone en `decimal` (`spouse_or_partner_share`,
   `relative_share`) y la suma se convierte a `money` una sola vez, para no redondear dos veces.
5. **Ninguna de las dos deducciones puede ser negativa (ADR 003 §4.1).** Una deducción en cuota es una
   minoración: el resultado se acota en `$0` con `Money.max`. La cuantía del art. 11 octies es una
   cantidad legal positiva y las fracciones de prorrateo viven en `[0, 1]` (ADR 003 §3.e.2), de modo
   que el suelo protege solo contra un dato fuera de dominio del llamador (ADR 003 §4.4).
6. **El prorrateo del art. 11 octies.3 se divide entre los contribuyentes con derecho respecto de una
   misma persona y por partes iguales.** El número de cotitulares es una precondición del llamador
   (entero mayor o igual que uno, ADR 003 §4.4) y se acota con `Integer.max of (…, 1)` para que un
   valor fuera de contrato no divida por cero (clase `zero_divisor` del ticket).
7. **El contribuyente diagnosticado aplica la cuantía completa, sin prorrateo.** El apartado 3
   prorratea «cuando sean varios los contribuyentes con derecho a la deducción respecto de una misma
   persona», y el diagnóstico propio no se comparte con nadie: el Manual práctico de Renta 2025 lo
   dice expresamente («en todo caso, sin prorrateo») en la ficha de la deducción. Los dos supuestos del
   artículo —el del apartado 1 y el de los familiares del apartado 2— son compatibles entre sí y se
   suman cuando concurren en el mismo contribuyente (duda D-9 del backlog, resuelta aquí por lectura
   literal: «También podrán aplicar esta misma deducción»).
8. **La cuantía del art. 11 octies.1 es de 4.000 euros en 2026.** El Manual práctico de Renta 2025
   publica 2.000 euros porque describe la redacción anterior a la disposición final 2.13 de la Ley
   2/2026, de 3 de agosto, que la eleva a 4.000 euros con efectos desde el 1 de enero de 2026; el texto
   fijado es el vigente en el ejercicio y manda sobre el ejemplo del Manual.
9. **Los requisitos de convivencia, de cargo y de derecho al mínimo por descendiente o ascendiente son
   hechos acreditados del llamador.** El art. 11 octies.2.a) exige que el cónyuge o pareja de hecho
   conviva con el contribuyente o esté a su cargo y la letra b) que el descendiente o ascendiente dé
   derecho a la aplicación del mínimo por descendiente o ascendiente; las entradas booleanas congeladas
   (`spouse_or_partner_diagnosed_with_als`, `descendant_or_ascendant_diagnosed_with_als`) llegan ya
   depuradas con esos requisitos (ADR 003 §4.2) y el importe no cambia con ellos.

## Los dos `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/extremadura.json`, ticket
`W2-EX-13`, huella `b08f99c10cf6da61b4b7b0a85a30f4f9322f5b4dcc9c3aa42fcfec72424cb9d7`). No se
modifica sin pasar por el Planner.

```catala-metadata
declaration scope ExtremaduraAlsSubsidyDeduction:
  # Art. 11 septies: deducción del importe que resulte de aplicar los tipos medios de gravamen a
  # la cuantía de la subvención o ayuda pública de la Comunidad Autónoma de Extremadura a
  # enfermos de esclerosis lateral amiotrófica que se integre en la base liquidable.
  input als_subsidy_in_taxable_base content money
  # Art. 74.2 LIRPF: tipo medio de gravamen general autonómico, como fracción en [0, 1] y
  # `Absent` si la base liquidable general es cero (ADR 003 §3.e.2 y §3.e.4).
  input regional_general_average_tax_rate content optional of decimal
  output als_subsidy_deduction content money

declaration scope ExtremaduraAlsPatientAndFamilyDeduction:
  # Art. 11 octies.1: 4.000 euros para los contribuyentes diagnosticados con esclerosis lateral
  # amiotrófica, sin prorrateo (Manual práctico de Renta 2025: «en todo caso, sin prorrateo»).
  input taxpayer_diagnosed_with_als content boolean
  # Art. 11 octies.2: la misma deducción para el cónyuge o pareja de hecho diagnosticado que
  # conviva con el contribuyente o esté a su cargo, y para el descendiente o ascendiente
  # diagnosticado que dé derecho al mínimo por descendiente o ascendiente.
  input spouse_or_partner_diagnosed_with_als content boolean
  input descendant_or_ascendant_diagnosed_with_als content boolean
  # Art. 11 octies.3: cuando sean varios los contribuyentes con derecho respecto de una misma
  # persona, el importe se prorratea entre ellos por partes iguales.
  input taxpayers_sharing_spouse_deduction content integer
  input taxpayers_sharing_relative_deduction content integer
  internal amount_per_diagnosed_person content money
  internal spouse_or_partner_share content decimal
  internal relative_share content decimal
  output als_patient_and_family_deduction content money
```

## Artículo 11 septies. Deducción por la obtención de ayudas o subvenciones otorgadas por la Comunidad Autónoma de Extremadura a las personas con enfermedad de Esclerosis Lateral Amiotrófica.


Los contribuyentes que hubiesen integrado en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública otorgada por la Comunidad Autónoma de Extremadura a enfermos de Esclerosis Lateral Amiotrófica, podrán deducirse de la cuota íntegra el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de la subvención o ayuda que se integre en la base liquidable.

<small>Se añade por el art. único.1 de la Ley 1/2025, de 3 de abril. [Ref. BOE-A-2025-7444](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7444)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 3 de la citada Ley.</small>

<small>Téngase en cuenta que este artículo ya fue añadido por el Decreto-ley 1/2025, de 23 de enero.</small>

<small>Se añade por el art. único.1 del Decreto-ley 1/2025, de 23 de enero. [Ref. BOE-A-2025-5113](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5113)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 2 del citado Decreto-ley.</small>

El tipo medio general autonómico del art. 74.2 LIRPF por la cuantía de la ayuda que llega a la base
liquidable, con un solo redondeo y acotado en `$0` (notas 1 a 5). Una ayuda de 6.000,00 euros y el tipo
medio de 0,1046 del caso de control del ADR 007 §1 dan 627,60 euros.

```catala
scope ExtremaduraAlsSubsidyDeduction:
  # Art. 11 septies: «el importe que resulte de aplicar los tipos medios de gravamen a la cuantía de
  # la subvención o ayuda que se integre en la base liquidable». Un solo producto del tipo medio
  # general autonómico (nota 1) por la cuantía de la ayuda que llega a la base liquidable (nota 2),
  # convertido a céntimos una única vez (nota 4) y acotado en `$0` porque la deducción es una
  # minoración que nunca puede ser negativa (nota 5). Sin tipo medio —base liquidable general cero—
  # no hay cuota autonómica que devolver y la deducción es `$0` (nota 3).
  definition als_subsidy_deduction equals
    match regional_general_average_tax_rate with pattern
    -- Absent: $0
    -- Present content average_tax_rate: Money.max of $0, (als_subsidy_in_taxable_base * average_tax_rate)
```

## Artículo 11 octies. Deducción destinada a los enfermos de Esclerosis Lateral Amiotrófica y sus familiares.


1\. Los contribuyentes que hayan sido diagnosticados con esclerosis lateral amiotrófica podrán deducirse 4.000 euros de la cuota íntegra autonómica.

2\. También podrán aplicar esta misma deducción los contribuyentes:

a) cuyo cónyuge o pareja de hecho, siempre que convivan con él o estén a su cargo, haya sido diagnosticado con esta enfermedad;

b) cuyo descendiente o ascendiente, que dé derecho a la aplicación del mínimo por descendiente o ascendiente, haya sido diagnosticado con esta enfermedad.

3\. Cuando sean varios los contribuyentes con derecho a la deducción respecto de una misma persona, su importe se prorrateará entre ellos por partes iguales.

<small>Se modifica el apartado 1 por la disposición final 2.13 de la Ley 2/2026, de 3 de agosto. [Ref. BOE-A-2026-17839](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-17839)</small>

<small>Téngase en cuenta que esta modificación tiene efectos desde el 1 de enero de 2026, según establece la disposición final 7 de la citada Ley.</small>

<small>Se añade por el art. único.1 de la Ley 1/2025, de 3 de abril. [Ref. BOE-A-2025-7444](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-7444)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 3 de la citada Ley.</small>

<small>Téngase en cuenta que este artículo ya fue añadido por el Decreto-ley 1/2025, de 23 de enero.</small>

<small>Se añade por el art. único.1 del Decreto-ley 1/2025, de 23 de enero. [Ref. BOE-A-2025-5113](https://www.boe.es/buscar/doc.php?id=BOE-A-2025-5113)</small>

<small>Esta modificación surte efectos desde el 1 de enero de 2025, según establece la disposición final 2 del citado Decreto-ley.</small>

La cuantía completa del apartado 1 sin prorrateo, más la parte que corresponda de las cuantías del
apartado 2 cuando el diagnóstico es del cónyuge o pareja de hecho o del descendiente o ascendiente,
divididas por partes iguales entre los contribuyentes con derecho respecto de esa persona (notas 5 a
9). Un contribuyente diagnosticado que además comparte con un solo cotitular el derecho por su cónyuge
diagnosticado suma 4.000,00 y 2.000,00 euros.

```catala
scope ExtremaduraAlsPatientAndFamilyDeduction:
  # Art. 11 octies.1: «podrán deducirse 4.000 euros de la cuota íntegra autonómica», en la redacción
  # de la disposición final 2.13 de la Ley 2/2026 con efectos 1 de enero de 2026 (nota 8). Es una
  # cuantía legal en `money`, no un umbral de comparación (ADR 003 §3.c.2).
  definition amount_per_diagnosed_person equals $4,000.00

  # Art. 11 octies.2.a) y .3: prorrateo por partes iguales entre los contribuyentes con derecho
  # respecto de una misma persona, compuesto en `decimal` para no redondear dos veces (ADR 003
  # §3.c.1). El número de cotitulares es una precondición del llamador (entero mayor o igual que uno,
  # ADR 003 §4.4) y se acota a uno para que un valor fuera de contrato no divida por cero (nota 6).
  definition spouse_or_partner_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_spouse_deduction, 1)))

  # Art. 11 octies.2.b) y .3: el mismo prorrateo por partes iguales para el descendiente o ascendiente
  # diagnosticado que da derecho al mínimo por descendiente o ascendiente (nota 6).
  definition relative_share equals
    1.0 / (decimal of (Integer.max of (taxpayers_sharing_relative_deduction, 1)))

  # Art. 11 octies.1 y 2: sin diagnóstico propio ni de cónyuge o pareja de hecho ni de descendiente o
  # ascendiente no hay derecho a la deducción.
  label no_right_to_als_patient_and_family_deduction_art_11_octies
  definition als_patient_and_family_deduction equals $0

  # Art. 11 octies.1, 2 y 3: la cuantía completa cuando el contribuyente está diagnosticado —«en todo
  # caso, sin prorrateo» (nota 7)—, más la parte del prorrateo que corresponda por el cónyuge o pareja
  # de hecho diagnosticado y por el descendiente o ascendiente diagnosticado. Los tres sumandos se
  # componen en una sola cadena `decimal` y el único producto sobre `money` redondea una vez al céntimo
  # (ADR 003 §3.c.1 y §3.d.1); el importe nunca es negativo (nota 5).
  label als_patient_and_family_deduction_art_11_octies
  exception no_right_to_als_patient_and_family_deduction_art_11_octies
  definition als_patient_and_family_deduction
  under condition taxpayer_diagnosed_with_als
    or spouse_or_partner_diagnosed_with_als
    or descendant_or_ascendant_diagnosed_with_als
  consequence equals
    Money.max of $0,
      (amount_per_diagnosed_person
        * ((if taxpayer_diagnosed_with_als then 1.0 else 0.0)
          + (if spouse_or_partner_diagnosed_with_als then spouse_or_partner_share else 0.0)
          + (if descendant_or_ascendant_diagnosed_with_als then relative_share else 0.0)))
```
