# ADR-061: El reverso del art. 3.2 del ISD — hecho propio de la no sujeción y desenlace para la clase que el texto no resuelve

- **Fecha:** 2026-12-16
- **Estado:** aceptado para entrega en rama; sujeto a revisión personal antes de fusionar. **No** es la
  firma de auditoría de `W5-ISD-02`: la auditoría independiente de la rama
  `pazos/night-audit-isd02-20261215` (punta `eb1ceb78`; el documento
  `docs/AUDIT_W5_ISD-02_ART3_2_2026-12-15.md` **no** está en esta rama ni en `main`, ver §3.4)
  mantiene el ticket bloqueado y este ADR no se la atribuye (§0).
- **Artículos afectados:** ISD arts. 3.2, 4.1, 4.2, 4.3, 5, 9.1.b) y 25 (Ley 29/1987); Reglamento del
  Impuesto sobre Sucesiones y Donaciones (RD 1629/1991), arts. 1.1, 1.2 y 2; Ley 58/2003 (LGT), art. 35.4.
- **Fuentes:** `sources/isd_29_1987/2026/BOE-A-1987-28141.md` (BOE-A-1987-28141, commit
  `ecc4d995586c21893790b4a1b83594d88cdb9b58`, sha256 `a25403afc576154f946eab21aafb8e82fd8030db477348a05034fa3ef370c2af`),
  `sources/r_isd_1629_1991/2026/BOE-A-1991-27678.md` (BOE-A-1991-27678, commit
  `49ace2fc0ab7db17ab5b021ca6a01091798203b7`, sha256
  `503665749b23cb77adf5316dcf862fa59a46983ab99161bac04b42c3f3c0fcd6`, alta nueva de esta rama) y
  `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186) para el art. 35.4. Las tres están
  fijadas en `sources/MANIFEST.json` y `scripts/fetch_norm.sh --verify` las recompone (42 normas OK).

## 0. Qué resuelve este ADR y qué no

1. **Qué resuelve.** El contrato del sujeto pasivo de la donación (`Isd_donation_taxpayer`, ticket
   `W5-ISD-02`) deduce hoy la no sujeción del art. 3.2 del **reverso** de `recipient_is_physical_person`,
   de modo que publica el desenlace determinado `LegalEntityNotSubjectArticle3Two` para una comunidad de
   bienes o una herencia yacente, que no son personas jurídicas. La auditoría independiente del 16-12
   (`docs/AUDIT_W5_ISD-02_ART3_2_2026-12-15.md`, hallazgo H1 en su §5, veredicto BLOCK; el documento vive
   solo en la rama `pazos/night-audit-isd02-20261215`, punta `eb1ceb78`, y no en esta rama ni en `main`,
   ver §3.4) pide una corrección **de
   contrato**: un hecho propio del art. 3.2 y un desenlace para la clase que no es ni persona física ni
   persona jurídica. Eso es lo que se hace aquí, con el desarrollo del precepto fijado en `sources/` por
   primera vez.
2. **Qué no resuelve.** No cambia el estado de `W5-ISD-02` en `docs/COVERAGE.md` (sigue `pendiente`), no
   toca ningún cierre de rol de `docs/ticket_reports/`, no modifica el documento de auditoría ni su test de
   caracterización, y no declara `validado_aeat`: sigue faltando el contraste con el Manual Práctico o
   Renta WEB Open que exige `AGENTS.md` §3. La firma de `auditado` es de un auditor independiente del
   contrato nuevo y esta rama no la ejerce.
3. **Qué no se discute.** El desbloqueo de la tanda. El número 061 está libre en todas las referencias del
   repositorio (los ADR 055 a 060 los ocupan ramas de LIS, LGT, SS e IS en vuelo; se comprobó sobre todas
   las ramas con `git rev-list --all`).

## 1. El contrato nuevo del reverso del art. 3.2

### 1.1. El supuesto del precepto entra como hecho propio

El texto fijado:

> «2. Los incrementos de patrimonio a que se refiere el número anterior, obtenidos por personas jurídicas,
> no están sujetos a este impuesto y se someterán al Impuesto sobre Sociedades.»
> (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:130`)

