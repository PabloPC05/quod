> Module Lgt_prescription_interruption
> Using Lgt_prescription_periods

# W6-LGT-07 — Interrupción de la prescripción: los actos interruptivos del art. 68, el reinicio del cómputo y su alcance

El art. 68 no fija plazos: dice qué actos interrumpen el plazo del art. 66, cuándo vuelve a
empezar a contarse y a quién alcanza el efecto. El módulo modela las cuatro listas de actos
interruptivos (apartados 1 a 4), los actos de la asistencia mutua (apartado 5), el reinicio del
cómputo (apartados 6 y 7) y el alcance de la interrupción a los demás obligados y a las
obligaciones conexas (apartados 8 y 9), sobre la lista de actos con fecha que entrega el llamador
y el derecho del art. 66 que publica `Lgt_prescription_periods` (W6-LGT-05).

Texto literal copiado sin modificar de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), entrada `LGT_58_2003`
del `sources/MANIFEST.json`. Se omiten las notas `<small>` de consolidación como historial de
reformas; la del apartado 9 se cita en la sección 10 porque es la que fecha su redacción vigente.

## Alcance del módulo

- `LgtPrescriptionInterruption` — arts. 68.1 a 68.9: filtra la lista de actos interruptivos por el
  derecho del art. 66 que se computa, cuenta los que interrumpen, dice si hubo interrupción,
  publica como `optional` la fecha en que se reinicia el cómputo con su estado (reiniciado, a la
  espera de un hito procesal que no consta o sin efecto) y el alcance del efecto a los demás
  obligados y a las obligaciones conexas.
- `acts_chronologically_ordered` — comprobación de que la lista entera de actos está ordenada por
  fecha, par a par consecutivo, que es la condición que el art. 68.6 necesita para reiniciar desde el
  acto más reciente sin que el último sea un máximo de una lista desordenada (ADR 044 §1).
- `restart_state` — el estado del reinicio (`LgtPrescriptionRestartState`): `Restarted`, uno de los
  cuatro estados de espera del art. 68.7, `AwaitingExpiryAccreditation`, `MilestoneBeforeAccreditedAct`,
  `NoInterruption`, `NoChronologicalOrder` o `PrescriptionAlreadyExpired`. La fecha `optional` y el
  estado se publican juntos porque una fecha
  ausente puede significar cuatro cosas distintas y el consumidor no debe adivinarlas (ADR 043 §1).

*Preceptos del bloque que **no** se modelan aquí:*

- Art. 68.8, párrafo segundo: que la interrupción «solo afectará a la deuda a la que se refiera»
  cuando hay varias deudas liquidadas de un mismo obligado es una regla sobre la deuda y no sobre el
  sujeto; la interfaz no recibe la lista de deudas. Se transcribe en la sección 9.
- Art. 68.8, párrafo tercero: la suspensión por litigio, concurso u otras causas legales respecto
  del deudor principal o de un responsable extiende el efecto a los demás sujetos solidariamente
  obligados; la interfaz no recibe el hecho de la suspensión, que además es un efecto distinto de la
  interrupción que este módulo modela.

## 1. Los derechos del art. 66 que se interrumpen

###### Artículo 66. Plazos de prescripción.

Prescribirán a los cuatro años los siguientes derechos:

a) El derecho de la Administración para determinar la deuda tributaria mediante la oportuna liquidación.

b) El derecho de la Administración para exigir el pago de las deudas tributarias liquidadas y autoliquidadas.

c) El derecho a solicitar las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.

d) El derecho a obtener las devoluciones derivadas de la normativa de cada tributo, las devoluciones de ingresos indebidos y el reembolso del coste de las garantías.

- **Modelado.** El derecho que se interrumpe entra como `prescribed_right`, con la enumeración
  `LgtPrescriptionPeriod` de W6-LGT-05: la letra a) `DetermineTaxDebtByAssessment`, la b)
  `EnforcePaymentOfLiquidatedDebt`, la c) `RequestRefunds` y la d) `ObtainRefunds`. Los cuatro
  apartados del art. 68 dan una lista distinta de actos para cada letra, de modo que el derecho
  computado elige la lista que se aplica y esa elección es todo el filtro del módulo.
- El módulo no compone la fecha final de prescripción: publica el reinicio y deja el plazo de
  cuatro años al art. 66 (W6-LGT-05). La composición de los dos se hace en el cierre de la oleada
  con la ventana del ADR 003 §2.1 (ADR 018 §14).

## 2. La interrupción del derecho a liquidar (art. 68.1)

###### Artículo 68. Interrupción de los plazos de prescripción.

1\. El plazo de prescripción del derecho a que se refiere el párrafo a) del artículo 66 de esta Ley se interrumpe:

a) Por cualquier acción de la Administración tributaria, realizada con conocimiento formal del obligado tributario, conducente al reconocimiento, regularización, comprobación, inspección, aseguramiento y liquidación de todos o parte de los elementos de la obligación tributaria que proceda, aunque la acción se dirija inicialmente a una obligación tributaria distinta como consecuencia de la incorrecta declaración del obligado tributario.

b) Por la interposición de reclamaciones o recursos de cualquier clase, por las actuaciones realizadas con conocimiento formal del obligado tributario en el curso de dichas reclamaciones o recursos, por la remisión del tanto de culpa a la jurisdicción penal o por la presentación de denuncia ante el Ministerio Fiscal, así como por la recepción de la comunicación de un órgano jurisdiccional en la que se ordene la paralización del procedimiento administrativo en curso.

c) Por cualquier actuación fehaciente del obligado tributario conducente a la liquidación o autoliquidación de la deuda tributaria.

- **Modelado.** La letra a) es `AdministrationAssessmentAction`: «cualquier acción de la
  Administración tributaria, realizada con conocimiento formal del obligado tributario, conducente
  al reconocimiento, regularización, comprobación, inspección, aseguramiento y liquidación». El
  acto entra con su fecha y su clase, y la concurrencia del conocimiento formal es un requisito del
  acto que el llamador ya ha valorado: el módulo no lo vuelve a juzgar.
- La letra b) son cuatro clases: `ClaimOrAppealFiled` (la interposición de reclamaciones o
  recursos), `ActDuringClaimOrAppeal` (las actuaciones realizadas con conocimiento formal del
  obligado en su curso), `CriminalReferralOrProsecutorComplaint` (la remisión del tanto de culpa a
  la jurisdicción penal o la denuncia ante el Ministerio Fiscal) y `JudicialStayOrder` (la recepción
  de la comunicación de un órgano jurisdiccional que ordena la paralización del procedimiento).
- La letra c) es `TaxpayerAssessmentAction`: la actuación fehaciente del obligado conducente a la
  liquidación o autoliquidación de la deuda.
- El «aunque la acción se dirija inicialmente a una obligación tributaria distinta como
  consecuencia de la incorrecta declaración del obligado tributario» con que cierra la letra a) no
  añade una clase de acto: describe el alcance del acto de la Administración y lo cumple la clase
  que ya lo representa, sin condición adicional sobre la obligación a la que se dirige.
- El derecho a liquidar no se interrumpe por actos de la Administración dirigidos a recaudar, ni
  por el pago: su lista es la del apartado 1 y ninguna otra.

## 3. La interrupción del derecho a exigir el pago (art. 68.2)

2\. El plazo de prescripción del derecho a que se refiere el párrafo b) del artículo 66 de esta ley se interrumpe:

a) Por cualquier acción de la Administración tributaria, realizada con conocimiento formal del obligado tributario, dirigida de forma efectiva a la recaudación de la deuda tributaria.

