# ADR-043: recongelado de la ruta LGT de deuda — el reinicio del art. 68 sin hito acreditado, la fecha del art. 67 sin hecho y el interés del art. 26 sobre la regularización del art. 27

- **Fecha:** 2026-12-15
- **Estado:** Aceptado (el Planner de la Oleada 6 actúa como árbitro; cierra el NO-GO de la revisión
  `#pullrequestreview-6355466491` de la PR #45 y las dudas de contrato que ese NO-GO abre en
  `W6-LGT-07` y `W6-LGT-06`, y fija el alcance del `W6-LGT-01`)
- **Ámbito:** LGT 58/2003 arts. 26.1 a 26.6, 27.2, 28.5, 62, 66, 67.1, 67.2 y 68.1 a 68.9; RGR
  939/2005 art. 72. Enmienda la congelación de `Lgt_prescription_interruption` (`W6-LGT-07`) y
  `Lgt_prescription_computation` (`W6-LGT-06`), y fija la lectura con la que se implementa
  `Lgt_late_payment_interest` (`W6-LGT-01`). No toca la congelación de `W6-LGT-02`, `W6-LGT-03`,
  `W6-LGT-04` ni `W6-LGT-05`, ni la de los siete tickets de `lgt_sanciones.json`.
- **Fuentes:**
  - LGT (`legalize-es`) fijada en `sources/MANIFEST.json` como `LGT_58_2003`: `BOE-A-2003-23186`,
    commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`, SHA-256
    `c88cd022a6c1670e65682172918f0916fa5a6c3d2292a722367ed4e21cdeebb3`. Las citas se dan por línea
    de `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`.
  - RGR 939/2005 fijado como `RGR_939_2005` (`BOE-A-2005-14803`) y RGAT 1065/2007 como
    `RGAT_1065_2007` (`BOE-A-2007-15984`), ambos en el mismo `MANIFEST.json`.
  - `docs/ADR/003-convenciones-de-modelado.md` §2.1 (día inicial excluido), §3.d (redondeo único),
    §3.e.4 (cociente con denominador cero, `Absent`) y §4.4 (precondiciones del llamador).
  - `docs/ADR/018-dudas-planner-lgt-deuda.md` §2 (divisor de 365 días, lectura y no texto), §4 (ni
    el interés legal ni el tipo de la Ley de Presupuestos están en `sources/`: son entradas del
    llamador) y §14 (composición del cómputo al cerrar la oleada).
  - `docs/ADR/029-arbitraje-lgt-deuda-sanciones.md` §1.1, §1.6, §2.1, §2.2 y §2.4, que este ADR
    mantiene y precisa.
  - Revisión `#pullrequestreview-6355466491` de la PR #45 (NO-GO de cierre conjunto) y los informes
    archivados del ticket: `archive/adr029/wave-2c/W6-LGT-07/coder` (`3ca409f8`, `a841a98e`) y
    `.../oracle` (`d3e8791d`, `d3480369`).

## Contexto

La revisión del 15-12-2026 rechaza el cierre conjunto de la ruta de deuda por cuatro defectos de
contrato, y los cuatro tienen la misma raíz: **una fecha que el expediente no acredita se estaba
rellenando con una fecha que la ley no fija para ese caso**.

| Ticket | Lo que se atasca |
| :--- | :--- |
| `W6-LGT-07` | Con `restart_waits_for_firm_resolution` verdadero y la fecha firme `Absent`, el reinicio se devolvía como el día siguiente al acto: un reinicio fabricado mientras el cómputo puede seguir suspendido. |
| `W6-LGT-07` | `List.last_element` se usaba como si la lista viniera ordenada, sin comprobar el orden ni que los actos fueran anteriores al vencimiento del plazo. |
| `W6-LGT-07` | El párrafo segundo del art. 68.7 tiene tres hitos (conclusión del concurso, aprobación del convenio, exigibilidad de la deuda sometida al convenio) y el párrafo primero tiene dos (resolución firme y notificación del Ministerio Fiscal); el módulo colapsaba las cinco en dos. |
| `W6-LGT-06` | La rama `Absent` de una fecha que la regla sí consume se escribía con `filing_deadline_date`: el día inicial de la prescripción se publicaba con una fecha que no es el hecho del que la ley manda contar. |

El NO-GO no discute ninguna cifra: los tres tickets son de fechas y de hechos. Y el `W6-LGT-01` —el
interés de demora del art. 26, que es el objetivo útil para la regularización voluntaria de
ejercicios previos— no se puede implementar mientras el 68 publique una fecha de reinicio que no
existe, porque el período de devengo del interés empieza justo donde el art. 67 (o su reinicio del
art. 68) lo pone.

## Parte 1 — `W6-LGT-07`: el reinicio sin hito acreditado

