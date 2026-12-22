# ADR-044: Segundo recongelado de la ruta LGT de deuda — orden completa, vencimiento acreditado y las dos causas del art. 68.7.b)

- **Fecha:** 2026-12-15
- **Estado:** Aceptado (revisión personal de la PR #52, revisión `6356628204`)
- **Ámbito:** `W6-LGT-07` (`Lgt_prescription_interruption`), art. 68 de la LGT 58/2003. No toca
  `W6-LGT-01`, `W6-LGT-02` ni `W6-LGT-06`.
- **Sustituye en parte a:** `docs/ADR/043-recongelado-lgt-deuda-art68-art67-art26.md` §1 y §2, que
  siguen vigentes en todo lo demás.
- **Lo completa:** `docs/ADR/054-recongelado-lgt07-alcance-del-efecto.md`, que recongela el alcance
  del efecto del art. 68.8 y 68.9 (`LgtInterruptionExtension`) sobre la interrupción acreditada de
  este ADR §1 y §3. Nada de lo que este ADR fija sobre el orden, el vencimiento o los hitos del
  art. 68.7 cambia.
- **Fuente única:** `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
  `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), art. 68 en las líneas 1368-1418 y art. 66 en las
  líneas 1316-1324. Ninguna cita de este ADR viene de otra parte que de ese fichero.

## Contexto: lo que la revisión `6356628204` dejó abierto

El cierre de la revisión `6355466491` (ADR 043) arregló que el reinicio no se fabricase cuando el hito
del art. 68.7 no consta. La revisión `6356628204` acepta esa parte y señala tres defectos que quedan:

1. **`acts_chronologically_ordered` no comprueba el orden.** Publicaba «ningún acto acreditado es
   posterior al último», que es cierto para la lista `2023, 2021, 2024` aunque la lista no esté
   ordenada. El nombre promete una cosa y la definición publica otra.
2. **Un vencimiento `Absent` se leía como «plazo vivo».** `prescription_expired_before_last_act`
   devolvía `false` sin vencimiento, así que el módulo reiniciaba el cómputo de un plazo cuya
   extinción no constaba: eso es resucitar deuda con la ausencia de evidencia.
3. **Una sola clase agrupaba dos causas con dos hitos.** `CriminalReferralOrProsecutorComplaint`
   reunía la remisión del tanto de culpa y la denuncia ante el Ministerio Fiscal, y el módulo elegía
   entre la resolución firme y la notificación del Fiscal según cuál constase: podía tomar la
   notificación de un expediente ajeno al proceso.

El Coder de la PR #52 ya había declarado los tres como dudas abiertas (`W6-LGT-07__coder.json`): la
comprobación de orden era «necesaria y no suficiente» y la clase agrupada exigía «un constructor
nuevo». Este ADR cierra las tres dudas con un recongelado acotado.

## Decisión 1 — El orden se comprueba en la lista entera (§1)

`acts_chronologically_ordered` recorre la lista por pares consecutivos con `List.sequence` y
`List.nth_element`: ningún acto es anterior al que le precede. La lista `2023, 2021, 2024` publica
`false` y el estado es `NoChronologicalOrder`, sin fecha de reinicio.

- El módulo **no reordena** el expediente. El orden de los actos es una presentación del expediente,
  no un hecho jurídico que el motor pueda elegir: si la lista llega desordenada, la garantía que el
  art. 68.6 necesita —que el último sea el más reciente— no consta, y el módulo lo declara en lugar
  de suponerlo.
- `List.last_element` sigue leyéndose, pero ahora sobre una lista cuya ordenación está comprobada.
  No se usa a ciegas en ninguna rama.

## Decisión 2 — El hito es el de la causa, y no puede ser anterior al acto (§2)

La enumeración `LgtInterruptiveActKind` sustituye `CriminalReferralOrProsecutorComplaint` por dos
clases, con el hito que el art. 68.7, párrafo primero, da a cada una:

| Clase | Precepto | Hito |
| :--- | :--- | :--- |
| `ContentiousAdministrativeAppealFiled` | art. 68.7, párrafo primero: «la interposición del recurso ante la jurisdicción contencioso-administrativa» | «la notificación de la resolución firme que ponga fin al proceso judicial» |
| `CriminalReferralToCriminalJurisdiction` | art. 68.1.b): «la remisión del tanto de culpa a la jurisdicción penal» | «la notificación de la resolución firme que ponga fin al proceso judicial» |
| `ProsecutorComplaintFiled` | art. 68.1.b): «la presentación de denuncia ante el Ministerio Fiscal» | «la notificación del Ministerio Fiscal devolviendo el expediente» |

