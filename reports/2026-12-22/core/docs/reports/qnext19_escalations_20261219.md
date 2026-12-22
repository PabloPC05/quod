# QNEXT19 — reproducción y triaje de los 9 tests y 6 fuzz escalados (2026-12-19)

Nota del Integrador. **No es un ADR.** Recoge qué se ha leído de `auto/staging` (solo lectura por
SSH), cómo se ha reproducido cada escalado en una copia temporal aislada y a qué causa responde
cada uno. Ningún caso, umbral ni aserción se ha tocado: los recuentos de abajo son los que salen hoy
del código tal y como está.

Base de la reproducción: `auto/staging` = `a696b15585` (2026-12-19 22:22 +0100) más los dos commits
de `fix/qfix19-fiscal` (`ed32cc7a` y `bd5bcd35`), que no están ni en `main` ni en `auto/staging`.

## 1. Lo que se ha leído (solo lectura)

| Fuente | Contenido |
| :--- | :--- |
| `_target/wave_state_status.json` | estado de la cola: `updated_at 2026-12-19T21:47:24Z`, 0 activos, 17 `VERIFYING`, 71 `BLOCKED`, 1 `READY`, 0 en revisión Opus |
| `_target/wave_state_dev.json` | 544 tareas (seq 544): 388 `MERGED`, 67 `ESCALATED`, 17 `VERIFYING`, 71 `BLOCKED`, 1 `READY` |
| `_target/wave_state_escalations/<id>__<rol>.{diff,err}` | artefactos de los escalados (el `.err` son 128–305 B: solo el recuento, no el log) |
| `journalctl --user -u quod-feeder` | 104 líneas `ESCALATED` desde el 18-12; escalados de la tanda entre 01:38 y 22:20 del 19-12 |
| `git for-each-ref refs/heads/wave-2c/*` y `git diff auto/staging...<rama>` | ramas de los 15 escalados, 2–3 commits por delante de `auto/staging` |

La cola **no se ha tocado**: ni `tasks retry`, ni el estado, ni las ramas de staging. Los 15
escalados siguen `ESCALATED` en `auto/staging` y siguen sin reencolar.

## 2. Inventario

Seis tareas mecánicas `fuzz` y nueve tareas de agente con `3 fallo(s)` en el cierre. Son exactamente
los 6 + 9 que la cola tiene escalados:

| # | Tarea | Rama | Escalado | Recuento de la cola |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `W2-IB-01:fuzz` | — (mecánica) | 19-12 00:38 | `fuzz diferencial en rojo (1)` |
| 2 | `W2-IB-02:fuzz` | — | 19-12 01:41 | ídem |
| 3 | `W2-LR-01:fuzz` | — | 19-12 01:55 | ídem |
| 4 | `W2-LR-02:fuzz` | — | 19-12 14:00 | ídem |
| 5 | `W5-IP-13:fuzz` | — | 19-12 16:17 | ídem (`ImportError` al importar el módulo) |
| 6 | `W5-IP-15:fuzz` | — | 19-12 16:23 | ídem |
| 7 | `W4-SS-04:oracle` | `wave-2c/W4-SS-04/oracle` | 18-12 20:51 | `7 fallidos de 51` |
| 8 | `W4-SS-07:oracle` | `wave-2c/W4-SS-07/oracle` | 13-12 20:04 | `53 fallidos de 53` |
| 9 | `W4-SS-03:fix2` | `wave-2c/W4-SS-03/fix2` | 19-12 02:22 | `16 fallidos de 50` |
| 10 | `W5-IP-04:oracle` | `wave-2c/W5-IP-04/oracle` | 19-12 01:30 | `2 fallidos de 36` |
| 11 | `W5-IP-08:oracle` | `wave-2c/W5-IP-08/oracle` | 19-12 01:25 | `10 fallidos de 30` |
| 12 | `W2-BI-08:oracle` | `wave-2c/W2-BI-08/oracle` | 19-12 17:39 | `31 fallidos de 34` |
| 13 | `W2-BI-10:oracle` | `wave-2c/W2-BI-10/oracle` | 19-12 18:22 | `13 fallidos de 32` |
| 14 | `W2-BI-13:oracle` | `wave-2c/W2-BI-13/oracle` | 19-12 17:59 | `5 fallidos de 53` |
| 15 | `W2-LR-11:fix1` | `wave-2c/W2-LR-11/fix1` | 19-12 18:41 | `5 fallidos de 54` |

