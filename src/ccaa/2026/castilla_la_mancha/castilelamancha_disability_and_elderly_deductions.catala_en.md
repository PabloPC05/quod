> Module CastileLaMancha_disability_and_elderly_deductions
> Using Fiscal_types

# W2-CM-04 — Deducciones por discapacidad del contribuyente, de ascendientes o descendientes y para personas mayores de 75 años (arts. 4, 5 y 6)

Las tres deducciones de cuantía fija de la Ley 8/2013, de 21 de noviembre, de Medidas Tributarias de
Castilla-La Mancha: 300 euros por el contribuyente con un grado de discapacidad acreditado igual o
superior al 65 por ciento (art. 4), 300 euros por cada ascendiente o descendiente con ese grado que
genere el derecho al mínimo por discapacidad (art. 5) y los dos importes de 150 euros del art. 6
—uno para el contribuyente mayor de 75 años y otro por el cuidado de cada ascendiente mayor de 75
años—, con la exclusión del art. 6.3 por residencia en centros de la Junta. Las tres se aplican
solo a los contribuyentes que cumplen el límite de renta del art. 13.2 y, en los supuestos que el
art. 13.4, párrafo segundo, enumera, con el prorrateo del mínimo que ese párrafo manda.

Texto literal copiado sin modificar de `sources/ccaa/2026/castilla_la_mancha/BOE-A-2014-1368.md`
(norma `CCAA_CASTILLA_LA_MANCHA` del `sources/MANIFEST.json`, commit
`48d5294f256160c6c3bca73b014a17696f623da0`): líneas 239 a 241 para el art. 4, 243 a 245 para el
art. 5 y 247 a 253 para el art. 6. El art. 13.2, que no forma parte del bloque literal del ticket,
se transcribe de la línea 673 del mismo fichero y el art. 13.4, párrafo segundo, de la línea 693,
porque los dos gobiernan el límite de renta y el prorrateo de los tres artículos. Se omiten las
notas `<small>` de consolidación que acompañan al art. 13 (`sources/README.md`: no son texto
articulado).

Decisiones de modelado que la letra no cierra y que se aplican en este módulo:

1. **El grado del 65 por ciento es el constructor `AtLeast65` de `Fiscal_types.DisabilityLevel`.** El
   tipo ya graduado en `None`, `Between33And65` y `AtLeast65` es la única lectura de «un grado de
   discapacidad acreditado igual o superior al 65 por ciento»; `Between33And65` no lo alcanza
   (ADR 003 §1.1). Que el grado llegue acreditado y que el contribuyente, el ascendiente o el
   descendiente tenga derecho al mínimo por discapacidad del art. 60 LIRPF son hechos que el
   llamador afirma al entregar el dato: el *scope* no recalcula ni gradúa ninguna minusvalía, solo
   compara el constructor recibido (ADR 003 §4.2: lo que no está en `sources/` —el baremo del art.
   10.2.c) RIRPF, entre otros— entra como `input`).
2. **El límite de renta del art. 13.2 es `<=` y se mide sobre la suma de las bases imponibles.** «No
   sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta»
   deja dentro el valor exacto (ADR 003 §1.1). La suma de dos importes en `money` es exacta al
   céntimo (ADR 003 §3.b), así que el umbral se compara una sola vez contra ella y no se acota en
   `$0`: una base negativa —los arts. 48.a y 50.3 LIRPF conservan el signo— está por debajo del
   techo y cumple el requisito (ADR 003 §4.1).
3. **El art. 13.2 alcanza a los tres artículos.** Su párrafo primero enumera «los artículos 1, 2, 2
   bis, 3 bis, 4, 5 y 6»: las tres deducciones de este módulo llevan el mismo límite y la misma
   comparación, cada `scope` en su propia definición `income_limit_met` (los tres son *scopes*
   independientes en la `catala-metadata` congelada).
