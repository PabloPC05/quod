# QFAST19: las 17 parejas con un rol `VERIFYING` y el hermano `ESCALATED` (2026-12-19)

El `merge_worker` del scheduler (`scripts/wave2c_scheduler.py`) fusiona un ticket **solo** cuando el
Coder y el Oracle están los dos en `VERIFYING` (`mergeable_units`). Cuando un rol entregaba y el otro
se quedaba `ESCALATED`, la pareja entraba en un limbo que nadie cerraba: no formaba unidad, nadie la
relanzaba (`ESCALATED` no se lanza sin que Opus lo pida) y `idle()` daba la cola por terminada con
ella dentro. En `dev-machine`, el estado del 19-12-2026 a las 23:17 tenía **exactamente 17 parejas**
así, todas con target `auto/staging`, y `wave_state_status.json` las publicaba como `verifying` para
siempre.

Este informe fija el comportamiento nuevo (`tasks feeder`), la evidencia sobre el snapshot real, el
plan de recuperación y el de rollback, ya probados **en una copia aislada**. No se ha tocado
`auto/staging`, ni `main`, ni la cola real, ni se ha ratificado ningún ADR.

## 1. Qué hace la pareja en el limbo

`pair_limbos` (puro, solo mira el estado) detecta las parejas Coder+Oracle de un mismo ticket y
target con **un** rol `VERIFYING` y **el otro** `ESCALATED`. `pair_triage` las clasifica con la misma
evidencia que miraría el `merge_worker` —el cierre del ticket antes que el cruce— y con la escalada
del hermano:

| Acción | Cuándo | Qué hace |
| :--- | :--- | :--- |
| `late` | el hermano se escaló por `timeout`/`idle`, su rama tiene un sha nuevo y ningún cierre lo bloquea | nada: lo recoge `recover_late_deliveries` con su tope (`MAX_LATE_RECOVERIES`) y sin relanzar al agente |
| `relaunch` | `timeout`/`idle` **sin** entrega y con tope disponible (`MAX_PAIR_RECOVERIES = 1`) | el hermano vuelve a `READY`; **no** gasta intento (`attempts` no cambia) y la mitad entregada sigue en `VERIFYING` |
| `settle` | cierre con `needs_adr`, duda de severidad `alta`, comprobación en `fail`, fallo gastado, entrega ya rechazada o tope de relanzamientos agotado | la mitad entregada pasa a `ESCALATED` con el motivo y el sha que lo sostiene (`pair_reason`, `pair_settled`); el hermano **conserva** su escalada |

Invariantes que no se tocan:

1. **Doble validación.** El feeder nunca fusiona, ni deja que la mitad entregada entre sola al
   `merge_worker`: si el hermano no puede recuperarse, la pareja se cierra como pareja. `MERGED`
   sigue siendo 388 antes y después.
2. **Sin reintentos infinitos.** El relanzamiento está topado por `MAX_PAIR_RECOVERIES`
   (`--task-max-pair-recoveries`) y el cierre es idempotente por `hermano@sha`: el mismo limbo no se
   cierra dos veces.
3. **`needs_adr` se distingue.** La escalada de la mitad que espera queda en `needs_adr` frente a
   `pair` (severidad, `verify`, fallo), y `wave_state_status.json` publica `pairs.needs_adr` con los
   tickets que piden ADR.
4. **Hilo vivo, no se toca.** Como en la entrega tardía, un hermano cuyo hilo sigue vivo no se
   cierra: su rama todavía puede moverse. Sin `t3` que conteste se da por vivo (falla cerrado).
5. **Nada de esto avanza el target.** El feeder no mergea, no hace push y no escribe en `auto/staging`.

## 2. Evidencia sobre el snapshot real (17 parejas)

Snapshot `_target/wave_state_dev.json` de `dev-machine` leído por SSH (solo lectura):
`sha256 8386669dbdce1007baf9f37bccd9938f9befa2d7f3f13cf0e6cff8c62d73477d`, 544 tareas
(`MERGED 388`, `BLOCKED 71`, `ESCALATED 67`, `VERIFYING 17`, `READY 1`), `updated_at` del 19-12.

