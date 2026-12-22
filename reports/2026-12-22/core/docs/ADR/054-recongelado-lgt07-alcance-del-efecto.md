# ADR-054: recongelado acotado del alcance del art. 68.8 y 68.9 — el efecto no se extiende sin la interrupción acreditada

- **Fecha:** 2026-12-15
- **Estado:** Aceptado (lo levanta el Planner de la Oleada 6 al cerrar la revisión
  `#pullrequestreview-6359267565` de la PR #68; no reabre el ADR 043 ni el ADR 044, que siguen
  vigentes en todo lo demás)
- **Ámbito:** LGT 58/2003, arts. 66, 67 y 68.8 y 68.9. Enmienda **solo** el tipo y la definición de
  las dos salidas de alcance del efecto de `Lgt_prescription_interruption` (`W6-LGT-07`). No toca el
  filtro de actos (68.1 a 68.5), el reinicio (68.6 y 68.7), la enumeración de clases de acto, el
  estado del reinicio ni el vencimiento del plazo, y no toca ningún otro ticket de la oleada.
- **Fuentes:** LGT (`legalize-es`) fijada en `sources/MANIFEST.json` como `LGT_58_2003`
  (`BOE-A-2003-23186`, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`); `docs/ADR/003`
  §3.d y §4.4; `docs/ADR/018` §14; `docs/ADR/043` §1 y `docs/ADR/044` §1 y §3; revisión
  `#pullrequestreview-6359267565` de la PR #68.

## Contexto

El art. 68.8, párrafo primero, dice que «interrumpido el plazo de prescripción para un obligado
tributario, dicho efecto se extiende a todos los demás obligados», y el art. 68.9 propaga la
interrupción del derecho a liquidar a los derechos a) y c) de las obligaciones conexas. Las dos
salidas se escribían como `interruption_occurred`, que solo dice **que el expediente acredita actos
de la clase que el derecho admite**. Ese booleano no distingue tres situaciones que el precepto sí
distingue:

| Situación | Lo que dice el módulo hoy | Lo que dice la ley |
| :--- | :--- | :--- |
| Hay un acto aplicable y el plazo estaba vivo | extiende | extiende |
| El último acto es **posterior** al vencimiento del plazo ya acreditado | **extiende** | **no hay interrupción**: el derecho se había extinguido y el acto no interrumpe nada (ADR 043 §1.3 ya lo dijo para la fecha de reinicio) |
| Hay actos pero el vencimiento del plazo **no consta** | **extiende** | **no se sabe**: la ausencia de prueba no es prueba de que el plazo siguiera abierto (ADR 044 §3) |

El tercer caso es el más grave, porque un `false` habría sido igual de incorrecto: convierte una
pregunta sin respuesta acreditada en una respuesta negativa, y quien lea el `true` de hoy convierte
una pregunta sin respuesta en una afirmación. El defecto no está en la lectura de los apartados 8 y 9,
que no cambian: está en el hecho del que se deducen.

## Decisión 1 — el efecto se deduce de una interrupción acreditada

Se declara un interno, `interruption_accredited`, que exige las cuatro condiciones que el art. 66 y el
art. 68 ponen juntas:

1. `interruption_occurred` — hay al menos un acto aplicable al derecho computado;
2. `acts_chronologically_ordered` — la lista viene ordenada, que es la única forma de saber cuál es el
   último acto (ADR 043 §1.2, ADR 044 §1);
3. `prescription_expiry_accredited` — el vencimiento del plazo en curso consta;
4. `not prescription_expired_before_last_act` — el último acto no es posterior a ese vencimiento.

`interruption_accredited` es el **único** hecho del que el módulo deduce un efecto jurídico. El
booleano `interruption_occurred` se queda como está y el módulo lo documenta como lo que es: el
recuento de actos acreditados, no el juicio de interrupción.

## Decisión 2 — `IndeterminateNotAccredited`, no `false`

Las dos salidas pasan de `boolean` a una enumeración de tres valores, `LgtInterruptionExtension`:

| Valor | Cuándo | Por qué no otro |
| :--- | :--- | :--- |
| `Extends` | interrupción acreditada; en el 68.9, además, derecho a) y tributación distinta | — |
| `DoesNotExtend` | no hay acto aplicable; o el último acto es posterior al vencimiento acreditado; o concurre la excepción del 68.8; o el 68.9 no alcanza al derecho computado o no hay tributación distinta | el precepto da una respuesta negativa con los hechos acreditados o con su propio supuesto |
| `IndeterminateNotAccredited` | hay actos pero el vencimiento del plazo no consta, o el orden de los actos no consta | no hay respuesta que afirmar ni que negar: `false` mentiría por omisión y `true` mentiría por afirmación |

