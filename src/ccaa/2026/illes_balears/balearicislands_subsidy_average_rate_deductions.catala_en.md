> Module BalearicIslands_subsidy_average_rate_deductions
> Using Fiscal_types

# W2-IB-06 — Deducciones por subvenciones y ayudas integradas en la base imponible general que se neutralizan con el tipo medio de gravamen autonómico

Los tres artículos del ticket comparten una sola mecánica: cuando el contribuyente integra en la base
imponible general el importe de una subvención o de una ayuda pública, la deducción de la cuota
íntegra autonómica es «el resultado de aplicar el tipo medio de gravamen» a ese importe. Cada `scope`
publica el importe de su deducción; la aplicación a la cuota líquida autonómica, la suma de las
deducciones y los límites de los arts. 4 y siguientes de la ley balear son del ticket de cierre de la
comunidad.

Texto literal copiado sin modificar de `sources/ccaa/2026/illes_balears/BOE-A-2014-6925.md` (norma
`CCAA_ILLES_BALEARS` del `sources/MANIFEST.json`, commit
`7662a9e5c3e3b2220359bd58185c68a1ce678915`), líneas 310 a 317 para el art. 3 ter, 338 a 349 para el
art. 3 quinquies y 350 a 355 para el art. 3 sexties. Se omiten las notas `<small>` de consolidación
(historial de reformas), que no forman parte del texto articulado (`sources/README.md`).

Decisiones de modelado que la letra no cierra y que se aplican aquí:

1. **Las tres deducciones son un solo producto del tipo medio por el importe integrado.** Ninguno de
   los tres artículos fija un porcentaje propio, un tope en euros ni un límite de renta: el único
   coeficiente que la letra nombra es el tipo medio de gravamen, y el único importe es el de la
   subvención o ayuda que llega a la base liquidable. Por eso la deducción no tiene escalas ni
   umbrales propios y la frontera del `$0` y la del 100 % del tipo son las dos únicas que se prueban.
2. **El tipo medio entra ya calculado y el módulo no lo reconstruye.** Es la salida
   `regional_general_average_tax_rate` de `BalearicIslands_scale` (art. 74.2 LIRPF): una fracción en
   `[0, 1]`, con dos decimales del porcentaje, y `Absent` cuando la base liquidable general es cero
   (ADR 003 §3.e.2 y §3.e.4). Recalcularlo aquí duplicaría el cociente del art. 74.2 y su redondeo,
   que es la única operación legal de la cadena.
3. **Un tipo medio `Absent` da una deducción de `$0.00`.** Sin base liquidable general no hay cuota
   íntegra autonómica sobre la que la ayuda haya tributado ni que devolver, y el precepto no define
   entonces ningún tipo: el `Absent` no se convierte en un tipo inventado sino en el suelo de la
   propia deducción (ADR 003 §3.e.4 y §4.1).
4. **La fracción del tipo se acota en `[0, 1]`.** El tipo que publica la escala está ya en ese
   intervalo; la acotación protege la frontera del 100 % —una ayuda no puede deducirse por encima de
   su importe íntegro, porque el tipo medio mide la carga que la propia ayuda soporta— y es la regla
   de las fracciones que prorratean del ADR 003 §3.e.2. No enmascara ningún supuesto legal: no hay
   un tipo medio mayor que 1 en ningún tramo de la escala balear.
5. **Redondeo único (ADR 003 §3.c.1 y §3.d.1).** El producto del tipo por el importe se compone en
   `decimal` —`decimal of` sobre los importes— y se convierte a `money` una sola vez con `money of`,
   que redondea al céntimo más próximo alejándose de cero. No hay ninguna cadena de dos productos o
   divisiones sobre `money`, de modo que el único redondeo del importe es el de la deducción.
6. **Ninguna de las tres deducciones puede ser negativa (ADR 003 §4.1).** Una deducción en cuota es
   una minoración: si el importe integrado llegara negativo —un dato fuera de dominio de quien llama
   (ADR 003 §4.4)— el resultado se acota en `$0` con `Money.max of $0, (…)`, con el paréntesis que
   fija la precedencia sobre el producto. El recorte alcanza al resultado y no a la entrada, que el
   módulo no toca.
7. **El art. 3 ter dice «tipo mediano de gravamen» y se modela el tipo medio.** El tipo mediano no es
   calculable con los datos del modelo y ninguna fuente fijada lo define; el Manual práctico de Renta
   2025, en su ficha «Por subvenciones y ayudas por declaración de zona afectada gravemente por una
   emergencia de protección civil» para Illes Balears, lee «el resultado de aplicar el tipo medio de
   gravamen al importe de la subvención en la base liquidable». Se sigue la lectura del Manual, que
   es la que el Planner congeló como D-IB-12 en `docs/wave2_backlog/illes_balears.json`.
