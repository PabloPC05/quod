# ADR-024: Dudas del Oracle de la Oleada 5B (ISD, donaciones) — la cláusula residual del art. 3.1.b), la aceptación del art. 618 CC y el alcance del art. 3.2

- **Fecha:** 2026-12-12
- **Estado:** Aceptado (Planner de la Oleada 5B; cierra las cinco dudas que el Oracle de `W5-ISD-01` escaló con
  `needs_adr` —una de severidad alta— y recongela la `catala-metadata` de ese ticket)
- **Ámbito:** Ley 29/1987, del Impuesto sobre Sucesiones y Donaciones, art. 3.1.a), 3.1.b), 3.1.c) y 3.2;
  Código Civil, arts. 618, 619, 621, 622 y 623; Ley 35/2006 (LIRPF), arts. 6.4, 33.1, 33.3.b) y 33.3.c),
  34.1.a) y 36, párrafo primero
- **Fuentes** (fijadas en `sources/MANIFEST.json`, las mismas del ADR 012; todas las citas de este ADR están
  comprobadas contra esos ficheros y se dan por línea, `:NNNN`):
  - Ley 29/1987 (`ISD_29_1987`): `sources/isd_29_1987/2026/BOE-A-1987-28141.md`, commit
    `ecc4d995586c21893790b4a1b83594d88cdb9b58`, SHA-256
    `a25403afc576154f946eab21aafb8e82fd8030db477348a05034fa3ef370c2af`.
  - Código Civil (`CODIGO_CIVIL`): `sources/aux/2026/BOE-A-1889-4763.md`, commit
    `c95157bae0d7f24a9b5ade37aa6682854793658a`, SHA-256
    `f205e308bd139aa770e5b3c40df2fe806f15af825e41650fbe2434c68987a660`.
  - Ley 35/2006, del IRPF (`LIRPF_35_2006`): `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, commit
    `688dc2066620c95c604b1d2673bcc8e1b8c5386b`, SHA-256
    `37c43499c50d45cb82a18330281d91de82840cc4073a2faac854fadf1db07347`.
  - `docs/ADR/012-dudas-planner-isd-donaciones.md` (congelación de los once módulos y lecturas transversales de
    la oleada), `docs/ADR/003-convenciones-de-modelado.md` (§3 y §4) y `docs/glossary_proposals/W5-ISD.md`.
  - `docs/wave5_backlog/isd_donaciones.json`: el fragmento congelado, antes y después de este ADR.
  - Informe del Oracle de `W5-ISD-01` (rama `wave-2c/W5-ISD-01/oracle`,
    `docs/ticket_reports/W5-ISD-01__oracle.json`) y cierre JSON del Coder del mismo ticket, leídos ambos sin
    abrir el código del Coder de su rama, como exige `AGENTS.md` §5.2.

## Contexto y ambigüedad detectada

El Planner congeló `Isd_transfer_and_taxable_event` (`W5-ISD-01`) en el ADR 012 con una enumeración de cinco
naturalezas y siete booleanos «del llamador», pero la congelación fijó **qué hechos existen y qué sale por cada
`scope`**: no fijó, rama a rama, **qué constructor publica `transfer_nature`** en las entregas gratuitas que no
llegan a ser donación de los arts. 618 y 619 CC ni en las combinaciones que la tabla del ADR 012 §1 no enumera.
El Oracle, que calcula sus casos a mano desde el BOE y no ve el código del Coder, ha cerrado su fichero con
cinco dudas abiertas —las cinco con `needs_adr`, la primera de severidad alta— y con la advertencia de que las
26 divergencias de su reintento no son atribuibles con su material: 25 de ellas las achaca a su propio cálculo
(la aserción de §1.2, ya corregida) y no a la especificación.

La duda que importa es estructural y no de un caso: **el art. 3.1.b) no grava solo la donación**. Su texto
enumera dos supuestos y el segundo no tiene constructor en la enumeración congelada, de modo que el `scope` no
puede ser total. Las otras cuatro son la misma cuestión vista desde los arts. 619 y 623 CC y desde el art. 3.2,
más una prelación que ningún texto resuelve:

1. **(alta)** Una entrega gratuita «inter vivos» a la que le falta la liberalidad o la aceptación no es la
   donación del art. 618 CC, pero el art. 3.1.b) la grava igualmente y el enumerado no tiene constructor para
   ella: sin ADR el módulo no puede publicar `transfer_nature` y el `scope` deja de ser total, que es el defecto
   que el ADR 012 §1, precisión 3, quiso evitar para la herencia.
2. **(media)** El art. 619 CC, segunda parte, considera donación la que impone al donatario «un gravamen
   inferior al valor de lo donado»; la congelación solo fijó que «la naturaleza es lucrativa» y las dos
   naturalezas lucrativas del enumerado son `LucrativeInterVivos` y `RemuneratoryInterVivos`.
3. **(baja)** Con méritos o servicios que **sí** son deuda exigible **y** contraprestación onerosa a la vez, las
   dos ramas no lucrativas son aplicables y ni el texto ni el ADR 012 fijan cuál prevalece.
4. **(media)** El art. 3.2 somete al Impuesto sobre Sociedades solo «los incrementos de patrimonio a que se
   refiere el número anterior»: la duda es si una entrega **no** sujeta al ISD percibida por una persona
   jurídica debe publicarse como no sujeta al IS por este `scope` o como sujeta por su propia naturaleza de renta.
5. **(media)** `donee_acceptance_proven` se cita en la spec solo para el art. 618 CC, pero el art. 619 no exime
   de aceptación a la donación remuneratoria ni a la modal, y el Oracle ha dejado tres escenarios con la
   aceptación a `false` y la donación remuneratoria probada.

## Decisiones

### 1. El art. 3.1.b) tiene cláusula residual y el enumerado gana un constructor: `OtherGratuitousInterVivos` (duda 1, severidad alta)

**Texto fijado, byte a byte.**

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:126` — «b) La adquisición de bienes y derechos por donación o
> cualquier otro negocio jurídico a título gratuito, «intervivos».»