b) Por la interposición de reclamaciones o recursos de cualquier clase, por las actuaciones realizadas con conocimiento formal del obligado en el curso de dichas reclamaciones o recursos, por la declaración del concurso del deudor o por el ejercicio de acciones civiles o penales dirigidas al cobro de la deuda tributaria, así como por la recepción de la comunicación de un órgano jurisdiccional en la que se ordene la paralización del procedimiento administrativo en curso.

c) Por cualquier actuación fehaciente del obligado tributario conducente al pago o extinción de la deuda tributaria.

- **Modelado.** La letra a) es `AdministrationCollectionAction`, la acción de la Administración
  «dirigida de forma efectiva a la recaudación de la deuda tributaria»: la misma clase que el
  llamador usa para la acción de cobro que no es una liquidación.
- La letra b) comparte con el apartado 1 la interposición de reclamaciones y recursos y las
  actuaciones de su curso, y añade dos clases propias de este derecho: `InsolvencyDeclaration` (la
  declaración del concurso del deudor) y `CivilOrCriminalCollectionAction` (el ejercicio de
  acciones civiles o penales dirigidas al cobro). La paralización judicial es la misma
  `JudicialStayOrder` del apartado 1.
- La letra c) es `TaxpayerPaymentAction`: la actuación fehaciente del obligado conducente al pago o
  a la extinción de la deuda, que el apartado 1 no admite porque no conduce a liquidar sino a pagar.

## 4. La interrupción del derecho a solicitar las devoluciones (art. 68.3)

3\. El plazo de prescripción del derecho al que se refiere el párrafo c) del artículo 66 de esta ley se interrumpe:

a) Por cualquier actuación fehaciente del obligado tributario que pretenda la devolución, el reembolso o la rectificación de su autoliquidación.

b) Por la interposición, tramitación o resolución de reclamaciones o recursos de cualquier clase.

- **Modelado.** La letra a) une en una sola actuación «la devolución, el reembolso o la
  rectificación de su autoliquidación», y la enumeración congelada separa la petición de devolución
  (`TaxpayerRefundRequest`) de la rectificación de la autoliquidación
  (`TaxpayerRectificationAction`). Las dos clases interrumpen este derecho, porque el precepto las
  trata igual: son actuaciones fehacientes del obligado que pretenden una de las tres cosas que la
  letra enumera.
- La letra b) son `ClaimOrAppealFiled` y `ActDuringClaimOrAppeal`: «la interposición, tramitación o
  resolución» de reclamaciones o recursos de cualquier clase, es decir, el acto que abre el recurso,
  las actuaciones de su curso y el acto que lo cierra.
- Este derecho no se interrumpe por actos de la Administración: su lista no incluye ninguna clase
  de la Administración, porque quien puede interrumpirlo es el obligado que pide o impugna.

## 5. La interrupción del derecho a obtener las devoluciones (art. 68.4)

4\. El plazo de prescripción del derecho al que se refiere el párrafo d) del artículo 66 de esta ley se interrumpe:

a) Por cualquier acción de la Administración tributaria dirigida a efectuar la devolución o el reembolso.

b) Por cualquier actuación fehaciente del obligado tributario por la que exija el pago de la devolución o el reembolso.

c) Por la interposición, tramitación o resolución de reclamaciones o recursos de cualquier clase.

- **Modelado.** La letra a) es `AdministrationRefundAction`: la acción de la Administración «dirigida
  a efectuar la devolución o el reembolso», contrapartida exacta de la acción de recaudación del
  apartado 2.
- La letra b) es `TaxpayerRefundRequest`: «cualquier actuación fehaciente del obligado tributario
  por la que exija el pago de la devolución o el reembolso». Es la misma clase que el apartado 3.a)
  usa para la petición, porque la enumeración congelada tiene una sola clase para la actuación del
  obligado relativa a la devolución; lo que cambia entre los dos apartados es el derecho que se
  interrumpe, no la clase del acto.
- La letra c) son `ClaimOrAppealFiled` y `ActDuringClaimOrAppeal`, igual que en el apartado 3.b).
- `TaxpayerRectificationAction` no interrumpe el derecho a obtener las devoluciones: la
  rectificación de la autoliquidación la enumera el apartado 3.a) y este apartado no la recoge.

## 6. Los actos de la asistencia mutua (art. 68.5)

5\. Las actuaciones a las que se refieren los apartados anteriores y las de naturaleza análoga producirán los efectos interruptivos de la prescripción cuando se realicen en otro Estado en el marco de la asistencia mutua, aun cuando dichos actos no produzcan efectos interruptivos semejantes en el Estado en el que materialmente se realicen.

- **Modelado.** `MutualAssistanceAct` es la clase que representa «las actuaciones a las que se
  refieren los apartados anteriores y las de naturaleza análoga» cuando se realizan en otro Estado
  en el marco de la asistencia mutua, y el apartado la admite para los cuatro derechos, sin
  distinguir el apartado del que provenga el acto análogo.
- El inciso final —«aun cuando dichos actos no produzcan efectos interruptivos semejantes en el
  Estado en el que materialmente se realicen»— no añade una condición al módulo: el acto entra por
  su clase y el módulo no comprueba qué efecto tendría en el Estado donde se realiza. Lo que el
  inciso prohíbe es exactamente no mirar ese efecto.

## 7. El reinicio del cómputo (art. 68.6)

6\. Producida la interrupción, se iniciará de nuevo el cómputo del plazo de prescripción, salvo lo establecido en el apartado siguiente.

- **Modelado.** Producida la interrupción, el cómputo se inicia de nuevo el día siguiente al acto
  interruptivo: `Date.add_round_down of act.act_date, 1 day`, que es la regla del art. 5.1 del
  Código Civil para el cómputo de plazos por días (ADR 003 §2.1). Sumar un día no tiene la
  ambigüedad de fin de mes de los meses ni la del 29 de febrero de los años, así que la fecha es
  exacta y no hay redondeo que aplicar.
- El acto que fija el reinicio es el **último** de los actos que interrumpen: cada interrupción
  vuelve a poner el contador a cero, de modo que la que manda es la más reciente. Se lee con
  `List.last_element` sobre la lista ya filtrada, y esa lectura solo es correcta si el último
  elemento es además el más reciente en el tiempo. Por eso el módulo no lo supone: publica
  `acts_chronologically_ordered` —la lista entera está ordenada por fecha, comprobada par a par
  consecutivo— y, si la comprobación falla, no calcula ninguna fecha (`restart_state` es
  `NoChronologicalOrder`). Que el último sea un máximo no basta: la lista `2023, 2021, 2024` lo tiene
  por último sin estar ordenada, y el módulo no reordena el expediente por su cuenta. La garantía de
  orden es del expediente; el módulo la verifica en lugar de inventar un orden que no consta
  (ADR 044 §1).
- Sin actos interruptivos no hay interrupción y no hay reinicio que publicar: la fecha queda
  `Absent` y `restart_state` es `NoInterruption`. El módulo no devuelve el día inicial del art. 67
  como si fuera un reinicio: un reinicio que no se ha producido no tiene fecha, y confundir el día
  inicial con el día del reinicio haría creer que el cómputo se movió (ADR 043 §1).
- Si el último acto interruptivo es posterior al vencimiento del plazo que estaba corriendo, el
  derecho ya se había extinguido y el acto no puede interrumpirlo: `restart_state` es
  `PrescriptionAlreadyExpired` y no hay fecha. El vencimiento entra por
  `prescription_expiry_date`, que compone el llamador con el plazo del art. 66 (W6-LGT-05) y, si
  hubo interrupciones anteriores, desde el reinicio anterior; el módulo no revive una prescripción
  vencida ni recalcula el plazo por su cuenta (ADR 043 §1).