8. **El art. 3 quinquies.2 se resuelve sobre la parte proporcional del rendimiento neto reducido.**
   Cuando la ayuda forma parte de los rendimientos de actividades económicas, la base de la deducción
   no es el importe percibido sino «la parte proporcional del rendimiento neto reducido que
   corresponda a la ayuda o subvención respecto del total de ingresos íntegros»: el rendimiento neto
   reducido multiplicado por el cociente entre la ayuda y los ingresos íntegros. El cociente entra
   como `subsidy_share_of_gross_income` —una fracción que prorratea, acotada en `[0, 1]` (ADR 003
   §3.e.2)— y su denominador, `total_gross_income`, es el divisor que el ticket declara en
   `zero_divisor_fields`: si la actividad no tiene ingresos íntegros positivos no hay parte
   proporcional que atribuir y la base es `0`, sin dividir por cero. Cuando la ayuda no forma parte
   de rendimientos de actividades económicas, la base es el importe íntegro integrado en la base
   liquidable autonómica del apartado 1.
9. **La base de la deducción es el importe que se integra en la base liquidable, no el percibido.**
   Los tres artículos hablan del importe «en la base liquidable» o «integrado en la base liquidable
   autonómica»: la subvención se recibe entera, pero solo la parte que llega a la base liquidable
   después de las reducciones de los arts. 48 y 50 LIRPF puede neutralizarse al tipo medio. El
   importe ya determinado entra como `input` (ADR 003 §4.2) y el módulo no lo reconstruye.
10. **Los hechos que cualifican la ayuda no se modelan.** Que la emergencia haya sido declarada por
    el Consejo de Ministros como zona afectada gravemente por una emergencia de protección civil
    (art. 23 de la Ley 17/2015), que la subvención la conceda la Comunidad Autónoma de las Illes
    Balears, que palíe el impacto de la guerra en Oriente Medio durante 2026 o que la ayuda se
    destine a las personas afectadas por la talidomida en España entre 1950 y 1985 son hechos
    acreditados que el llamador resuelve antes de invocar el `scope`, y ninguna `catala-metadata`
    congelada declara entradas para ellos porque no cambian el importe. El período también lo aporta
    el llamador: el art. 3 sexties se aplica «a partir del ejercicio fiscal de 2023» y el art. 3
    quinquies solo alcanza a las ayudas de 2026.

## Los tres `scope` del ticket

Esta es la `catala-metadata` congelada por el Planner (`docs/wave2_backlog/illes_balears.json`,
huella `f983817baa1f108040ca2992ba0598942fd5742b13dc3198678d7341eb06d43f`). No se modifica sin pasar
por el Planner.

```catala-metadata
declaration scope BalearicIslandsCivilProtectionEmergencyAidDeduction:
  # Art. 3 ter, párrafo primero: contribuyentes «que integren en la base imponible general
  # rendimientos correspondientes a subvenciones o ayudas públicas otorgadas por la comunidad
  # autónoma de las Illes Balears por razón de daños que lleven causa de emergencias ... hayan
  # sido declaradas por el Consejo de Ministros como zonas afectadas gravemente por una
  # emergencia de protección civil».
  input subsidy_included_in_regional_general_base content money
  # Art. 3 ter, párrafo segundo: «El importe de esta deducción será el resultado de aplicar el
  # tipo mediano de gravamen al importe de la subvención en la base liquidable». El Manual de
  # la AEAT lee «el tipo medio de gravamen»; entra como `optional of decimal` la salida
  # `regional_general_average_tax_rate` de BalearicIslandsGeneralScale (W2-IB-01), con
  # `Absent` cuando la base liquidable general es cero (ADR 003 §3.e.4).
  input regional_general_average_tax_rate content optional of decimal
  internal applicable_average_tax_rate content decimal
  output civil_protection_emergency_aid_deduction content money

declaration scope BalearicIslandsMiddleEastWarAidDeduction:
  # Art. 3 quinquies.1: «Los contribuyentes que integren en la base imponible general ... el
  # importe correspondiente a subvenciones o ayudas otorgadas por la Comunidad Autónoma de las
  # Illes Balears que tengan por objeto paliar el impacto provocado por la guerra en Oriente
  # Medio durante el año 2026 pueden aplicar una deducción en la cuota íntegra autonómica».
  input subsidy_included_in_regional_general_base content money
  # Art. 3 quinquies.1, párrafo segundo: «el resultado de aplicar el tipo medio de gravamen
  # autonómico sobre el importe de la subvención o ayuda integrado en la base liquidable
  # autonómica».
  input regional_general_average_tax_rate content optional of decimal
  # Art. 3 quinquies.2: si la ayuda forma parte de los rendimientos de actividades económicas,
  # la base es «la parte proporcional del rendimiento neto reducido que corresponda a la ayuda
  # o subvención respecto del total de ingresos íntegros».
  input includes_business_income content boolean
  input business_net_income content money
  input subsidy_share_of_gross_income content decimal
  # Total de ingresos íntegros de la actividad: denominador de la parte proporcional
  # (`zero_divisor_fields`).
  input total_gross_income content money
  internal applicable_average_tax_rate content decimal
  internal proportional_business_income content decimal
  internal deduction_base content decimal
  output middle_east_war_aid_deduction content money

declaration scope BalearicIslandsThalidomideAidDeduction:
  # Art. 3 sexties: «cuando el contribuyente integre en la base imponible general del impuesto
  # el importe correspondiente a la ayuda pública destinada a las personas afectadas por la
  # talidomida en España durante el periodo 1950-1985, podrá aplicar una deducción en la cuota
  # íntegra autonómica, consistente en el importe resultante de aplicar el tipo medio de
  # gravamen al importe de la ayuda pública a la base liquidable».
  input aid_included_in_regional_general_base content money
  input regional_general_average_tax_rate content optional of decimal
  internal applicable_average_tax_rate content decimal
  output thalidomide_aid_deduction content money
```

