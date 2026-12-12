# ADR-019: Decisiones del Planner de la Oleada 6A (LGT, sanciones y calificación)

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 6A; `W6-SAN-01` a `W6-SAN-07`)
- **Ámbito:** LGT 58/2003 arts. 13, 15, 16, 183, 184, 187, 188, 191 a 195 y 206 bis, congelados en
  `docs/wave6_backlog/lgt_sanciones.json`
- **Fuentes** (fijada en `sources/MANIFEST.json` con `scripts/fetch_norm.sh`):
  - Ley 58/2003, de 17 de diciembre, General Tributaria (`LGT_58_2003`):
    `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`, `BOE-A-2003-23186`, commit
    `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`, SHA-256
    `c88cd022a6c1670e65682172918f0916fa5a6c3d2292a722367ed4e21cdeebb3`, 867.565 bytes,
    `source_effective_date` 2027-01-01. Todas las citas de este ADR se han comprobado contra ese
    fichero.
  - `docs/ADR/003-convenciones-de-modelado.md`: desigualdades (§1), `money` frente a `decimal` (§3) y
    convenciones de llamador (§4).
  - `docs/ADR/013-reorientacion-estatal-iva-cotizaciones-lgt-lsc.md`: el encargo de la oleada y su §4
    (Planners primero).
  - `docs/ADR/011-dudas-planner-sociedades.md` y `docs/ADR/012-dudas-planner-isd-donaciones.md`: forma
    del ADR y patrón del *scope* de clasificación con hechos no calculables.
- **Origen:** dudas del Planner al leer el texto fijado, resueltas antes de congelar la
  `catala-metadata` (huella `fd7982fb48664a171794606f1fcb07391f3895b321ee124fb32615790733f8e8`).
  Los cierres `docs/ticket_reports/W6-SAN-*-__planner.json` citan estos apartados en `decisions` y no
  dejan ninguna duda con `needs_adr: true` ni de severidad `alta`.

## Contexto

La LGT es la norma que fija el coste de equivocarse: qué es una infracción, cómo se califica, cuánto
se paga de multa, qué reducciones caben y qué ocurre cuando la operación se ha montado para no pagar.
La Oleada 6A cubre dos de sus títulos desde dos Planners distintos. Este ADR congela la parte de
**calificación y sanciones**; los intereses de demora, los recargos de los arts. 27 y 28 y la
prescripción son del Planner de deuda (`docs/wave6_backlog/lgt_deuda.json`, tickets `W6-LGT-*`), que
corre en paralelo y con el que este fragmento solo se toca por las remisiones que el §8 enumera.

Tres rasgos del texto fijado condicionan el modelado:

1. **Casi todo es clasificación, no aritmética.** Los arts. 191 a 195 no calculan una cuota: eligen
   entre leve, grave y muy grave y fijan un porcentaje sobre una base. Las magnitudes que deciden esa
   elección —la ocultación, los medios fraudulentos, el perjuicio económico— son cocientes con
   umbrales del 10, del 20, del 50 y del 75 por ciento.
2. **Los hechos que deciden son pruebas, no operaciones.** Que un acto sea «notoriamente artificioso»,
   que exista simulación, que la Administración no pueda conocer el importe de las operaciones o que
   haya un criterio administrativo publicado antes del plazo son acreditaciones. Ninguna se deduce de
   un importe.
3. **La instrucción de la oleada no coincidía con el texto fijado en un punto que cambia un importe.**
   Las reducciones del art. 188 se citaban con la redacción anterior a la Ley 11/2021 (§1).

## Decisiones

### 1. Las reducciones del art. 188 del texto fijado son 65 / 30 / 40, no 50 / 30 / 25

**Ambigüedad.** La instrucción con la que arrancó este Planner pedía modelar «30 % por conformidad,
50 % actas con acuerdo, 25 % por pronto pago». El texto fijado dice otra cosa desde la Ley 11/2021, de
9 de julio, que modificó los apartados 1 y 3 (`sources/…/BOE-A-2003-23186.md:3778`).

