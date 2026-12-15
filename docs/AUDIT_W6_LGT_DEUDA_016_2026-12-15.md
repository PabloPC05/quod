# Cierre acotado de la ruta LGT de deuda: el art. 67 sin fecha de relleno y el art. 26 del caso ordinario

Informe de la rama `pazos/lgt016-sin-lgt07-20261215`, base `origin/main`
`0bc9e916fff96156008a364e6f3bbdf854fafe60`. **Cierra `W6-LGT-01` y `W6-LGT-06` y solo esos dos.**
`W6-LGT-07` queda fuera a propósito: su `catala_metadata` se recongela para que el fragmento no consuma
una fecha `optional` como obligatoria, pero el módulo sigue siendo un esqueleto y **no se declara
`auditado`**. No se toca ninguna otra oleada.

## 1. Qué se cierra y qué no

| Ticket | Módulo | Antes | Ahora | Qué cambia |
| :--- | :--- | :--- | :--- | :--- |
| `W6-LGT-06` | `Lgt_prescription_computation` | `pendiente` | `auditado` | `prescription_start_date` pasa a `optional of date` y la rama `Absent` deja de rellenarse con `filing_deadline_date` |
| `W6-LGT-01` | `Lgt_late_payment_interest` | `pendiente`, esqueleto | `auditado` | Se implementan los cinco scopes del art. 26 sobre el caso ordinario y la conexión con el art. 27.2 |
| `W6-LGT-07` | `Lgt_prescription_interruption` | `pendiente`, esqueleto | `pendiente`, esqueleto | **Solo** la `catala_metadata` recongelada (ADR 043 Parte 1). Sin código, sin escenarios, sin auditoría |

Las sanciones (`lgt_sanciones.json`), la LIRPF, el IS, el ISD, el IVA y la LGT autonómica no cambian.
No hay `validado_aeat` en ningún ticket: no existe caso del Manual Práctico AEAT ni de Renta WEB Open
sobre la LGT y no se simula.

## 2. Los dos defectos que esta rama cierra

### 2.1. El art. 67 no publica como día inicial la fecha de otro hecho

En `main`, `LgtPrescriptionStartDate.prescription_start_date` era `date` y las cuatro reglas que
consumen una fecha `optional` escribían su rama `Absent` con `filing_deadline_date`. Esa fecha es el
hecho del art. 67.1, caso a), y no el de la letra c), el de la letra d) ni el de los hechos del
presupuesto de la responsabilidad: publicarla como día inicial de esas reglas entrega al consumidor
(el art. 68 y el art. 26) un período de devengo que la ley no le da. Ahora la salida es
`optional of date` y la rama `Absent` devuelve `Absent`, que es la respuesta del precepto y no un
relleno (ADR 043 §2, ADR 003 §4.4).

### 2.2. El art. 26 del caso ordinario y la salvedad del art. 27.2 sin duplicar el interés

El caso modelado es la regularización **voluntaria** de ejercicios previos, sin procedimiento judicial
ni concursal: presentación extemporánea sin requerimiento previo. El interés lo decide el art. 26 con la
salvedad del art. 26.2.b), que remite al art. 27.2, y esa salvedad **se consume, no se reimplementa**:

| Escenario | Supuesto | `late_filing_surcharge_regime_applies` | Resultado |
| :--- | :--- | :--- | :--- |
| `Test_Interes_RegularizacionVoluntaria_EjerciciosPrevios_SinInteres` | presentación extemporánea | `true` | base `$0.00`, interés `$0.00`, tipo medio `Absent` |
| `Test_Interes_RegularizacionConRequerimiento_EjerciciosPrevios_Devenga` | presentación extemporánea | `false` | interés `$99.90` sobre `$2,500.00` con dos tramos |

`late_filing_surcharge_regime_applies` es la salida `late_filing_surcharge_applies` de
`LgtLateFilingSurchargeApplicability` (`W6-LGT-02`, `auditado`) y entra por el `consumes` del ticket.

**El interés del art. 27 no se duplica.** Dentro del régimen del art. 27.2, su párrafo tercero manda
exigir interés desde el día siguiente al término de los doce meses; ese interés es del art. 27 y lo
compone `W6-LGT-02`. El art. 26 no lo añade: `default_interest_due = false` significa «el art. 26 no
añade», no «no se paga nada», y el módulo no publica ningún importe por ese concepto.

### 2.3. Las tasas y los días son del llamador, y son sintéticos

Ni el interés legal del dinero ni el tipo de la Ley de Presupuestos están en `sources/`: son entradas
del llamador (ADR 018 §4) y quien integre el motor tiene que aportar los de cada período. Los
escenarios declaran sus tramos y el informe del art. 26 documenta su origen: 184 días al `3.5 %`
(`2024-07-01` a `2024-12-31`, 31 + 31 + 30 + 31 + 30 + 31) y 181 días al `4.5 %`
(`2025-01-01` a `2025-06-30`, 31 + 28 + 31 + 30 + 31 + 30, año no bisiesto);
`$2,500.00 × 14.585 ÷ 365 = $99.90` con el divisor de 365 días (ADR 018 §2) y redondeo único
(ADR 003 §3.d). **Los tipos son cifras declaradas y acotadas al escenario, no los históricos de las
notas del BOE**; los demás escenarios usan tipos redondos (`4 %`, `5 %`) para no sugerir una fuente
que no existe.

