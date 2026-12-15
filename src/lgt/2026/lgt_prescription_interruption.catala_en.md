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
  publica la fecha en que se reinicia el cómputo y el alcance del efecto a los demás obligados y a
  las obligaciones conexas.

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
  vuelve a poner el contador a cero, de modo que la que manda es la más reciente y la fecha
  publicada nunca es anterior a la del último acto interruptivo. Se lee con `List.last_element`
  sobre la lista ya filtrada.
- Sin actos interruptivos no hay interrupción y no hay reinicio que publicar: la salida devuelve
  `initial_prescription_start_date`, el día inicial del art. 67 que entrega el llamador, para no
  inventar una interrupción que no consta.

## 8. El reinicio que espera una resolución firme (art. 68.7)

7\. Cuando el plazo de prescripción se hubiera interrumpido por la interposición del recurso ante la jurisdicción contencioso-administrativa, por el ejercicio de acciones civiles o penales, por la remisión del tanto de culpa a la jurisdicción competente o la presentación de denuncia ante el Ministerio Fiscal o por la recepción de una comunicación judicial de paralización del procedimiento, el cómputo del plazo de prescripción se iniciará de nuevo cuando la Administración tributaria reciba la notificación de la resolución firme que ponga fin al proceso judicial o que levante la paralización, o cuando se reciba la notificación del Ministerio Fiscal devolviendo el expediente.

Cuando el plazo de prescripción se hubiera interrumpido por la declaración de concurso del deudor, el cómputo se iniciará de nuevo cuando adquiera firmeza la resolución judicial de conclusión del concurso. Si se hubiere aprobado un convenio, el plazo de prescripción se iniciará de nuevo en el momento de su aprobación para las deudas tributarias no sometidas al mismo. Respecto de las deudas tributarias sometidas al convenio concursal, el cómputo del plazo de prescripción se iniciará de nuevo cuando aquéllas resulten exigibles al deudor.

Lo dispuesto en este apartado no será aplicable al plazo de prescripción del derecho de la Administración tributaria para exigir el pago cuando no se hubiera acordado la suspensión en vía contencioso-administrativa.

- **Modelado.** `restart_waits_for_firm_resolution` publica que el reinicio no es el día siguiente al
  acto sino la fecha de una resolución que aún no consta: es verdadero cuando el último acto
  interruptivo es la remisión del tanto de culpa o la denuncia
  (`CriminalReferralOrProsecutorComplaint`), las acciones civiles o penales dirigidas al cobro
  (`CivilOrCriminalCollectionAction`), la comunicación judicial de paralización
  (`JudicialStayOrder`) o la declaración de concurso del deudor (`InsolvencyDeclaration`).
- Art. 68.7, párrafo tercero: «Lo dispuesto en este apartado no será aplicable al plazo de
  prescripción del derecho de la Administración tributaria para exigir el pago cuando no se hubiera
  acordado la suspensión en vía contencioso-administrativa». El hecho entra como booleano positivo
  del llamador, `administrative_court_suspension_agreed`, y el módulo lo niega al aplicarlo: con el
  derecho a exigir el pago (`EnforcePaymentOfLiquidatedDebt`) y sin suspensión acordada, el
  apartado 7 no se aplica, rige el apartado 6 y `restart_waits_for_firm_resolution` es falso
  (ADR 029 §2.2). Para el derecho a liquidar el booleano es irrelevante y el diferimiento rige
  siempre.