## 3. Los seis `fuzz`: verde con el arnés de `fix/qfix19-fiscal`

Comando de la cola (`scripts/wave2c_scheduler.py`, `FUZZ_SHELL`) sobre `auto/staging` + arnés de
`fix/qfix19-fiscal`, `QUOD_FUZZ_PROFILE=fast`:

```
python3 scripts/generate_ccaa_fuzzing.py --ccaa <slug> --module <módulo> --out <out> &&
LD_LIBRARY_PATH= scripts/clerk_slot.sh clerk build >/dev/null &&
QUOD_FUZZ_PROFILE=fast PYTHONPATH=tests/fuzzing python3 -m pytest <out> -q -n 2
```

Las tres órdenes van dentro de `nix develop --command bash -c '…'` —fuera del devShell no hay
`clerk`— y `clerk build` necesita el target del ticket (`ccaa_2026`, `ip_2026`). La receta
verificada, con las cifras que tiene que dar cada ticket, está en
`patches/qnext19-tests/README.md` y `docs/reports/qfast19_reintento_20261219.md`.

| Tarea | Fragmento / módulo | Resultado |
| :--- | :--- | :--- |
| `W2-IB-01` | `illes_balears` / `BalearicIslands_scale` | **4 passed** |
| `W2-IB-02` | `illes_balears` / `BalearicIslands_minimum` | **5 passed** |
| `W2-LR-01` | `la_rioja` / `LaRioja_scale` | **4 passed** |
| `W2-LR-02` | `la_rioja` / `LaRioja_minimum` | **2 passed** |
| `W5-IP-13` | `ip_itsgf` / `Ip_rights_and_options` | **1 passed** (1 *scope* omitido: fronteras de fragmento estatal) |
| `W5-IP-15` | `ip_itsgf` / `Ip_assessment_regime` | **1 passed** |

Clasificación:

- **`W2-IB-01/02` y `W2-LR-01/02`: defecto del arnés, corregido.** El generador sorteaba importes
  monetarios fuera del contrato del llamador (parte del mínimo por encima de la base, cuantías
  negativas del mínimo, cuotas negativas); la corrección de `ed32cc7a` los acota al dominio y deja
  el mismo número de aserciones. Es la conclusión de
  `docs/reports/triage_w2ib_w2lr_contract_20261219.md`, ahora confirmada ejecutando la puerta.
- **`W5-IP-13` y `W5-IP-15`: obsoletos, sin defecto de cálculo.** Los dos escalaron con un
  `ImportError` al importar el módulo generado, es decir, mientras el módulo no estaba registrado o
  construido en el target `ip_2026`. Hoy `clerk.toml:57` registra los 19 módulos del target —
  `Ip_rights_and_options`, `Ip_assessment_regime` e `Itsgf_taxable_event` incluidos— y las dos
  puertas pasan. No hay nada que corregir en el modelo: lo que falta es reencolar la tarea.

El arnés corregido **no está en `main` ni en `auto/staging`**: hasta que se coja `fix/qfix19-fiscal`,
los cuatro autonómicos volverán a escalar en la próxima pasada.

## 4. Los nueve tests: recuento reproducido, sin tocar un caso

Copia temporal aislada (`/tmp`), `auto/staging` + rama del Coder del ticket + fichero del Oracle,
`clerk test <fichero> --backend python`:

| Tarea | Recuento de la cola | Reproducido | ¿Cuadra? |
| :--- | :--- | :--- | :--- |
| `W4-SS-04:oracle` | 7 / 51 | 7 fallidos, 44 pasados, 51 | sí |
| `W4-SS-07:oracle` | 53 / 53 | la rama del Coder **no fusiona** con `auto/staging` | no ejecutable |
| `W4-SS-03:fix2` | 16 / 50 | 16 fallidos de 88 al correr los dos ficheros (test del Coder + Oracle) | sí (16) |
| `W5-IP-04:oracle` | 2 / 36 | 2 fallidos, 34 pasados, 36 | sí |
| `W5-IP-08:oracle` | 10 / 30 | 10 fallidos, 20 pasados, 30 | sí |
| `W2-BI-08:oracle` | 31 / 34 | 31 fallidos, 3 pasados, 34 | sí |
| `W2-BI-10:oracle` | 13 / 32 | 13 fallidos, 19 pasados, 32 | sí |
| `W2-BI-13:oracle` | 5 / 53 | 5 fallidos, 48 pasados, 53 | sí |
| `W2-LR-11:fix1` | 5 / 54 | 5 fallidos, 97 pasados, 102 (dos ficheros) | sí (5) |

Los cinco tickets cuyo módulo no está en `main` —`W2-BI-08/10/13` y `W5-IP-04/08`— quedan
reproducibles con los parches de `patches/qnext19-tests/`, aplicables sobre `auto/staging` y
validados con `git apply --check` sobre un checkout limpio.

### 4.1 Desacuerdos de cálculo, con el texto de por medio (no se corrigen aquí)

- **`W2-LR-11` (5 casos, un solo hallazgo).** El Oracle exige el suelo del art. 32.16 en el
  **resultado** (`section_14_deductions = [-$500,00; $400,00]` → total `0,00`); el módulo acota
  **cada sumando** en `$0` antes de sumar y da `$400,00`. El comentario del caso cita el art. 32.16 y
  el art. 77.2 LIRPF. Decidir si un sumando negativo se anula antes de sumar es del Planner o de un
  ADR, no del Integrador.
- **`W4-SS-03` (16 casos, deducción por gastos genéricos).** El Oracle aplica ADR 003 §4.1 (suelo en
  `$0` de la deducción) sobre una base negativa: `-1.000,00 × 7 %` → deducción `$0,00` y neto
  `-1.000,00`. El módulo publica la deducción con signo (`-$70,00`) y neto `-$930,00`. Es la duda que
  el propio `fix2` escala en su cierre.
- **`W5-IP-04` (2 casos).** Los dos que el cierre del Oracle ya marca con `needs_adr: true`: la
  dirección ejercida por un familiar del grupo (art. 4.8.Dos.c, párr. 3) y una remuneración positiva
  sobre una totalidad nula (divisor cero, ADR 003 §3.e.4).
- **`W5-IP-08` (10 casos).** Los tres grupos de divergencia que el cierre del Oracle aísla en el
  art. 11 (valor del inmueble afecto y bienes afectos).
- **`W2-BI-08/10/13` y `W4-SS-04`.** Recuentos altos pero parciales (31/34, 13/32, 5/53, 7/51): son
  discrepancias de casos concretos sobre módulos implementados, no un fallo sistémico del arnés.

### 4.2 `W4-SS-07`: deriva del recongelado y rama que ya no fusiona

El fichero del Oracle cita la huella de la `catala-metadata` congelada `2cdb405d…`; el módulo de
`auto/staging` cita `6c0a0b70…`; el fragmento `docs/wave4_backlog/cotizaciones.json` declara hoy
`96ff8337…` (que es, en efecto, el `sha256` de su `catala_metadata`). Tres huellas distintas para el
mismo ticket: el módulo de staging se escribió contra una congelación anterior a la del Oracle, y la
rama del Coder —que trae la reescritura— choca con staging en la línea de la huella y en 37 hunks de
su test. El `53 de 53` de la cola se midió el 13-12 sobre una base en la que la fusión sí entraba;
hoy no entra. Decidir cuál de las tres congelaciones vale es del Planner.

