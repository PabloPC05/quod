> Module Galicia_subsidy_deductions

# Decreto Legislativo 1/2011 (Galicia) — Artículos 5.Dieciséis, 5.Veinticuatro y 5.Veintiséis. Deducciones por subvenciones y ayudas mediante los tipos medios de gravamen

Los tres apartados que la Ley 5/2025, de 23 de diciembre, añadió al artículo 5 del texto refundido
gallego comparten una sola mecánica: cuando el contribuyente integra en la base imponible general el
importe de una subvención o de cualquier otra ayuda pública, la deducción de la cuota íntegra
autonómica es «el resultado de aplicar los tipos medios de gravamen al importe de la subvención en la
base liquidable». Cada `scope` publica el importe de su deducción; la aplicación a la cuota líquida
autonómica, las incompatibilidades del art. 5 y la suma de todas las deducciones del artículo son del
ticket de cierre `W2-GA-15` (ADR 004 §2).

Texto literal copiado sin modificar de `sources/ccaa/2026/galicia/BOE-A-2011-18161.md` (norma
`CCAA_GALICIA` del `sources/MANIFEST.json`, commit `0cf377100bb14930bea220ecc7128940ffb15f5a`).

Decisiones de modelado que la letra de los tres apartados no cierra y que se aplican aquí:

1. **El «tipo medio de gravamen» es el general autonómico del art. 74.2 LIRPF.** Los tres apartados
   conceden la deducción «en la cuota íntegra autonómica», y el tipo que mide la carga de esa cuota
   sobre la base liquidable general es el que publica `Galicia_scale.GaliciaGeneralScale` en
   `regional_general_average_tax_rate` (art. 74.2 LIRPF): una fracción en `[0, 1]` con dos decimales
   de porcentaje, conforme a la ADR 003 §3.e.2. El módulo no reconstruye el tipo —lo recibe ya
   calculado, como fija la `rounding_notes` del backlog— para que su único redondeo legal sea el del
   art. 74.2.
2. **La lectura está contrastada con el Manual práctico de Renta 2025 de la AEAT.** Las tres fichas
   del Manual para Galicia (art. 5.Dieciséis «Por las subvenciones y/o ayudas obtenidas como
   consecuencia de los daños causados por los incendios forestales…», art. 5.Veinticuatro «Por las
   ayudas y subvenciones recibidas por personas con diagnóstico de ELA» y art. 5.Veintiséis «Por las
   ayudas recibidas por las personas afectadas por la talidomida…») repiten la fórmula legal sin
   ejemplo numérico y precisan que la base es el importe de la subvención o ayuda pública **que se
   integre en la base liquidable**; el apartado «Gravamen autonómico» del mismo Manual define el tipo
   medio general autonómico como el cociente entre la cuota obtenida por la escala autonómica y la
   base liquidable general, que es exactamente el contrato de esta entrada. El preámbulo de la Ley
   5/2025 (`BOE-A-2026-3385`), al describir las deducciones por la ELA y por la talidomida, concreta
   que son «los tipos medios de gravamen de la base imponible general», de modo que el tipo del
   ahorro no interviene en ningún supuesto. El plural de la letra admite además la lectura de sumar
   el tipo medio general estatal; se descarta porque la deducción se aplica a la cuota íntegra
   autonómica, que es la única que la comunidad puede minorar (art. 77.1.b) LIRPF), y la alternativa
   queda registrada como duda abierta en el cierre del ticket.
3. **La base es el importe de la ayuda que llega a la base liquidable, no el total percibido.** La
   letra dice «al importe de la subvención en la base liquidable» y el Manual añade «que se integre en
   la base liquidable»: si la ayuda entra en la base imponible general y las reducciones de los arts.
   48 y 50 LIRPF no la trasladan entera, la deducción se calcula solo sobre la parte que sí llega a la
   base liquidable. `subsidy_deduction_base` es ese importe ya determinado por el llamador (ADR 003
   §4.2): el módulo no lo reconstruye ni lo prorratea.
4. **Un tipo medio `Absent` da una deducción de `$0`.** El tipo medio general autonómico no existe
   cuando la base liquidable general es cero o negativa, y `Galicia_scale` devuelve entonces `Absent`
   en lugar de inventar un tipo cero (ADR 003 §3.e.4, divergencia D-5). Sin base liquidable general no
   hay cuota íntegra autonómica sobre la que la ayuda haya tributado ni que devolver, de modo que la
   deducción es `$0`: el cero no es un tipo inventado, es el suelo de la propia deducción (ADR 003
   §4.1).