y su desarrollo, que hasta esta rama no estaba en `sources/`:

> «1. El Impuesto sobre Sucesiones y Donaciones, de naturaleza directa y subjetiva, grava los incrementos
> de patrimonio obtenidos a título lucrativo por personas físicas en los términos establecidos en la Ley
> 29/1987, de 18 de diciembre, y en este Reglamento.» (art. 1.1 del Reglamento, `:119`)

> «2. La obtención por las personas jurídicas de los incrementos de patrimonio a que se refiere este
> Impuesto no quedará sujeta al mismo y se someterá al Impuesto sobre Sociedades.» (art. 1.2, `:121`)

> «Es incremento de patrimonio sujeto al Impuesto sobre Sucesiones y Donaciones toda incorporación de
> bienes y derechos que se produzca en el patrimonio de una persona física [...]» (art. 2, `:125`)

**Decisión.** `IsdDonationTaxpayer` recibe `recipient_is_legal_person` como hecho propio del art. 3.2
—el mismo nombre y el mismo significado con el que ya lo recibe el adaptador gallego de la cadena
(`ADR 042` §2)— y deja de deducirlo del reverso de `recipient_is_physical_person`. Los dos hechos son
condiciones distintas de dos preceptos distintos: el art. 5.b) pide persona física para que haya
contribuyente y el art. 3.2 nombra a la persona jurídica para excluir el incremento.

**Por qué no basta el reverso.** «No persona física» no es «persona jurídica»: el propio art. 35.4 de la
Ley 58/2003 nombra una tercera clase, las herencias yacentes, comunidades de bienes y demás entidades
«que, carentes de personalidad jurídica, constituyan una unidad económica o un patrimonio separado
susceptible de imposición», y las declara obligadas «en las leyes en que así se establezca». El reverso del
art. 5.b) las barrería hacia la no sujeción del art. 3.2, que es un desenlace que el texto concede solo a
las personas jurídicas.

### 1.2. La clase que el texto no resuelve se publica como tal