| Ticket | Espera (`VERIFYING`) | Hermano `ESCALATED` | Escalada del hermano | Evidencia del cierre | Acción |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `W2-BI-01` | `W2-BI-01:coder` | `W2-BI-01:oracle` | `timeout` | `needs_adr` | `settle` |
| `W2-BI-03` | `W2-BI-03:coder` | `W2-BI-03:oracle` | `timeout` | `needs_adr` | `settle` |
| `W2-BI-05` | `W2-BI-05:oracle` | `W2-BI-05:coder` | `timeout` | `verify` | `settle` |
| `W2-BI-08` | `W2-BI-08:coder` | `W2-BI-08:oracle` | `fail` | `needs_adr` | `settle` |
| `W2-BI-10` | `W2-BI-10:coder` | `W2-BI-10:oracle` | `fail` | `needs_adr` | `settle` |
| `W2-BI-13` | `W2-BI-13:coder` | `W2-BI-13:oracle` | `fail` | `needs_adr` | `settle` |
| `W2-BI-21` | `W2-BI-21:coder` | `W2-BI-21:oracle` | `timeout` | `needs_adr` | `settle` |
| `W2-LR-14` | `W2-LR-14:coder` | `W2-LR-14:oracle` | `timeout` | `needs_adr` | `settle` |
| `W4-IVA-08` | `W4-IVA-08:coder` | `W4-IVA-08:oracle` | `timeout` | `needs_adr` | `settle` |
| `W4-IVR-09` | `W4-IVR-09:coder` | `W4-IVR-09:oracle` | prefijo de `last_error` | `needs_adr` | `settle` |
| `W4-SS-04` | `W4-SS-04:coder` | `W4-SS-04:oracle` | `fail` | `needs_adr` | `settle` |
| `W4-SS-07` | `W4-SS-07:coder` | `W4-SS-07:oracle` | prefijo de `last_error` | `fail` | `settle` |
| `W5-IP-04` | `W5-IP-04:coder` | `W5-IP-04:oracle` | `fail` | `needs_adr` | `settle` |
| `W5-IP-06` | `W5-IP-06:coder` | `W5-IP-06:oracle` | `merge` | `needs_adr` | `settle` |
| `W5-IP-07` | `W5-IP-07:coder` | `W5-IP-07:oracle` | `timeout` | `needs_adr` | `settle` |
| `W5-IP-08` | `W5-IP-08:coder` | `W5-IP-08:oracle` | `fail` | `needs_adr` | `settle` |
| `W5-ISD-MD-01` | `W5-ISD-MD-01:oracle` | `W5-ISD-MD-01:coder` | prefijo de `last_error` | `idle` | `relaunch` |

Resumen del plan: **`needs_adr` 14, `verify` 1, `fail` 1, `idle` 1** (16 `settle`, 1 `relaunch`).

Dos matices que la evidencia deja claros:

- En `W2-BI-08/10/13`, `W4-SS-04`, `W5-IP-04/08` el hermano se escaló por `fail` (tests en rojo),
  pero su cierre además deja una duda con `needs_adr`: el `merge_worker` para por el cierre antes que
  por el cruce, así que el motivo que se le enseña a Opus es el ADR y la escalada original del
  hermano se conserva en su propio campo.
- `W5-ISD-MD-01:coder` es el único caso transitorio **sin entrega**: su rama existe y está a
  **0 commits** de `auto/staging`. Se relanza una vez; `attempts` no sube.

## 3. Cómo se probó (copia aislada, sin tocar la cola real)