- **El vencimiento hay que acreditarlo.** Un `prescription_expiry_date` `Absent` no significa que el
  plazo siguiera vivo: significa que no consta si el acto interrumpió un plazo vivo o uno ya
  extinguido. En ese caso el módulo no publica fecha y el estado es `AwaitingExpiryAccreditation`, de
  modo que la ausencia de evidencia no resucita una deuda (ADR 044 §3). El módulo no compone la fecha:
  la recibe.

## 8. El reinicio que espera una resolución firme (art. 68.7)

7\. Cuando el plazo de prescripción se hubiera interrumpido por la interposición del recurso ante la jurisdicción contencioso-administrativa, por el ejercicio de acciones civiles o penales, por la remisión del tanto de culpa a la jurisdicción competente o la presentación de denuncia ante el Ministerio Fiscal o por la recepción de una comunicación judicial de paralización del procedimiento, el cómputo del plazo de prescripción se iniciará de nuevo cuando la Administración tributaria reciba la notificación de la resolución firme que ponga fin al proceso judicial o que levante la paralización, o cuando se reciba la notificación del Ministerio Fiscal devolviendo el expediente.

Cuando el plazo de prescripción se hubiera interrumpido por la declaración de concurso del deudor, el cómputo se iniciará de nuevo cuando adquiera firmeza la resolución judicial de conclusión del concurso. Si se hubiere aprobado un convenio, el plazo de prescripción se iniciará de nuevo en el momento de su aprobación para las deudas tributarias no sometidas al mismo. Respecto de las deudas tributarias sometidas al convenio concursal, el cómputo del plazo de prescripción se iniciará de nuevo cuando aquéllas resulten exigibles al deudor.

Lo dispuesto en este apartado no será aplicable al plazo de prescripción del derecho de la Administración tributaria para exigir el pago cuando no se hubiera acordado la suspensión en vía contencioso-administrativa.

- **Modelado.** `restart_waits_for_firm_resolution` publica que el reinicio no es el día siguiente al
  acto sino el día siguiente a un hito procesal: es verdadero cuando el último acto interruptivo es
  el recurso ante la jurisdicción contencioso-administrativa (`ContentiousAdministrativeAppealFiled`),
  la remisión del tanto de culpa (`CriminalReferralToCriminalJurisdiction`) o la denuncia ante el
  Ministerio Fiscal (`ProsecutorComplaintFiled`), las acciones civiles o penales dirigidas al cobro
  (`CivilOrCriminalCollectionAction`), la comunicación judicial de paralización (`JudicialStayOrder`)
  o la declaración de concurso del deudor (`InsolvencyDeclaration`).
- Art. 68.7, párrafo primero: el hito es la recepción de la notificación de la resolución firme que
  pone fin al proceso judicial o levanta la paralización (`firm_resolution_notice_date`) o la
  notificación del Ministerio Fiscal devolviendo el expediente
  (`prosecutor_file_return_notice_date`). Son dos hitos distintos y cada causa tiene el suyo: la
  remisión del tanto de culpa y las acciones civiles o penales usan la resolución firme, y la
  denuncia ante el Ministerio Fiscal usa la notificación del Fiscal que devuelve el expediente. El
  módulo no elige entre las dos fechas acreditadas: una notificación del Fiscal de otro expediente no
  es el hito de una remisión del tanto de culpa, y por eso la enumeración separa las dos causas en
  dos clases (ADR 044 §2).
- Art. 68.7, párrafo primero, y el acto: un hito **anterior** al acto cuya interrupción cierra el
  cómputo no reinicia nada —no puede ser el día desde el que vuelve a contarse un plazo que empieza
  después de él—, así que el estado es `MilestoneBeforeAccreditedAct` y no hay fecha (ADR 044 §2).
- Art. 68.7, párrafo segundo: el hito es la firmeza de la resolución judicial de conclusión del
  concurso (`insolvency_conclusion_firm_date`); si se aprobó un convenio, es la fecha de su
  aprobación para las deudas **no** sometidas al mismo (`convenio_approval_date`), y la fecha en que
  las deudas sometidas resulten exigibles al deudor (`convenio_debt_exigible_date`) para las que sí
  lo están, que entran como `debt_subject_to_convenio`. Las tres ramas del párrafo se modelan por
  separado: colapsarlas en la firmeza de la conclusión cambiaría la fecha del convenio, y excluir el
  convenio sin decirlo dejaría sin reinicio un supuesto que el texto regula (ADR 043 §2).
- Art. 68.7, párrafo tercero: «Lo dispuesto en este apartado no será aplicable al plazo de
  prescripción del derecho de la Administración tributaria para exigir el pago cuando no se hubiera
  acordado la suspensión en vía contencioso-administrativa». El hecho entra como booleano positivo
  del llamador, `administrative_court_suspension_agreed`, y el módulo lo aplica solo a ese derecho:
  con el derecho a exigir el pago (`EnforcePaymentOfLiquidatedDebt`) y sin suspensión acordada, el
  apartado 7 no se aplica, rige el apartado 6 y `restart_waits_for_firm_resolution` es falso
  (ADR 029 §2.2). Para los derechos a liquidar, a solicitar devoluciones y a obtener devoluciones el
  booleano es irrelevante y el diferimiento rige siempre, porque el párrafo tercero no los exceptúa
  (ADR 044 §5).
- `prescription_restart_date` es `optional of date` y tiene valor solo cuando hay un día que la ley
  fije: el día siguiente al último acto (art. 68.6) o el día siguiente al hito que la causa exige
  (art. 68.7). Es `Absent` en los cinco casos en que una fecha con apariencia jurídica sería una
  invención: no hay interrupción, el expediente entrega los actos desordenados, el vencimiento del
  plazo en curso no consta, el derecho ya estaba prescrito en la fecha del último acto o el hito no
  consta (o consta antes del acto). La rama `Absent` de cada `match` es la respuesta, no un relleno:
  el apartado 7 excluye expresamente el día siguiente al acto mientras la resolución no conste, así
  que devolverlo sería fabricar un reinicio que el precepto no autoriza (ADR 043 §1 y ADR 044).
- `restart_state` distingue esos cinco motivos y los cuatro hitos de espera. Una fecha `Absent` sola
  no dice si el reinicio está pendiente de una resolución, si falta el vencimiento del plazo, si el
  derecho ya estaba prescrito o si el acto no interrumpió nada; el consumidor necesita esa diferencia
  y el módulo la publica en vez de dejarla a una convención de la ausencia (ADR 043 §1 y ADR 044 §3).
- **El dominio del art. 68.7 queda delimitado y bloqueado.** Los actos judiciales y concursales no
  son la ruta ordinaria: mientras el hito de su causa no conste, el módulo no publica fecha y lo dice
  con el estado (`AwaitingFirmResolutionNotice`, `AwaitingProsecutorFileReturn`,
  `AwaitingInsolvencyConclusion`, `AwaitingConvenioDebtExigibility`), y si consta antes del acto,
  con `MilestoneBeforeAccreditedAct`. Un caso con litigio o insolvencia no recibe el tratamiento del
  art. 68.6 por parecerse, salvo la única excepción que el propio texto escribe: el plazo para
  exigir el pago sin suspensión acordada, que el párrafo tercero devuelve al apartado 6. Todo lo
  demás del apartado 7 espera su hito (ADR 044 §4 y §5).
- El recurso ante la jurisdicción contencioso-administrativa es la **primera** causa que el párrafo
  primero nombra, y tiene clase propia: `ContentiousAdministrativeAppealFiled`. El módulo le aplica el
  reinicio desde la notificación de la resolución firme, no el día siguiente al acto. `ClaimOrAppealFiled`
  sigue siendo «la interposición de reclamaciones o recursos de cualquier clase» del apartado 1.b) y
  conserva el reinicio del apartado 6: son dos actos distintos con dos efectos distintos, y colapsarlos
  hacía que un caso contencioso-administrativo se calculase como ordinario. La premisa del ADR 029 §2.4
  —que el 68.7 no distingue por la clase de recurso— no se sostiene contra el texto, y este recongelado
  la enmienda (ADR 044 §5).