> `sources/aux/2026/BOE-A-1889-4763.md:6538` — «La donación es un acto de liberalidad por el cual una persona
> dispone gratuitamente de una cosa en favor de otra, que la acepta.»

**Decisión.** Se añade la variante `-- OtherGratuitousInterVivos` a `declaration enumeration IsdTransferNature`.
Cubre el segundo supuesto del precepto —«cualquier otro negocio jurídico a título gratuito, «intervivos»»—, es
decir, la entrega que es **gratuita** (no hay contraprestación onerosa, ni deuda exigible, ni título sucesorio)
y que **no llega a ser donación** de los arts. 618 o 619 CC porque el llamador no acredita la liberalidad o la
aceptación. Nombre: el del precepto, con la forma de las otras dos variantes «inter vivos»
(`LucrativeInterVivos`, `RemuneratoryInterVivos`).

Consecuencias, idénticas a las de las dos naturalezas lucrativas y por las mismas razones:

| Salida | Valor | Precepto |
| :--- | :--- | :--- |
| `subject_to_inheritance_and_gift_tax` | `true` | ISD 3.1.b) (`:126`): la gratuidad basta, la donación no es el único supuesto |
| `donee_income_subject_to_personal_income_tax` | `false` | LIRPF 6.4 (`:294`): la renta está sujeta al ISD |
| `donor_capital_gain_subject_to_personal_income_tax` | `true`, salvo `assets_covered_by_article_20_6` | LIRPF 33.1 (`:1404`), 34.1.a) (`:1498`) y 36 (`:1522`): es una transmisión **lucrativa**, aunque no sea donación |

**Por qué no es ninguna de las cinco variantes existentes.** `LucrativeInterVivos` y `RemuneratoryInterVivos`
afirman una donación de los arts. 618 o 619 CC que el llamador no acredita; `PayableServicePayment` y
`OnerousTransmission` afirman una contraprestación, que aquí no existe; `SuccessionOrLifeInsurance` afirma un
título de los arts. 3.1.a) o 3.1.c). Publicar cualquiera de ellas afirmaría un hecho que el texto no sostiene en
esa rama.

**Por qué no se deja el `scope` parcial.** Una enumeración sin constructor para un supuesto que el precepto
grava obliga al Coder a devolver una naturaleza falsa o a no devolver ninguna, y la segunda opción no existe:
`transfer_nature` es un `output` sin dominio restringido. La precisión 3 del ADR 012 §1 —«`SuccessionOrLifeInsurance`
se declara aunque no se modele […] sin esa rama el *scope* devolvería «donación» por omisión ante una herencia»—
se aplica literalmente aquí: sin esta rama, toda entrega gratuita no calificada se publicaría como donación.

**Alternativa descartada.** Reutilizar `LucrativeInterVivos` para las entregas gratuitas no calificadas
(«lucrativo» en el sentido amplio del art. 33 LIRPF). Se descarta porque colapsa en un solo constructor la
donación de los arts. 618 y 619 CC y lo que precisamente **no** es donación, que es la distinción que la
enumeración existe para publicar.

