# Revisión de la ruta LGT de deuda tras el NO-GO de la PR #45 — art. 68 sin hito, art. 67 sin hecho y art. 26 completo

Informe de la rama `pazos/pazos-lgt-20261215`, base `origin/main` `e5bdd775`. Cierra el NO-GO de la
revisión [`6355466491`](https://github.com/PabloPC05/quod/pull/45#pullrequestreview-6355466491) de la
PR #45 sobre los tres tickets de la ruta de deuda: **`W6-LGT-07` recuperado y rehecho**, **`W6-LGT-06`
con el contrato corregido** y **`W6-LGT-01` implementado**. No toca las sanciones, no crea cobertura
nueva y no declara `validado_aeat` nada.

## 1. Qué se cierra y qué no

| Ticket | Módulo | Antes | Ahora | Qué cambia |
| :--- | :--- | :--- | :--- | :--- |
| W6-LGT-07 | `Lgt_prescription_interruption` | `pendiente`, esqueleto (60 líneas) | `auditado` | Recuperado del archivo y rehecho contra el contrato nuevo: 538 líneas y 36 + 50 escenarios |
| W6-LGT-06 | `Lgt_prescription_computation` | `pendiente` (sin auditor) | `auditado` | La salida pasa a `optional` y la rama `Absent` deja de rellenarse con `filing_deadline_date` |
| W6-LGT-01 | `Lgt_late_payment_interest` | `pendiente`, esqueleto (99 líneas) | `auditado` | Implementados los cinco scopes del art. 26: 28 + 22 escenarios |

Los siete tickets de `lgt_deuda.json` quedan por tanto `auditado`. **Las siete sanciones de
`lgt_sanciones.json` siguen como estaban**: `W6-SAN-01` y `W6-SAN-02` auditados y `W6-SAN-03` a
`W6-SAN-07` pendientes. Esta rama no audita sanciones: el encargo de la revisión era cerrar la ruta de
deuda y no ampliar el frente de sanciones, y una auditoría de sanción exige una lectura completa del
articulado que aquí no se hace.

## 2. Los cinco defectos del NO-GO, uno a uno

| Lo que dijo la revisión | Qué se hizo |
| :--- | :--- |
| «con `restart_waits_for_firm_resolution=true` y fecha firme `Absent`, `prescription_restart_date` devuelve `day_after_last_act`; eso fabrica un reinicio mientras puede seguir suspendido» | `prescription_restart_date` es `optional of date`: con el hito sin acreditar la fecha es `Absent` y `restart_state` dice a qué se espera. No queda ninguna rama que devuelva el día siguiente al acto cuando el 68.7 la excluye |
| «distinguir espera sin fecha vs fecha determinada, salida optional/estado, no usar fecha fallback en cálculo de intereses/prescripción» | `restart_state` (`LgtPrescriptionRestartState`) publica ocho estados: cuatro de espera, `Restarted`, `NoInterruption`, `NoChronologicalOrder` y `PrescriptionAlreadyExpired` |
| «`List.last_element` exige orden cronológico garantizado y actos anteriores a la expiración» | `acts_chronologically_ordered` comprueba que ningún acto acreditado es posterior al último y `prescription_expiry_date` bloquea el acto posterior al vencimiento: en los dos casos no se calcula fecha |
| «incluir convenio concursal y notificación fiscal si aplicables o excluir explícitamente» | Se incluyen: `convenio_approval_date`, `debt_subject_to_convenio`, `convenio_debt_exigible_date` y `prosecutor_file_return_notice_date`, con las tres ramas del párrafo segundo y los dos hitos del párrafo primero separados |
| «LGT06 fecha `Absent` sustituida por `filing_deadline` es material» | La salida del art. 67 pasa a `optional of date` y ninguna rama `Absent` se rellena con la fecha de otro hecho |

El detalle de cada decisión está en
`docs/ADR/043-recongelado-lgt-deuda-art68-art67-art26.md`, que es el ADR que recongela los tres
tickets y fija la lectura del art. 26.

## 3. El recongelado, acotado a tres tickets

`docs/wave6_backlog/lgt_deuda.json` cambia solo lo que el contrato nuevo exige:

| Ticket | Huella nueva de la `catala-metadata` | Cambios |
| :--- | :--- | :--- |
| W6-LGT-01 | `236dabcc23de5320c8668819b032f48b897046424097f05a2f1f2cb86e566bef` | Añade `sanction_suspension_before_voluntary_period_end` (art. 26.2.c) |
| W6-LGT-06 | `0ab0af2ec946799a8f2e6c2e7fa95e7aa816730bb28b7e441ba40c6058e1ab98` | `prescription_start_date` pasa a `optional of date` |
| W6-LGT-07 | `cc7cac19018c90287e6c27fad834e24b15133d523890878c01c323220ddf36e7` | `prescription_restart_date` a `optional`; entradas del convenio y del Fiscal; `restart_state` y `acts_chronologically_ordered`; se retira `initial_prescription_start_date` |

Los demás tickets del fragmento no cambian, `sources/` no se toca y no hay redacción 2027 que
excluir en estos artículos (la única modificación con efectos de 2027 es la letra f) del art. 65.2).