4. **El prorrateo del art. 13.4, párrafo segundo, solo alcanza al art. 5 y al art. 6.2.** El párrafo
   reduce el importe «cuando dos o más contribuyentes tengan derecho a la aplicación de las
   deducciones previstas en los artículos 1, 2, 5 y 6.2 de esta ley, respecto de los mismos
   ascendientes, descendientes o personas mayores de 75 años, y alguno de ellos no cumpla el
   requisito establecido en el apartado 2». La lista no incluye el art. 4 ni el art. 6.1, de modo que
   `CastileLaManchaTaxpayerDisabilityDeduction` no recibe proporción alguna y el apartado 1 del art. 6
   tampoco: solo el `proration_share` del art. 5 y del art. 6.2 la reciben. La proporción llega como
   fracción en `[0, 1]` y se acota por los dos extremos (ADR 003 §3.e.2): por abajo con
   `Decimal.max of 0.0, …` y por arriba con un `if` explícito, porque Catala 1.3.2 solo documenta
   `Decimal.max` (`docs/CATALA_1X_SPEC.md` §2). Una fracción fuera de ese dominio es un error del
   llamador y la acotación no inventa un reparto: deja escrito el suelo y el techo del contrato.
5. **Un solo redondeo por magnitud (ADR 003 §3.d.1).** Los importes del art. 5 y del art. 6.2 son un
   producto de tres factores —cuantía legal × número de personas × proporción de reparto—, así que
   la cadena se hace en `decimal` y se convierte a `money` una sola vez, con `$1.00 * (…)`. Los
   importes del art. 4 y del art. 6.1 son cuantías fijas sin producto y valen 300,00 y 150,00 sin
   ninguna operación intermedia.
6. **«Mayores de 75 años» son 75 cumplidos o más (art. 6.1 y 6.2).** El ADR 002, integrado en el ADR
   003 §1.3, fija `>= 75` para esta expresión; la edad llega como `taxpayer_age`, que el llamador
   calcula con `Fiscal_types.CompletedAge` a la fecha de devengo (art. 61.3.ª LIRPF).
7. **La exclusión del art. 6.3 se mide en días naturales y no interrumpe el derecho cuando la
   estancia es una convalecencia.** «Residan, durante más de treinta días naturales del período
   impositivo en Centros Residenciales de Mayores» es `> 30` (ADR 003 §1.1: el día 30 no es «más de
   treinta»), y el propio apartado exceptúa «las estancias temporales derivadas de convalecencias
   debidamente acreditadas por el Servicio de Salud de Castilla-La Mancha»: con
   `taxpayer_temporary_stay_for_convalescence` en cierto, los días no rompen el derecho. Los dos
   datos son del contribuyente, que es el mayor de 75 años del art. 6.1.
8. **El art. 6.2 cuenta ascendientes y su exclusión es del llamador.** El número de ascendientes
   mayores de 75 años que causan derecho al mínimo del art. 59 LIRPF y que no incurren en la
   exclusión del art. 6.3 llega ya depurado en
   `ascendants_over_75_generating_deduction` (precondición documentada en el contrato del `scope`):
   el art. 6.3 habla de los mayores de 75 años «que generen el derecho» y aquí esos mayores son los
   ascendientes, cuya residencia no es un dato de este `scope`.
9. **Suelo en `$0` en cada salida (ADR 003 §4.1).** Toda deducción en cuota es una minoración y su
   importe nunca es negativo: `Money.max of $0, (…)` cierra las cuatro salidas. En los dos productos
   el suelo también actúa por sumando, porque un número de personas negativo (dato fuera de dominio)
   daría un importe negativo que el suelo devuelve a cero.
10. **Las incompatibilidades del art. 13.3.d) y e) no son de este módulo.** El art. 13.3.d) declara
    incompatibles los arts. 4 y 5 «respecto de una misma persona» y el art. 13.3.e) los arts. 4 y 5
    con el art. 6 «respecto de la misma persona mayor de 75 años»: son exclusiones entre deducciones
    de la misma declaración, que el fragmento del backlog declara en su campo de incompatibilidades y
    que el ticket de cierre aplica (ADR 004 §2). Los cuatro `scope` calculan cada deducción por
    separado y no eligen por su cuenta cuál se aplica.

## Texto literal

### Artículo 4. Deducción por discapacidad del contribuyente.

Los contribuyentes que tengan un grado de discapacidad acreditado igual o superior al 65 por ciento y tengan derecho a la aplicación del mínimo por discapacidad del contribuyente, previsto en la Ley 35/2006, de 28 de noviembre, podrán deducirse de la cuota íntegra autonómica la cantidad de 300 euros.

### Artículo 5. Deducción por discapacidad de ascendientes o descendientes.

Los contribuyentes podrán deducirse de la cuota íntegra autonómica la cantidad de 300 euros por cada ascendiente o descendiente, con un grado de discapacidad acreditado igual o superior al 65 por ciento, siempre que estos generen el derecho a la aplicación del mínimo por discapacidad de ascendientes o descendientes, respectivamente, establecido en la Ley 35/2006, de 28 de noviembre.