### 2. La donación del art. 619 CC, segunda parte, es `LucrativeInterVivos` (duda 2, severidad media)

**Texto fijado, byte a byte.**

> `sources/aux/2026/BOE-A-1889-4763.md:6542` — «Es también donación la que se hace a una persona por sus méritos
> o por los servicios prestados al donante, siempre que no constituyan deudas exigibles, o aquella en que se
> impone al donatario un gravamen inferior al valor de lo donado.»

**Decisión.** Las dos ramas del art. 619 son donaciones, pero **no son la misma figura**:

1. **Méritos o servicios** con deuda **no** exigible → `RemuneratoryInterVivos`. La naturaleza toma el nombre de
   la causa: el mérito o el servicio.
2. **Gravamen inferior al valor** de lo donado → `LucrativeInterVivos`, no `RemuneratoryInterVivos`: el texto no
   menciona mérito ni servicio alguno, y el ADR 012 §1, precisión 2, ya fijó que «la naturaleza es lucrativa y el
   gravamen minora la base por los arts. 9.1.b) y 16». Publicarla como remuneratoria afirmaría una causa de
   servicios que el llamador no ha alegado.

Leída con §1 y §3, la rama depende de si la donación existe: con la aceptación acreditada (art. 623 CC) la
donación modal publica `LucrativeInterVivos`; **sin** aceptación acreditada no hay donación y la entrega gratuita
cae en la cláusula residual del art. 3.1.b), es decir en `OtherGratuitousInterVivos`. Las tres
consecuencias tributarias son las mismas en los dos casos, así que el escenario `article_619_charge_below_value_alone`
del Oracle conserva sus tres aserciones y solo cambia la naturaleza que debe esperar.

### 3. La entrega gratuita exige aceptación también en las dos ramas del art. 619 CC (duda 5, severidad media)

**Texto fijado, byte a byte.**

> `sources/aux/2026/BOE-A-1889-4763.md:6558` — «La donación se perfecciona desde que el donante conoce la
> aceptación del donatario.»

> `sources/aux/2026/BOE-A-1889-4763.md:6554` — «Las donaciones con causa onerosa se regirán por las reglas de
> los contratos y las remuneratorias por las disposiciones del presente título en la parte que excedan del valor
> del gravamen impuesto.»

> `sources/aux/2026/BOE-A-1889-4763.md:6550` — «Las donaciones que hayan de producir sus efectos entre vivos se
> regirán por las disposiciones generales de los contratos y obligaciones en todo lo que no se halle determinado
> en este título.»

**Decisión.** `donee_acceptance_proven` se lee en **toda** rama de donación, no solo en la del art. 618 CC:

1. El art. 619 empieza diciendo «Es **también** donación»: lo que añade es la causa, no una figura distinta.
2. El art. 623 no distingue clases: la donación —cualquiera— se perfecciona con la aceptación, y el art. 622
   somete las remuneratorias a «las disposiciones del presente título», del que forman parte los arts. 618 y 623.
3. La consecuencia de que falte la aceptación no es la no sujeción, sino la cláusula residual del art. 3.1.b)
   (§1): la entrega sigue siendo gratuita y sigue gravada, con el constructor `OtherGratuitousInterVivos`.

**Duda que esto no reabre.** La aceptación es un elemento civil, no una prueba de la gratuidad, y por eso el
`scope` no la usa para negar el hecho imponible: se modela con la entrada **positiva** `donee_acceptance_proven`,
que ya existía, y el comentario de la metadata se extiende para que el Coder no la lea como exclusiva del
art. 618. No se añade ninguna condición negativa artificial (`AGENTS.md` §1.2).

**Alcance del cambio en el Oracle.** Los tres escenarios que el Oracle cita (§2.1, §2.2 y §5.2) conservan sus
tres consecuencias tributarias y cambian la naturaleza esperada: con la aceptación a `false` la entrega no es la
donación remuneratoria sino la de la cláusula residual. El Oracle debe **añadir** el mismo supuesto con
`donee_acceptance_proven = true` para cubrir `RemuneratoryInterVivos`, y el caso de la donación modal de §2 con
aceptación para cubrir `LucrativeInterVivos`.

### 4. Prelación: la deuda exigible del art. 619 CC manda sobre la contraprestación onerosa (duda 3, severidad baja)