## 9. La extensión a los demás obligados (art. 68.8)

8\. Interrumpido el plazo de prescripción para un obligado tributario, dicho efecto se extiende a todos los demás obligados, incluidos los responsables. No obstante, si la obligación es mancomunada y solo se reclama a uno de los obligados tributarios la parte que le corresponde, el plazo no se interrumpe para los demás.

Si existieran varias deudas liquidadas a cargo de un mismo obligado al pago, la interrupción de la prescripción solo afectará a la deuda a la que se refiera.

La suspensión del plazo de prescripción contenido en la letra b) del artículo 66 de esta Ley, por litigio, concurso u otras causas legales, respecto del deudor principal o de alguno de los responsables, causa el mismo efecto en relación con el resto de los sujetos solidariamente obligados al pago, ya sean otros responsables o el propio deudor principal, sin perjuicio de que puedan continuar frente a ellos las acciones de cobro que procedan.

- **Modelado.** El párrafo primero tiene una regla y una excepción, y se modelan como tales y no con
  una condición negativa (AGENTS.md §1.2): la definición base publica la regla —interrumpido el
  plazo, el efecto «se extiende a todos los demás obligados, incluidos los responsables»— y la
  excepción, encadenada con `exception`, la deja en falso cuando la obligación es mancomunada y solo
  se reclama a uno de los obligados la parte que le corresponde. Los dos hechos del «No obstante»
  entran como `obligation_is_joint_shared` y `claim_limited_to_one_obligor`.
- La regla base **no** es `interruption_occurred`: ese booleano solo dice que el expediente acredita
  actos de la clase que el derecho admite, y un acto posterior al vencimiento no interrumpe un plazo
  ya extinguido. El efecto se deduce de `interruption_accredited`, que exige además el orden de los
  actos, el vencimiento acreditado y que el último acto no sea posterior a él (ADR 054 §1).
- Cuando hay actos pero el vencimiento del plazo en curso no consta —o el orden de los actos no
  consta, y entonces no se sabe cuál es el último—, el módulo **no responde `false`**: publica
  `IndeterminateNotAccredited`, porque la ausencia de prueba del vencimiento no es prueba de que el
  plazo estuviera vivo (ADR 054 §2). La excepción del «No obstante» sí responde `DoesNotExtend`
  aunque el alcance esté indeterminado: es una regla sobre el sujeto reclamado y no sobre el acto.
- Los párrafos segundo y tercero se transcriben y no se modelan: el segundo reparte la interrupción
  entre varias deudas de un mismo obligado —la interfaz no recibe las deudas— y el tercero extiende
  el efecto de la **suspensión**, que es una causa distinta de la interrupción y una entrada del
  art. 66.b) que este ticket no recibe.

## 10. Las obligaciones tributarias conexas (art. 68.9)

9\. La interrupción del plazo de prescripción del derecho a que se refiere la letra a) del artículo 66 de esta Ley relativa a una obligación tributaria determinará, asimismo, la interrupción del plazo de prescripción de los derechos a que se refieren las letras a) y c) del citado artículo relativas a las obligaciones tributarias conexas del propio obligado tributario cuando en éstas se produzca o haya de producirse una tributación distinta como consecuencia de la aplicación, ya sea por la Administración Tributaria o por los obligados tributarios, de los criterios o elementos en los que se fundamente la regularización de la obligación con la que estén relacionadas las obligaciones tributarias conexas.

A efectos de lo dispuesto en este apartado, se entenderá por obligaciones tributarias conexas aquellas en las que alguno de sus elementos resulten afectados o se determinen en función de los correspondientes a otra obligación o período distinto.

- **Modelado.** `interruption_extends_to_connected_obligations` publica `Extends` cuando el derecho
  computado es la letra a) —el único desde el que el apartado propaga el efecto—, la interrupción
  está **acreditada** (ADR 054 §1) y el llamador declara que en las obligaciones conexas «se produzca
  o haya de producirse una tributación distinta como consecuencia de la aplicación … de los criterios
  o elementos en los que se fundamente la regularización»: ese hecho es
  `connected_obligations_with_different_taxation`. **El supuesto del apartado se decide antes que la
  acreditación**: si el derecho computado no es la letra a) o no hay tributación distinta, el 68.9 no
  llega a la obligación conexa y la respuesta es `DoesNotExtend`, conste o no el vencimiento del plazo
  —una regla que no alcanza no es una extensión sin prueba—. Dentro del supuesto, el vencimiento sin
  acreditar da `IndeterminateNotAccredited` y, sin interrupción acreditada, `DoesNotExtend`.
- El párrafo segundo, que define las obligaciones tributarias conexas, se transcribe y no se
  modela: es una definición, no una regla de cuantificación ni un hecho que el llamador entregue.
- Nota de consolidación que acompaña al apartado en el texto fijado:

<small>Se añade el apartado 9 por el art. único.10 de la Ley 34/2015, de 21 de septiembre. [Ref. BOE-A-2015-10143#aunico](https://www.boe.es/buscar/doc.php?id=BOE-A-2015-10143).</small>

- La nota fecha la redacción vigente del apartado 9 en 2026. No añade una cifra ni un plazo: se
  cita y no se modela.

## 11. Contrato de las entradas

- `prescribed_right` — el derecho del art. 66 cuyo plazo se interrumpe, con la enumeración de
  W6-LGT-05: la letra a) `DetermineTaxDebtByAssessment`, la b) `EnforcePaymentOfLiquidatedDebt`, la
  c) `RequestRefunds` o la d) `ObtainRefunds` (art. 68.1 a 68.4). Selecciona la lista aplicable.
- `interruptive_acts` — la lista de actos interruptivos con su fecha y su clase, tal como los
  acredita el expediente. El módulo no valora la validez ni el conocimiento formal del acto: filtra
  por clase y toma la fecha que el llamador le da. Precondición del llamador (ADR 003 §4.4): los
  actos no son anteriores al día inicial del cómputo. El orden, en cambio, no es una precondición
  silenciosa: se comprueba y se publica en `acts_chronologically_ordered`.
- `firm_resolution_notice_date` — la fecha en que la Administración recibe la notificación de la
  resolución firme que pone fin al proceso judicial o levanta la paralización (art. 68.7, párrafo
  primero); `Absent` mientras no conste.
- `prosecutor_file_return_notice_date` — la fecha en que se recibe la notificación del Ministerio
  Fiscal devolviendo el expediente (art. 68.7, párrafo primero, segundo hito); `Absent` mientras no
  conste.
- `insolvency_conclusion_firm_date` — la fecha en que adquiere firmeza la resolución judicial de
  conclusión del concurso (art. 68.7, párrafo segundo); `Absent` cuando no hubo declaración de
  concurso o mientras no conste la firmeza.
- `convenio_approval_date` — la fecha de aprobación del convenio concursal, para las deudas no
  sometidas al mismo (art. 68.7, párrafo segundo, segunda frase); `Absent` cuando no se aprobó
  convenio.
- `debt_subject_to_convenio` — que la deuda cuyo plazo se computa esté sometida al convenio
  concursal (art. 68.7, párrafo segundo, tercera frase).
- `convenio_debt_exigible_date` — la fecha en que la deuda sometida al convenio resulta exigible al
  deudor (art. 68.7, párrafo segundo, tercera frase); `Absent` mientras no conste.
- `prescription_expiry_date` — el último día del plazo que estaba corriendo antes del último acto
  interruptivo, compuesto por el llamador con el art. 66 (W6-LGT-05) y, si hubo interrupciones
  anteriores, desde el reinicio anterior; `Absent` cuando no se aporta la composición. Sirve para no
  revivir una prescripción vencida (ADR 043 §1).