### 1.1. Sin la fecha del hito, la fecha de reinicio es `Absent`

`prescription_restart_date` pasa de `date` a `optional of date`. La rama `Absent` de cada `match`
sobre las fechas del art. 68.7 **es la respuesta**: el párrafo primero dice que el cómputo «se
iniciará de nuevo cuando la Administración tributaria reciba la notificación de la resolución firme
… o cuando se reciba la notificación del Ministerio Fiscal devolviendo el expediente», y el párrafo
segundo, «cuando adquiera firmeza la resolución judicial de conclusión del concurso». Mientras el
hito no conste, el precepto no fija día: devolver el día siguiente al acto es exactamente el reinicio
que el apartado 7 excluye.

`restart_state` (`LgtPrescriptionRestartState`) publica la causa de la ausencia, porque una fecha
`optional` sola no distingue cuatro situaciones distintas:

| Constructor | Cuándo |
| :--- | :--- |
| `Restarted` | Hay fecha de reinicio: el día siguiente al último acto (art. 68.6) o al hito (art. 68.7). |
| `AwaitingFirmResolutionNotice` | El acto es una acción civil o penal de cobro o una paralización judicial y falta `firm_resolution_notice_date`. |
| `AwaitingProsecutorFileReturn` | El acto es la remisión del tanto de culpa o la denuncia y falta `prosecutor_file_return_notice_date`. |
| `AwaitingInsolvencyConclusion` | El acto es la declaración de concurso, no hay convenio aprobado y falta `insolvency_conclusion_firm_date`. |
| `AwaitingConvenioDebtExigibility` | La deuda está sometida al convenio y falta `convenio_debt_exigible_date`. |
| `NoInterruption` | No hay ningún acto interruptivo aplicable. |
| `NoChronologicalOrder` | El último acto de la lista no es el más reciente (§1.2). |
| `PrescriptionAlreadyExpired` | El último acto es posterior al vencimiento del plazo (§1.3). |

### 1.2. El orden de los actos se comprueba, no se supone

`List.last_element` devuelve el último elemento, no el acto de fecha más reciente. La lectura solo es
correcta si el último elemento de la lista es además el más reciente en el tiempo, así que el módulo
publica `acts_chronologically_ordered` —ningún acto acreditado es posterior al último de la lista— y,
si la comprobación falla, no calcula fecha (`NoChronologicalOrder`).

La comprobación es una **condición necesaria** y se declara como tal: no verifica que la lista esté
ordenada elemento a elemento, verifica lo que el art. 68.6 necesita, que el acto desde el que se
reinicia sea el más reciente. Una lista con dos actos del mismo día la cumple, y con razón: la fecha
del reinicio es la misma.

La garantía de orden es del expediente. El módulo no ordena la lista —ordenar es inventar un orden
que no consta— y no calla el defecto: lo publica en el booleano y en el estado.

### 1.3. Una prescripción vencida no se revive

Si el último acto interruptivo es posterior al último día del plazo que estaba corriendo, el derecho
ya se había extinguido y el acto no puede interrumpirlo (`PrescriptionAlreadyExpired`, sin fecha).
El vencimiento entra por `prescription_expiry_date`, que **compone el llamador** con el plazo del
art. 66 que publica `W6-LGT-05` y, si hubo interrupciones anteriores, desde el reinicio anterior: el
módulo no recalcula el plazo por su cuenta ni escribe la cifra de cuatro años (ADR 018 §14). El acto
del mismo día del vencimiento sí interrumpe: el plazo concluye al final de ese día.

### 1.4. El convenio concursal y la notificación del Ministerio Fiscal se separan

El párrafo primero del art. 68.7 tiene **dos** hitos y el párrafo segundo, **tres**. El módulo los
modela por separado, elige por la clase del acto que interrumpió —no por cuál de las fechas
opcionales venga rellena— y añade las tres entradas que faltaban:

| Hito | Entrada | Precepto |
| :--- | :--- | :--- |
| Notificación de la resolución firme | `firm_resolution_notice_date` | 68.7, párrafo primero, primer hito |
| Notificación del Ministerio Fiscal devolviendo el expediente | `prosecutor_file_return_notice_date` | 68.7, párrafo primero, segundo hito |
| Firmeza de la conclusión del concurso | `insolvency_conclusion_firm_date` | 68.7, párrafo segundo |
| Aprobación del convenio (deudas no sometidas) | `convenio_approval_date` | 68.7, párrafo segundo, 2.ª frase |
| Exigibilidad de la deuda sometida al convenio | `convenio_debt_exigible_date` + `debt_subject_to_convenio` | 68.7, párrafo segundo, 3.ª frase |