- `prescription_restart_date` pasa entonces a ser el día siguiente a la fecha de la resolución firme
  que pone fin al proceso judicial o levanta la paralización (`firm_resolution_notice_date`) o a la
  de firmeza de la resolución judicial de conclusión del concurso
  (`insolvency_conclusion_firm_date`). La fecha se elige por la causa que interrumpió —la
  declaración de concurso usa la firmeza de la conclusión y las demás el párrafo primero—, no por
  cuál de las dos opcionales venga rellena, y se le suma un día: el apartado 7 reinicia el mismo
  plazo del art. 67, cuyo día inicial es el siguiente (ADR 029 §2.1). Las dos fechas son
  `optional of date` porque son fechas de un procedimiento ajeno a `sources/`. Si no consta la que
  corresponde al acto, la salida vuelve a la regla del apartado 6 —el día siguiente al último acto—
  para no inventar una fecha procesal, y `restart_waits_for_firm_resolution` sigue diciendo que el
  reinicio está pendiente (ADR 029 §2.4).
- El recurso ante la jurisdicción contencioso-administrativa del párrafo primero no tiene clase
  propia en la enumeración congelada. `ClaimOrAppealFiled` es «la interposición de reclamaciones o
  recursos de cualquier clase», así que cubre también el recurso judicial, y el módulo le aplica el
  reinicio del apartado 6 al día siguiente, no el del párrafo primero; separar las dos cosas exige
  una clase nueva y un recongelado de la spec, y queda como duda abierta del cierre (ADR 029 §2.4).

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
- La regla base es `interruption_occurred`: sin interrupción no hay efecto que extender, y el
  silencio del llamador no se convierte en una interrupción presunta.
- Los párrafos segundo y tercero se transcriben y no se modelan: el segundo reparte la interrupción
  entre varias deudas de un mismo obligado —la interfaz no recibe las deudas— y el tercero extiende
  el efecto de la **suspensión**, que es una causa distinta de la interrupción y una entrada del
  art. 66.b) que este ticket no recibe.

## 10. Las obligaciones tributarias conexas (art. 68.9)

9\. La interrupción del plazo de prescripción del derecho a que se refiere la letra a) del artículo 66 de esta Ley relativa a una obligación tributaria determinará, asimismo, la interrupción del plazo de prescripción de los derechos a que se refieren las letras a) y c) del citado artículo relativas a las obligaciones tributarias conexas del propio obligado tributario cuando en éstas se produzca o haya de producirse una tributación distinta como consecuencia de la aplicación, ya sea por la Administración Tributaria o por los obligados tributarios, de los criterios o elementos en los que se fundamente la regularización de la obligación con la que estén relacionadas las obligaciones tributarias conexas.

A efectos de lo dispuesto en este apartado, se entenderá por obligaciones tributarias conexas aquellas en las que alguno de sus elementos resulten afectados o se determinen en función de los correspondientes a otra obligación o período distinto.

- **Modelado.** `interruption_extends_to_connected_obligations` es verdadero cuando el derecho
  computado es la letra a) —el único desde el que el apartado propaga el efecto—, la interrupción
  consta y el llamador declara que en las obligaciones conexas «se produzca o haya de producirse una
  tributación distinta como consecuencia de la aplicación … de los criterios o elementos en los que
  se fundamente la regularización»: ese hecho es
  `connected_obligations_with_different_taxation`.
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
  por clase y toma la fecha que el llamador le da.
- `initial_prescription_start_date` — el día inicial del cómputo del art. 67 que publica W6-LGT-06,
  que es la fecha que se devuelve cuando no consta ningún acto interruptivo.
- `firm_resolution_notice_date` — la fecha en que la Administración recibe la notificación de la
  resolución firme que pone fin al proceso judicial o levanta la paralización (art. 68.7, párrafo
  primero); `Absent` cuando la interrupción no es de las de ese párrafo.
- `insolvency_conclusion_firm_date` — la fecha en que adquiere firmeza la resolución judicial de
  conclusión del concurso (art. 68.7, párrafo segundo); `Absent` cuando no hubo declaración de
  concurso.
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
- `prescription_restart_date` — el día siguiente al último acto interruptivo (art. 68.6), el día
  siguiente a la fecha de la resolución firme o de la firmeza del concurso cuando el reinicio
  espera a una de ellas (art. 68.7) o, sin actos interruptivos, el día inicial del art. 67 que
  entra por `initial_prescription_start_date`.