```
# 1. snapshot real, solo lectura por SSH a dev-machine
scp dev-machine:~/actualizar-ramas/quod/_target/wave_state_dev.json /tmp/qfast19-aislado/
# 2. copia aislada del repo (32 MB, bare) para que `git show`/`rev-list` vean las ramas reales
git clone --bare ssh://dev-machine/home/pablo/actualizar-ramas/quod /tmp/qfast19-aislado/repo.git
# 3. simulación: no escribe nada (el sha del snapshot no cambia)
python3 scripts/run_wave2_queue.py --root /tmp/qfast19-aislado/repo.git tasks \
    --tasks-file /tmp/qfast19-aislado/wave_state_dev.json feeder --threads idle --json
# 4. ensayo del plan sobre la copia
python3 scripts/run_wave2_queue.py --root /tmp/qfast19-aislado/repo.git tasks \
    --tasks-file /tmp/qfast19-aislado/wave_state_dev.json feeder --threads idle --apply
# 5. idempotencia: el segundo pase no encuentra ninguna pareja
#    "feeder: 0 pareja(s) en el limbo, aplicado" / "aplicado: nada"
```

Las 34 ramas de las 17 parejas se verificaron contra el repo real: `rev-parse` y
`rev-list --count auto/staging..rama` coinciden al 100 % con la copia aislada (`auto/staging` =
`a696b155`, 34 ramas comprobadas, 0 discrepancias).

Efecto del plan sobre la copia (`MERGED` intacto):

| Medida | Antes | Después |
| :--- | :--- | :--- |
| `VERIFYING` | 17 | 1 (`W5-ISD-MD-01:oracle`, esperando al hermano relanzado) |
| `ESCALATED` | 67 | 82 |
| `READY` | 1 | 2 (el hermano relanzado) |
| `MERGED` | 388 | 388 |
| Tickets con `pairs.needs_adr` | — | 14 |

## 4. Plan de recuperación en `auto/staging` (exacto; **no ejecutado** aquí)

Requisito: el coordinador autoriza. El feeder no ratifica ADR ni fusiona nada por sí solo.

```bash
# 0. En dev-machine, dentro del repo de la cola. Copia fechada y huella del estado.
cd ~/actualizar-ramas/quod
cp _target/wave_state_dev.json  _target/wave_state_dev.json.bak-qfast19-$(date -u +%Y%m%dT%H%M%SZ)
sha256sum _target/wave_state_dev.json        # 8386669d… en este snapshot

# 1. Plan en seco, con la vivacidad REAL de los hilos (`check` consulta t3). No escribe nada.
python3 scripts/run_wave2_queue.py tasks feeder --threads check

# 2. (Opcional) confirmar a mano que los hilos de los hermanos están ociosos:
#    por cada pareja del plan:  t3 thread show <hilo del hermano> --json  → "status": "completed"

# 3. Aplicar, con tope por si se quiere ir de poco en poco.
python3 scripts/run_wave2_queue.py tasks feeder --threads check --apply --limit 17

# 4. Comprobar el resultado.
python3 scripts/run_wave2_queue.py tasks status
#    esperado: "verifying" vacío (o solo parejas esperando a un hermano relanzado),
#              "merged": 388, y "pairs": {"needs_adr": [los 14 tickets], ...}
```

Alternativa sin CLI: `tasks run --watch` aplica el mismo plan en cada sondeo (`cycle(recover=True)`),
después de la entrega tardía y antes de lanzar.

Desbloqueo posterior (lo decide el coordinador, uno por uno): `tasks retry <ticket>:<rol>` devuelve
la tarea a `READY`, y además limpia `pair_settled`/`pair_recoveries`, así que la pareja vuelve a
poder cerrarse con evidencia nueva. Para los 14 `needs_adr` la puerta es el ADR: el feeder no lo
ratifica.

## 5. Rollback (exacto, probado en la copia)