Excluir el convenio habría sido más barato, pero el texto lo regula con una fecha propia y la deuda
sometida al convenio es precisamente la del caso ordinario de regularización: dejarla fuera habría
convertido una omisión documental en un silencio del módulo.

**La clase que agrupa dos causas.** La enumeración congelada tiene una sola clase,
`CriminalReferralOrProsecutorComplaint`, para la remisión del tanto de culpa a la jurisdicción penal
y para la denuncia ante el Ministerio Fiscal. El precepto cierra esas dos causas con dos hitos
alternativos —la resolución firme que pone fin al proceso judicial o la notificación del Fiscal
devolviendo el expediente—, así que para esa clase el módulo toma la notificación del Fiscal si
consta y la resolución firme si no. Separar las dos causas con su hito propio exigiría un constructor
nuevo; queda como duda del cierre con severidad `media`, porque la lectura actual no inventa ninguna
fecha y solo elige entre dos que el expediente acredita.

### 1.5. Lo que este ADR **no** cambia

- El filtro de actos por derecho (arts. 68.1 a 68.5) y el alcance del art. 68.8 y 68.9 quedan como
  los dejó el ADR 029.
- El párrafo tercero del art. 68.7 sigue entrando como booleano positivo del llamador
  (`administrative_court_suspension_agreed`), con el derecho a exigir el pago como único alcanzado
  (ADR 029 §2.2).
- `restart_waits_for_firm_resolution` se mantiene como salida y ahora significa lo que dice: el
  reinicio depende de un hito procesal, no del día siguiente al acto, conste o no la fecha.
- La entrada `initial_prescription_start_date` desaparece: existía solo para devolver el día inicial
  del art. 67 como si fuera un reinicio, que es el relleno que este ADR prohíbe. Sin interrupción, la
  fecha es `Absent` y el estado, `NoInterruption`. El consumidor tiene el día inicial en
  `W6-LGT-06`, que es su productor.

## Parte 2 — `W6-LGT-06`: la fecha del art. 67 que no consta no se sustituye

`prescription_start_date` pasa también a `optional of date`. Las cuatro fechas que solo existen en
algunos supuestos (`accrual_date`, `refund_deadline_date`,
`latest_collection_action_notice_date`, `responsibility_facts_date`) siguen siendo `optional` de
entrada, y su rama `Absent` deja de escribirse con `filing_deadline_date`: si la regla que el
llamador eligió consume una fecha que no consta, el día inicial **no se publica** (`Absent`) en vez
de publicarse con la fecha de otro hecho.

El motivo es el mismo de la Parte 1 y no es estilístico: `filing_deadline_date` es el hecho del art.
67.1, caso a), y no del caso d) ni del presupuesto de la responsabilidad. Publicarlo como día inicial
de esas reglas hace que el consumidor —el art. 68 en `W6-LGT-07` y el art. 26 en `W6-LGT-01`—
compute un período de devengo sobre una fecha que la ley no le da.

`filing_deadline_date` y `voluntary_period_end_date` siguen siendo entradas obligatorias: son las dos
fechas que el contrato exige siempre y las que las reglas a) y b) consumen (ADR 029 §1.6). Lo que
cambia es que ya no se usan como comodín de las otras seis reglas.

## Parte 3 — `W6-LGT-01`: el interés de demora del caso ordinario

### 3.1. El caso que se modela primero

El caso ordinario es la **regularización voluntaria de ejercicios previos sin litigio**: el obligado
presenta fuera de plazo una autoliquidación de la que resulta una cantidad a ingresar, sin
requerimiento previo de la Administración. Ahí concurren las tres piezas de la ruta:

1. **Art. 27.2** (`W6-LGT-02`, `auditado`): recargo por declaración extemporánea sin requerimiento
   previo. Su salida `late_filing_surcharge_applies` entra en `LgtDefaultInterestAccrual` como
   `late_filing_surcharge_regime_applies`, que es la salvedad del art. 26.2.b).
2. **Art. 67.1, caso a)** (`W6-LGT-06`): el día inicial del cómputo es el siguiente al fin del plazo
   para presentar la autoliquidación; si hay interrupción, el art. 68 (`W6-LGT-07`) publica el
   reinicio, y esa fecha es el inicio del período de devengo del interés.
3. **Art. 26.3 y 26.6**: el interés se calcula «sobre el importe no ingresado en plazo» «durante el
   tiempo al que se extienda el retraso», con el tipo del art. 26.6 por tramos.

Los tres módulos se conectan por sus contratos ya congelados —el booleano del art. 27 es un
`consumes` de `W6-LGT-01` desde el ADR 018— y las fechas las compone el llamador, que es lo que el
ADR 018 §14 decidió para no duplicar el cómputo en tres módulos. El módulo no recalcula el recargo ni
el plazo: los recibe calificados.