### Artículo 6. Deducciones para personas mayores de 75 años.

1\. Los contribuyentes mayores de 75 años podrán deducirse de la cuota íntegra autonómica la cantidad de 150 euros.

2\. Los contribuyentes podrán deducirse de la cuota íntegra autonómica la cantidad de 150 euros por el cuidado de cada ascendiente mayor de 75 años, siempre que cause derecho a la aplicación del mínimo por ascendientes mayores de 75 años previsto en la Ley 35/2006, de 28 de noviembre.

3\. No procederán las deducciones previstas en los anteriores apartados cuando los mayores de 75 años que generen el derecho a las mismas residan, durante más de treinta días naturales del período impositivo en Centros Residenciales de Mayores de la Junta de Comunidades de Castilla-La Mancha o en plazas concertadas o subvencionadas por esta en otros centros, a excepción de las estancias temporales derivadas de convalecencias debidamente acreditadas por el Servicio de Salud de Castilla-La Mancha.

### Artículo 13. Normas comunes para la aplicación de las deducciones establecidas en los artículos anteriores. Apartado 2.

2\. La aplicación de las deducciones a que se refieren los artículos 1, 2, 2 bis, 3 bis, 4, 5 y 6 de esta ley sólo podrá realizarse por aquellos contribuyentes cuya base imponible, entendiendo como tal la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros en tributación individual o a 36.000 euros en tributación conjunta.

### Artículo 13. Apartado 4, párrafo segundo.

No obstante, cuando dos o más contribuyentes tengan derecho a la aplicación de las deducciones previstas en los artículos 1, 2, 5 y 6.2 de esta ley, respecto de los mismos ascendientes, descendientes o personas mayores de 75 años, y alguno de ellos no cumpla el requisito establecido en el apartado 2 de este artículo, el importe de la deducción para los demás contribuyentes quedará reducido a la proporción que resulte de la aplicación de las normas para el prorrateo del mínimo por descendientes, ascendientes y discapacidad previstas en la Ley 35/2006, de 28 de noviembre.

## Interfaz

La `catala-metadata` congelada por el Planner (`docs/wave2_backlog/castilla_la_mancha.json`, ticket
`W2-CM-04`, huella `e45627594e00261490a02db29a319b128f04aedf7a3cf04047550d1d8036d5db`), sin
sub-scopes y sin cambios.

```catala-metadata
declaration scope CastileLaManchaTaxpayerDisabilityDeduction:
  # Art. 4: 300 euros para los contribuyentes con un grado de discapacidad acreditado igual o
  # superior al 65 por ciento que tengan derecho al mínimo por discapacidad del contribuyente
  # (art. 60 LIRPF).
  input taxpayer_disability_level content Fiscal_types.DisabilityLevel
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  internal income_limit_met content boolean
  internal taxpayer_requirement_met content boolean
  internal disability_amount content money
  output taxpayer_disability_deduction content money

declaration scope CastileLaManchaDependentDisabilityDeduction:
  # Art. 5: 300 euros por cada ascendiente o descendiente con un grado de discapacidad
  # acreditado igual o superior al 65 por ciento que genere el derecho al mínimo por
  # discapacidad de ascendientes o descendientes (art. 60 LIRPF).
  input dependents_with_disability_at_least_65 content integer
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo (art. 61.1.ª LIRPF, partes
  # iguales) cuando otro contribuyente con derecho no cumple el art. 13.2. Fracción en [0, 1].
  input proration_share content decimal
  internal income_limit_met content boolean
  internal dependent_disability_amount content money
  output dependent_disability_deduction content money

declaration scope CastileLaManchaElderlyDeduction:
  # Art. 6.1: 150 euros para los contribuyentes mayores de 75 años (art. 61.3.ª y ADR 002:
  # 75 años cumplidos o más a la fecha de devengo).
  input taxpayer_age content integer
  # Art. 6.3: no proceden las deducciones cuando los mayores de 75 años que generan el derecho
  # residan «durante más de treinta días naturales del período impositivo» en Centros
  # Residenciales de Mayores de la Junta o en plazas concertadas o subvencionadas.
  input taxpayer_days_in_residential_care_home content integer
  input taxpayer_temporary_stay_for_convalescence content boolean
  # Art. 6.2: 150 euros «por el cuidado de cada ascendiente mayor de 75 años» que cause derecho
  # al mínimo por ascendientes mayores de 75 años (art. 59 LIRPF).
  input ascendants_over_75_generating_deduction content integer
  # Art. 13.2: suma de las bases imponibles general y del ahorro.
  input general_tax_base content money
  input savings_tax_base content money
  input filing_mode content Fiscal_types.FilingMode
  # Art. 13.4, párrafo segundo: proporción del prorrateo del mínimo por ascendientes
  # (art. 61.1.ª LIRPF). Fracción en [0, 1].
  input proration_share content decimal
  internal income_limit_met content boolean
  internal taxpayer_over_75_requirement_met content boolean
  internal elderly_amount content money
  internal care_amount content money
  output taxpayer_over_75_deduction content money
  output elderly_care_deduction content money
```