## 3. El recongelado, acotado a tres tickets

`docs/wave6_backlog/lgt_deuda.json` cambia solo lo que el contrato nuevo exige, y la huella de cada
spec es el SHA-256 de su texto:

| Ticket | Huella de la `catala_metadata` | Cambios |
| :--- | :--- | :--- |
| `W6-LGT-01` | `236dabcc23de5320c8668819b032f48b897046424097f05a2f1f2cb86e566bef` | Añade `sanction_suspension_before_voluntary_period_end` (art. 26.2.c *in fine*, ADR 043 Parte 4) |
| `W6-LGT-06` | `0ab0af2ec946799a8f2e6c2e7fa95e7aa816730bb28b7e441ba40c6058e1ab98` | `prescription_start_date` pasa a `optional of date` |
| `W6-LGT-07` | `cc7cac19018c90287e6c27fad834e24b15133d523890878c01c323220ddf36e7` | Recongelado del ADR 043 Parte 1: reinicio `optional`, `restart_state`, orden comprobado, entradas del convenio y del Ministerio Fiscal, y se retira `initial_prescription_start_date`. **Sin implementación en esta rama** |

Los demás tickets del fragmento no cambian, `sources/` no se toca y no hay redacción 2027 que excluir
en estos artículos. Las citas `ADR 043 §N` de los módulos y de los cierres se han alineado con las
partes del ADR: §1 art. 68, §2 art. 67, Parte 3 y Parte 4 art. 26.

## 4. Pruebas y puertas, ejecutadas en local

Con `clerk` 1.3.2 del `devShell` del `flake.nix`, los builds serializados con `scripts/clerk_slot.sh` y
`LD_LIBRARY_PATH=` para que el `nix` del sistema arranque.

| Comprobación | Comando | Resultado |
| :--- | :--- | :--- |
| Tipado global | `clerk typecheck` | **RC 0**, 0 `ERROR` |
| Suite `lgt_2026` · intérprete | `clerk test --backend interpret lgt_2026` | **797/797**, 0 fallos |
| Suite `lgt_2026` · OCaml | `clerk test --backend ocaml lgt_2026` | **797/797**, 0 fallos |
| Suite `lgt_2026` · Python | `clerk test --backend python lgt_2026` | **797/797**, 0 fallos |
| Suite `lgt_2026` · C | `clerk test --backend c lgt_2026` | **797/797**, 0 fallos |
| Texto legal | `check_legal_text.py` | OK, 29 avisos (todos previos y fuera de `src/lgt/`) |
| Contratos | `check_contracts.py` | OK |
| Fronteras | `check_boundaries.py` | OK |
| Cierres | `collect_reports.py --strict` | OK, 0 dudas `alta`, 0 `needs_adr` |
| Estructura | `check_repo.py` | OK, 0 errores (1 aviso nuevo y esperado: `W6-LGT-07` sin módulo implementado) |

Reparto de los 797 del target: 741 de base más 30 + 22 escenarios del art. 26 (Coder y Oracle) y 2 + 2
del art. 67, sin retirar ninguno de los que ya existían.

## 5. Límites y riesgos

- **Sin AEAT y sin fuzzing.** El techo es `auditado`; no se declara nada ante la AEAT.
- **Los días no se recalculan.** Catala 1.3.2 no resta fechas en días (ADR 018 §3): el módulo recibe
  `delay_days` y `segment_days` y publica la ventana de fechas con cada tramo, de modo que la
  composición del llamador es auditable, pero **el módulo no verifica que los días cuadren con la
  ventana**. Un expediente con días y fechas incoherentes no se detecta aquí.
- **`W6-LGT-07` no se certifica.** La prescripción no se declara auditada: falta la interrupción
  implementada y probada, y sin ella no hay período de devengo completo que sostener.
- **Duda abierta de severidad `media`**: la salvedad del art. 26.2.e) remite a una normativa de
  asistencia mutua que no está en `sources/`.
- **Java no ejecutado** (no hay JDK en la máquina) y **CI de GitHub bloqueado por facturación**: las
  puertas se corren en local.

## 6. Siguientes

1. Revisión personal de esta PR.
2. El art. 68 (`W6-LGT-07`) en su propia revisión: la interrupción, el orden de los actos, el
   vencimiento acreditado y el alcance del art. 68.8 y 68.9.
3. Un caso de la AEAT o de Renta WEB Open sobre el art. 26 o el art. 67 para pasar de `auditado` a
   `validado_aeat`.