## Artículo 3 ter. Deducción por determinadas subvenciones y ayudas otorgadas por razón de una declaración de zona afectada gravemente por una emergencia de protección civil

Se establece una deducción en la cuota íntegra del impuesto a favor de los contribuyentes que integren en la base imponible general rendimientos correspondientes a subvenciones o ayudas públicas otorgadas por la comunidad autónoma de las Illes Balears por razón de daños que lleven causa de emergencias que, de acuerdo con el artículo 23 de la Ley 17/2015, de 9 de julio, del Sistema Nacional de Protección Civil, hayan sido declaradas por el Consejo de Ministros como zonas afectadas gravemente por una emergencia de protección civil.

El importe de esta deducción será el resultado de aplicar el tipo mediano de gravamen al importe de la subvención en la base liquidable.

El tipo medio —leído del «tipo mediano» por la nota 7— por el importe de la subvención integrado en
la base liquidable, con un solo redondeo y acotado en `$0` (notas 2 a 6). La declaración de la
emergencia y el origen autonómico de la ayuda son hechos del llamador (nota 10).

```catala
scope BalearicIslandsCivilProtectionEmergencyAidDeduction:
  # Art. 3 ter, párrafo segundo: «aplicar el tipo mediano de gravamen al importe de la subvención en
  # la base liquidable», leído como «tipo medio» (nota 7). El tipo llega calculado por la escala
  # (nota 2); si es `Absent` no hay cuota autonómica que devolver y el tipo aplicable es 0,0000
  # (nota 3), y en cualquier caso se acota en [0, 1] para que la deducción no supere el importe
  # íntegro de la ayuda (nota 4).
  definition applicable_average_tax_rate equals
    match regional_general_average_tax_rate with pattern
    -- Absent: 0.0
    -- Present content average_tax_rate: Decimal.max of 0.0, (Decimal.min of (average_tax_rate, 1.0))

  # Un solo producto del tipo aplicable por el importe de la subvención en la base liquidable,
  # compuesto en `decimal` y convertido a `money` una única vez (nota 5), con el suelo de `$0` de
  # toda deducción en cuota (nota 6).
  definition civil_protection_emergency_aid_deduction equals
    Money.max of $0, (money of ((decimal of subsidy_included_in_regional_general_base)
      * applicable_average_tax_rate))
```

## Artículo 3 quinquies. Deducción por obtención de subvenciones o ayudas para paliar el impacto provocado por la guerra en Oriente Medio durante el año 2026

1\. Los contribuyentes que integren en la base imponible general del impuesto sobre la renta de las personas físicas el importe correspondiente a subvenciones o ayudas otorgadas por la Comunidad Autónoma de las Illes Balears que tengan por objeto paliar el impacto provocado por la guerra en Oriente Medio durante el año 2026 pueden aplicar una deducción en la cuota íntegra autonómica del impuesto.

El importe de la deducción a que se refiere el párrafo anterior será el resultado de aplicar el tipo medio de gravamen autonómico sobre el importe de la subvención o ayuda integrado en la base liquidable autonómica.