**Texto fijado, byte a byte.**

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3752` — «1\. La cuantía de las sanciones pecuniarias impuestas según los artículos 191 a 197 de esta Ley se reducirá en los siguientes porcentajes:»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3754` — «a) Un 65 por ciento en los supuestos de actas con acuerdo previstos en el artículo 155 de esta Ley.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3756` — «b) Un 30 por ciento en los supuestos de conformidad.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3764` — «3\. El importe de la sanción que deba ingresarse por la comisión de cualquier infracción, una vez aplicada, en su caso, la reducción por conformidad a la que se refiere la letra b) del apartado 1 de este artículo, se reducirá en el 40 por ciento si concurren las siguientes circunstancias:»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3772` — «La reducción prevista en este apartado no será aplicable a las sanciones que procedan en los supuestos de actas con acuerdo.»

**Decisión.** Se modela el texto fijado y no la redacción anterior:

| Supuesto | Porcentaje del texto fijado | Redacción anterior a la Ley 11/2021 |
| :--- | ---: | ---: |
| Actas con acuerdo (art. 155) | **65 %** | 50 % |
| Conformidad | **30 %** | 30 % |
| Pronto pago (art. 188.3) | **40 %** | 25 % |

La instrucción se corrige; la norma no se toca (`AGENTS.md` §1.1). El `open_doubt` `D-1` del fragmento
lo deja escrito con severidad `media` y `needs_adr: false`, porque la duda se cierra con este apartado
y no bloquea la implementación.

**Orden de aplicación y aritmética.** El apartado 3 lo dice expresamente: la reducción por pronto pago
se aplica «una vez aplicada, en su caso, la reducción por conformidad a la que se refiere la letra b)
del apartado 1», y no alcanza a las sanciones de las actas con acuerdo (`:3772`). El *scope*
`LgtPenaltyReduction` publica tres piezas: `first_reduction_percentage` (0,65 o 0,30 o nada),
`amount_after_first_reduction` —importe legal que el propio texto nombra, y por tanto `money` legítimo
según el ADR 003 §3.c.2— y `reduced_sanction_amount`, que aplica el 40 por ciento sobre esa cantidad
con **un solo producto** y un solo redondeo (§3.d del mismo ADR).

### 2. Alcance exacto de la oleada: siete módulos y dos tandas

**Decisión.** El fragmento congela siete módulos en `src/lgt/2026/`, con los prefijos `Lgt_penalty_*` y
`Lgt_qualification_*` para no chocar con los del Planner de deuda:

| Ticket | Módulo | Artículos | Tanda |
| :--- | :--- | :--- | :--- |
| `W6-SAN-01` | `Lgt_qualification_abuse_and_simulation` | 13, 15 y 16 | W6-A |
| `W6-SAN-02` | `Lgt_penalty_common_rules` | 184 (y 183) | W6-A |
| `W6-SAN-03` | `Lgt_penalty_failure_to_pay` | 191 | W6-B |
| `W6-SAN-04` | `Lgt_penalty_assessment_and_refunds` | 192 y 193 | W6-B |
| `W6-SAN-05` | `Lgt_penalty_improper_requests_and_offsets` | 194 y 195 | W6-B |
| `W6-SAN-06` | `Lgt_penalty_norm_conflict` | 206 bis | W6-B |
| `W6-SAN-07` | `Lgt_penalty_gradation_and_reductions` | 187 y 188 | W6-B |

La tanda W6-B va después del merge de W6-A porque los cinco módulos importan
`Lgt_penalty_common_rules` con `> Using` para compartir `LgtInfringementClass` (arts. 183.2 y 184.1);
importar un módulo de la propia tanda está prohibido (`docs/CATALA_1X_SPEC.md` §7). El reparto en dos
tandas es el precio de no declarar dos veces la misma enumeración (`AGENTS.md` §1.3), que sería el
defecto inverso y peor.

Queda fuera de la oleada, con la razón escrita en `out_of_scope` del fragmento y en el §10: los arts.
196 a 206 salvo el 206 bis, el procedimiento sancionador (arts. 207 y siguientes), la extinción y la
prescripción de las sanciones (arts. 189 y 190), el delito contra la Hacienda Pública y las sanciones
no pecuniarias del art. 186.

### 3. Arts. 13, 15 y 16: tres scopes de clasificación, y el art. 15.3 no tipifica sanción

**Texto fijado, byte a byte.**

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:392` — «Las obligaciones tributarias se exigirán con arreglo a la naturaleza jurídica del hecho, acto o negocio realizado, cualquiera que sea la forma o denominación que los interesados le hubieran dado, y prescindiendo de los defectos que pudieran afectar a su validez.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:400` — «1\. Se entenderá que existe conflicto en la aplicación de la norma tributaria cuando se evite total o parcialmente la realización del hecho imponible o se minore la base o la deuda tributaria mediante actos o negocios en los que concurran las siguientes circunstancias:»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:402` — «a) Que, individualmente considerados o en su conjunto, sean notoriamente artificiosos o impropios para la consecución del resultado obtenido.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:404` — «b) Que de su utilización no resulten efectos jurídicos o económicos relevantes, distintos del ahorro fiscal y de los efectos que se hubieran obtenido con los actos o negocios usuales o propios.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:406` — «2\. Para que la Administración tributaria pueda declarar el conflicto en la aplicación de la norma tributaria será necesario el previo informe favorable de la Comisión consultiva a que se refiere el artículo 159 de esta ley.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:408` — «3\. En las liquidaciones que se realicen como resultado de lo dispuesto en este artículo se exigirá el tributo aplicando la norma que hubiera correspondido a los actos o negocios usuales o propios o eliminando las ventajas fiscales obtenidas, y se liquidarán intereses de demora.»

**Decisiones.**

1. **Tres scopes y no uno.** El art. 13 recalifica lo que las partes han llamado de otra forma; el
   art. 15 exige el tributo de los actos usuales cuando la operación es artificiosa y sin efectos
   distintos del ahorro; el art. 16 grava lo efectivamente realizado cuando hay simulación. Son tres
   supuestos distintos con tres consecuencias distintas, y el texto no fija la prelación entre el
   conflicto y la simulación. Un scope único que eligiera entre ellos ocultaría un `Conflict` real
   (`AGENTS.md` §1.2): cada uno publica su régimen y el integrador compone.
2. **Una enumeración común del régimen.** `LgtTaxationRegime` tiene cuatro constructores —
   `DeclaredForm`, `LegalNatureRequalification`, `UsualOrProperActs` y `ActuallyPerformedAct`— y los
   tres scopes publican `applicable_taxation_regime` con ella. La consecuencia en la deuda se publica
   aparte, en booleanos, para que el consumidor no tenga que interpretar un constructor.
3. **El art. 15.3 no menciona sanción.** La redacción vigente exige «el tributo aplicando la norma que
   hubiera correspondido a los actos o negocios usuales o propios» y manda liquidar intereses de
   demora; la sanción del conflicto solo aparece en el art. 206 bis, añadido por la Ley 34/2015. La
   salida `penalty_requires_article_206_bis` publica esa lectura: el módulo **no** crea una sanción que
   el texto no tipifica, y el módulo del art. 206 bis (`W6-SAN-06`) es el único que la cuantifica.
   Es el `open_doubt` `D-2`.
4. **El informe del art. 15.2 es requisito de la declaración, no del supuesto.** «Para que la
   Administración tributaria pueda declarar el conflicto … será necesario el previo informe favorable
   de la Comisión consultiva»: entra en la conjunción de `conflict_in_norm_application_declared`, y
   `conflict_requirements_met` se publica como `internal` para que el auditor vea las dos piezas
   separadas. Lo mismo se hace con la igualdad sustancial y la publicidad del criterio administrativo
   en el art. 206 bis.2.
5. **Art. 13 sin entradas artificiales.** `taxation_follows_legal_nature` es `true` y
   `declared_denomination_is_binding` es `false` siempre: son mandatos sin excepción, y declararlos
   como salida constante permite al Oracle fijarlos con un test. La única entrada que decide el
   constructor es `declared_form_differs_from_legal_nature`, que es un hecho.
6. **Art. 16.3 condicionado al acto efectivamente realizado.** Los intereses y la sanción de la
   simulación solo proceden si el acto realmente realizado queda bajo el hecho imponible; sin deuda que
   regularizar no hay ni unos ni otra, y el booleano
   `actually_performed_act_covered_by_taxable_event` es del llamador.

### 4. Los hechos no calculables entran como entradas del llamador, con su cita

**Decisión (ADR 003 §4.2 y §4.4).** Ningún scope de la oleada deduce un hecho que la LGT no define
aritméticamente. Son `input` con su cita:

| Entrada | Precepto y cita literal |
| :--- | :--- |
| `declared_form_differs_from_legal_nature` | art. 13, «cualquiera que sea la forma o denominación que los interesados le hubieran dado» |
| `validity_defects_affecting_the_act` | art. 13, «prescindiendo de los defectos que pudieran afectar a su validez» |
| `acts_notoriously_artificial_or_improper` | art. 15.1.a) |
| `no_relevant_effects_distinct_from_tax_saving` | art. 15.1.b) |
| `advisory_committee_favourable_report` | art. 15.2, informe de la Comisión consultiva del art. 159 |
| `simulation_exists` | art. 16.2, «será declarada por la Administración tributaria en el correspondiente acto de liquidación» |
| `substantially_identical_case_to_administrative_criterion` | art. 206 bis.2 |
| `administration_cannot_know_invoicing_amount` | art. 187.1.c), segunda rama |
| `prior_sanction_within_four_years` y `prior_infringement_same_nature` | art. 187.1.a) |

**Por qué así.** Sustituir una denominación por una naturaleza jurídica, apreciar artificiosidad o
declarar una simulación son calificaciones: no hay cifra de la que se deduzcan. El módulo las recibe,
las usa y documenta el contrato al lado del `scope`; no las supone ni las aproxima con un indicio
inventado, que rompería `AGENTS.md` §1.1.

### 5. Dos cocientes del 10 por ciento que no son la misma magnitud

**Texto fijado, byte a byte.**

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3648` — «2\. A efectos de lo establecido en este título, se entenderá que existe ocultación de datos a la Administración tributaria cuando no se presenten declaraciones o se presenten declaraciones en las que se incluyan hechos u operaciones inexistentes o con importes falsos, o en las que se omitan total o parcialmente operaciones, ingresos, rentas, productos, bienes o cualquier otro dato que incida en la determinación de la deuda tributaria, siempre que la incidencia de la deuda derivada de la ocultación en relación con la base de la sanción sea superior al 10 por ciento.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3718` — «El perjuicio económico se determinará por el porcentaje resultante de la relación existente entre:»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3722` — «2.º La cuantía total que hubiera debido ingresarse en la autoliquidación o por la adecuada declaración del tributo o el importe de la devolución inicialmente obtenida.»