`ClaimOrAppealFiled` sigue siendo «la interposición de reclamaciones o recursos de cualquier clase» del
art. 68.1.b) y conserva el reinicio del apartado 6 al día siguiente: la reclamación
económico-administrativa interrumpe, no difiere. Lo que no se sostiene es la premisa del ADR 029 §2.4
—que el párrafo primero del 68.7 no distingue por la clase de recurso—, que la Decisión 5 enmienda.

- Cada clase toma **su** fecha y solo la suya: `latest_milestone_date` deja de elegir entre dos
  fechas acreditadas, así que una notificación del Fiscal de otro expediente no puede convertirse en
  el hito de una remisión del tanto de culpa.
- Un hito acreditado **anterior** al acto no puede ser el día desde el que vuelve a contarse un plazo
  que empieza después de él: el estado es `MilestoneBeforeAccreditedAct` y no hay fecha.
- Las ramas del concurso (firmeza de la conclusión, aprobación del convenio para las deudas no
  sometidas y exigibilidad de la deuda sometida) no cambian: siguen modelo del ADR 043 §2.

## Decisión 3 — El vencimiento es un hecho que hay que acreditar (§3)

`prescription_expiry_date` sigue siendo `optional of date`, con un significado distinto: `Absent` ya
no es «no vencido», es «vencimiento no acreditado». La salida pasa a distinguirlo:

| `prescription_expiry_date` | Último acto frente al vencimiento | `restart_state` | `prescription_restart_date` |
| :--- | :--- | :--- | :--- |
| `Absent` | no se compara | `AwaitingExpiryAccreditation` | `Absent` |
| `Present` | acto ≤ vencimiento | `Restarted` o el `Awaiting…` de su causa | la que la ley fija |
| `Present` | acto > vencimiento | `PrescriptionAlreadyExpired` | `Absent` |

- Sin interrupción (`interruptive_acts_count = 0`) el estado sigue siendo `NoInterruption` y el
  vencimiento no se mira: sin acto no hay reinicio que condicionar.
- El módulo **no compone** el vencimiento: entra del llamador, que lo calcula con el plazo del
  art. 66 (W6-LGT-05) y, si hubo interrupciones, desde el reinicio anterior (ADR 018 §14). El motor
  no escribe la cifra de cuatro años ni la cuenta por su cuenta.
- Consecuencia aceptada: un consumidor que no acredite el vencimiento no obtiene fecha. Es el precio
  de no resucitar una deuda extinguida, y es la lectura que pidió la revisión («ausencia de evidencia
  => no determinable»).

## Decisión 4 — El dominio del art. 68.7 queda delimitado, no adivinado

El módulo tiene dos territorios y ahora lo dice con su estado, no solo en la prosa:

- **Ruta ordinaria (art. 68.6).** Actos del art. 68.1 a 68.5 que no son de causa judicial ni
  concursal: el reinicio es el día siguiente al último acto, con el vencimiento acreditado. También cae
  aquí, por mandato expreso del párrafo tercero, el plazo para exigir el pago cuando no se hubiera
  acordado la suspensión en vía contencioso-administrativa, aunque el acto sea un recurso
  contencioso-administrativo.
- **Dominio contencioso o de insolvencia (art. 68.7).** Recurso ante la jurisdicción
  contencioso-administrativa, remisión del tanto de culpa, denuncia ante el Ministerio Fiscal,
  acciones civiles o penales dirigidas al cobro, paralización judicial y declaración de concurso: el
  resultado **no se publica** mientras el hito de esa causa no conste (`AwaitingFirmResolutionNotice`,
  `AwaitingProsecutorFileReturn`, `AwaitingInsolvencyConclusion`, `AwaitingConvenioDebtExigibility`),
  y tampoco cuando el hito consta pero es anterior al acto (`MilestoneBeforeAccreditedAct`).