### 3.2. Los tipos no se inventan

Ni el interés legal del dinero ni el tipo de la Ley de Presupuestos Generales del Estado están en
`sources/`. Se quedan como entradas del llamador (`legal_interest_rate`,
`budget_act_sets_default_interest_rate`, `budget_act_default_interest_rate`) con su tipo declarado,
tal como fijó el ADR 018 §4. Las notas de consolidación del art. 26.6 (4,0625 por ciento hasta
2023, 3,75 por ciento hasta 2022) son históricas y no se transcriben como cifras del módulo.

El incremento del 25 por ciento es una operación sobre el tipo (`decimal × 1.25`), no sobre un
importe, y el interés se compone entero en `decimal` —`Σ (tipo_i × días_i) × base ÷ 365`— con una
sola conversión a `money` al final (ADR 003 §3.d). El divisor de 365 días es la lectura del ADR 018
§2, no texto legal: ni el art. 26 ni el RGR 72 lo fijan.

### 3.3. Lo que no se calcula sin hechos

- **Días.** El número de días del período entra del llamador (`delay_days` y `segment_days`): Catala
  1.3.2 no resta dos fechas en días (ADR 018 §3). El módulo publica la ventana con fechas, descuenta
  las dilaciones imputables a la Administración y calcula con los días acreditados.
- **Tipo medio.** `weighted_average_interest_rate` es `optional of decimal`: con cero días de
  devengo no hay cociente y la salida es `Absent`, nunca `0.0` (ADR 003 §3.e.4).
- **Base.** La base es uno de los dos importes que el art. 26.3 nombra —el no ingresado en plazo o la
  devolución cobrada improcedentemente—, elegido por el supuesto; no se suman ni se recalculan.

## Parte 4 — `W6-LGT-01`: el hecho del art. 26.2.c) *in fine* que la spec no traía

La letra c) del art. 26.2 exige el interés cuando la suspensión del acto administrativo se ha
acordado «en virtud de recurso o reclamación contra una sanción», y añade que «no se exigirán
intereses de demora … hasta que finalice el plazo de pago en período voluntario» que abre la
resolución que pone fin a la vía administrativa. La congelación de `W6-LGT-01` (ADR 018) no tenía el
hecho con el que el llamador califica esa segunda mitad, así que la salvedad quedaba transcrita y no
consumible: el módulo no podía distinguir «suspendido por una sanción recurrida» de «suspendido por
otra causa».

Este ADR añade **un solo miembro** al scope de exigencia, `sanction_suspension_before_voluntary_period_end`
(`boolean`, entrada del llamador: la suspensión es de un recurso o reclamación contra una sanción y
el plazo de pago en período voluntario abierto por la resolución que pone fin a la vía administrativa
no ha terminado). Nada más cambia: los demás nombres, los tipos, las salidas y los umbrales del
ticket son los mismos y el hecho no lo califica el módulo, lo recibe. La `catala_metadata` de
`W6-LGT-01` pasa a la huella
`236dabcc23de5320c8668819b032f48b897046424097f05a2f1f2cb86e566bef`.

## Consecuencias

1. **Recongelado acotado a tres tickets.** `docs/wave6_backlog/lgt_deuda.json` cambia la
   `catala_metadata` de `W6-LGT-06` (Parte 2) y de `W6-LGT-07` (Parte 1) con su huella, el tipo de
   `prescription_start_date` en los `produces`/`consumes` afectados y retira el `consumes` de
   `initial_prescription_start_date`; y añade el hecho de la Parte 4 a la de `W6-LGT-01`. Ningún otro
   ticket ni fragmento cambia, y `sources/` no se toca.
2. **Los tests se rehacen, no se ablandan.** Los escenarios del Coder y del Oracle que esperaban el
   día siguiente al acto con el hito `Absent` pasan a esperar `Absent` y el estado de espera
   correspondiente; se añaden los casos del convenio, de la notificación del Ministerio Fiscal, del
   orden roto y del plazo vencido, y los casos sintéticos de varios ejercicios en `W6-LGT-01`.
3. **Riesgo asumido.** La comprobación de orden es necesaria y no suficiente (§1.2) y la comparación
   con el vencimiento es una comparación de fechas, no un recálculo del plazo. Si el expediente
   entrega los actos desordenados o el vencimiento mal compuesto, el módulo lo publica; no lo
   corrige.
4. **Estado de los tickets.** Este ADR no declara `auditado` ninguno: la firma la da el cierre del
   Auditor después de ejecutar las pruebas, y `auditado` no es `validado_aeat` (no hay caso del
   Manual Práctico AEAT ni de Renta WEB Open sobre la LGT, y el techo de la oleada sigue siendo
   `auditado`).