**Texto fijado, byte a byte.** Los mismos dos preceptos de §1 y §2 (`:126` y `:6542`), y la condición que el
art. 619 impone a la donación remuneratoria: «siempre que no constituyan deudas exigibles».

**Decisión.** Cuando el llamador afirma a la vez `merit_or_service_rendered_to_donor`,
`service_constitutes_payable_debt` y `onerous_consideration_paid`, `transfer_nature` es
**`PayableServicePayment`** y no `OnerousTransmission`, por dos razones que apuntan en el mismo sentido:

1. **Especialidad.** El art. 619 CC nombra el supuesto concreto —servicios prestados **al donante** que
   constituyen deuda exigible— y lo excluye expresamente de la donación; `OnerousTransmission` es la figura
   general de la transmisión con contraprestación, que el art. 3.1.b) deja fuera por no ser «a título gratuito».
   El hecho específico describe la realidad con más precisión que el genérico.
2. **Alcanzabilidad.** Pagar una deuda exigible **es** entregar una contraprestación onerosa: si la
   contraprestación prevaleciera, `PayableServicePayment` solo se alcanzaría en la combinación inhabitual en que
   el llamador afirmase la deuda exigible y negase la contraprestación, y la entrada
   `service_constitutes_payable_debt` del art. 619 quedaría prácticamente muerta.

**No hay conflicto que ocultar.** Las dos naturalezas no lucrativas producen las mismas tres consecuencias (no
sujetas al ISD, renta del perceptor sujeta al IRPF, el donante sin ganancia), de modo que la prelación es
editorial: fija qué se publica, no cuánto se paga. El escenario que el Oracle evitó se puede cubrir sin riesgo.

**Nota para el Coder.** El cierre del Coder de `W5-ISD-01` declara una cadena que coloca la contraprestación
onerosa **antes** de la deuda exigible; esta decisión la invierte y la implementación de su rama debe seguir el
orden de §6.

### 5. El art. 3.2 declara el Impuesto sobre Sociedades solo para los incrementos sujetos al ISD (duda 4, severidad media)

**Texto fijado, byte a byte.**

> `sources/isd_29_1987/2026/BOE-A-1987-28141.md:130` — «2. Los incrementos de patrimonio a que se refiere el
> número anterior, obtenidos por personas jurídicas, no están sujetos a este impuesto y se someterán al
> Impuesto sobre Sociedades.»

**Decisión.** Se adopta la lectura literal del precepto, que es la del Oracle: la remisión del art. 3.2 alcanza
solo a «los incrementos de patrimonio **a que se refiere el número anterior**», es decir a los que estarían
sujetos al ISD por el art. 3.1. Por tanto:

1. `subject_to_inheritance_and_gift_tax = true` para `LucrativeInterVivos`, `RemuneratoryInterVivos`,
   `OtherGratuitousInterVivos` y `SuccessionOrLifeInsurance`, y **`false`** cuando `recipient_is_legal_person`
   es `true` (el art. 3.2 los saca del impuesto).
2. `subject_to_corporate_income_tax = true` solo en esas cuatro naturalezas **con** `recipient_is_legal_person`.
   En `PayableServicePayment` y `OnerousTransmission` es `false` **aunque** el perceptor sea persona jurídica: la
   entrega no es un incremento del número anterior y su tributación societaria, si la hay, no la declara este
   `scope`.

**Por qué no se publica la sujeción societaria de toda renta.** El *scope* modela el hecho imponible del ISD y la
exclusión del art. 3.2; la sujeción al Impuesto sobre Sociedades de una renta que no nace del art. 3.1 se rige
por la Ley 27/2014, que no está fijada en `sources/` para esta oleada y no se reproduce ni se parafrasea
(`ADR 003` §4.2). Declararla aquí sería inventar un hecho imponible en el módulo equivocado.

**Lo que se ve en el resultado.** Ni el ISD ni el IS coexisten nunca para el mismo incremento: el segundo inciso
del art. 3.2 es una exclusión con destino, no una acumulación, y así queda en la tabla de §6.

### 6. La calificación es una función total: orden de exclusión y tabla de consecuencias

El orden es el del texto y resuelve todas las combinaciones de los siete booleanos de entrada. Se evalúa de
arriba abajo y la primera fila que se cumple es la que publica `transfer_nature`:

| # | Condición (hechos del llamador) | `transfer_nature` | Precepto |
| :-: | :--- | :--- | :--- |
| 1 | `title_is_succession_or_life_insurance` | `SuccessionOrLifeInsurance` | ISD 3.1.a) y 3.1.c) (`:124`, `:128`); ADR 012 §1, precisión 3 |
| 2 | `merit_or_service_rendered_to_donor` **y** `service_constitutes_payable_debt` | `PayableServicePayment` | CC 619, primera parte (`:6542`); §4 |
| 3 | `onerous_consideration_paid` | `OnerousTransmission` | ISD 3.1.b), «a título gratuito» (`:126`) |
| 4 | `merit_or_service_rendered_to_donor` **y** **no** `service_constitutes_payable_debt` **y** `donee_acceptance_proven` | `RemuneratoryInterVivos` | CC 619, primera parte (`:6542`), y CC 623 (`:6558`); §2 y §3 |
| 5 | (`liberality_proven` **o** `donee_bears_charge_below_value`) **y** `donee_acceptance_proven` | `LucrativeInterVivos` | CC 618 (`:6538`) y CC 619, segunda parte (`:6542`), con CC 623; §2 y §3 |
| 6 | cualquier otra combinación | `OtherGratuitousInterVivos` | ISD 3.1.b), cláusula residual (`:126`); §1 |

La única condición negativa de la tabla es la del art. 619 CC, «siempre que no constituyan deudas exigibles», y
se aplica sobre la entrada positiva `service_constitutes_payable_debt`, como ya fijó el ADR 012 §1, precisión 1:
no es una negación artificial para silenciar un `Conflict` (`AGENTS.md` §1.2). Las filas 4 y 5 no se solapan en
la práctica —una donación no se hace a la vez por méritos y por liberalidad— y, si el llamador afirmase las dos
cosas, prevalece la 4 por especialidad, coherentemente con §4.

Consecuencias de cada naturaleza. `w` es `assets_covered_by_article_20_6`:

| `transfer_nature` | ISD | Renta del perceptor en el IRPF | Ganancia del donante en el IRPF | Impuesto sobre Sociedades |
| :--- | :--- | :--- | :--- | :--- |
| `LucrativeInterVivos` | sí | no (LIRPF 6.4) | sí, salvo `w` (LIRPF 33.1, 34.1.a, 36 y 33.3.c) | sí, si el perceptor es persona jurídica |
| `RemuneratoryInterVivos` | sí | no (LIRPF 6.4) | sí, salvo `w` | sí, si el perceptor es persona jurídica |
| `OtherGratuitousInterVivos` | sí | no (LIRPF 6.4) | sí, salvo `w` | sí, si el perceptor es persona jurídica |
| `PayableServicePayment` | no | sí (no hay exclusión del art. 6.4) | no (es rendimiento, no alteración lucrativa) | no (art. 3.2, segundo inciso) |
| `OnerousTransmission` | no | sí | no | no (art. 3.2, segundo inciso) |
| `SuccessionOrLifeInsurance` | sí | no (LIRPF 6.4) | no, por el art. 33.3.b) LIRPF (`:1430`) | sí, si el perceptor es persona jurídica |

## Impacto en los módulos dependientes

`IsdTransferNature` es un tipo de un solo ticket y esta es la comprobación que respalda el cambio aditivo:

1. **Dentro de `src/`**, `IsdTransferNature` y `transfer_nature` solo aparecen en
   `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md` (esqueleto con la metadata congelada): `grep -rn
   'IsdTransferNature\|transfer_nature' src/` no devuelve ninguna otra coincidencia. Los cuatro módulos ISD ya
   escritos (`Isd_donation_taxpayer`, `Isd_donation_taxable_base` —fusionado en `main`—, `Isd_donation_reductions`,
   `Isd_state_tariff_and_tax`) no lo consumen ni lo declaran.
2. **Dentro de los fragmentos**, solo lo cita `W5-ISD-01` en `docs/wave5_backlog/isd_donaciones.json`.
   `docs/wave5_backlog/isd_donaciones_madrid.json` (ADR 021) y la capa gallega (`W5-ISD-GA-01` a `W5-ISD-GA-06`)
   no lo mencionan: consumen bases, reducciones y escalas, no la calificación de la entrega.
3. **Unión de la spec.** El constructor nuevo entra en `planner_freeze.catala_metadata` y cambia su SHA-256, como
   en el ADR 022; ningún otro ticket del fragmento cambia su metadata ni su huella.
4. **Lo que sí hay que rehacer, y no es `src/`.** La implementación de la rama `wave-2c/W5-ISD-01/coder` (sin
   fusionar) debe añadir la rama del constructor nuevo a su coincidencia sobre la enumeración y reordenar la
   prelación de §4; el fichero del Oracle debe revisar las naturalezas esperadas de §3 y añadir los dos casos que
   faltan. Son las dos entregas que este ADR desbloquea.