5. **Redondeo único (ADR 003 §3.c.1, §3.d.1 y §3.e.3).** La deducción es un solo producto —el tipo
   medio, cuatro decimales de fracción, por el importe de la ayuda— y se convierte a `money` una única
   vez, al final. No hay ninguna cadena de dos productos o divisiones que arrastrar, y el redondeo del
   tipo (art. 74.2) y el del importe son dos operaciones legales distintas que se conservan.
6. **Ninguna de las tres deducciones puede ser negativa (ADR 003 §4.1).** Una deducción en cuota es
   una minoración: si la base de la deducción llegara negativa —un dato fuera de dominio de quien
   llama (ADR 003 §4.4)— el importe se acota en `$0` con `Money.max`. El recorte alcanza al resultado
   y no a la entrada, que el módulo no toca. El paréntesis del segundo argumento fija la precedencia
   de `Money.max` sobre el producto (`docs/CATALA_1X_SPEC.md` §6).
7. **La subsunción de la ayuda y la procedencia del órgano que la concede no se modelan.** El art.
   5.Dieciséis exige que la ayuda sea de las incluidas en el Decreto 76/2025, de 29 de agosto, que no
   está fijado en `sources/`, y que la obtenga de la Administración general de la Comunidad Autónoma
   de Galicia; el art. 5.Veinticuatro exige que la ayuda se destine a personas con diagnóstico de
   esclerosis lateral amiotrófica o con sus fenotipos y el art. 5.Veintiséis, a las personas afectadas
   por la talidomida en España entre 1950 y 1985. Son hechos acreditados que el llamador resuelve
   antes de invocar el `scope` (ADR 003 §4.2): la `catala-metadata` congelada no declara ninguna
   entrada booleana para ellos y el importe no cambia con ellos.
8. **El período en que se integra la ayuda lo aporta el llamador.** El art. 5.Dieciséis sirve a las
   ayudas del Decreto 76/2025 por los incendios de 2025 —con efectos desde el 1 de enero de 2025,
   según la disposición final tercera de la Ley 5/2025— y el art. 5.Veintiséis, desde el 1 de enero de
   2023; ninguno de los tres `scope` recibe el ejercicio fiscal, porque la deducción se practica en el
   período en que la ayuda se integra y esa comprobación es del llamador.

## Los tres `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/galicia.json`, huella
`1cf13a01026435fb611f5774bd70a98e5090efdb8b40fc8b87c89131c91c4225`). No se modifica sin pasar por
el Planner.

```catala-metadata
declaration scope GaliciaForestFireSubsidyDeduction:
  # Art. 5.Dieciséis: subvenciones del Decreto 76/2025 por los incendios forestales de
  # 2025 integradas en la base imponible general.
  input subsidy_deduction_base content money
  # Art. 5.Dieciséis, párrafo segundo: «el resultado de aplicar los tipos medios de
  # gravamen al importe de la subvención en la base liquidable». El tipo que corresponde
  # es el general autonómico (Galicia_scale, art. 74.2 LIRPF).
  input regional_general_average_tax_rate content optional of decimal
  output forest_fire_subsidy_deduction content money

declaration scope GaliciaAlsSubsidyDeduction:
  # Art. 5.Veinticuatro: ayudas públicas a personas con diagnóstico de esclerosis lateral
  # amiotrófica o con sus fenotipos, integradas en la base imponible general.
  input subsidy_deduction_base content money
  # Art. 5.Veinticuatro: «aplicar los tipos medios de gravamen al importe de la subvención
  # o ayuda pública en la base liquidable» (tipo medio general autonómico).
  input regional_general_average_tax_rate content optional of decimal
  output als_subsidy_deduction content money

declaration scope GaliciaThalidomideAidDeduction:
  # Art. 5.Veintiséis: ayuda pública a las personas afectadas por la talidomida en España
  # durante el período 1950-1985, integrada en la base imponible general.
  input subsidy_deduction_base content money
  # Art. 5.Veintiséis: «aplicar los tipos medios de gravamen al importe de la ayuda
  # pública en la base liquidable» (tipo medio general autonómico).
  input regional_general_average_tax_rate content optional of decimal
  output thalidomide_aid_deduction content money
```

## Artículo 5.Dieciséis. Deducción por las subvenciones y/o ayudas obtenidas como consecuencia de los daños causados por los incendios forestales que provocaron la activación del Peifoga en situación 2 acaecidos en Galicia en 2025

Dieciséis. Deducción por las subvenciones y/o ayudas obtenidas como consecuencia de los daños causados por los incendios forestales que provocaron la activación del Peifoga en situación 2 acaecidos en Galicia en 2025.