**Decisión.** El 10 por ciento del art. 184.2 y el del art. 187.1.b) miden cosas distintas y ninguno
sustituye al otro:

| Criterio | Numerador | Denominador | Dónde se calcula | Efecto |
| :--- | :--- | :--- | :--- | :--- |
| Ocultación (art. 184.2) | deuda derivada de la ocultación | base de la sanción | `Lgt_penalty_common_rules.LgtOcultation` | decide si hay ocultación y, con ella, la clase de los arts. 191 a 193 |
| Perjuicio económico (art. 187.1.b) | base de la sanción | cuantía total que hubiera debido ingresarse o devolución obtenida | `Lgt_penalty_gradation_and_reductions.LgtPenaltyGradation` | incrementa el mínimo de la multa en 10, 15, 20 o 25 puntos |

Es el `open_doubt` `D-3`. Cada uno se calcula una sola vez, en su scope, con su cita y su denominador;
encadenarlos o reutilizar el cociente de uno en el otro daría un incremento de graduación falso.

**Umbrales.** Se aplica la tabla del ADR 003 §1.1: «superior al 10 por ciento» es `>` y el valor exacto
del umbral no cumple; «inferior o igual al 25 / 50 / 75 por ciento» es `<=`. El perjuicio de exactamente
el 10 por ciento no incrementa la sanción, porque el tramo empieza en «superior al 10 por ciento».