**El supuesto del apartado decide antes que la acreditación.** En el art. 68.9 el hecho que abre el
apartado —que el derecho computado sea la letra a) y que en las conexas se produzca o haya de
producirse una tributación distinta— se comprueba primero: si no concurre, el apartado no alcanza a la
obligación conexa y la respuesta es `DoesNotExtend` aunque el vencimiento del plazo no conste, porque
una regla que no llega no es una extensión sin prueba. Solo dentro de su supuesto la falta de
acreditación vuelve el resultado indeterminado. La excepción del 68.8 funciona igual, y por eso su
`consequence` es `DoesNotExtend` y no un valor indeterminado.

La enumeración es el idioma que el repositorio ya usa para un resultado con un tercer valor
(`Galicia_isd_ordinary_liquidation` publica `Indeterminate`), y evita el par de booleanos que obligaría
a leer dos salidas para saber si la primera significa algo.

**La excepción del art. 68.8 no se indetermina.** «Si la obligación es mancomunada y solo se reclama a
uno de los obligados tributarios la parte que le corresponde, el plazo no se interrumpe para los
demás» es una regla sobre el sujeto reclamado, no sobre el acto: si los dos hechos constan, el
resultado es `DoesNotExtend` aunque el vencimiento del plazo no esté acreditado. Se mantiene el
`label`/`exception` del ADR 029 y no se escribe con condición negativa (AGENTS.md §1.2).

## Decisión 3 — lo que no se modela y lo que no se amplía

- **El litigio, el concurso y las sanciones no se amplían.** El alcance de la suspensión del
  art. 68.8, párrafo tercero, sigue fuera del contrato: es una causa distinta de la interrupción y una
  entrada del art. 66.b) que este ticket no recibe (ADR 043 §1.5).
- **No se revive ninguna deuda.** `PrescriptionAlreadyExpired` sigue siendo el estado del reinicio y
  `prescription_restart_date` sigue siendo `Absent`; esta enmienda solo alinea el alcance del efecto
  con lo que el módulo ya decidía para la fecha.
- **No se infiere historia.** El módulo no reconstruye interrupciones anteriores ni compone el plazo
  de cuatro años: el vencimiento lo aporta el llamador compuesto con `W6-LGT-05` y, si hubo
  interrupciones anteriores, desde el reinicio anterior (ADR 018 §14). Si el llamador no lo acredita,
  el efecto queda indeterminado, que es la respuesta honesta.
- **No se certifica la prescripción completa.** El módulo publica el reinicio y el alcance del efecto;
  la composición del período final y su comparación con una fecha de prescripción efectiva siguen sin
  hacerse aquí y no se declaran auditadas por esta vía.

## Recongelado y efectos sobre las pruebas

`docs/wave6_backlog/lgt_deuda.json` cambia la `catala_metadata` de `W6-LGT-07` (huella nueva
`39472eae3c7a250bbd042960afbaa2e0379469629dfb43fba4277ca44cecd861`): añade la enumeración
`LgtInterruptionExtension`, declara los dos internos y cambia el tipo de las dos salidas en el
`produces`. Ninguna entrada cambia, ningún otro ticket cambia y `sources/` no se toca.

Los escenarios que afirmaban `true` con el vencimiento del plazo sin acreditar **no se ablandan**: su
expectativa pasa a `IndeterminateNotAccredited`, que es lo que el contrato nuevo exige, y los casos en
que el acto es posterior a un vencimiento acreditado pasan a `DoesNotExtend`, no a indeterminado. Se
añaden casos adversarios propios —último acto posterior al vencimiento acreditado, vencimiento
ausente con excepción mancomunada, iteración rota con un solo obligado, y el 68.9 con el derecho b)—
calculados desde este ADR y el texto del BOE, sin leer la implementación.

## Consecuencias

1. **Un cambio de tipo, dos salidas.** Un consumidor que lea estas salidas tiene tres valores y no
   puede confundir «no consta» con «no se extiende». Es un cambio de contrato: quien integre el motor
   tiene que tratarlo como tal.
2. **Riesgo asumido.** El módulo no verifica que el vencimiento que entrega el llamador esté bien
   compuesto; solo exige que conste y compara fechas. Un expediente con el vencimiento mal compuesto
   produce un efecto mal calificado y el módulo no lo detecta (mismo riesgo del ADR 043 §1.3).
3. **Estado del ticket.** Este ADR no declara `auditado` por sí solo: la firma la da el cierre del
   Auditor después de ejecutar las pruebas, y `auditado` no es `validado_aeat`.