- `restart_waits_for_firm_resolution` — que el reinicio dependa de una resolución que aún no consta
  (art. 68.7). Es falso para el derecho a exigir el pago cuando no se acordó la suspensión en vía
  contencioso-administrativa (art. 68.7, párrafo tercero).
- `interruption_extends_to_other_obligors` — la regla del art. 68.8, párrafo primero, con su
  excepción de la obligación mancomunada reclamada en parte.
- `interruption_extends_to_connected_obligations` — el efecto del art. 68.9 sobre los derechos a) y
  c) de las obligaciones conexas.

## 12. Notas de modelado

- No hay importes: el módulo no usa `money` ni `decimal`, y la única operación aritmética es sumar
  un día a una fecha. No hay cadena que convertir a `money` ni redondeo que aplicar (ADR 003 §3.d).
- No hay divisores: `zero_divisor_fields` está vacío y el módulo no divide por ningún campo.
- El ticket no declara `boundary_thresholds`: el art. 68 no fija importes ni porcentajes, así que no
  hay literales `u-0.01` / `u+0.01` que probar. Las fronteras que sí tienen dos lados son las de la
  lista de actos —vacía y de un solo elemento— y las de la fecha, y los tests las cubren en fin de
  mes, en 28 de febrero de un año común y en el 29 de febrero bisiesto.
- Las listas se recorren con `list of … such that`, `number of` y `List.last_element`; no se
  inventan campos de estado ni se ordena la lista, porque la regla del precepto es de fecha del
  acto, no de posición.

## 13. La `catala-metadata` congelada por el Planner

La spec congelada del ticket (`docs/wave6_backlog/lgt_deuda.json`, huella
`58b60903a75c6ca1d8e4879727f0ba6787d259a1b773a8480fd87e566b2ca8c6`, recongelada por el
ADR 029 §2.2) se pega completa y sin cambios. No lleva sub-scopes comentados: el único `scope` del
ticket es `LgtPrescriptionInterruption`, y los tipos y las entradas son exactamente los que
implementa el bloque `catala` de más abajo.

```catala-metadata
declaration enumeration LgtInterruptiveActKind:
  # Art. 68: actos con eficacia interruptiva de los derechos del art. 66. Los apartados 1 a 4 dan una
  # lista distinta por derecho y los apartados 5 a 9 fijan los efectos del acto.
  -- AdministrationAssessmentAction
  -- ClaimOrAppealFiled
  -- ActDuringClaimOrAppeal
  -- CriminalReferralOrProsecutorComplaint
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

declaration scope LgtPrescriptionInterruption:
  # Arts. 68.1 a 68.9: qué actos interrumpen cada derecho, cuándo se reinicia el cómputo y a qué
  # obligados y obligaciones alcanza la interrupción. El reinicio de los supuestos del art. 68.7
  # empieza el día siguiente a la resolución firme o a la firmeza de la conclusión del concurso, y
  # el apartado 7 no se aplica al plazo de la Administración para exigir el pago si no se acordó la
  # suspensión en vía contencioso-administrativa.
  input prescribed_right content Lgt_prescription_periods.LgtPrescribedRight
  input interruptive_acts content list of LgtInterruptiveAct
  input initial_prescription_start_date content date
  input firm_resolution_notice_date content optional of date
  input insolvency_conclusion_firm_date content optional of date
  input administrative_court_suspension_agreed content boolean
  input obligation_is_joint_shared content boolean
  input claim_limited_to_one_obligor content boolean
  input connected_obligations_with_different_taxation content boolean
  internal applicable_acts content list of LgtInterruptiveAct
  output interruptive_acts_count content integer
  output interruption_occurred content boolean
  output prescription_restart_date content date
  output restart_waits_for_firm_resolution content boolean
  output interruption_extends_to_other_obligors content boolean
  output interruption_extends_to_connected_obligations content boolean
```