### 6. Art. 184.1: calificación unitaria y base total, salvo el art. 191.6

**Texto fijado, byte a byte.**

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3646` — «Cada infracción tributaria se calificará de forma unitaria como leve, grave o muy grave y, en el caso de multas proporcionales, la sanción que proceda se aplicará sobre la totalidad de la base de la sanción que en cada caso corresponda, salvo en el supuesto del apartado 6 del artículo 191 de esta ley.»

**Decisión.** El precepto impone dos cosas y las dos se publican:

1. `unitary_classification` es `true` siempre: una infracción se califica de forma unitaria, sin partir
   la conducta en tramos con clases distintas.
2. `penalty_applies_over_whole_sanction_base` es `true` salvo en el supuesto del art. 191.6, la única
   excepción que el texto nombra. La excepción entra como hecho positivo del llamador
   (`falls_under_article_191_six`) y se consume de `W6-SAN-03`; **no** se escribe una condición negativa
   en la regla base, que es lo que prohíbe `AGENTS.md` §1.2.

**Por qué la excepción no se modela como negación.** Escribir `under condition not falls_under_…`
ocultaría el único caso en que la regla general no se aplica tras una comparación que el lector no ve.
El scope publica la conjunción con el hecho positivo y la excepción queda a la vista del auditor.


### 7. La escala de los arts. 191 a 195 se escribe con `label` y `exception`, nunca con negaciones

**Texto fijado, byte a byte (art. 191, el modelo de los cuatro preceptos tipificadores).**

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3826` — «2\. La infracción tributaria será leve cuando la base de la sanción sea inferior o igual a 3.000 euros o, siendo superior, no exista ocultación.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3828` — «La infracción no será leve, cualquiera que sea la cuantía de la base de la sanción, en los siguientes supuestos:»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3848` — «La utilización de medios fraudulentos determinará que la infracción sea calificada en todo caso como muy grave.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3852` — «4\. La infracción será muy grave cuando se hubieran utilizado medios fraudulentos.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3858` — «5\. Cuando el obligado tributario hubiera obtenido indebidamente una devolución y como consecuencia de la regularización practicada procediera la imposición de una sanción de las reguladas en este artículo, se entenderá que la cuantía no ingresada es el resultado de adicionar al importe de la devolución obtenida indebidamente la cuantía total que hubiera debido ingresarse en la autoliquidación y que el perjuicio económico es del 100 por ciento.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3862` — «6\. No obstante lo dispuesto en los apartados anteriores, siempre constituirá infracción leve la falta de ingreso en plazo de tributos o pagos a cuenta que hubieran sido incluidos o regularizados por el mismo obligado tributario en una autoliquidación presentada con posterioridad sin cumplir los requisitos establecidos en el apartado 4 del artículo 27 de esta ley para la aplicación de los recargos por declaración extemporánea sin requerimiento previo.»

**Decisión.**

1. **Orden de la escalera.** La clasificación se resuelve de muy grave a leve, que es el orden en que
   el texto construye las excepciones: el medio fraudulento arrastra «en todo caso» a muy grave
   (`:3848`), la ocultación con base superior a 3.000 euros y las tres letras del 191.3 son graves
   (`:3838`), y lo demás es leve (`:3826`). Cada escalón lleva su `label` y el siguiente es `exception`
   del anterior (ADR 003 §4.3).
2. **El art. 191.6 es la última excepción y siempre leve.** «No obstante lo dispuesto en los apartados
   anteriores, siempre constituirá infracción leve …» (`:3862`): se modela como `exception` de la
   escalera entera, con dos hechos del llamador (autoliquidación posterior sin los requisitos del
   art. 27.4 y ausencia de requerimiento previo sobre los mismos conceptos y períodos).
3. **Las tres letras del 191.2 y del 191.3 son supuestos, no negaciones.** «La infracción no será
   leve … en los siguientes supuestos» (`:3828`) se interpreta como una enumeración de hechos que
   excluyen la clase leve; se modelan como condiciones positivas de la clase grave y del escalón
   correspondiente, no como `not` en la regla base.
4. **Los documentos falsos y el medio fraudulento conviven.** La letra a) del 191.2 y del 191.3 dice
   «sin que ello sea constitutivo de medio fraudulento» y el art. 191.3, párrafo segundo, dice que los
   medios fraudulentos determinan «en todo caso» la clase muy grave. La precedencia la resuelve el
   encadenamiento (muy grave primero), no una comparación escondida: si el documento falso supera el
   10 por ciento de la base, el art. 184.3.b) lo convierte en medio fraudulento y la clase sube sola.
5. **Art. 191.5.** Cuando la devolución se ha obtenido indebidamente, la cuantía no ingresada es la
   devolución más la cuantía total que hubiera debido ingresarse, el perjuicio es del 100 por ciento y
   la infracción del art. 193 no se sanciona (`:3860`). Las dos consecuencias se publican
   (`economic_damage_is_one_hundred_percent` y `article_193_penalty_excluded`) porque las consume el
   integrador, y la incompatibilidad se registra además como `I-2` en el fragmento.
6. **Art. 192 y 193 sin las letras de retenciones.** El art. 192 regula las declaraciones necesarias
   para practicar liquidaciones y el 193 la obtención indebida de devoluciones; ninguno contiene las
   letras c) de retenciones del art. 191.2 y 191.3 ni el supuesto del 191.4, párrafo segundo. Se
   modelan con la misma estructura y sin esas ramas, y el módulo no las importa por analogía
   (art. 14).
7. **Los porcentajes de la multa son los del precepto, sin graduar en el módulo.** Los arts. 191 a 193
   publican el mínimo y el máximo de la clase (50 / 50 a 100 / 100 a 150 por ciento); el incremento de
   puntos del art. 187 lo aplica `W6-SAN-07` sobre el mínimo, que es lo que el propio texto manda
   («se graduará incrementando el porcentaje mínimo»).

### 8. Las remisiones que el fragmento no puede cerrar solo: el Planner de deuda y el procedimiento

**Decisión.** Cuatro remisiones de esta oleada apuntan a preceptos que modela otro fragmento o que no
son cálculo. En todos los casos el hecho entra como `input` con su cita, la remisión se documenta en el
módulo y el hueco se declara en `consumes` con `from: null` y `status: "pending"`:

| Remisión | Precepto | Qué se modela aquí |
| :--- | :--- | :--- |
| Art. 191.6 → art. 27.4 | recargo por declaración extemporánea | el booleano `self_regularisation_without_article_27_four_requirements` |
| Art. 188.3.a) → art. 62.2 | plazo de pago en período voluntario | el booleano `prompt_payment_without_appeal` |
| Art. 191.1 → art. 161.1.b) | declaración de concurso y exoneración | nada: se cita y no se modela |
| Art. 192.1 → art. 27 | regularización con recargo | el booleano del llamador que documenta el módulo |

Es el `open_doubt` `D-4` para el art. 27.4. El importe de los intereses de demora de los arts. 15.3 y
16.3 tampoco se calcula aquí: los scopes publican que procede liquidarlos
(`late_payment_interest_liquidated`) y el importe lo pone `W6-LGT-*`.

### 9. Art. 194: la devolución solicitada y no obtenida

**Texto fijado, byte a byte.**

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3936` — «1\. Constituye infracción tributaria solicitar indebidamente devoluciones derivadas de la normativa de cada tributo mediante la omisión de datos relevantes o la inclusión de datos falsos en autoliquidaciones, comunicaciones de datos o solicitudes, sin que las devoluciones se hayan obtenido.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3938` — «La infracción tributaria prevista en este apartado será grave.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3940` — «La base de la sanción será la cantidad indebidamente solicitada.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3942` — «La sanción consistirá en multa pecuniaria proporcional del 15 por ciento.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3944` — «2\. Asimismo, constituye infracción tributaria solicitar indebidamente beneficios o incentivos fiscales mediante la omisión de datos relevantes o la inclusión de datos falsos siempre que, como consecuencia de dicha conducta, no proceda imponer al mismo sujeto sanción por alguna de las infracciones previstas en los artículos 191, 192 ó 195 de esta ley, o en el primer apartado de este artículo.»

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3946` — «La infracción tributaria prevista en este apartado será grave y se sancionará con multa pecuniaria fija de 300 euros.»

**Decisiones.**

1. **El apartado 1 y el apartado 2 son dos scopes.** Tienen bases y sanciones distintas: el 1 sanciona
   con el 15 por ciento de la cantidad indebidamente solicitada y el 2 con una multa fija de 300 euros.
   Un solo scope con una rama interna escondería que las dos multas no comparten base.
2. **«Sin que las devoluciones se hayan obtenido» es un hecho positivo.** El booleano
   `refund_actually_obtained` es del llamador; si la devolución se obtuvo, la infracción es la del
   art. 193 y no la del 194.1, y la base la publica `W6-SAN-04`. Es el `open_doubt` `D-5`: una
   obtención parcial se declara como obtención y el módulo no prorratea entre los dos preceptos, porque
   el texto no lo prevé.
3. **El apartado 2 exige que no proceda otra sanción.** «Siempre que … no proceda imponer al mismo
   sujeto sanción por alguna de las infracciones previstas en los artículos 191, 192 ó 195 … o en el
   primer apartado de este artículo» entra como hecho positivo del llamador
   (`other_penalty_under_articles_191_192_195_or_194_one`) y se registra como `I-3` en el fragmento.
4. **Art. 195: clase única grave y porcentaje por tipo de partida.** La enumeración
   `LgtImproperItemKind` distingue las partidas a compensar o deducir en la base (15 por ciento) de las
   partidas a deducir en la cuota y de los créditos tributarios aparentes (50 por ciento). Vive en el
   módulo del art. 195 y **no** se declara en el del art. 206 bis, que recibe el hecho como booleano,
   para no crear una dependencia entre dos módulos de la misma tanda.
5. **La deducción del art. 195.3 no se resta.** Se publica `later_penalties_deduction_applies` y la
   resta la hace el integrador cuando exista la sanción ulterior; el texto la limita a «la parte
   proporcional correspondiente» de una sanción futura que aún no se ha impuesto.

### 10. El art. 186 queda fuera, con la razón escrita

> `sources/lgt_58_2003/2026/BOE-A-2003-23186.md:3674` — «1\. Cuando la multa pecuniaria impuesta por infracción grave o muy grave sea de importe igual o superior a 30.000 euros y se hubiera utilizado el criterio de graduación de comisión repetida de infracciones tributarias, se podrán imponer, además, las siguientes sanciones accesorias:»

**Decisión.** El art. 186 regula sanciones accesorias no pecuniarias —pérdida de subvenciones y
prohibición de contratar— con umbrales (30.000 y 60.000 euros, y tramos de 60.000, 150.000 y 300.000) y
duraciones (uno a cinco años). Es computable, pero queda fuera de la oleada por dos razones: su
imposición es potestativa («se podrán imponer», y el verbo se repite en los dos apartados) y el encargo
del ADR 013 limita la 6A a la cuantificación de las sanciones y sus reducciones. Se cita en
`out_of_scope` y los umbrales quedan localizados en `sources/…/BOE-A-2003-23186.md:3672-3694` para la
oleada que lo recoja. Es el `open_doubt` `D-6`.

### 11. Redondeo y aritmética

Se aplica el ADR 003 sin excepciones nuevas:

1. **Un solo redondeo por magnitud legal.** Ningún scope encadena dos productos o divisiones sobre
   `money`. La única cadena de dos reducciones del art. 188 se corta publicando el importe intermedio,
   que el texto nombra (§3.c.2).
2. **Los porcentajes son fracciones `decimal` en [0, 1]** y nunca se convierten a `money`
   (§3.e.2): `0.65`, `0.30`, `0.40`, `0.5`, `0.15`, `1.0`, `1.5` y los incrementos de puntos
   (`0.05`, `0.15`, `0.25`).
3. **Las comparaciones con porcentajes se hacen en `decimal`** (§3.a): los umbrales del 10, 20, 25, 50
   y 75 por ciento de los arts. 184.2, 184.3, 191 a 193 y 187.1.
4. **Cociente con denominador cero: `optional` con `Absent`, nunca `0.0`** (§3.e.4). Son cinco
   cocientes: la incidencia de la ocultación, la de la llevanza incorrecta, la de los documentos falsos,
   el perjuicio económico y la incidencia de la facturación. Los dos que se publican como salida
   (`economic_damage_percentage`) llevan el `optional` en el tipo; los internos, también.
5. **Suelo en `$0` solo donde el texto lo sostiene.** La oleada no acota ninguna base ni ninguna multa:
   los arts. 191 a 195 no dicen que la base no pueda ser negativa y una base negativa es un error del
   llamador (§4.1 y §4.4). Los porcentajes de multa, en cambio, se publican como el mínimo y el máximo
   que el texto fija y no como un intervalo construido.
6. **Sin regla de redondeo inventada.** La LGT fijada no contiene ninguna regla de redondeo de multas
   ni de bases: no se modela ninguna, y el importe de la multa lo redondea el consumidor con un único
   producto `money * decimal`.

### 12. Fuentes que faltan: qué entra como hecho del llamador

No están fijadas en `sources/` el Reglamento general del régimen sancionador (RD 2063/2004), el
Reglamento general de las actuaciones y los procedimientos de gestión e inspección tributaria
(RD 1065/2007), el Código Penal ni la Ley 1/2025 de eficiencia del Servicio Público de Justicia. La
instrucción de la oleada ya lo advierte para el primero: sus reglas de graduación de detalle entran
como datos del llamador. Ninguna se reproduce ni se parafrasea; cada una entra como hecho acreditado
con la cita del precepto legal al que desarrolla (`ADR 003` §4.2):

| Hecho del llamador | Norma que no está fijada |
| :--- | :--- |
| cumplimiento de los requisitos del art. 27.4 en la autoliquidación posterior | LGT art. 27.4 (fragmento de deuda) |
| ingreso en el plazo del art. 62.2 y aplazamiento con aval | LGT art. 62.2 (fragmento de deuda) |
| detalle de la llevanza incorrecta de los libros y de sus porcentajes | RD 2063/2004 |
| contenido y publicidad del criterio administrativo del art. 15.2 | RD 1065/2007 y acuerdo de la Comisión consultiva |
| concurrencia de un supuesto penal y remisión del tanto de culpa | Código Penal y art. 180 LGT |

**Deuda de fuentes de la oleada, para el Integrador.** El RD 2063/2004 es el único que puede llegar a
cambiar un importe: desarrolla la llevanza incorrecta de los libros y las infracciones de los arts. 196
a 206. Mientras no esté, el fragmento no depende de él para nada que no sea un hecho del llamador.

## Consecuencias

- **Siete tickets y dos tandas.** `W6-SAN-01` y `W6-SAN-02` en W6-A, archivos disjuntos y sin
  dependencias. `W6-SAN-03` a `W6-SAN-07` en W6-B, después del merge de W6-A, porque los cinco importan
  `Lgt_penalty_common_rules` con `> Using`.
- **Lo que el Coder no puede hacer.** No puede declarar una segunda enumeración de clases de
  infracción ni de partidas improcedentes, no puede redefinir `LgtTaxationRegime`, no puede corregir
  los porcentajes del art. 188 a los de la instrucción, no puede acotar a `$0` una base de la sanción,
  no puede devolver `0.0` donde el cociente no está definido y no puede usar `> Using` de un módulo de
  su misma tanda salvo el de W6-A.
- **Lo que el Oracle debe probar como mínimo.** Las cuatro combinaciones del art. 187.1.b) en 10, 25,
  50 y 75 por ciento y el valor exacto de cada umbral; el 10 por ciento del art. 184.2 con la deuda
  ocultada en el umbral y un céntimo a cada lado; el 50 por ciento del art. 184.3.a) 3.º; los 3.000
  euros del art. 191.2 en 2.999,99 / 3.000,00 / 3.000,01; el 50 por ciento de las retenciones del
  art. 191.3.c) y 191.4; las cuatro combinaciones del art. 188 (nada, 30, 65, 30 + 40) con el importe
  al céntimo; el 20 por ciento de la facturación del art. 187.1.c); los cuatro porcentajes del
  art. 206 bis.4 y la incompatibilidad del 206 bis.5; y las dos ramas del art. 191.6.
- **Dudas abiertas.** Ninguna que impida implementar: las seis registradas en
  `docs/wave6_backlog/lgt_sanciones.json` (`D-1` a `D-6`) están resueltas en este ADR y citadas en los
  cierres `planner` de cada ticket, sin `needs_adr: true` ni severidad `alta`. Las dos que un auditor
  debe volver a mirar son el texto del art. 188 (§1, porque la instrucción citaba el anterior) y la
  frontera entre el conflicto del art. 15 y la simulación del art. 16 (§3, porque el texto no fija
  prelación).