5. **`docs/glossary_proposals/W5-ISD.md`** gana la variante en su fila de `IsdTransferNature`, el precepto de la
   aceptación (CC 618, 622 y 623) en la suya y la huella del `planner_freeze` recongelado, para que el glosario
   propuesto no describa una enumeración de cinco valores.

## Consecuencias

1. **Recongelación de un solo ticket.** `docs/wave5_backlog/isd_donaciones.json` actualiza la `catala_metadata` de
   `W5-ISD-01` con su `catala_metadata_sha256`, la unión de los once módulos en `planner_freeze.catala_metadata`
   y su SHA-256, que pasa de `28129507c1ea800a2f723a81540e952af81599702e810d493b31fc513b07d147` a
   `97dba0f7963e978285513dcc421084ed964e98ad4b3a570e542169cd7a58e89b`; la huella propia del ticket pasa
   de `b8f08396…` a `a7bea0816b0b6229015d8ab67e91d73f90755755f853211b310b121517dee387`; `frozen_at` sigue en `2026-12-12`
   porque la recongelación es del mismo día que el ADR 012. Los otros diez tickets no cambian.
2. **Qué cambia en la interfaz de `W5-ISD-01`:**

   | Elemento | Cambio |
   | :--- | :--- |
   | `IsdTransferNature` | Se añade la variante `OtherGratuitousInterVivos`, con el comentario que la sitúa en la cláusula residual del art. 3.1.b) |
   | `donee_acceptance_proven` | Sin cambio de firma: comentario nuevo que la declara requisito de las tres ramas de donación (CC 623 y 622) |
   | `donor_capital_gain_subject_to_personal_income_tax` | Sin cambio de firma: comentario nuevo que extiende la ganancia a la entrega gratuita no donativa |
   | `subject_to_corporate_income_tax` | Sin cambio de firma: comentario nuevo con el alcance literal del art. 3.2 |
   | `produces` y `consumes` | Sin cambios: ninguna entrada ni salida nueva; la firma del contrato con `W5-ISD-02` a `W5-ISD-05` y con la capa gallega no se mueve |

3. **La metadata nueva tipa.** El bloque completo se ha pasado por `catala typecheck` (Catala 1.3.2) desde la
   raíz del repo, como fichero temporal fuera de él (`> Module Isd_scratch`) y dentro de una valla
   ```` ```catala-metadata ````: la valla no es un adorno, porque fuera de ella el lector *literate* trata el
   texto como prosa y el `typecheck` termina en verde sin leer una sola declaración (ADR 022 §3). Las únicas
   advertencias son las esperables en un bloque sin cuerpo (`output` declarado y no definido, entradas sin uso).
4. **`src/` no se toca desde el Planner.** El esqueleto `src/isd/2026/isd_transfer_and_taxable_event.catala_en.md`
   conserva la metadata anterior en su valla hasta que el Coder pegue la nueva; `scripts/check_repo.py` no compara
   ese fichero con el fragmento (por eso el ADR 022 tampoco lo tocó) y `docs/SYMBOLS_INDEX.md` se regenera desde
   `src/`, de modo que sigue citando las cinco variantes hasta que exista el módulo. La huella nueva es la que
   viaja en el prompt del Coder y del Oracle del ticket.
5. **Los cierres del Planner.** `docs/ticket_reports/W5-ISD-01__planner.json` añade las cinco decisiones con su
   apartado y el `checks_run` de la recongelación; en `docs/wave5_backlog/isd_donaciones.json` se registran como
   `D-8` a `D-12`, resueltas, y las notas del ticket describen la cadena de §6.
6. **`sources/` no se toca:** ninguna redacción nueva, ninguna instantánea histórica y `MANIFEST.json` sin
   cambios.
7. **Riesgo asumido.** §2, §3 y §4 son interpretaciones, no texto literal, y son las que un contribuyente
   discutiría: que la donación remuneratoria y la modal exijan aceptación se apoya en los arts. 622 y 623 CC, y la
   prelación de §4 es la única de las dos lecturas posibles que mantiene alcanzable el art. 619. Si una consulta
   vinculante de la DGT fija otro criterio sobre la donación modal o sobre la aceptación en la remuneratoria, se
   enmienda este ADR y se recongela el mismo ticket. §1 y §5 son lectura directa del precepto.
