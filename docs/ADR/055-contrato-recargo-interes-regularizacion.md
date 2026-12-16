# ADR 055 — El extremo del contrato del art. 26.2.b), la tasa no acreditada y el estado del derecho en la regularización voluntaria

- **Estado:** aceptado para W6-LGT-08; no cambia el alcance de ningún módulo ya auditado.
- **Ámbito:** `docs/wave6_backlog/lgt_deuda.json` (ticket nuevo `W6-LGT-08`) y el extremo `consumes` de
  `W6-LGT-01`; `src/lgt/2026/lgt_voluntary_regularisation.catala_en.md`.
- **Fuente única:** `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` (BOE-A-2003-23186, commit
  `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), art. 26 en las líneas 496 a 538, art. 27 en las 540 a
  578, art. 66 en las 1316 a 1324, art. 67 en las 1344 a 1362 y art. 68 en las 1370 a 1418. Ninguna cita
  de este ADR viene de otra parte que ese fichero.
- **No cambia:** `docs/PLAN.md`, la Pista G, `_target/wave_state*`, el pool de worktrees, las
  protecciones de rama, la facturación, ni los servicios o proyectos ajenos. No toca Lean.

## Contexto

La oleada 6 escribió por separado el recargo por declaración extemporánea (art. 27, `W6-LGT-02`), el
interés de demora (art. 26, `W6-LGT-01`), el día inicial del cómputo (art. 67, `W6-LGT-06`) y la
interrupción (art. 68, `W6-LGT-07`). Ninguno de los cuatro necesita a los otros para publicar su
precepto, pero la regularización voluntaria del art. 27 y ss. no existe sin la costura: el recargo
decide si hay interés, el interés necesita el día desde el que se devenga y la prescripción decide si
el derecho sigue vivo. `W6-LGT-08` es esa costura y este ADR fija las cinco decisiones que no se
pueden leer de un solo módulo.

## Decisión 1 — El booleano de la salvedad es el que excluye el interés, no el que declara el recargo

El `consumes` de `W6-LGT-01` para `LgtDefaultInterestAccrual.late_filing_surcharge_regime_applies`
apuntaba a `LgtLateFilingSurchargeApplicability.late_filing_surcharge_applies`, con esta nota: «el
interés no se exige en el supuesto cubierto por el recargo del art. 27.2».

Ese extremo es demasiado ancho. El art. 26.2.b) remite a «lo dispuesto en el apartado 2 del artículo
27», y el apartado 2 tiene dos ramas con dos efectos distintos sobre el interés:

- párrafo segundo, escala del 1 por ciento más 1 por ciento por mes completo: el recargo «excluirá las
  sanciones que hubieran podido exigirse y los intereses de demora devengados hasta la presentación de
  la autoliquidación o declaración»;
- párrafo tercero, recargo del 15 por ciento pasados 12 meses: excluye solo las sanciones y dice que en
  esos casos «se exigirán los intereses de demora por el período transcurrido desde el día siguiente al
  término de los 12 meses posteriores a la finalización del plazo establecido para la presentación hasta
  el momento en que la autoliquidación o declaración se haya presentado».

Con el extremo anterior, la rama del 15 por ciento —que es la que más importe acumula— se quedaba sin
interés: un error de la costura, no de los módulos. El booleano que sí recoge el efecto es
`LgtLateFilingSurcharge.interest_excluded_by_surcharge`, que el módulo del recargo publica justamente
para distinguir las dos ramas (`not twelve_months_elapsed`). El extremo del `consumes` de `W6-LGT-01`
pasa a ese `from_name`; el nombre del input del consumidor, su tipo y la definición del módulo del art.
26 no cambian, y ese módulo sigue `auditado` sobre la misma instantánea.

La costura no se queda en el extremo: `LgtRegularisationCharge` publica el hecho combinado
`interest_excluding_regime_applies = late_filing_surcharge_applies and interest_excluded_by_surcharge`,
que es el que se pasa a `late_filing_surcharge_regime_applies`. Así el booleano del art. 26 recibe el
régimen que excluye el interés, y no la simple procedencia del recargo.

## Decisión 2 — Sin tasa acreditada hay estado y no un cero

El tipo del interés de demora es el interés legal del dinero incrementado en el 25 por ciento, salvo el
de la Ley de Presupuestos y salvo el de las deudas garantizadas (art. 26.6). El interés legal del dinero
y el tipo de la Ley de Presupuestos **no están en `sources/`**, así que son entradas del llamador (ADR
018 §4). La consecuencia para la costura es que el expediente puede tener fechas, días y hasta recargo
calculado, y aun así no tener tasa.

Publicar `$0.00` en ese caso sería una cifra inventada —diría que no se debe nada— y el texto no dice
eso. `LgtRegularisationCharge` publica entonces `interest_status = InterestDueRateNotAccredited` y
`default_interest_amount = Absent`. El módulo del art. 26 sigue publicando su importe, que la costura no
da a conocer. La acreditación de la tasa es doble: los tramos tienen que existir y el llamador tiene que
declarar que cubren el período de devengo que el expediente cuenta
(`interest_segments_cover_accrual_period`); sin las dos cosas no hay importe.

La lista vacía de tramos es la ausencia de tramos acreditados, no un tipo cero: el módulo del art. 26 la
recorre y su importe no llega a ninguna salida.

## Decisión 3 — La fecha de inicio del interés de la rama del 15 por ciento la publica el módulo del recargo

El art. 27.2, párrafo tercero, fija el inicio del interés de su rama en el día siguiente al término de
los 12 meses. `LgtLateFilingSurchargeInterest.late_filing_interest_start_date` publica exactamente esa
fecha. La costura la usa cuando el recargo procede y su rama no excluye el interés; cuando no procede
(requerimiento previo, art. 27.1, párrafo segundo) el interés del art. 26.2.b) se devenga desde el día
que el llamador acredita, y ese es el único caso en que se publica la fecha de entrada
`interest_accrual_start_date_general`. Cuando el régimen excluye el interés, la fecha de inicio no se
publica.

El tránsito entre las dos ramas se decide con las fechas del expediente, no con los meses que teclea el
llamador: el `complete_months_of_delay` es la cuenta de los meses completos del art. 27.2, párrafo
primero, y el paso al 15 por ciento lo decide el módulo del recargo comparando la presentación con el
duodécimo aniversario del término (ADR 018 §7.2). El expediente sintético lo prueba en los tres puntos
de la frontera.

## Decisión 4 — El vencimiento de la prescripción se acredita, no se fabrica

El art. 66 fija cuatro años y `LgtPrescriptionPeriod.prescription_years` los publica una sola vez
(ADR 018 §12). Lo que la costura **no** hace es sumar esos años a la fecha inicial para inventar el
vencimiento: el vencimiento es un hecho del expediente y su ausencia no es «plazo vivo» (ADR 044 §3).
Además, Catala 1.3.2 no convierte un `integer` de años en una `duration`, igual que no convierte la
diferencia de dos fechas en días (ADR 018 §3), de modo que la suma sería una segunda implementación del
cómputo, no una conexión.

`LgtRegularisationPrescriptionCheck` recibe el vencimiento acreditado, lo pasa al módulo del art. 68 y
publica el estado del derecho en la fecha de referencia del expediente:

| Hecho del expediente | `right_status` |
| :--- | :--- |
| acto acreditado posterior al vencimiento | `PrescriptionExpired` |
| sin acto y con vencimiento acreditado anterior a la fecha de referencia | `PrescriptionExpired` |
| sin acto y con vencimiento acreditado igual o posterior a la fecha de referencia | `PrescriptionPeriodRunning` |
| sin vencimiento acreditado | `PrescriptionNotAccredited` |
| estado de espera del art. 68.7, actos desordenados o hito anterior al acto | `PrescriptionNotAccredited` |

El día del vencimiento cuenta como plazo en curso: la comparación es estricta, coherente con el criterio
de los plazos que vencen al final de su último día (ADR 003 §2 y ADR 044 §3). Con `restart_state =
NoInterruption` el módulo del art. 68 no mira el vencimiento, y por eso la costura lo mira ella: sin
acto no hay reinicio, pero el derecho sí puede haberse extinguido.

## Decisión 5 — Con reinicio acreditado, el vencimiento que manda es el del plazo nuevo

Cuando el art. 68 reinicia el cómputo, el plazo que corre ya no es el que vencía en la fecha acreditada,
sino uno nuevo que empieza el día siguiente al acto o al hito del art. 68.7. Publicar «plazo en curso»
sin el vencimiento del plazo nuevo repetiría el defecto que el ADR 044 §3 cerró. Por eso la costura pide
un segundo hecho, `accredited_restarted_prescription_expiry_date`, y sin él el estado es
`PrescriptionNotAccredited`. La fecha de reinicio sí se publica tal como la da el módulo del art. 68.

## Decisión 6 — El cero del hecho que no existe y el estado del hecho que no consta

La costura publica tres cosas distintas y no las mezcla:

| Situación del expediente | Recargo | Interés |
| :--- | :--- | :--- |
| el art. 27 rige (presentación fuera de plazo sin requerimiento) | el importe de la escala del art. 27.2 y su reducción | calculado, excluido por el art. 27.2 o sin tasa acreditada |
| el art. 27 **no** rige (presentación en plazo o requerimiento previo) | `$0.00` en el recargo, la reducción y el importe reducido | debido, desde el día que el llamador acredita |
| la tasa del interés **no consta** | — | estado `InterestDueRateNotAccredited` y sin importe |

El `$0.00` de la segunda fila es el cero del hecho que **no existe** (`not_applicable`), igual que la
cuota de una base negativa: no hay recargo que exigir. No es el cero del hecho que **no consta**
(`unavailable`), que en esta costura se publica como estado y nunca como cifra. El importe que el módulo
del art. 27 calcula no se da a conocer cuando el artículo no rige, para que ningún lector sume un recargo
que el art. 27.1 no permite; el tipo de la escala sí se publica, porque es el del artículo y no el de este
expediente. Los dos ceros y la ausencia se distinguen por el booleano `late_filing_surcharge_applies` y
por `interest_status`, y los tests cubren los tres.

## Decisión 7 — La ventana del art. 26 es la del devengo que la costura publica

El módulo del art. 26 pide los días del retraso y no los deriva de las fechas (ADR 018 §3). Para que la
ventana y el día inicial no puedan decir cosas distintas, `period_scope.delay_start_date` es el mismo
valor que publica `interest_accrual_start_date`: el término de los 12 meses en la rama del 15 por ciento,
el día acreditado por el llamador cuando el art. 27 no rige, y el término del plazo de presentación en la
rama que excluye el interés, que es la ventana que el artículo excluye y cuyos días no llegan a ningún
importe. El extremo final es siempre la fecha de presentación. `interest_excluded_days` son los días de
dilación del art. 26.4 y no la exclusión del art. 27.2: los dos hechos se publican por separado y el
contrato lo dice.

## Decisión 8 — El vencimiento que rige se publica aparte del que consume el art. 68

`prescription_expiry_date` es el vencimiento del plazo **anterior** al último acto acreditado, que es el
dato que el módulo del art. 68 necesita para saber si el acto interrumpió un plazo vivo (ADR 044 §3). El
vencimiento que **rige** en la fecha de referencia es otro: el del plazo nuevo cuando hubo reinicio. Se
publica como `effective_prescription_expiry_date`, elegido por `restart_state`, para que un lector no
concluya de la primera fecha lo contrario de lo que dice `right_status`.

## Lo que este ADR no decide

- **No declara `auditado` ni `validado_aeat` el ticket `W6-LGT-08`.** Su fila en `docs/COVERAGE.md` queda
  en `pendiente`: el cierre del rol Auditor de esta rama no es un auditor independiente, y no hay caso
  del Manual Práctico AEAT ni de Renta WEB Open sobre la LGT que lo respalde.
- **No cambia el alcance de `W6-LGT-01`, `W6-LGT-02`, `W6-LGT-05`, `W6-LGT-06` ni `W6-LGT-07`.** La
  corrección de la Decisión 1 es del extremo del contrato y de la costura, no de sus módulos: el nombre,
  el tipo y la definición de `late_filing_surcharge_regime_applies` en `Lgt_late_payment_interest`
  quedan como están y el módulo sigue `auditado` sobre la misma instantánea.
- **El texto de `W6-LGT-01` sigue nombrando el extremo antiguo y queda pendiente de enmienda.** Su
  prosa (§ «Modelado», líneas 68 a 74 y 179 a 180), su fichero de tests (líneas 542 a 555), las dos
  auditorías de la oleada (`docs/AUDIT_W6_LGT_ART26_ORDINARIO_2026-12-15.md:38-45` y
  `docs/AUDIT_W6_LGT_DEUDA_016_2026-12-15.md:39-45`), la propuesta de glosario
  (`docs/glossary_proposals/W6-LGT.md:68`) y el ADR 043 (líneas 167 a 168) atribuyen la salvedad a
  `late_filing_surcharge_applies`. Enmendarlas cambia la instantánea de un módulo auditado y exige su
  propio recongelado, así que **no se tocan en este cambio**: la corrección vigente es la de este ADR y
  el extremo del fragmento. Queda como duda `media` en el cierre del ticket.
- **El supuesto del expediente es el del art. 26.2.b).** Los hechos `sanction_suspension_before_voluntary_period_end`
  (26.2.c) y `executive_or_reduced_enforcement_surcharge_chargeable` (26.2.d) se declaran y se pasan
  porque el scope del art. 26 los exige, pero bajo ese supuesto no seleccionan ninguna rama: un
  expediente en período ejecutivo se modela con `W6-LGT-01` y `W6-LGT-03`, no con esta costura.
- **No modela el art. 27.2, párrafos quinto a séptimo** (supresión del recargo por regularizar otros
  períodos): tiene su scope en `LgtLateFilingSurchargeWaiver` y su conexión es otro ticket.
- **No compara escenarios ni recomienda regularizar.** El módulo publica lo que el texto permite calcular
  con lo que el expediente acredita; una comparación de escenarios no es una recomendación y aquí no hay
  ninguna.

## Qué lo cierra

1. Un auditor independiente sobre esta rama y sobre el ADR 055, con revisión del extremo del contrato
   corregido y de los estados nuevos. La revisión del 2026-12-16 es subordinada —mismo autor que la
   implementación— y no sustituye a ese cierre.
2. Un caso del Manual Práctico AEAT o de Renta WEB Open que recorra un recargo del art. 27 con su
   interés, y un perfil de fuzzing sobre `lgt_2026`, para que el techo deje de ser `auditado`.
3. La confirmación de que el extremo corregido del `consumes` de `W6-LGT-01` es el que el Planner quería
   congelar; mientras no conste, la nota del `consumes` documenta el motivo y la huella del fragmento no
   cambia.