| Qué se deshace | Comando | Comprobación |
| :--- | :--- | :--- |
| El cierre de parejas | `cp _target/wave_state_dev.json.bak-qfast19-<ts> _target/wave_state_dev.json` | `sha256sum` = el del respaldo y `tasks feeder --threads check` vuelve a listar las mismas 17 parejas |
| Una pareja concreta | `tasks retry <ticket>:<rol>` | la tarea queda `READY` con `pair_*` a cero y `attempts` a 0 |
| Los artefactos de la escalada | `rm _target/wave_state_escalations/<ticket>__<rol>.diff _target/wave_state_escalations/<ticket>__<rol>.err` | opcional: son evidencia, no estado |
| Un merge ya integrado en `auto/staging` | `git switch -c rollback/<ticket> auto/staging && git revert -m 1 <sha-del-merge> && git push origin rollback/<ticket>` | **nunca** `--force`: se deshace con un commit de reversión y su PR |

Probado en la copia aislada: tras `--apply`, restaurar el respaldo devuelve
`sha256 8386669dbdce1007baf9f37bccd9938f9befa2d7f3f13cf0e6cff8c62d73477d` y el plan vuelve a
`needs_adr 14, verify 1, fail 1, idle 1`, 17 parejas. El rollback es exacto y no deja residuo en el
estado.

## 6. Pruebas

```
python3 -m unittest scripts.tests.test_wave2c_scheduler        # 136 tests, 2 fallos de entorno
python3 -m unittest scripts.tests.test_run_wave2_queue \
      scripts.tests.test_integrate_wave2 scripts.tests.test_wire_wave2   # 212 tests OK
python3 -m unittest discover -s scripts/tests                  # 1142 tests: los mismos fallos
                                                               # de entorno que la base
python3 scripts/check_repo.py                                  # OK (152 avisos previos)
```

Los 16 tests nuevos (`PairLimboTest`) fijan: que la mitad entregada no entra sola al `merge_worker`;
que un cierre con `needs_adr` se distingue de severidad alta y de una comprobación en rojo; que un
hilo vivo no se toca; que una entrega tardía limpia se recupera **antes** de cerrar la pareja; que el
relanzamiento es único y no gasta intento; que sin lanzador no se relanza; que el cierre es
idempotente por `hermano@sha` y que `tasks feeder` sin `--apply` no escribe ni un byte.

Fallos que quedan, todos anteriores a este cambio y de la máquina (comprobado ejecutando la base con
el árbol limpio: los mismos):

- `PoolTest.test_default_pool_dir_al_lado_del_repo`: en macOS el `tmpdir` es `/var/...` y su
  resuelto `/private/var/...`; en Linux (CI) no aparece.
- `test_clerk_slot.*` (3) y `test_aeat_evidence_registry.SyntheticTreeTest.*` (7): necesitan
  `clerk`/`nix` reales o un árbol sintético que en esta máquina no se monta.
- `MergeTest.test_merge_secuencial_nunca_dos_a_la_vez` es una carrera con su hilo «rival»: en
  aislado falla 3 de 3 **igual con y sin este cambio** (espera 4 unidades de fuzz y ve 2) y dentro
  de la suite es intermitente. No toca el feeder ni lo toca el feeder a él.

## 7. Límites

- No se ha tocado `main`, `staging`, `auto/staging`, otras ramas, la cola real, credenciales ni
  servicios. La copia aislada vive en `/tmp/qfast19-aislado/` y se puede borrar.
- No se ha ratificado ningún ADR ni se ha abierto PR. Los 14 `needs_adr` siguen pidiendo decisión.
- No se ha lanzado ningún agente ni ningún piloto pesado: cero `clerk`, cero fuzzing, cero RAM de
  agentes. El único coste fue clonar 32 MB y leer refs por SSH.
- La clasificación lee **lo mismo** que el `merge_worker` (el cierre del ticket en su sha y la
  escalada del hermano). No interpreta la ley ni cambia un caso, un umbral o una aserción: un cierre
  con `needs_adr` sigue siendo un cierre con `needs_adr`.
- `--threads idle` es una **simulación** de la vivacidad de los hilos. La ejecución real debe usar el
  valor por defecto `--threads check`; si un hilo sigue vivo, esa pareja espera (falla cerrado).