Cuando el contribuyente integre en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública obtenida de la Administración general de la Comunidad Autónoma de Galicia de las incluidas en el Decreto 76/2025, de 29 de agosto, de medidas urgentes de ayuda para la reparación de los daños causados por los incendios forestales producidos en Galicia durante el verano y el otoño de 2025, podrá aplicarse una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas.

El importe de dicha deducción será el resultado de aplicar los tipos medios de gravamen al importe de la subvención en la base liquidable.

El tipo medio general autonómico por el importe de la ayuda que llega a la base liquidable, con un
solo redondeo y acotado en `$0` (notas 1 a 6). La ayuda del Decreto 76/2025 entra como hecho
acreditado del llamador (nota 7).

```catala
scope GaliciaForestFireSubsidyDeduction:
  # Art. 5.Dieciséis, párrafo segundo: «el resultado de aplicar los tipos medios de gravamen al
  # importe de la subvención en la base liquidable». Un solo producto del tipo medio general
  # autonómico por el importe de la ayuda que llega a la base liquidable, convertido a céntimos
  # una única vez (nota 5), y acotado en `$0` porque la deducción es una minoración que nunca
  # puede ser negativa (nota 6). Sin tipo medio —base liquidable general cero o negativa— no hay
  # cuota autonómica que devolver y la deducción es `$0` (nota 4).
  definition forest_fire_subsidy_deduction equals
    match regional_general_average_tax_rate with pattern
    -- Absent: $0
    -- Present content average_tax_rate: Money.max of $0, (subsidy_deduction_base * average_tax_rate)
```

## Artículo 5.Veinticuatro. Deducción por las ayudas y subvenciones recibidas por personas con diagnóstico de esclerosis lateral amiotrófica o con sus fenotipos

Veinticuatro. Deducción por las ayudas y subvenciones recibidas por personas con diagnóstico de esclerosis lateral amiotrófica o con sus fenotipos.

Cuando el contribuyente integre en la base imponible general el importe correspondiente a una subvención o cualquier otra ayuda pública destinadas a personas con diagnóstico de esclerosis lateral amiotrófica o con sus fenotipos, podrá aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas, que consistirá en el importe resultante de aplicar los tipos medios de gravamen al importe de la subvención o ayuda pública en la base liquidable.

La misma mecánica que el art. 5.Dieciséis —un solo producto, un solo redondeo y el suelo de `$0`—
sobre la ayuda destinada a las personas con diagnóstico de ELA o con sus fenotipos (notas 1 a 7).

```catala
scope GaliciaAlsSubsidyDeduction:
  # Art. 5.Veinticuatro: «el importe resultante de aplicar los tipos medios de gravamen al importe
  # de la subvención o ayuda pública en la base liquidable». El tipo medio general autonómico se
  # multiplica una sola vez por el importe que llega a la base liquidable (nota 5), el resultado se
  # acota en `$0` (nota 6) y la falta de tipo medio —base liquidable general cero o negativa—
  # devuelve `$0` (nota 4).
  definition als_subsidy_deduction equals
    match regional_general_average_tax_rate with pattern
    -- Absent: $0
    -- Present content average_tax_rate: Money.max of $0, (subsidy_deduction_base * average_tax_rate)
```

## Artículo 5.Veintiséis. Deducción por las ayudas recibidas por las personas afectadas por la talidomida en España durante el periodo 1950-1985

Veintiséis. Deducción por las ayudas recibidas por las personas afectadas por la talidomida en España durante el periodo 1950-1985.

Cuando el contribuyente integre en la base imponible general el importe correspondiente a la ayuda pública destinada a las personas afectadas por la talidomida en España durante el periodo 1950-1985, podrá aplicar una deducción en la cuota íntegra autonómica del impuesto sobre la renta de las personas físicas, que consistirá en el importe resultante de aplicar los tipos medios de gravamen al importe de la ayuda pública en la base liquidable.

La misma mecánica sobre la ayuda a las personas afectadas por la talidomida, con efectos desde el 1
de enero de 2023 según la disposición final tercera de la Ley 5/2025 (notas 1 a 8).

```catala
scope GaliciaThalidomideAidDeduction:
  # Art. 5.Veintiséis: «el importe resultante de aplicar los tipos medios de gravamen al importe de
  # la ayuda pública en la base liquidable». Igual que en los otros dos apartados: un solo producto
  # (nota 5), acotado en `$0` (nota 6) y con `$0` cuando no hay tipo medio que aplicar (nota 4).
  definition thalidomide_aid_deduction equals
    match regional_general_average_tax_rate with pattern
    -- Absent: $0
    -- Present content average_tax_rate: Money.max of $0, (subsidy_deduction_base * average_tax_rate)
```