## 5. Clasificación final

| Causa | Tareas | Estado |
| :--- | :--- | :--- |
| Arnés de fuzzing (contrato del llamador, ADR 003 §4.4) | `W2-IB-01/02`, `W2-LR-01/02` | **corregido** en `fix/qfix19-fiscal`, pendiente de llegar a staging |
| Configuración obsoleta (módulo ya registrado y construido) | `W5-IP-13`, `W5-IP-15` | **obsoleto**: la puerta pasa; solo falta reencolar |
| Desacuerdo de cálculo con el texto fijado | `W2-LR-11`, `W4-SS-03`, `W5-IP-04`, `W5-IP-08`, `W2-BI-08/10/13`, `W4-SS-04` | **real**: decisión del Planner o ADR; los cierres ya lo dicen |
| Deriva del recongelado + rama que no fusiona | `W4-SS-07` | **real y bloqueante**: Planner fija la congelación, el Coder rebasa |

No se ha encontrado ningún otro defecto técnico del arnés ni de las puertas después de la corrección
de `fix/qfix19-fiscal`: los 7 recuentos de test reproducidos coinciden al caso con los de la cola, lo
que descarta que sean artefactos de la herramienta.

## 6. Cambios recientes que explican el estado

- `main`: PR #115 (`_state_module` llama a `_bridge.ensure(package)`; sin él, todo fragmento estatal
  fallaba con `ImportError`) y PR #116 (`enum_of` sortea con `st.one_of` las variantes con contenido
  enumerado).
- `auto/staging` (19-12): entran W2-BI-09 y W5-IP-13 (`fix1` + `auditor-r2`), W2-LR-13 y W2-BI-22/24,
  y el fuzz de W4-IS-07/08, W4-IVA-05 y W5-IP-09/12. A las 22:22 la cola queda sin tareas activas.
- El registro de módulos en el target `ip_2026` se hizo en staging después del 14-12: por eso los
  `ImportError` de `W5-IP-13/15` ya no se reproducen.

## 7. Límites de esta nota

- Backend `python` únicamente. La cola informó los mismos recuentos en `c` y `ocaml` para los nueve
  tests; no se han vuelto a correr los otros dos.
- Perfil `QUOD_FUZZ_PROFILE=fast` (200 ejemplos). El `default` (10.000) y el `ci` no se han ejecutado.
- `pytest -n 2` en vez de `-n auto`, por presión de memoria en la máquina de reproducción; el número
  de ejemplos no cambia con el paralelismo.
- No se ha ejecutado el piloto completo, ni `clerk typecheck` global sobre `auto/staging`, ni
  `check_repo.py` sobre el árbol de staging.
- Los artefactos `.err` de la cola truncan el log a 400 caracteres: la causa exacta de cada `fuzz`
  se ha reconstruido reejecutando la puerta, no leyendo el mensaje guardado.

## 8. Pendiente (no tocado en esta rama)

1. Llevar `fix/qfix19-fiscal` a `auto/staging`; sin él, los cuatro `fuzz` autonómicos vuelven a
   escalar.
2. Reencolar `W5-IP-13:fuzz` y `W5-IP-15:fuzz`: la puerta pasa y no hace falta cambio de código.
3. Planner: decidir el suelo por sumando (`W2-LR-11`) y el suelo de la deducción por gastos genéricos
   sobre base negativa (`W4-SS-03`); ADR para las dudas `needs_adr` de `W5-IP-04` y `W5-IP-08`.
4. Planner: fijar cuál de las tres congelaciones de `W4-SS-07` vale; después, rebasar la rama del
   Coder (hoy no fusiona con `auto/staging`).
5. Reencolar los siete `oracle`/`coder` de cálculo cuando (3) esté decidido.