## 4. Evidencia ejecutada

Todo con `clerk` 1.3.2 del `devShell` del `flake.nix`, los builds serializados con
`scripts/clerk_slot.sh` y `LD_LIBRARY_PATH=` para que el `nix` del sistema arranque.

| Comprobación | Comando | Resultado |
| :--- | :--- | :--- |
| Tipado global | `clerk typecheck` | **RC 0**, 0 `ERROR`, 671 avisos (todos previos salvo dos de entradas no consumidas de `W6-LGT-01`) |
| Suite `lgt_2026` · intérprete | `clerk test --backend interpret lgt_2026` | **881/881**, 0 fallos |
| Suite `lgt_2026` · OCaml | `clerk test --backend ocaml lgt_2026` | **881/881**, 0 fallos |
| Suite `lgt_2026` · Python | `clerk test --backend python lgt_2026` | **881/881**, 0 fallos |
| Suite `lgt_2026` · C | `clerk test --backend c lgt_2026` | **881/881**, 0 fallos |
| Suite `lgt_2026` · Java | — | **no viable**: no hay JDK en la máquina |
| Texto legal | `python3 scripts/check_legal_text.py` | **OK**, 9 359 párrafos, 6 363 idénticos byte a byte, 28 avisos |
| Contratos | `python3 scripts/check_contracts.py` | **OK**, 105 `mismatch` y 710 `pending` registrados |
| Fronteras | `python3 scripts/check_boundaries.py` | **OK**, 239/245 con las tres fronteras, 304/304 con sus clases de entrada |
| Índice de símbolos | `python3 scripts/generate_symbol_index.py` | **OK**, 350 módulos, 776 scopes, 927 símbolos |
| Cierres | `python3 scripts/collect_reports.py --strict` | **OK**, 800 informes, 0 errores, 0 dudas `alta`, 0 `needs_adr` |
| Puerta de repo | `python3 scripts/check_repo.py` | **OK**, 0 errores, 48 avisos (todos previos: fronteras del bloque 0 y tickets sin módulo de las oleadas 4 y 5) |

Los 881 casos son el total del target `lgt_2026`, es decir los catorce tickets de la oleada y no solo
los tres que se cierran. Cuatro backends dan el mismo recuento al caso. Java queda fuera por entorno,
no por divergencia: no se declara probado lo que no se ha ejecutado.

## 5. Dudas abiertas que el revisor debería leer

Ninguna exige ADR (la puerta estricta de `collect_reports.py` está en verde) y ninguna es de severidad
`alta`. Las cuatro que cambian algo si se recongela:

1. **`W6-LGT-07`, la clase agrupada** (`media`). `CriminalReferralOrProsecutorComplaint` reúne la
   remisión del tanto de culpa y la denuncia ante el Ministerio Fiscal, que el texto cierra con dos
   hitos alternativos. El módulo toma la notificación del Fiscal si consta y la resolución firme si no:
   no inventa fecha, pero separarlas con su hito propio exige un constructor nuevo.
2. **`W6-LGT-07`, el recurso contencioso-administrativo** (`media`, ya documentada en el ADR 029 §2.4).
   `ClaimOrAppealFiled` cubre también el recurso judicial, así que ese acto reinicia por el 68.6 y no
   por el párrafo primero del 68.7. Separarlo exige recongelado.
3. **`W6-LGT-01`, la asistencia mutua** (`media`). El art. 26.2.e) remite a «la normativa sobre
   asistencia mutua», que no está en `sources/`: el supuesto exige interés y la salvedad no se modela.
4. **`W6-LGT-01`, dos entradas no consumidas** (`baja`). La spec congelada declara `delay_start_date` y
   `delay_end_date` en `LgtDefaultInterestPeriod` y el scope no las usa porque no publica la ventana:
   `clerk` avisa de dos variables no usadas. Retirarlas o publicar la ventana es un recongelado menor.

## 6. Límites de esta revisión

- **No hay AEAT.** Ningún fichero de `tests/golden_aeat/` recorre un módulo de LGT y no hay perfil de
  fuzzing sobre él, así que el techo de estos tickets sigue siendo `auditado`. `validado_aeat` no se
  toca.
- **Cuatro backends, no cinco.** Java no se ha podido ejecutar por falta de JDK.
- **No se ha tocado código ajeno a la ruta de deuda:** ni módulos de sanciones, ni sus cierres, ni
  `clerk.toml`, ni `docs/PLAN.md`, ni el scheduler, ni la cola.
- **Los casos son sintéticos y con nombres genéricos.** No hay datos personales: las fechas y los
  importes están calculados a mano desde el BOE y los escenarios de varios ejercicios son inventados a
  propósito.
- **No se declara nada ante la AEAT.** Este informe no es una declaración tributaria ni una validación
  oficial: es una revisión interna de modelo.
- **CI bloqueado por facturación.** Las puertas se han corrido en local; no se declara ninguna verde en
  GitHub Actions porque no hay ejecución de GitHub Actions.