La ruta de Pazos que esta entrega documenta es la **ordinaria y sin litigio**: un consumidor que
quiera el coste de regularizar sin procedimiento judicial no depende de ninguna de las cinco fechas
del art. 68.7, y un caso con concurso o litigio no recibe fecha de este módulo hasta que su hito esté
acreditado, con la única excepción que el propio párrafo tercero escribe (el plazo para exigir el pago
sin suspensión acordada, que vuelve al apartado 6). Ese bloqueo es la delimitación: el dominio
controvertido no se calcula como si fuera ordinario, salvo donde el texto lo devuelve expresamente al
apartado 6. Se mantiene fuera del módulo, como en el ADR 043, el párrafo segundo y tercero del
art. 68.8 (reglas sobre la deuda y suspensión por litigio o concurso, que no son la interrupción que
el art. 68 regula).

## Decisión 5 — El recurso contencioso-administrativo tiene clase propia (§5)

La primera causa que el art. 68.7, párrafo primero, nombra es «la interposición del recurso ante la
jurisdicción contencioso-administrativa», y el hito que le da es «la notificación de la resolución
firme que ponga fin al proceso judicial». El contrato anterior la tenía dentro de
`ClaimOrAppealFiled`, que es la clase del art. 68.1.b) («reclamaciones o recursos de cualquier
clase»), y por tanto le aplicaba el reinicio del apartado 6 al día siguiente: un caso contencioso-
administrativo se calculaba como ordinario.

- Se añade la clase `ContentiousAdministrativeAppealFiled`, que **interrumpe los cuatro derechos** del
  art. 66 —el 68.1.b), el 68.2.b), el 68.3.b) y el 68.4.c) dicen «reclamaciones o recursos de
  cualquier clase»— y difiere el reinicio al hito del párrafo primero. `ClaimOrAppealFiled` no cambia.
- **El párrafo tercero exceptúa solo el plazo para exigir el pago.** El diferimiento rige: con el
  derecho b) si se acordó la suspensión en vía contencioso-administrativa; con los derechos a), c) y d)
  siempre, porque el precepto no los exceptúa. La guarda del módulo enumera esos tres derechos de forma
  positiva y deja el booleano de suspensión para el único que el texto nombra.
- **Enmienda del ADR 029 §2.4.** La premisa «el 68.7 no distingue por la clase de recurso» no se
  sostiene contra el texto fijado: distingue el recurso contencioso-administrativo del resto de
  recursos y reclamaciones. La duda que el ADR 029 §2.4 dejó abierta queda cerrada en el sentido que
  el texto impone, y no hay aquí una elección de modelado que documentar más allá de la cita.
- Consecuencia para el consumidor: la ruta ordinaria (art. 68.6) ya no recibe ningún caso judicial,
  salvo la excepción que el propio párrafo tercero escribe. Lo que el apartado 7 nombra se queda en el
  apartado 7.

## Lo que este ADR no decide

- **No amplía las sanciones.** `W6-SAN-03` a `W6-SAN-07` siguen como estaban.
- **No reabre el art. 26 ni el art. 67.** `W6-LGT-01` y `W6-LGT-06` conservan su contrato; esta
  entrega solo documenta y audita el caso ordinario del art. 26 con la conexión al art. 27 ya
  auditada (documento de auditoría de la tanda).
- **No declara nada ante la AEAT.** El techo sigue siendo `auditado`: no hay caso de
  `tests/golden_aeat/` que recorra LGT ni perfil de fuzzing sobre ella.

## Consecuencias

- **Huella nueva del ticket.** `docs/wave6_backlog/lgt_deuda.json` recongela solo `W6-LGT-07`; el
  `catala_metadata_sha256` del fragmento no cambia porque el `planner_freeze` no se toca, y el del
  ticket se recalcula sobre su texto nuevo.
- **Oracle ciego nuevo.** El contrato cambia, así que los casos esperados se recalculan a mano desde
  el BOE en `test_lgt_prescription_interruption_oracle.catala_en.md`, sin leer el código del Coder.
- **Cierres por rol.** Se rehacen `W6-LGT-07__coder.json`, `W6-LGT-07__oracle.json` y
  `W6-LGT-07__auditor.json`; la auditoría del contrato nuevo la firma un revisor que no lo escribió.
- **Pruebas.** La suite `lgt_2026` se conserva entera y se amplía; no se retira ningún escenario de
  los 881 que ya estaban en verde salvo los que citaban la clase agrupada o un vencimiento `Absent`
  como si fuera plazo vivo, que se migran al contrato nuevo conservando su evidencia.