## Implementación

```catala
scope CastileLaManchaTaxpayerDisabilityDeduction:
  # Art. 13.2: «la suma de la base imponible general y la del ahorro, no sea superior a 27.000 euros
  # en tributación individual o a 36.000 euros en tributación conjunta». La suma es exacta en
  # `money` (ADR 003 §3.b) y el techo deja dentro el valor exacto porque «no sea superior a» es `<=`
  # (ADR 003 §1.1). Una base negativa está por debajo del techo: el módulo no la acota en `$0`
  # (ADR 003 §4.1).
  definition income_limit_met equals
    (general_tax_base + savings_tax_base)
    <= (if filing_mode = Individual then $27,000.00 else $36,000.00)

  # Art. 4: «un grado de discapacidad acreditado igual o superior al 65 por ciento». El constructor
  # `AtLeast65` es exactamente ese umbral y `Between33And65` no lo alcanza (ADR 003 §1.1). El derecho
  # al mínimo por discapacidad del contribuyente del art. 60 LIRPF lo afirma el llamador al entregar
  # el grado acreditado (decisión 1).
  definition taxpayer_requirement_met equals
    taxpayer_disability_level = AtLeast65

  # Art. 4, regla general: sin grado del 65 por ciento o sin derecho al mínimo, no hay deducción.
  label no_right_to_taxpayer_disability_deduction_art_4
  definition disability_amount equals $0.00

  # Art. 4: «podrán deducirse de la cuota íntegra autonómica la cantidad de 300 euros». Es una
  # cuantía fija, sin producto ni prorrateo —el art. 13.4, párrafo segundo, no la enumera
  # (decisión 4)—, así que no hay ninguna operación que redondear (ADR 003 §3.d.1).
  label taxpayer_disability_amount_art_4
  exception no_right_to_taxpayer_disability_deduction_art_4
  definition disability_amount
  under condition income_limit_met and taxpayer_requirement_met
  consequence equals $300.00

  # Art. 4 y ADR 003 §4.1: la deducción en cuota nunca es negativa. Aquí los dos sumandos ya lo
  # garantizan, y el suelo deja escrito el contrato del `scope`.
  definition taxpayer_disability_deduction equals
    Money.max of $0, (disability_amount)
```

```catala
scope CastileLaManchaDependentDisabilityDeduction:
  # Art. 13.2: el mismo límite de renta que el art. 4 (decisión 3).
  definition income_limit_met equals
    (general_tax_base + savings_tax_base)
    <= (if filing_mode = Individual then $27,000.00 else $36,000.00)

  # Art. 5, regla general: sin ascendientes ni descendientes con grado del 65 por ciento, no hay
  # deducción.
  label no_right_to_dependent_disability_deduction_art_5
  definition dependent_disability_amount equals $0.00

  # Art. 5: «300 euros por cada ascendiente o descendiente» con grado igual o superior al 65 por
  # ciento y con derecho al mínimo por discapacidad de ascendientes o descendientes del art. 60
  # LIRPF. El número de personas lo entrega el llamador ya depurado (decisión 1) y el art. 13.4,
  # párrafo segundo, manda reducirlo a «la proporción que resulte de la aplicación de las normas para
  # el prorrateo del mínimo», que aquí llega como `proration_share`. Los tres factores se multiplican
  # en `decimal` y se convierten a `money` una sola vez (ADR 003 §3.d.1): con dos personas y una
  # proporción de un tercio son 200,00 y no el producto de dos redondeos. La proporción se acota en
  # `[0, 1]` (ADR 003 §3.e.2): por abajo con `Decimal.max of 0.0, …` y por arriba con el `if`, porque
  # Catala 1.3.2 solo documenta `Decimal.max`.
  label dependent_disability_amount_art_5
  exception no_right_to_dependent_disability_deduction_art_5
  definition dependent_disability_amount
  under condition income_limit_met and dependents_with_disability_at_least_65 > 0
  consequence equals
    let share equals
      (if proration_share > 1.0 then 1.0 else Decimal.max of 0.0, proration_share) in
    $1.00 * (300.0 * (decimal of dependents_with_disability_at_least_65) * share)

  # Art. 5 y ADR 003 §4.1: el suelo en `$0` cubre además el número de personas negativo, que es un
  # dato fuera de dominio del llamador (ADR 003 §4.4) y no puede restar de la cuota.
  definition dependent_disability_deduction equals
    Money.max of $0, (dependent_disability_amount)
```