- `administrative_court_suspension_agreed` — si se ha acordado la suspensión en vía
  contencioso-administrativa (art. 68.7, párrafo tercero). Es el hecho positivo que el precepto
  enuncia en negativo: sin suspensión acordada, el apartado 7 no se aplica al plazo para exigir el
  pago y el reinicio vuelve al apartado 6 (ADR 029 §2.2).
- `obligation_is_joint_shared` y `claim_limited_to_one_obligor` — los dos hechos del «No obstante»
  del art. 68.8, párrafo primero: la obligación es mancomunada y la reclamación se limita a la parte
  que corresponde a uno de los obligados.
- `connected_obligations_with_different_taxation` — que en las obligaciones tributarias conexas se
  produzca o haya de producirse una tributación distinta (art. 68.9).

Salidas de `LgtPrescriptionInterruption`

- `interruptive_acts_count` — número de actos de la lista que interrumpen el derecho computado;
  cero cuando no hay ninguno o cuando ninguno es de la clase que ese derecho admite.
- `interruption_occurred` — que el número anterior sea mayor que cero.
- `acts_chronologically_ordered` — que ningún acto acreditado sea posterior al último de la lista.
  Es la condición que hace correcta la lectura con `List.last_element`, y es falsa tanto si el
  expediente entrega los actos desordenados como si el último de la lista no es el más reciente
  (ADR 043 §1).
- `prescription_restart_date` — `optional of date`: el día siguiente al último acto interruptivo
  (art. 68.6) o al hito que la causa exige (art. 68.7), y `Absent` cuando no hay interrupción, el
  orden no consta, el derecho ya estaba prescrito o el hito no consta.
- `restart_state` — el estado del reinicio: `Restarted`, `AwaitingFirmResolutionNotice`,
  `AwaitingProsecutorFileReturn`, `AwaitingInsolvencyConclusion`,
  `AwaitingConvenioDebtExigibility`, `NoInterruption`, `NoChronologicalOrder` o
  `PrescriptionAlreadyExpired` (ADR 043 §1).
- `restart_waits_for_firm_resolution` — que el reinicio dependa de un hito procesal y no del día
  siguiente al acto (art. 68.7). Es falso para el derecho a exigir el pago cuando no se acordó la
  suspensión en vía contencioso-administrativa (art. 68.7, párrafo tercero).
- `interruption_extends_to_other_obligors` — `LgtInterruptionExtension`: la regla del art. 68.8,
  párrafo primero, con su excepción de la obligación mancomunada reclamada en parte. `Extends` con la
  interrupción acreditada, `DoesNotExtend` cuando el precepto o su excepción lo excluyen y
  `IndeterminateNotAccredited` cuando el vencimiento del plazo o el orden de los actos no constan.
- `interruption_extends_to_connected_obligations` — `LgtInterruptionExtension`: el efecto del
  art. 68.9 sobre los derechos a) y c) de las obligaciones conexas, con los mismos tres valores.

## 12. Notas de modelado

- No hay importes: el módulo no usa `money` ni `decimal`, y la única operación aritmética es sumar
  un día a una fecha. No hay cadena que convertir a `money` ni redondeo que aplicar (ADR 003 §3.d).
- No hay divisores: `zero_divisor_fields` está vacío y el módulo no divide por ningún campo.
- El ticket no declara `boundary_thresholds`: el art. 68 no fija importes ni porcentajes, así que no
  hay literales `u-0.01` / `u+0.01` que probar. Las fronteras que sí tienen dos lados son las de la
  lista de actos —vacía y de un solo elemento— y las de la fecha, y los tests las cubren en fin de
  mes, en 28 de febrero de un año común y en el 29 de febrero bisiesto.
- Las listas se recorren con `list of … such that`, `number of`, `List.sequence`,
  `List.nth_element` y `List.last_element`. Sí hay un campo de estado —`restart_state`— porque la
  fecha es `optional` y su ausencia tiene cinco causas distintas; no se ordena la lista, se comprueba
  su orden par a par, que es lo que el precepto necesita, y `List.last_element` solo se lee sobre una
  lista cuya ordenación está acreditada (ADR 043 §1 y ADR 044 §1).

## 13. La `catala-metadata` recongelada por el ADR 043, el ADR 044 y el ADR 054

La spec congelada del ticket (`docs/wave6_backlog/lgt_deuda.json`) se recongeló con el alcance del
ADR 043 §1 y §2 —`prescription_restart_date` pasa a `optional of date`, con el estado del reinicio, la
comprobación de orden, el vencimiento del plazo y los hitos del convenio y del Ministerio Fiscal— y se
recongela por segunda vez con el alcance del ADR 044: la enumeración de actos separa la remisión del
tanto de culpa de la denuncia ante el Ministerio Fiscal, el estado del reinicio añade
`AwaitingExpiryAccreditation` y `MilestoneBeforeAccreditedAct`, y se declaran los dos internos que los
calculan. Se recongela por tercera vez con el alcance del ADR 054: las dos salidas del alcance del
efecto —`interruption_extends_to_other_obligors` e
`interruption_extends_to_connected_obligations`— pasan de `boolean` a `LgtInterruptionExtension`,
porque una interrupción sin el vencimiento del plazo acreditado no es ni extensible ni no extensible,
y se declaran los dos internos que lo deciden (`interruption_accredited` y
`interruption_effect_indeterminate`). Ninguna entrada cambia y ninguna salida cambia de nombre. El
texto se pega completo y sin cambios; la huella que declara el ticket es la de este bloque.