2\. Las subvenciones o ayudas a que se refiere este artículo pueden formar parte de los rendimientos de actividades económicas del contribuyente. En este caso, el importe de la deducción será el resultado de aplicar el tipo medio de gravamen autonómico sobre la parte proporcional del rendimiento neto reducido que corresponda a la ayuda o subvención respecto del total de ingresos íntegros.

Los dos apartados del artículo con una sola mecánica (notas 1 a 6): la base es el importe íntegro
integrado en la base liquidable autonómica en el apartado 1 y la parte proporcional del rendimiento
neto reducido en el apartado 2, que es el supuesto de las ayudas que forman parte de rendimientos de
actividades económicas (nota 8).

```catala
scope BalearicIslandsMiddleEastWarAidDeduction:
  # Art. 3 quinquies.1, párrafo segundo: el tipo medio de gravamen autonómico llega calculado por la
  # escala (nota 2). Sin tipo medio —base liquidable general cero— la deducción no existe y el tipo
  # aplicable es 0,0000 (nota 3); la fracción se acota en [0, 1] (nota 4).
  definition applicable_average_tax_rate equals
    match regional_general_average_tax_rate with pattern
    -- Absent: 0.0
    -- Present content average_tax_rate: Decimal.max of 0.0, (Decimal.min of (average_tax_rate, 1.0))

  # Art. 3 quinquies.2: «la parte proporcional del rendimiento neto reducido que corresponda a la
  # ayuda o subvención respecto del total de ingresos íntegros». El cociente entre la ayuda y los
  # ingresos íntegros entra como fracción del llamador, acotada en [0, 1] porque prorratea (nota 8),
  # y la base es 0 cuando la actividad no tiene ingresos íntegros positivos: el divisor declarado en
  # `zero_divisor_fields` no puede dar una parte proporcional de nada (nota 8).
  definition proportional_business_income equals
    if total_gross_income > $0 then
      Decimal.max of 0.0, (Decimal.min of (subsidy_share_of_gross_income, 1.0))
    else 0.0

  # Art. 3 quinquies.2: la base es la parte proporcional del rendimiento neto reducido cuando la
  # ayuda forma parte de rendimientos de actividades económicas; en el resto de supuestos, el
  # importe íntegro de la ayuda integrado en la base liquidable autonómica del apartado 1 (nota 8).
  # Se arrastra en `decimal` porque sobre ella se aplica el tipo medio antes del único redondeo
  # (nota 5).
  definition deduction_base equals
    if includes_business_income then
      (decimal of business_net_income) * proportional_business_income
    else (decimal of subsidy_included_in_regional_general_base)

  # Un solo producto del tipo aplicable por la base de la deducción, convertido a `money` una única
  # vez (nota 5) y acotado en `$0` (nota 6).
  definition middle_east_war_aid_deduction equals
    Money.max of $0, (money of (deduction_base * applicable_average_tax_rate))
```

## Artículo 3 sexties. Deducción por las ayudas recibidas por las personas afectadas por la talidomida en España durante el periodo 1950-1985

A partir del ejercicio fiscal de 2023, cuando el contribuyente integre en la base imponible general del impuesto el importe correspondiente a la ayuda pública destinada a las personas afectadas por la talidomida en España durante el periodo 1950-1985, podrá aplicar una deducción en la cuota íntegra autonómica, consistente en el importe resultante de aplicar el tipo medio de gravamen al importe de la ayuda pública a la base liquidable.

La misma mecánica que el art. 3 ter —tipo medio por el importe de la ayuda en la base liquidable,
con un solo redondeo y el suelo de `$0` (notas 1 a 6)—, con efectos desde el ejercicio 2023 que el
llamador resuelve (nota 10).

```catala
scope BalearicIslandsThalidomideAidDeduction:
  # Art. 3 sexties: «aplicar el tipo medio de gravamen al importe de la ayuda pública a la base
  # liquidable». El tipo llega calculado por la escala (nota 2); `Absent` deja la deducción en el
  # suelo de `$0` (nota 3) y la fracción se acota en [0, 1] (nota 4).
  definition applicable_average_tax_rate equals
    match regional_general_average_tax_rate with pattern
    -- Absent: 0.0
    -- Present content average_tax_rate: Decimal.max of 0.0, (Decimal.min of (average_tax_rate, 1.0))

  # Un solo producto del tipo aplicable por el importe de la ayuda que se integra en la base
  # liquidable, compuesto en `decimal` y convertido a `money` una única vez (nota 5), acotado en `$0`
  # (nota 6).
  definition thalidomide_aid_deduction equals
    Money.max of $0, (money of ((decimal of aid_included_in_regional_general_base)
      * applicable_average_tax_rate))
```