```catala
scope CastileLaManchaElderlyDeduction:
  # Art. 13.2: el mismo límite de renta que los arts. 4 y 5 (decisión 3).
  definition income_limit_met equals
    (general_tax_base + savings_tax_base)
    <= (if filing_mode = Individual then $27,000.00 else $36,000.00)

  # Art. 6.1 y 6.3: el contribuyente mayor de 75 años —75 cumplidos o más, ADR 002 y ADR 003 §1.3—
  # tiene derecho salvo que resida «durante más de treinta días naturales del período impositivo» en
  # un Centro Residencial de Mayores de la Junta o en plazas concertadas o subvencionadas por esta,
  # exclusión que no opera si la estancia es una convalecencia acreditada por el SESCAM (decisión 7):
  # «más de treinta» son más de 30 días y el día 30 conserva el derecho (ADR 003 §1.1).
  definition taxpayer_over_75_requirement_met equals
    taxpayer_age >= 75
    and (taxpayer_days_in_residential_care_home <= 30
         or taxpayer_temporary_stay_for_convalescence)

  # Art. 6.1, regla general: sin 75 años cumplidos o con la residencia del art. 6.3, no hay deducción.
  label no_right_to_over_75_deduction_art_6_1
  definition elderly_amount equals $0.00

  # Art. 6.1: «los contribuyentes mayores de 75 años podrán deducirse … la cantidad de 150 euros». Es
  # una cuantía fija y el art. 13.4, párrafo segundo, no la enumera: no lleva prorrateo (decisión 4).
  label over_75_amount_art_6_1
  exception no_right_to_over_75_deduction_art_6_1
  definition elderly_amount
  under condition income_limit_met and taxpayer_over_75_requirement_met
  consequence equals $150.00

  # Art. 6.2, regla general: sin ascendientes mayores de 75 años que causen derecho al mínimo del
  # art. 59 LIRPF, no hay deducción por cuidado.
  label no_right_to_elderly_care_deduction_art_6_2
  definition care_amount equals $0.00

  # Art. 6.2: «150 euros por el cuidado de cada ascendiente mayor de 75 años». El número de
  # ascendientes llega ya depurado por el llamador, incluida la exclusión del art. 6.3 sobre la
  # residencia de cada ascendiente (decisión 8). El art. 13.4, párrafo segundo, sí enumera el art.
  # 6.2, de modo que la proporción del prorrateo del mínimo por ascendientes reduce el importe. El
  # producto de los tres factores se arrastra en `decimal` y se convierte a `money` una sola vez
  # (ADR 003 §3.d.1) y la proporción se acota en `[0, 1]` (decisión 4).
  label elderly_care_amount_art_6_2
  exception no_right_to_elderly_care_deduction_art_6_2
  definition care_amount
  under condition income_limit_met and ascendants_over_75_generating_deduction > 0
  consequence equals
    let share equals
      (if proration_share > 1.0 then 1.0 else Decimal.max of 0.0, proration_share) in
    $1.00 * (150.0 * (decimal of ascendants_over_75_generating_deduction) * share)

  # Art. 6.1 y 6.2 con el suelo del ADR 003 §4.1: ninguna de las dos deducciones de este apartado
  # puede resultar negativa, y el suelo cubre también un número de ascendientes negativo.
  definition taxpayer_over_75_deduction equals
    Money.max of $0, (elderly_amount)

  definition elderly_care_deduction equals
    Money.max of $0, (care_amount)
```