**El hueco, con las cuatro piezas fijadas.** (i) El art. 1 de la ley delimita ya el tributo por el lado del
que obtiene el incremento: «grava los incrementos patrimoniales obtenidos a título lucrativo por personas
físicas» (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:108`). (ii) El art. 3.2 excluye los incrementos
«obtenidos por personas jurídicas»; no dice nada de los obtenidos por un ente sin personalidad jurídica.
(iii) El art. 1.1 del Reglamento repite el límite del art. 1 de la ley y el art. 2 exige que la
incorporación se produzca «en el patrimonio de una persona física». (iv) El art. 35.4 LGT declara
obligados a esos entes «en las leyes en que así se establezca», y la Ley 29/1987 no lo establece: su art. 5
solo nombra a las personas físicas como contribuyentes y su art. 3.2 solo a las personas jurídicas como no
sujetas. **El desarrollo no cierra el hueco:** el Reglamento del ISD dedica su art. 3 a otras no sujeciones
—premios, subvenciones, prestaciones de planes de pensiones, seguros de deuda— y su art. 16.1 repite el
sujeto pasivo del art. 5 sin añadir la clase que falta; ninguna de sus disposiciones resuelve el
supuesto. Se comprobó sobre el texto fijado completo, no sobre un resumen.

**Decisión.** `IsdDonationTaxpayerKind` gana `AcquirerNatureIndeterminate`, que es la regla básica del
*scope* —no una condición negativa puesta para silenciar un `Conflict` (`AGENTS.md` §1.2)—, y el contrato
no publica ningún desenlace determinado para esa clase. Alternativas descartadas:

1. **Dejar `LegalEntityNotSubjectArticle3Two` y documentarlo como límite** — es exactamente lo que la
   auditoría no acepta: el consumidor que lee el valor no ve la nota al pie (`ADR 042` §1.3 ya lo había
   intentado).
2. **Tratar a esos entes como personas jurídicas** — afirmaría una personalidad que el derecho no les
   reconoce y una no sujeción que el art. 3.2 no les concede.
3. **Publicar `Absent` en `taxpayer_kind`** — la enumeración es una clasificación cerrada y un `optional`
   sobre ella trasladaría al consumidor la duda de si el hueco está en el perceptor o en la calificación de
   la entrega, que es otro contrato (`W5-ISD-01`).
4. **Un tercer booleano `acquirer_is_entity_without_legal_personality`** — modela la misma tabla con más
   hechos y permite combinaciones imposibles; la enumeración ya discrimina el desenlace.

### 1.3. `obligation_to_pay_tax` es `optional of boolean`

**El defecto hermano.** Con la enumeración nueva pero el booleano de antes, el *scope* seguiría publicando
`false` para la clase que el texto no resuelve, y ese `false` afirma la no sujeción: el mismo defecto que
H1 señala en `taxpayer_kind`, un desenlace determinado donde el texto no lo da.

**Decisión.** `obligation_to_pay_tax` pasa a `optional of boolean` y se deriva del desenlace ya
discriminado:

| Hechos del perceptor | `taxpayer_kind` | `obligation_to_pay_tax` | `presumed_taxable_base` |
| :--- | :--- | :--- | :--- |
| persona física | `DoneeOrFavouredParty` | `Present content true` (art. 5.b) | la del art. 4.2 si la presunción se cumple |
| persona física y presunción del art. 4.2 | `MinorDescendantUnderArticle4Two` | `Present content true` (art. 5.b) | `Present content` el valor transmitido |
| persona jurídica | `LegalEntityNotSubjectArticle3Two` | `Present content false` (art. 3.2: «no están sujetos») | `Absent` |
| ni persona física ni persona jurídica | `AcquirerNatureIndeterminate` | `Absent` | `Absent` |

`Present content false` no es un cero ni una obligación incumplida: es la no sujeción que el art. 3.2 y el
art. 1.2 del Reglamento conceden a la persona jurídica. `Absent` es «no acreditado» para la clase que el
texto no resuelve, que es el uso que el proyecto ya hace de `optional` (`ADR 012` §4.2, `ADR 042` §1.3).
Los cinco consumidores del *scope* son sus dos ficheros de tests: ninguna pieza de `engine/` ni de `src/ccaa/`
lee estas salidas, así que el cambio de tipo no rompe un puerto.

### 1.4. Precedencia y hechos contradictorios

La cadena de `label`/`exception` es `AcquirerNatureIndeterminate → DoneeOrFavouredParty → MinorDescendant… →
LegalEntityNotSubjectArticle3Two`. El art. 3.2 sigue gobernando sobre la presunción del art. 4.2 y sobre la
regla del art. 5.b) porque el hecho imponible se cierra antes de presumir (`ADR 042` §1.2, sin cambios). Un
llamador que afirme a la vez «persona física» y «persona jurídica» se contradice: el modelo no elige por
precedencia una naturaleza imposible, publica la no sujeción con la presunción como hecho —las dos salidas
que el texto sí da— y no convierte la contradicción en un importe. El orden no está en el BOE y se documenta
como decisión de modelado, no como lectura literal.

### 1.5. El perceptor de la presunción del art. 4.2 es persona física

**Hallazgo de la frontera, no del auditor.** El caso de frontera del ente sin personalidad jurídica con los
hechos del art. 4.2 —adquisición onerosa del ascendiente como representante de un menor, sin la prueba que
la rebate— publicaba `MinorDescendantUnderArticle4Two` y la obligación `Present content true`, porque la
condición del `label` del art. 4.2 miraba solo la presunción. Es una categoría de contribuyente afirmada
sobre un adquirente que el llamador declara como ente sin personalidad jurídica.

**Decisión.** La condición del art. 4.2 es la presunción **y** `recipient_is_physical_person`. Fundamento: el
precepto presume la transmisión «a favor de éstos», los descendientes menores de edad, y un menor es persona
física; el art. 1.1 del Reglamento, además, ciñe el tributo a los incrementos obtenidos por personas físicas.
Un llamador que afirme la presunción sobre un adquirente que no es persona física se contradice en sus
hechos: la presunción se sigue publicando como hecho (`presumption_of_lucrative_transmission`) y el desenlace
queda en la clase que el texto resuelve para ese perceptor —la no sujeción del art. 3.2 si es persona
jurídica, la clase sin desenlace si no es ni una cosa ni la otra—, sin inventar un contribuyente. El caso de
frontera que lo demuestra es `Test_Art3_2_Ente_Sin_Personalidad_Sin_Desenlace` del test del Coder: con la
condición anterior fallaba publicando `MinorDescendantUnderArticle4Two`; no se ajustó el esperado.

## 2. Las fuentes: el desarrollo del ISD queda fijado

1. **Alta nueva.** `scripts/fetch_norm.sh --add --id R_ISD_1629_1991 --boe-id BOE-A-1991-27678
   --tax-year 2026 ... es/53/BOE-A-1991-27678.md sources/r_isd_1629_1991/2026/BOE-A-1991-27678.md` dejó
   la norma en `sources/` con su commit de origen (`49ace2f…`) y su sha256 (`5036657…`) anotados en
   `sources/MANIFEST.json`; el texto se copió byte a byte, sin transformarlo.
2. **Premisa corregida.** `ADR 010` («Choques con `AGENTS.md`», apartado de fuentes) afirmaba que el
   Reglamento del ISD «no está en `legalize-es`» y que por eso sus remisiones se modelaban como entradas del
   llamador. La premisa es falsa hoy: el fichero existe en `es/53/BOE-A-1991-27678.md` y se ha fijado. Sus
   remisiones dejan de ser un hueco de fuente y pasan a ser **desarrollo leído**, que es lo que exige
   `AGENTS.md` §3 para dar por verificado un precepto.
3. **Lo que el desarrollo añade y lo que no.** Añade la definición del objeto del tributo por el lado de la
   persona física (art. 1.1 y art. 2), la exclusión de la persona jurídica (art. 1.2) y la lista de otras no
   sujeciones (art. 3), ninguna de ellas del art. 3.2 ni del perceptor que aquí se discute. No añade
   desenlace para el ente sin personalidad jurídica (§1.2). El módulo transcribe literales el art. 1 de la ley y los
   arts. 1.1, 1.2 y 2 del Reglamento, que son los que usa, y **no** transcribe ni parafrasea el art. 3 ni el art. 12 —negocios
   jurídicos gratuitos, materia de otros tickets— ni el art. 16, que repite el art. 5 sin cambiar nada.
4. **Ámbito.** El módulo publica el lado del ISD. La sujeción al Impuesto sobre Sociedades que el art. 3.2
   anuncia no se afirma aquí: la Ley 27/2014 no está fijada en `sources/` para esta oleada y el *scope* no
   la reproduce ni la parafrasea (`ADR 003` §4.2, `ADR 024` §5). El valor de la enumeración se llama
   `…NotSubjectArticle3Two` porque dice lo único que el texto del ISD dice.

## 3. Recongelado y trazabilidad

1. **Spec.** La `catala-metadata` de `W5-ISD-02` se recongela en `docs/wave5_backlog/isd_donaciones.json`
   con huella **`977b37ce7d2f26cbed2d2ff39290d2a49487fca1f7897c5a44a57d5f1c6c76c8`** (la de la corrección
   r1 de §6.1; la entrega anterior declaraba la huella del texto previo, que la corrección de las citas
   dejó superada y cuyo valor no se repite aquí para que no se confunda con el vigente: está en
   `8c569e3f`). La huella es el
   SHA-256 del `catala_metadata` del ticket tal como está en el JSON, **sin** el salto de línea que precede a
   la cerca de cierre del bloque del módulo: el texto del bloque, sin ese terminador, es byte a byte el del
   JSON, y `scripts/tests/test_isd_donation_citations.py` lo comprueba en las dos direcciones (texto y
   huella). El fragmento gana el `consumes`
   de `recipient_is_legal_person` (que el puerto de `engine/vertical_ports.py` ya atribuía a este ticket),
   cambia el tipo de `obligation_to_pay_tax` en `produces` a `optional of boolean` y reescribe las notas de
   `taxpayer_kind` y de la base presumida.
2. **Glosario.** `docs/glossary_proposals/W5-ISD.md` publicaba `IsdDonationTaxpayerKind` con dos valores
   —desactualizado desde `ADR 042`— y ya listaba `recipient_is_legal_person` entre las entradas de la
   capa; se corrige a los cuatro valores.
3. **Estado del ticket.** `W5-ISD-02` sigue `pendiente` en `docs/COVERAGE.md`; lo único que cambia en ese
   documento es la lista de ADR de la tanda.
4. **Ubicación del documento de auditoría que motiva el cambio.** `docs/AUDIT_W5_ISD-02_ART3_2_2026-12-15.md`
   **no** está en esta rama ni en `main` `6a076f2f`: vive solo en la rama
   `pazos/night-audit-isd02-20261215` (alta en `8607c240`, versión vigente `eb1ceb78`), junto con el test de
   caracterización `src/isd/tests/test_isd_donation_taxpayer_auditoria_art3_2.catala_en.md`. Por eso las
   referencias de este ADR llevan rama y commit: una ruta desnuda apuntaría a un fichero que el lector de
   esta rama no puede abrir. El veredicto citado es el literal del documento («Veredicto: BLOCK», encabezado
   de su §5 «Estados honestos (defecto H1 en `W5-ISD-02`)»). Este ADR no reproduce ni sustituye ese
   documento, y su firma no es la de esta rama (§0.2).

## 4. Pruebas y puertas ejecutadas en esta rama

Todas las puertas se ejecutaron en esta rama, por `scripts/clerk_slot.sh` dentro de `nix develop`, sobre
los ficheros que quedan en el commit.

| Puerta | Resultado real |
| :--- | :--- |
| `clerk typecheck` (proyecto entero) | `Typechecking successful!`, 0 errores |
| `clerk test --backend interpret` · `test_isd_donation_taxpayer.catala_en.md` | 20/20, 0 fallidos |
| `clerk test --backend ocaml` · el mismo fichero | 20/20, 0 fallidos |
| `clerk test --backend python` · el mismo fichero | 20/20, 0 fallidos |
| `clerk test --backend c` · el mismo fichero | 20/20, 0 fallidos |
| `clerk test --backend interpret` · `test_isd_donation_taxpayer_oracle.catala_en.md` | 25/25, 0 fallidos |
| `clerk test --backend ocaml` · el mismo fichero | 25/25, 0 fallidos |
| `clerk test --backend python` · el mismo fichero | 25/25, 0 fallidos |
| `clerk test --backend c` · el mismo fichero | 25/25, 0 fallidos |
| `python3 scripts/check_repo.py` | OK, 57 avisos (todos preexistentes en otros módulos; ninguno de este ticket) |
| `python3 scripts/check_contracts.py` | OK, 105 mismatch y 738 pending ya registrados en otros fragmentos |
| `python3 scripts/check_boundaries.py` | OK, 240/246 tickets con las tres fronteras y 306/306 con sus clases de entrada |
| `python3 scripts/collect_reports.py --strict` | OK, 809 informes, 0 errores y 0 avisos |
| `python3 scripts/check_legal_text.py --file src/isd/2026/isd_donation_taxpayer.catala_en.md` | OK, 24 párrafos revisados, 13 idénticos byte a byte, 0 avisos |
| `python3 scripts/generate_symbol_index.py --check` | OK, índice al día |
| `scripts/fetch_norm.sh --verify` | OK, 42 normas con SHA-256 y commit |

**Repetición de la tanda en la corrección r1 (§6).** Todas las puertas de arriba se volvieron a pasar sobre
el árbol corregido, y los dos ficheros de test se corrieron en los cuatro backends, no en uno:

| Puerta (r1) | Resultado real |
| :--- | :--- |
| `clerk typecheck` (proyecto entero) | `Typechecking successful!`, 0 errores |
| `clerk test` · `test_isd_donation_taxpayer.catala_en.md` · interpret / ocaml / python / c | 20/20 en cada backend, 0 fallidos |
| `clerk test` · `test_isd_donation_taxpayer_oracle.catala_en.md` · interpret / ocaml / python / c | 25/25 en cada backend, 0 fallidos |
| `python3 scripts/check_repo.py` | OK, 57 avisos (los mismos de antes) |
| `python3 scripts/check_legal_text.py --file src/isd/2026/isd_donation_taxpayer.catala_en.md` | OK, 24 párrafos, 13 idénticos byte a byte, 0 avisos |
| `python3 -m unittest discover -s scripts/tests` | 996 pruebas, todas en verde |
| `python3 -m unittest scripts.tests.test_isd_donation_citations` | 13 pruebas, todas en verde |

**Fronteras.** El umbral del ticket es `$0`: se prueba en `$0` (`Test_Art3_2_Hecho_Propio_En_El_Suelo`,
`Test_Art4_2_Base_Cero`), en `$0.01` (`Test_Art3_2_Hechos_Contradictorios_Gobierna_El_Art3_2`,
`Test_Art4_2_Base_Un_Centimo`) y con `negative_money` (`-$1,234.56` en
`Test_Art3_2_Ente_Sin_Personalidad_Valor_Fuera_De_Dominio`, `-$1,234.56` en
`Test_Art4_2_Base_Negativa_Fuera_De_Dominio`). Los cuatro vértices del art. 3.2 —persona jurídica con el
hecho propio, ente sin personalidad jurídica, hechos contradictorios y persona jurídica frente a la
presunción del art. 4.2— tienen caso propio en los dos ficheros.

**Aislamiento de roles en esta entrega.** La spec (la `catala-metadata` recongelada) y el contrato de este
ADR los escribe el integrador de la rama, que también actúa como Coder del ticket; el fichero del Oracle se
completó por un **Oracle ciego** que recibió solo el texto fijado y la spec congelada y no abrió el módulo
ni el test del Coder. Ese Oracle sostuvo por su cuenta la lectura de §1.5 contra los tres preceptos citados
y añadió siete casos propios (`$0`, `$0.01`, importe negativo, ente sin personalidad jurídica con y sin la
presunción, las dos naturalezas a la vez y la persona jurídica frente al art. 4.2). Un auditor subordinado
de este mismo autor no valdría como auditor independiente de aceptación, y no se ha usado como tal.
**Incidencia declarada:** durante su trabajo, un `grep` sobre `src/` devolvió al Oracle tres líneas de
comentario del módulo del Coder (dos de ellas con la forma de una aserción); el Oracle declara que no
dedujo ningún caso de ellas y sus esperados coinciden con los que ya había derivado del texto. Ningún
esperado se ajustó a una ejecución: el único caso que falló al ejecutarse
(`Test_Art3_2_Ente_Sin_Personalidad_Sin_Desenlace`) se corrigió cambiando el **contrato** (§1.5), no el
esperado.


## 5. Lo que queda en unknown

1. **Ninguna cifra está contrastada con el Manual Práctico de Renta ni con Renta WEB Open.** No hay
   `validado_aeat` y no puede haberlo con esta evidencia (`AGENTS.md` §3).
2. **La clase del ente sin personalidad jurídica sigue sin desenlace legal.** El ADR declara el hueco, no lo
   cierra: haría falta una fuente autorizada que resuelva el sujeto pasivo de una comunidad de bienes o de
   una herencia yacente en el ISD —una consulta vinculante de la DGT o el Manual Práctico—, documentada en
   su propio ADR (`AGENTS.md` §4.3).
3. **El régimen de atribución de rentas no se modela.** Si la adquisición se atribuye a los comuneros, el
   contribuyente sería cada uno de ellos y no el ente; ese camino (LIRPF art. 8.3 y ss.) no está en el
   alcance de este *scope* y no se implementa a medias.
4. **El art. 3 del Reglamento (otras no sujeciones) y su art. 12 (negocios jurídicos gratuitos) quedan
   fuera de alcance.** Se citan en `sources/` y el módulo no los modela: no son el reverso del art. 3.2 y
   la segunda es materia del contrato de calificación (`W5-ISD-01`).
5. **La auditoría independiente de `W5-ISD-02` no está hecha para este contrato.** El veredicto BLOCK del
   documento de auditoría de la rama `pazos/night-audit-isd02-20261215` (`eb1ceb78`; §3.4) sigue vigente
   hasta que un auditor que no sea este responsable revise el contrato nuevo.

## 6. Corrección r1 de la entrega (revisión del 16-12)

La revisión de la entrega de esta rama devolvió cuatro hallazgos. Los cuatro eran de **texto literal y de
trazabilidad**, ninguno tocaba el contrato: no se relajó ninguna puerta, no se cambió ningún esperado por
conveniencia y no se borró ningún caso. Lo que sigue enumera el defecto, la corrección y la prueba que la
demuestra; la prueba vive en `scripts/tests/test_isd_donation_citations.py` (13 pruebas).

### 6.1. Los cuatro hallazgos

1. **El art. 3.2 se citaba con el número gramatical cambiado.** El texto fijado
   (`sources/isd_29_1987/2026/BOE-A-1987-28141.md:130`) dice «Los incrementos de patrimonio a que se
   refiere el número anterior, obtenidos por personas jurídicas, **no están sujetos** a este impuesto y
   **se someterán** al Impuesto sobre Sociedades», y la entrega escribía entre comillas `no está sujeto` y
   `se someterá`. El analizador de la prueba encuentra nueve citas del art. 3.2 en esa forma: cuatro en el
   módulo (dos en la `catala-metadata`, dos en las decisiones de modelado), dos en el test del Coder y tres
   en el test del Oracle. Las nueve están corregidas, y la prosa que las envolvía se ajustó a la
   concordancia. El singular del art. 1.2 del Reglamento
   (`:121`: «la obtención ... no quedará sujeta ... y se someterá») es del texto y se conserva: la prueba lo
   fija para que la corrección no lo arrastre.
2. **El art. 4.2 se citaba con el participio en singular.** El texto fijado (`:138`) dice «En las
   adquisiciones a título oneroso **realizadas** por los ascendientes ...», porque concierta con «las
   adquisiciones»; el módulo escribía «realizada». Corregido en el contrato de entradas del módulo.
3. **La huella declarada no estaba bien explicada.** `8ba1c212…04ad9` era el SHA-256 del texto congelado
   del ticket (y del bloque del módulo **sin** el salto de línea que precede a la cerca de cierre), pero el
   ADR y el cuerpo de la PR lo presentaban como «idéntica byte a byte al bloque del módulo» sin decir qué
   texto sella; el SHA-256 del bloque con ese terminador es otro (`9f7ae2a2…`). Al corregir las citas de
   §6.1.1 hubo que recongelar la spec, así que la huella vigente pasa a ser
   `977b37ce7d2f26cbed2d2ff39290d2a49487fca1f7897c5a44a57d5f1c6c76c8` y §3.1 declara ahora el texto
   exacto que sella. La prueba comprueba las tres direcciones: la huella declarada es la del texto del
   JSON, ese texto es el del bloque del módulo más el terminador, y el ADR declara la huella vigente y no
   la anterior.
4. **La cita del documento de auditoría apuntaba a un fichero que esta rama no tiene.**
   `docs/AUDIT_W5_ISD-02_ART3_2_2026-12-15.md` vive solo en `pazos/night-audit-isd02-20261215` (punta
   `eb1ceb78`), no en esta rama ni en `main`; el ADR lo citaba con la ruta desnuda y el lector no podía
   abrirlo. Ahora el estado del ADR, §0.1 y §5.5 lo citan con rama y commit, y §3.4 explica por qué. El
   veredicto y el hallazgo citados son los del documento (BLOCK; H1, su §5), y se comprobó que no se le
   atribuye a esta rama ninguna firma de auditoría.

### 6.2. Lo que la corrección demuestra y lo que no

`scripts/tests/test_isd_donation_citations.py` falla con el texto de `8c569e3f` y pasa con el de esta
corrección: el mismo analizador de citas encuentra allí **diez** fragmentos entrecomillados en la forma
singular (cinco en el módulo, dos en el test del Coder, tres en el del Oracle) y ninguno aquí. Eso prueba
que la prueba prueba algo, que es lo único que una prueba de texto puede acreditar.

No prueba, y este ADR no lo afirma: que el contrato nuevo del art. 3.2 sea el desenlace correcto para el
ente sin personalidad jurídica (§5.2), ni que ninguna cifra esté contrastada con la AEAT (§5.1), ni que la
auditoría independiente del contrato nuevo esté hecha (§5.5). Sigue sin haber `validado_aeat`.