```catala
scope LgtPrescriptionInterruption:
  # Contrato del llamador (art. 68.1 a 68.4): «El plazo de prescripción del derecho a que se refiere
  # el párrafo a) del artículo 66 … se interrumpe». Cada letra del art. 66 tiene su propia lista de
  # actos, y el art. 68.5 añade los actos de la asistencia mutua a las cuatro.
  # -- prescribed_right: el derecho del art. 66 cuyo plazo se interrumpe; elige la lista aplicable.
  # Contrato del llamador (art. 68): «las actuaciones a las que se refieren los apartados
  # anteriores», cada una con su fecha y su clase.
  # -- interruptive_acts: los actos interruptivos acreditados en el expediente, con su fecha.
  # Contrato del llamador (art. 67 y art. 66.6): el día en que empezó a contarse el plazo cuando
  # todavía no consta ninguna interrupción; lo publica W6-LGT-06.
  # -- initial_prescription_start_date: día inicial del cómputo del art. 67.
  # Contrato del llamador (art. 68.7, párrafo primero): «cuando la Administración tributaria reciba
  # la notificación de la resolución firme que ponga fin al proceso judicial o que levante la
  # paralización». Fecha procesal, fuera de `sources/`.
  # -- firm_resolution_notice_date: fecha de la resolución firme que cierra el proceso judicial.
  # Contrato del llamador (art. 68.7, párrafo segundo): «cuando adquiera firmeza la resolución
  # judicial de conclusión del concurso». Fecha concursal, fuera de `sources/`.
  # -- insolvency_conclusion_firm_date: fecha de firmeza de la conclusión del concurso.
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
       # actuaciones en su curso, remisión del tanto de culpa o denuncia y paralización judicial
       # (letra b); actuación fehaciente del obligado conducente a la liquidación (letra c).
       -- DetermineTaxDebtByAssessment:
          act.act_kind = AdministrationAssessmentAction
          or act.act_kind = ClaimOrAppealFiled
          or act.act_kind = ActDuringClaimOrAppeal
          or act.act_kind = CriminalReferralOrProsecutorComplaint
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
          or act.act_kind = MutualAssistanceAct
       # Art. 68.4: acción de la Administración dirigida a efectuar la devolución o el reembolso
       # (letra a); actuación fehaciente del obligado que exija el pago de la devolución o el
       # reembolso (letra b); reclamaciones o recursos (letra c).
       -- ObtainRefunds:
          act.act_kind = AdministrationRefundAction
          or act.act_kind = TaxpayerRefundRequest
          or act.act_kind = ClaimOrAppealFiled
          or act.act_kind = ActDuringClaimOrAppeal
          or act.act_kind = MutualAssistanceAct)

  # Art. 68: cuántos actos de la lista interrumpen el derecho computado. La lista vacía —y la lista
  # en la que ningún acto es de la clase que el derecho admite— devuelve cero: el módulo no inventa
  # una interrupción que no consta.
  definition interruptive_acts_count equals number of applicable_acts

  # Art. 68: hay interrupción cuando hay al menos un acto interruptivo.
  definition interruption_occurred equals interruptive_acts_count > 0

  # Art. 68.7: el reinicio espera a una resolución firme cuando el último acto interruptivo es la
  # remisión del tanto de culpa o la denuncia, las acciones civiles o penales dirigidas al cobro, la
  # comunicación judicial de paralización o la declaración de concurso. Los demás actos reinician el
  # cómputo al día siguiente (art. 68.6).
  # Párrafo tercero: «Lo dispuesto en este apartado no será aplicable al plazo de prescripción del
  # derecho de la Administración tributaria para exigir el pago cuando no se hubiera acordado la
  # suspensión en vía contencioso-administrativa». El hecho entra en positivo por
  # `administrative_court_suspension_agreed` y aquí se niega: con el derecho b) y sin suspensión,
  # no hay diferimiento y rige el apartado 6 (ADR 029 §2.2).
  definition restart_waits_for_firm_resolution equals
    match (List.last_element of applicable_acts) with pattern
    -- Absent: false
    -- Present content act:
       (act.act_kind = CivilOrCriminalCollectionAction
        or act.act_kind = CriminalReferralOrProsecutorComplaint
        or act.act_kind = JudicialStayOrder
        or act.act_kind = InsolvencyDeclaration)
       and (prescribed_right = DetermineTaxDebtByAssessment
            or administrative_court_suspension_agreed)

  # Art. 68.6 con el art. 5.1 del Código Civil: «Producida la interrupción, se iniciará de nuevo el
  # cómputo del plazo», y se inicia el día siguiente al último acto interruptivo (ADR 003 §2.1).
  # Art. 68.7: si el reinicio espera a una resolución firme, la fecha se elige por la causa que
  # interrumpió —la declaración de concurso usa la firmeza de la conclusión y los demás supuestos la
  # notificación de la resolución firme— y se le suma un día, porque el apartado reinicia el mismo
  # plazo del art. 67 (ADR 029 §2.1, §2.4 y §2.6). Si no consta la fecha de la causa, se vuelve a la
  # regla del 68.6 para no inventar una fecha procesal. Sin actos interruptivos se devuelve el día
  # inicial del art. 67 que entrega el llamador.
  definition prescription_restart_date equals
    let day_after_last_act equals
      (match (List.last_element of applicable_acts) with pattern
       -- Absent: initial_prescription_start_date
       -- Present content act: Date.add_round_down of act.act_date, 1 day)
    in
    if restart_waits_for_firm_resolution then
      let last_act_is_insolvency equals
        (match (List.last_element of applicable_acts) with pattern
         -- Absent: false
         -- Present content act: act.act_kind = InsolvencyDeclaration)
      in
      if last_act_is_insolvency then
        (match insolvency_conclusion_firm_date with pattern
         -- Absent: day_after_last_act
         -- Present content firm_date: Date.add_round_down of firm_date, 1 day)
      else
        (match firm_resolution_notice_date with pattern
         -- Absent: day_after_last_act
         -- Present content firm_date: Date.add_round_down of firm_date, 1 day)
    else day_after_last_act

  # Art. 68.8, párrafo primero: «Interrumpido el plazo de prescripción para un obligado tributario,
  # dicho efecto se extiende a todos los demás obligados, incluidos los responsables». Es la regla
  # base, y sin interrupción no hay efecto que extender.
  label art_68_8_extension_a_los_demas_obligados
  definition interruption_extends_to_other_obligors equals interruption_occurred

  # Art. 68.8, párrafo primero, segunda frase: «No obstante, si la obligación es mancomunada y solo
  # se reclama a uno de los obligados tributarios la parte que le corresponde, el plazo no se
  # interrumpe para los demás». Es la excepción legal de la regla anterior y se encadena como tal,
  # sin condición negativa en la definición base (AGENTS.md §1.2).
  label art_68_8_excepcion_obligacion_mancomunada_parcial
  exception art_68_8_extension_a_los_demas_obligados
  definition interruption_extends_to_other_obligors
  under condition obligation_is_joint_shared and claim_limited_to_one_obligor
  consequence equals false

  # Art. 68.9: la interrupción del derecho a liquidar «determinará, asimismo, la interrupción del
  # plazo de prescripción de los derechos a que se refieren las letras a) y c) … relativas a las
  # obligaciones tributarias conexas … cuando en éstas se produzca o haya de producirse una
  # tributación distinta».
  definition interruption_extends_to_connected_obligations equals
    interruption_occurred
      and prescribed_right = DetermineTaxDebtByAssessment
      and connected_obligations_with_different_taxation
```