```catala-metadata
declaration enumeration LgtInterruptiveActKind:
  # Art. 68: actos con eficacia interruptiva de los derechos del art. 66. Los apartados 1 a 4 dan una
  # lista distinta por derecho y los apartados 5 a 9 fijan los efectos del acto. La remisión del
  # tanto de culpa y la denuncia ante el Ministerio Fiscal son dos causas distintas y tienen dos
  # hitos distintos en el art. 68.7; el recurso ante la jurisdicción contencioso-administrativa es la
  # primera causa que ese párrafo nombra y también tiene el suyo. Son tres clases con tres efectos
  # distintos de las reclamaciones y recursos del apartado 1.b) (ADR 044 §2 y §5).
  -- AdministrationAssessmentAction
  -- ClaimOrAppealFiled
  -- ActDuringClaimOrAppeal
  -- ContentiousAdministrativeAppealFiled
  -- CriminalReferralToCriminalJurisdiction
  -- ProsecutorComplaintFiled
  -- JudicialStayOrder
  -- TaxpayerAssessmentAction
  -- AdministrationCollectionAction
  -- TaxpayerPaymentAction
  -- InsolvencyDeclaration
  -- CivilOrCriminalCollectionAction
  -- TaxpayerRefundRequest
  -- AdministrationRefundAction
  -- TaxpayerRectificationAction
  -- MutualAssistanceAct

declaration structure LgtInterruptiveAct:
  # Art. 68: cada acto interruptivo, con su fecha y su clase.
  data act_date content date
  data act_kind content LgtInterruptiveActKind

declaration enumeration LgtPrescriptionRestartState:
  # Art. 68: estado del reinicio del cómputo. `Restarted` es el reinicio con fecha; los cuatro
  # `Awaiting…` son los hitos del art. 68.7 que el expediente todavía no acredita; `AwaitingExpiryAccreditation`
  # es el vencimiento del plazo en curso sin acreditar (ausencia de evidencia no es plazo vivo);
  # `MilestoneBeforeAccreditedAct` es el hito acreditado que no puede reiniciar el cómputo de un acto
  # posterior; los tres últimos son los casos en que no hay fecha de reinicio que publicar.
  -- Restarted
  -- AwaitingFirmResolutionNotice
  -- AwaitingProsecutorFileReturn
  -- AwaitingInsolvencyConclusion
  -- AwaitingConvenioDebtExigibility
  -- AwaitingExpiryAccreditation
  -- MilestoneBeforeAccreditedAct
  -- NoInterruption
  -- NoChronologicalOrder
  -- PrescriptionAlreadyExpired

declaration enumeration LgtInterruptionExtension:
  # Art. 68.8 y 68.9: alcance de una interrupción acreditada. `Extends` es la regla del párrafo
  # primero del 68.8 y del 68.9; `DoesNotExtend` es la respuesta del precepto cuando el hecho o la
  # excepción del párrafo primero, segunda frase, la excluyen; e `IndeterminateNotAccredited` es el
  # caso en que el expediente no acredita el vencimiento del plazo en curso ni el orden de los actos,
  # de modo que no hay interrupción acreditada ni interrupción negada (ADR 054 §1 y §2).
  -- Extends
  -- DoesNotExtend
  -- IndeterminateNotAccredited

declaration scope LgtPrescriptionInterruption:
  # Arts. 68.1 a 68.9: qué actos interrumpen cada derecho, cuándo se reinicia el cómputo y a qué
  # obligados y obligaciones alcanza la interrupción. El reinicio del art. 68.7 empieza el día
  # siguiente al hito que la causa exige —la resolución firme, la notificación del Ministerio
  # Fiscal, la firmeza de la conclusión del concurso, la aprobación del convenio o la exigibilidad
  # de la deuda sometida a él— y nunca el día siguiente al acto mientras el hito no conste.
  input prescribed_right content Lgt_prescription_periods.LgtPrescribedRight
  input interruptive_acts content list of LgtInterruptiveAct
  input firm_resolution_notice_date content optional of date
  input prosecutor_file_return_notice_date content optional of date
  input insolvency_conclusion_firm_date content optional of date
  input convenio_approval_date content optional of date
  input debt_subject_to_convenio content boolean
  input convenio_debt_exigible_date content optional of date
  input prescription_expiry_date content optional of date
  input administrative_court_suspension_agreed content boolean
  input obligation_is_joint_shared content boolean
  input claim_limited_to_one_obligor content boolean
  input connected_obligations_with_different_taxation content boolean
  internal applicable_acts content list of LgtInterruptiveAct
  internal awaiting_state content LgtPrescriptionRestartState
  internal latest_milestone_date content optional of date
  internal prescription_expiry_accredited content boolean
  internal prescription_expired_before_last_act content boolean
  internal milestone_before_accredited_act content boolean
  internal interruption_accredited content boolean
  internal interruption_effect_indeterminate content boolean
  output interruptive_acts_count content integer
  output interruption_occurred content boolean
  output acts_chronologically_ordered content boolean
  output prescription_restart_date content optional of date
  output restart_state content LgtPrescriptionRestartState
  output restart_waits_for_firm_resolution content boolean
  output interruption_extends_to_other_obligors content LgtInterruptionExtension
  output interruption_extends_to_connected_obligations content LgtInterruptionExtension
```

