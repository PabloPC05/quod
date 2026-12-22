# Cierre de `W6-LGT-07`: el alcance del efecto del art. 68.8 y 68.9 sobre una interrupción acreditada

- **Fecha:** 2026-12-15
- **Base:** `origin/main` `0bc9e916fff96156008a364e6f3bbdf854fafe60`, más la rama de la PR #76
  (`pazos/lgt016-sin-lgt07-20261215`), que cierra `W6-LGT-01` y `W6-LGT-06`. Esta rama es separable:
  añade el art. 68 y no toca el art. 26 ni el art. 67.
- **Alcance:** el defecto que la revisión `#pullrequestreview-6359267565` de la PR #68 deja abierto en
  `Lgt_prescription_interruption`: `interruption_extends_to_other_obligors` e
  `interruption_extends_to_connected_obligations` se deducían de `interruption_occurred` aunque el
  estado dijera `PrescriptionAlreadyExpired` o `AwaitingExpiryAccreditation`.
- **Fuera de alcance:** sanciones, litigio, concurso, `PLAN.md`, el pool compartido y cualquier
  declaración ante la AEAT.
- **Fuente única del texto legal:** `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
  (BOE-A-2003-23186, commit `7ad7cc62dd7292a0c49ec52c6a468db4306112ec`), arts. 66 y 67 en las líneas
  1316-1362 y art. 68 en las 1368-1418.

## 1. El defecto, en una frase

Un booleano que cuenta actos acreditados no es el juicio de interrupción. El módulo publicaba
`interruption_extends_to_other_obligors = true` en dos situaciones en que la ley no lo dice: cuando el
último acto era posterior a un vencimiento ya acreditado —el derecho se había extinguido y el acto no
interrumpe nada— y cuando el vencimiento del plazo simplemente no constaba. Lo primero afirmaba un
efecto contra el texto; lo segundo convertía una pregunta sin respuesta acreditada en una afirmación.

## 2. Qué se cambia

| Pieza | Antes | Ahora |
| :--- | :--- | :--- |
| Hecho del efecto | `interruption_occurred` | `interruption_accredited` (interno): acto aplicable, lista ordenada, vencimiento acreditado y último acto no posterior a él |
| Tipo de las dos salidas | `boolean` | `LgtInterruptionExtension`: `Extends`, `DoesNotExtend`, `IndeterminateNotAccredited` |
| Último acto posterior al vencimiento | `true` | `DoesNotExtend` |
| Vencimiento o orden sin acreditar | `true` | `IndeterminateNotAccredited` |
| Excepción del 68.8 (mancomunada, reclamación parcial) | `false` | `DoesNotExtend`, y **no** se indetermina |
| Supuesto del 68.9 (derecho a) y tributación distinta) | se evaluaba junto a `interruption_occurred` | se decide **antes** que la acreditación: si no concurre, `DoesNotExtend` |

**Por qué una enumeración y no un booleano.** «No consta» y «no se extiende» son respuestas distintas y
el consumidor tiene que poder distinguirlas sin leer una segunda salida. El repositorio ya usa ese
idioma para un resultado con tercer valor (`Galicia_isd_ordinary_liquidation` publica `Indeterminate`).
Recongelado acotado en el `docs/ADR/054-recongelado-lgt07-alcance-del-efecto.md`; el ADR 043 §1 y el
ADR 044 siguen vigentes y el ADR 044 remite al 054 para esta pieza.

**Lo que no se toca.** El filtro de actos (68.1 a 68.5), la enumeración de clases, el reinicio del 68.6
y 68.7, el estado del reinicio y el vencimiento del plazo no cambian. No se revive ninguna deuda: con
el acto posterior al vencimiento la fecha de reinicio sigue siendo `Absent` y el estado sigue siendo
`PrescriptionAlreadyExpired`. No se infiere historia: el vencimiento lo compone el llamador con el
plazo de `W6-LGT-05` y, si hubo interrupciones anteriores, desde el reinicio anterior (ADR 018 §14).

## 3. Los tres indicadores de efecto, revisados uno a uno

| Salida | ¿Es un efecto jurídico? | Decisión |
| :--- | :--- | :--- |
| `interruption_occurred` | **no**: cuenta actos aplicables acreditados | se queda como `boolean` y el módulo lo documenta como recuento, no como juicio de interrupción (§9 del módulo) |
| `restart_waits_for_firm_resolution` | **no**: elige qué regla de reinicio aplica (68.6 o 68.7) | se queda como `boolean`; no afirma ni niega interrupción |
| `prescription_restart_date` | sí | ya estaba protegido: `optional` con estado que publica la causa; no se publica fecha sin vencimiento acreditado |
| `interruption_extends_to_other_obligors` | sí (68.8) | pasa a `LgtInterruptionExtension` |
| `interruption_extends_to_connected_obligations` | sí (68.9) | pasa a `LgtInterruptionExtension` |

## 4. Las pruebas, y lo que el Oracle ciego encontró

Los escenarios existentes no se ablandan: los que afirmaban `true` con el vencimiento sin acreditar
pasan a `IndeterminateNotAccredited`, y los que tenían el acto posterior a un vencimiento acreditado
pasan a `DoesNotExtend`. Cada expectativa se recalculó desde el ADR 054 y las fechas del propio
escenario, sin leer el módulo, y las dos derivaciones —la del Oracle y la del Coder— coincidieron en
los 905 escenarios previos.

Se añaden **cinco escenarios adversarios** nuevos, escritos por el rol Oracle con aislamiento (sin leer
el módulo ni los tests del Coder, solo el ADR 054, el art. 68 y la spec congelada):

| Escenario | Qué prueba | Resultado |
| :--- | :--- | :--- |
| `Test_W6LGT07_Eff_Act_After_Accredited_Expiry_Does_Not_Extend` | acto posterior al vencimiento acreditado | `DoesNotExtend`, `PrescriptionAlreadyExpired`, sin fecha |
| `Test_W6LGT07_Eff_Absent_Expiry_Indeterminate_Effect` | vencimiento sin acreditar, obligación simple | `IndeterminateNotAccredited` en el 68.8 y `DoesNotExtend` en las conexas |
| `Test_W6LGT07_Eff_Joint_Shared_Exception_Decides_Without_Expiry` | excepción mancomunada sin vencimiento | `DoesNotExtend` (la excepción decide sobre el sujeto, no sobre el acto) |
| `Test_W6LGT07_Eff_Unordered_Acts_Indeterminate_Effect` | actos desordenados con tributación distinta | `IndeterminateNotAccredited` en las dos, `NoChronologicalOrder` |
| `Test_W6LGT07_Eff_Right_B_Extends_But_Not_Connected` | derecho b) con tributación distinta | `Extends` a los obligados, `DoesNotExtend` en las conexas |

**Una discrepancia real, resuelta en el ADR.** El escenario del vencimiento sin acreditar y el de la
excepción mancomunada revelaron que el ADR 054 no fijaba el orden entre el supuesto del apartado y la
acreditación: la primera implementación indeterminaba las conexas aunque el 68.9 no alcanzara al
derecho computado. El Oracle sostuvo su lectura desde el texto —«cuando en éstas se produzca o haya de
producirse una tributación distinta» es el supuesto del apartado— y la decisión se escribió en el
ADR 054, no en el caso: el supuesto decide primero y solo dentro de él la falta de acreditación
indetermina. El módulo se corrigió; el caso del Oracle se reconció contra el ADR, no contra el código.

## 5. Pruebas y puertas, ejecutadas en local

`clerk` 1.3.2 del `devShell`, builds serializados con `scripts/clerk_slot.sh` y `LD_LIBRARY_PATH=`.

| Comprobación | Resultado |
| :--- | :--- |
| `clerk typecheck` | **RC 0**, 0 `ERROR`, 629 avisos (todos previos) |
| `clerk test --backend interpret lgt_2026` | **910/910**, 0 fallos |
| `clerk test --backend ocaml lgt_2026` | **910/910**, 0 fallos |
| `clerk test --backend python lgt_2026` | **910/910**, 0 fallos |
| `clerk test --backend c lgt_2026` | **910/910**, 0 fallos |
| `check_legal_text.py` | OK |
| `check_contracts.py` | OK |
| `check_boundaries.py` | OK |
| `collect_reports.py --strict` | OK, 0 dudas `alta`, 0 `needs_adr` |
| `check_repo.py` | OK, 0 errores |

Del total, **905 son los escenarios que ya existían** en el árbol de las dos ramas —ninguno retirado— y
5 son los adversarios nuevos; el techo de la oleada no cambia.

## 6. Límites y riesgos

- **No se certifica la prescripción completa.** El módulo publica el reinicio y el alcance del efecto;
  no compone el período final ni lo compara con una fecha de prescripción efectiva. El techo es
  `auditado`: no hay caso del Manual Práctico AEAT ni de Renta WEB Open sobre la LGT, ni fuzzing.
- **El vencimiento no se verifica.** El módulo exige que conste y compara fechas; si el llamador lo
  compone mal, el efecto sale mal calificado y el módulo no lo detecta.
- **La comprobación de orden es necesaria, no suficiente** (ADR 043 §1.2): verifica que el último acto
  sea el más reciente, no que la lista esté ordenada elemento a elemento.
- **Cambio de contrato.** Un consumidor de las dos salidas tiene tres valores y no dos: quien integre
  el motor tiene que tratarlo como tal.
- Java no ejecutado (no hay JDK) y CI de GitHub bloqueado por facturación.

## 7. Siguientes

1. Revisión personal de esta PR y de la de `W6-LGT-01`/`W6-LGT-06`, en ese orden.
2. Un caso de la AEAT o de Renta WEB Open sobre la LGT para pasar de `auditado` a `validado_aeat`.
3. La composición del período de prescripción final (inicio o reinicio más el plazo del art. 66) sigue
   siendo trabajo de cierre de oleada, no de este ticket (ADR 018 §14).