```catala
scope LgtPrescriptionInterruption:
  # Contrato del llamador (art. 68.1 a 68.4): «El plazo de prescripción del derecho a que se refiere
  # el párrafo a) del artículo 66 … se interrumpe». Cada letra del art. 66 tiene su propia lista de
  # actos, y el art. 68.5 añade los actos de la asistencia mutua a las cuatro.
  # -- prescribed_right: el derecho del art. 66 cuyo plazo se interrumpe; elige la lista aplicable.
  # Contrato del llamador (art. 68): «las actuaciones a las que se refieren los apartados
  # anteriores», cada una con su fecha y su clase, en el orden en que el expediente las acredita.
  # -- interruptive_acts: los actos interruptivos acreditados en el expediente, con su fecha.
  # Contrato del llamador (art. 68.7, párrafo primero): «cuando la Administración tributaria reciba
  # la notificación de la resolución firme que ponga fin al proceso judicial o que levante la
  # paralización». Es el hito de la remisión del tanto de culpa y de las acciones civiles o penales
  # dirigidas al cobro, y no el de la denuncia.
  # -- firm_resolution_notice_date: fecha de la resolución firme que cierra el proceso judicial.
  # Contrato del llamador (art. 68.7, párrafo primero, segundo hito): «o cuando se reciba la
  # notificación del Ministerio Fiscal devolviendo el expediente». Es el hito propio de la denuncia
  # ante el Ministerio Fiscal; la notificación de otro expediente no es este hito.
  # -- prosecutor_file_return_notice_date: fecha de esa notificación del Ministerio Fiscal.
  # Contrato del llamador (art. 68.7, párrafo segundo): «cuando adquiera firmeza la resolución
  # judicial de conclusión del concurso».
  # -- insolvency_conclusion_firm_date: fecha de firmeza de la conclusión del concurso.
  # Contrato del llamador (art. 68.7, párrafo segundo, segunda frase): «Si se hubiere aprobado un
  # convenio, el plazo de prescripción se iniciará de nuevo en el momento de su aprobación para las
  # deudas tributarias no sometidas al mismo».
  # -- convenio_approval_date: fecha de aprobación del convenio concursal.
  # Contrato del llamador (art. 68.7, párrafo segundo, tercera frase): «Respecto de las deudas
  # tributarias sometidas al convenio concursal, el cómputo del plazo de prescripción se iniciará de
  # nuevo cuando aquéllas resulten exigibles al deudor».
  # -- debt_subject_to_convenio: la deuda cuyo plazo se computa está sometida al convenio.
  # -- convenio_debt_exigible_date: fecha en que esa deuda resulta exigible al deudor.
  # Contrato del llamador (art. 66 y art. 68): el último día del plazo que estaba corriendo antes del
  # último acto, compuesto con el plazo de W6-LGT-05 y, si hubo interrupciones, desde el reinicio
  # anterior. Sin ese vencimiento acreditado el módulo no puede saber si el acto interrumpió un plazo
  # vivo o uno ya extinguido, así que no publica reinicio (ADR 044 §3).
  # -- prescription_expiry_date: vencimiento del plazo en curso; `Absent` no es «plazo vivo».
  # Contrato del llamador (art. 68.7, párrafo tercero): «cuando no se hubiera acordado la suspensión
  # en vía contencioso-administrativa». Hecho positivo: sin suspensión acordada, el apartado 7 no se
  # aplica al plazo para exigir el pago (ADR 029 §2.2).
  # -- administrative_court_suspension_agreed: se ha acordado la suspensión en vía contencioso-administrativa.
  # Contrato del llamador (art. 68.8, párrafo primero): «si la obligación es mancomunada y solo se
  # reclama a uno de los obligados tributarios la parte que le corresponde».
  # -- obligation_is_joint_shared: la obligación es mancomunada.
  # -- claim_limited_to_one_obligor: la reclamación se limita a la parte de uno de los obligados.
  # Contrato del llamador (art. 68.9): «cuando en éstas se produzca o haya de producirse una
  # tributación distinta como consecuencia de la aplicación … de los criterios o elementos en los
  # que se fundamente la regularización».
  # -- connected_obligations_with_different_taxation: las obligaciones conexas tributarán distinto.

  # Art. 68.1 a 68.4: el filtro traduce las cuatro listas del precepto, apartado por apartado, y el
  # 68.5 añade la asistencia mutua a todas ellas. El módulo no valora la validez del acto: filtra por
  # clase y toma la fecha que el llamador entrega.
  definition applicable_acts equals
    list of act among interruptive_acts such that
      (match prescribed_right with pattern
       # Art. 68.1: acción de la Administración conducente al reconocimiento, regularización,
       # comprobación, inspección, aseguramiento y liquidación (letra a); reclamaciones y recursos,
       # actuaciones en su curso, remisión del tanto de culpa a la jurisdicción penal, denuncia ante
       # el Ministerio Fiscal y paralización judicial (letra b); actuación fehaciente del obligado
       # conducente a la liquidación (letra c).
       -- DetermineTaxDebtByAssessment:
          act.act_kind = AdministrationAssessmentAction
          or act.act_kind = ClaimOrAppealFiled
          or act.act_kind = ActDuringClaimOrAppeal
          or act.act_kind = ContentiousAdministrativeAppealFiled
          or act.act_kind = CriminalReferralToCriminalJurisdiction
          or act.act_kind = ProsecutorComplaintFiled
          or act.act_kind = JudicialStayOrder
          or act.act_kind = TaxpayerAssessmentAction
          or act.act_kind = MutualAssistanceAct
       # Art. 68.2: acción dirigida de forma efectiva a la recaudación (letra a); reclamaciones y
       # recursos, actuaciones en su curso, declaración del concurso, acciones civiles o penales
       # dirigidas al cobro y paralización judicial (letra b); pago o extinción (letra c).
       -- EnforcePaymentOfLiquidatedDebt:
          act.act_kind = AdministrationCollectionAction
          or act.act_kind = ClaimOrAppealFiled
          or act.act_kind = ActDuringClaimOrAppeal
          or act.act_kind = ContentiousAdministrativeAppealFiled
          or act.act_kind = InsolvencyDeclaration
          or act.act_kind = CivilOrCriminalCollectionAction
          or act.act_kind = JudicialStayOrder
          or act.act_kind = TaxpayerPaymentAction
          or act.act_kind = MutualAssistanceAct
       # Art. 68.3: actuación fehaciente del obligado que pretenda la devolución, el reembolso o la
       # rectificación de su autoliquidación (letra a) e interposición, tramitación o resolución de
       # reclamaciones o recursos (letra b). Ningún acto de la Administración interrumpe este derecho.
       -- RequestRefunds:
          act.act_kind = TaxpayerRefundRequest
          or act.act_kind = TaxpayerRectificationAction
          or act.act_kind = ClaimOrAppealFiled
          or act.act_kind = ActDuringClaimOrAppeal
          or act.act_kind = ContentiousAdministrativeAppealFiled
          or act.act_kind = MutualAssistanceAct
       # Art. 68.4: acción de la Administración dirigida a efectuar la devolución o el reembolso
       # (letra a); actuación fehaciente del obligado que exija el pago de la devolución o el
       # reembolso (letra b); reclamaciones o recursos (letra c).
       -- ObtainRefunds:
          act.act_kind = AdministrationRefundAction
          or act.act_kind = TaxpayerRefundRequest
          or act.act_kind = ClaimOrAppealFiled
          or act.act_kind = ActDuringClaimOrAppeal
          or act.act_kind = ContentiousAdministrativeAppealFiled
          or act.act_kind = MutualAssistanceAct)

  # Art. 68: cuántos actos de la lista interrumpen el derecho computado. La lista vacía —y la lista
  # en la que ningún acto es de la clase que el derecho admite— devuelve cero: el módulo no inventa
  # una interrupción que no consta.
  definition interruptive_acts_count equals number of applicable_acts

  # Art. 68: hay interrupción cuando hay al menos un acto interruptivo.
  definition interruption_occurred equals interruptive_acts_count > 0

  # Art. 68.6: el reinicio se cuenta desde el acto más reciente, y `List.last_element` devuelve el
  # último de la lista. La comprobación recorre la lista entera por pares consecutivos: ningún acto
  # es anterior al que le precede. Que el último sea un máximo no basta —una lista `2023, 2021, 2024`
  # lo tendría por último sin estar ordenada—, y el módulo no reordena el expediente por su cuenta:
  # si la comprobación falla, no se calcula ninguna fecha (`NoChronologicalOrder`) y el llamador
  # entrega la lista en el orden en que los actos constan (ADR 044 §1).
  definition acts_chronologically_ordered equals
    number of (list of position among
      (List.sequence of 1, number of applicable_acts) such that
        (match (List.nth_element of applicable_acts, position) with pattern
         -- Absent: false
         -- Present content earlier:
            (match (List.nth_element of applicable_acts, (position + 1)) with pattern
             -- Absent: false
             -- Present content later: earlier.act_date > later.act_date)))
    = 0

  # Art. 68.7: el reinicio espera a un hito procesal cuando el último acto interruptivo es la
  # remisión del tanto de culpa a la jurisdicción penal, la denuncia ante el Ministerio Fiscal, las
  # acciones civiles o penales dirigidas al cobro, la comunicación judicial de paralización o la
  # declaración de concurso. Los demás actos reinician el cómputo al día siguiente (art. 68.6).
  # Párrafo tercero: con el derecho a exigir el pago y sin suspensión acordada en vía
  # contencioso-administrativa, el apartado 7 no se aplica y rige el apartado 6 (ADR 029 §2.2).
  definition restart_waits_for_firm_resolution equals
    match (List.last_element of applicable_acts) with pattern
    -- Absent: false
    -- Present content act:
       (act.act_kind = CivilOrCriminalCollectionAction
        or act.act_kind = ContentiousAdministrativeAppealFiled
        or act.act_kind = CriminalReferralToCriminalJurisdiction
        or act.act_kind = ProsecutorComplaintFiled
        or act.act_kind = JudicialStayOrder
        or act.act_kind = InsolvencyDeclaration)
       # Art. 68.7, párrafo tercero: la exclusión alcanza solo al plazo para exigir el pago. Con el
       # derecho b) el diferimiento exige la suspensión acordada; con los derechos a), c) y d) rige
       # siempre, porque el precepto no los exceptúa (ADR 044 §5).
       and (prescribed_right = DetermineTaxDebtByAssessment
            or prescribed_right = RequestRefunds
            or prescribed_right = ObtainRefunds
            or administrative_court_suspension_agreed)

  # Art. 68.7: el hito que la causa exige, y solo el de esa causa. El párrafo primero da a la
  # remisión del tanto de culpa la resolución firme que pone fin al proceso judicial y a la denuncia
  # ante el Ministerio Fiscal la notificación que devuelve el expediente: una notificación del
  # Fiscal de otro expediente no es el hito de una remisión del tanto de culpa, y el módulo ya no
  # elige entre las dos fechas porque cada clase tiene la suya (ADR 044 §2). El párrafo segundo
  # distingue la firmeza de la conclusión del concurso, la aprobación del convenio para las deudas
  # no sometidas y la exigibilidad de la deuda sometida al convenio.
  definition latest_milestone_date equals
    match (List.last_element of applicable_acts) with pattern
    -- Absent: Absent
    -- Present content act:
       (if act.act_kind = InsolvencyDeclaration then
          (if debt_subject_to_convenio then convenio_debt_exigible_date
           else (match convenio_approval_date with pattern
                 -- Absent: insolvency_conclusion_firm_date
                 -- Present content approval: Present content approval))
        else
          (if act.act_kind = ProsecutorComplaintFiled then prosecutor_file_return_notice_date
           else firm_resolution_notice_date))

  # Estado de espera: a qué hito hay que esperar cuando el reinicio no es el día siguiente al acto.
  # Se calcula en paralelo a la fecha —`Restarted` exactamente cuando el hito de esa causa consta—
  # para que la salida de fecha y su estado no puedan decir cosas distintas.
  definition awaiting_state equals
    match (List.last_element of applicable_acts) with pattern
    -- Absent: NoInterruption
    -- Present content act:
       (if act.act_kind = InsolvencyDeclaration then
          (if debt_subject_to_convenio then
             (match convenio_debt_exigible_date with pattern
              -- Absent: AwaitingConvenioDebtExigibility
              -- Present content exigible: Restarted)
           else (match convenio_approval_date with pattern
                 -- Absent:
                    (match insolvency_conclusion_firm_date with pattern
                     -- Absent: AwaitingInsolvencyConclusion
                     -- Present content conclusion: Restarted)
                 -- Present content approval: Restarted))
        else
          (if act.act_kind = ProsecutorComplaintFiled then
             (match prosecutor_file_return_notice_date with pattern
              -- Absent: AwaitingProsecutorFileReturn
              -- Present content notice: Restarted)
           else
             (if act.act_kind = ContentiousAdministrativeAppealFiled
                 or act.act_kind = CriminalReferralToCriminalJurisdiction
                 or act.act_kind = CivilOrCriminalCollectionAction
                 or act.act_kind = JudicialStayOrder then
                (match firm_resolution_notice_date with pattern
                 -- Absent: AwaitingFirmResolutionNotice
                 -- Present content firm: Restarted)
              else Restarted)))

  # Art. 66 con el art. 68: el vencimiento del plazo en curso es el hecho que decide si el acto
  # interrumpió un plazo vivo. Sin él acreditado la pregunta no tiene respuesta y el módulo no la
  # supone: la ausencia de evidencia no es prueba de que el plazo siguiera abierto (ADR 044 §3).
  definition prescription_expiry_accredited equals
    match prescription_expiry_date with pattern
    -- Absent: false
    -- Present content expiry: true

  # Art. 66 con el art. 68: un acto posterior al vencimiento no interrumpe un derecho ya extinguido.
  # El vencimiento lo compone el llamador con el plazo del art. 66 y el módulo solo lo compara.
  definition prescription_expired_before_last_act equals
    match prescription_expiry_date with pattern
    -- Absent: false
    -- Present content expiry:
       (match (List.last_element of applicable_acts) with pattern
        -- Absent: false
        -- Present content act: act.act_date > expiry)

  # Art. 68.7: el hito tiene que ser posterior al acto cuya interrupción cierra el cómputo. Un hito
  # anterior no reinicia nada: no puede ser el día desde el que vuelve a contarse un plazo que
  # empieza después de él, así que el reinicio queda indeterminado en vez de publicarse con una
  # fecha que la ley no autoriza (ADR 044 §2).
  definition milestone_before_accredited_act equals
    match latest_milestone_date with pattern
    -- Absent: false
    -- Present content milestone:
       (match (List.last_element of applicable_acts) with pattern
        -- Absent: false
        -- Present content act: milestone < act.act_date)

  # Art. 68: la fecha de reinicio y su estado. La fecha es `optional` porque el apartado 7 no
  # autoriza a reiniciar el día siguiente al acto mientras la resolución no conste, y porque sin
  # interrupción, con el orden roto, con el vencimiento del plazo sin acreditar, con un hito anterior
  # al acto o con el plazo ya vencido no hay reinicio que publicar. La rama `Absent` de cada `match`
  # es la respuesta del precepto, no un relleno (ADR 043 §1 y ADR 044 §1 y §3).
  definition restart_state equals
    if not acts_chronologically_ordered then NoChronologicalOrder
    else (if not interruption_occurred then NoInterruption
          else (if not prescription_expiry_accredited then AwaitingExpiryAccreditation
                else (if prescription_expired_before_last_act then PrescriptionAlreadyExpired
                      else (if not restart_waits_for_firm_resolution then Restarted
                            else (if milestone_before_accredited_act then
                                    MilestoneBeforeAccreditedAct
                                  else awaiting_state)))))

  definition prescription_restart_date equals
    if not acts_chronologically_ordered then Absent
    else (if not interruption_occurred then Absent
          else (if not prescription_expiry_accredited then Absent
                else (if prescription_expired_before_last_act then Absent
                      else (if not restart_waits_for_firm_resolution then
                              (match (List.last_element of applicable_acts) with pattern
                               -- Absent: Absent
                               -- Present content act:
                                  Present content (Date.add_round_down of act.act_date, 1 day))
                            else (if milestone_before_accredited_act then Absent
                                  else (match latest_milestone_date with pattern
                                        -- Absent: Absent
                                        -- Present content milestone:
                                           Present content (Date.add_round_down of milestone, 1 day)))))))

  # Art. 68.8 y 68.9: la interrupción está acreditada cuando hay un acto interruptivo aplicable, la
  # lista viene ordenada, el vencimiento del plazo en curso consta y el último acto no es posterior a
  # ese vencimiento. Es el único hecho del que el módulo deduce un efecto: sin actos no hay
  # interrupción y con el plazo ya extinguido tampoco (ADR 054 §1).
  definition interruption_accredited equals
    interruption_occurred
      and acts_chronologically_ordered
      and prescription_expiry_accredited
      and not prescription_expired_before_last_act

  # Art. 66 con el art. 68: cuando hay actos pero el expediente no acredita el vencimiento del plazo
  # en curso —o no acredita el orden de los actos, y entonces no se sabe cuál es el último—, el efecto
  # no se afirma ni se niega. La ausencia de prueba no es prueba de que el plazo estuviera vivo, así
  # que el módulo responde `IndeterminateNotAccredited` y no un `false` que pasaría por respuesta del
  # precepto (ADR 054 §2).
  definition interruption_effect_indeterminate equals
    interruption_occurred
      and (not acts_chronologically_ordered or not prescription_expiry_accredited)

  # Art. 68.8, párrafo primero: «Interrumpido el plazo de prescripción para un obligado tributario,
  # dicho efecto se extiende a todos los demás obligados, incluidos los responsables». La regla solo
  # se afirma sobre una interrupción acreditada: con el plazo ya extinguido no hubo interrupción que
  # extender y con el vencimiento sin acreditar el alcance no consta (ADR 054 §1 y §2).
  label art_68_8_extension_a_los_demas_obligados
  definition interruption_extends_to_other_obligors equals
    if interruption_effect_indeterminate then IndeterminateNotAccredited
    else (if interruption_accredited then Extends else DoesNotExtend)

  # Art. 68.8, párrafo primero, segunda frase: «No obstante, si la obligación es mancomunada y solo
  # se reclama a uno de los obligados tributarios la parte que le corresponde, el plazo no se
  # interrumpe para los demás». Es la excepción legal de la regla anterior y se encadena como tal,
  # sin condición negativa en la definición base (AGENTS.md §1.2).
  label art_68_8_excepcion_obligacion_mancomunada_parcial
  exception art_68_8_extension_a_los_demas_obligados
  definition interruption_extends_to_other_obligors
  under condition obligation_is_joint_shared and claim_limited_to_one_obligor
  consequence equals DoesNotExtend

  # Art. 68.9: la interrupción del derecho a liquidar «determinará, asimismo, la interrupción del
  # plazo de prescripción de los derechos a que se refieren las letras a) y c) … relativas a las
  # obligaciones tributarias conexas … cuando en éstas se produzca o haya de producirse una
  # tributación distinta». El supuesto del apartado —derecho a) y tributación distinta— se decide
  # primero: si no concurre, el apartado no alcanza a la obligación conexa y la respuesta es
  # `DoesNotExtend` aunque el vencimiento del plazo no conste, porque no es una extensión sin prueba
  # sino una regla que no llega. Solo dentro del supuesto la falta de acreditación vuelve el resultado
  # indeterminado (ADR 054 §1 y §2).
  definition interruption_extends_to_connected_obligations equals
    if prescribed_right = DetermineTaxDebtByAssessment
        and connected_obligations_with_different_taxation then
      (if interruption_effect_indeterminate then IndeterminateNotAccredited
       else (if interruption_accredited then Extends else DoesNotExtend))
    else DoesNotExtend
```
