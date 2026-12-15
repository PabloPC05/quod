# Revisión de la tanda 6 — LGT deuda y sanciones (evidencia y límites)

> **Continuidad (2026-12-15).** Esta revisión dejó cuatro tickets `pendiente` con cuatro cierres y dos
> sin auditoría. La rama `coverage/next-lgt-next-20261215` cierra esa deuda en
> `docs/AUDIT_W6_LGT_NEXT_2026-12-15.md`: audita `W6-LGT-06` y `W6-SAN-04`, recupera `W6-LGT-07` de
> las ramas archivadas y revisa `W6-SAN-03`, `W6-SAN-05`, `W6-SAN-06` y `W6-SAN-07`. Este informe se
> conserva como registro de la primera pasada.

Informe de la rama `coverage/lgt-20261215`, base `origin/main` `f1f4ead0`. Revisa los **seis** tickets de la
oleada 6 que tenían los cuatro cierres (Planner, Coder, Oracle y Auditor) y decide su estado en
`docs/COVERAGE.md`. **No es validación AEAT, no crea ningún módulo, no cambia una sola línea de Catala y no
mueve la cola.**

## 1. Qué se cierra y qué no

Catorce tickets en la oleada 6 (siete de deuda en `docs/wave6_backlog/lgt_deuda.json`, siete de sanciones en
`docs/wave6_backlog/lgt_sanciones.json`). Todos los módulos están cableados: fichero en `src/lgt/2026/`, target
`lgt_2026` en `clerk.toml:51-54` y dos ficheros de test por ticket en `src/lgt/tests/`. Lo que decide el estado
es el cierre, no el fichero:

| Ticket | Módulo | Cierres | Estado aquí | Motivo |
| :--- | :--- | :--- | :--- | :--- |
| W6-LGT-02 | `Lgt_late_filing_surcharge` | 4/4 | `auditado` | verificado en esta rama |
| W6-LGT-03 | `Lgt_enforcement_surcharges` | 4/4 | `auditado` | verificado en esta rama |
| W6-LGT-04 | `Lgt_voluntary_period_deadlines` | 4/4 | `auditado` | verificado en esta rama |
| W6-LGT-05 | `Lgt_prescription_periods` | 4/4 | `auditado` | verificado en esta rama |
| W6-SAN-01 | `Lgt_qualification_abuse_and_simulation` | 4/4 | `auditado` | verificado en esta rama |
| W6-SAN-02 | `Lgt_penalty_common_rules` | 4/4 | `auditado` | verificado; queda una duda `media` |
| W6-LGT-06 | `Lgt_prescription_computation` | 3/4 | `pendiente` | sin cierre de auditoría |
| W6-SAN-04 | `Lgt_penalty_assessment_and_refunds` | 3/4 | `pendiente` | sin cierre de auditoría |
| W6-SAN-03 | `Lgt_penalty_failure_to_pay` | 4/4 | `pendiente` | fuera del lote; condición negativa sin confirmar |
| W6-SAN-05 | `Lgt_penalty_improper_requests_and_offsets` | 4/4 | `pendiente` | fuera del lote |
| W6-SAN-06 | `Lgt_penalty_norm_conflict` | 4/4 | `pendiente` | fuera del lote |
| W6-SAN-07 | `Lgt_penalty_gradation_and_reductions` | 4/4 | `pendiente` | fuera del lote |
| W6-LGT-01 | `Lgt_late_payment_interest` | 1/4 | `pendiente` | esqueleto sin código Catala |
| W6-LGT-07 | `Lgt_prescription_interruption` | 1/4 | `pendiente` | implementación archivada, no fusionada |

Que un ticket tenga los cuatro informes **no basta**: los seis que se cierran aquí se han vuelto a ejecutar
(§2), se ha comprobado que su auditoría es posterior al código (§4) y se ha leído el código contra el texto
fijado. Los cuatro que tienen cuatro cierres y siguen `pendiente` no se auditan en esta rama: preferimos dejar
un ticket abierto a firmar una lectura que no hemos hecho.

## 2. Evidencia ejecutada

Todo con `clerk` 1.3.2 del `devShell` del `flake.nix` (el binario suelto del store no resuelve `zarith`; hace
falta el `ocamlc` envuelto de `nix/ocaml-libdir.nix`). Los builds van serializados con `scripts/clerk_slot.sh`
(plazas compartidas por máquina, dos por defecto) y `LD_LIBRARY_PATH=` para que el `nix` del sistema arranque.

| Comprobación | Comando | Resultado |
| :--- | :--- | :--- |
| Tipado global | `clerk typecheck` | **RC 0**, 0 `ERROR`, 742 avisos (todos previos) |
| Suite 6A · intérprete | `clerk test --backend interpret lgt_2026` | **0 fallos / 741 / 100 %** |
| Suite 6A · OCaml | `clerk test --backend ocaml lgt_2026` | **0 fallos / 741 / 100 %** |
| Suite 6A · Python | `clerk test --backend python lgt_2026` | **0 fallos / 741 / 100 %** |
| Suite 6A · C | `clerk test --backend c lgt_2026` | **0 fallos / 741 / 100 %** |
| Suite 6A · Java | `clerk test --backend java lgt_2026` | **no viable**: no hay JDK en la máquina (RC 127) |
| Texto legal | `python3 scripts/check_legal_text.py` | **OK**, 9 253 párrafos, 6 303 idénticos byte a byte, 28 avisos |
| Contratos | `python3 scripts/check_contracts.py` | **OK** |
| Fronteras | `python3 scripts/check_boundaries.py` | **OK**, 238/244 con las tres fronteras, 301/301 con sus clases |
| Cierres | `python3 scripts/collect_reports.py --strict` | **OK**, 789 informes, 0 errores, 0 dudas `alta`, 0 `needs_adr` |
| Puerta de repo | `python3 scripts/check_repo.py` | **OK**, 0 errores, 49 avisos |

Los 741 casos son el total del target `lgt_2026`, es decir **los catorce** tickets de la oleada, no solo los
seis que se cierran. Cuatro backends (intérprete, OCaml, Python y C) dan el mismo recuento al caso, que es lo
que exige la nota de `auditado` en `docs/COVERAGE.md`. Java queda fuera por entorno, no por una divergencia de
resultados: sin JDK no hay backend que ejecutar, y no se declara probado lo que no se ha ejecutado.

## 3. Fuentes y vigencia

Las tres normas están fijadas en `sources/MANIFEST.json` y su SHA-256 se ha recalculado en esta rama:

| Norma | Fichero | SHA-256 | Comprobado |
| :--- | :--- | :--- | :--- |
| LGT 58/2003 | `sources/lgt_58_2003/2026/BOE-A-2003-23186.md` | `c88cd022a6c1670e…` | coincide |
| RGR 939/2005 | `sources/lgt_58_2003/2026/BOE-A-2005-14803.md` | `f3ac80ee270baf8c…` | coincide |
| RGAT 1065/2007 | `sources/lgt_58_2003/2026/BOE-A-2007-15984.md` | `71236b2cbbcf92bc…` | coincide |

La instantánea lleva `last_updated: 2027-01-01` y una única modificación con efectos de 2027 en el cuerpo: la
letra f) del art. 65.2, por el Real Decreto-ley 43/2026 (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:1302`).
**Ningún artículo de este lote la toca** (arts. 13, 15 y 16 de calificación y conflicto; 27 y 28 de recargos;
62 de plazos; 66 y 66 bis de prescripción; 183 y 184 de reglas comunes de la sanción), así que no hay redacción
2027 que excluir ni instantánea `pre2027` que usar.

Los ficheros de `current` se leen literales: `check_legal_text.py` confirma 6 303 párrafos idénticos byte a
byte, y la única condición negativa que avisa en `src/lgt/` es
`src/lgt/2026/lgt_penalty_failure_to_pay.catala_en.md:320`, de `W6-SAN-03`, que **no** entra en este lote.

## 4. Los cierres no son de antes del código

Una auditoría anterior a la última modificación del módulo no audita nada. Comprobado commit a commit que el
commit del cierre del Auditor es descendiente del último commit de su módulo:

| Ticket | Último commit del módulo | Commit del cierre | Veredicto |
| :--- | :--- | :--- | :--- |
| W6-LGT-02 | `624d7d10` (2026-12-12) | 2026-12-13 | posterior |
| W6-LGT-03 | `248863e1` (2026-12-12) | 2026-12-13 | posterior |
| W6-LGT-04 | `3f3ce2fc` (2026-12-13) | 2026-12-13 | posterior |
| W6-LGT-05 | `b4ea7523` (2026-12-12) | 2026-12-13 | posterior |
| W6-SAN-01 | `6f4a4204` (2026-12-12) | 2026-12-13 | posterior |
| W6-SAN-02 | `77721c35` (2026-12-12) | 2026-12-13 | posterior |

Los informes no son de goma: citan `fichero:línea` del módulo, del test y de `sources/`, y su `checks_run`
registra los comandos con su duración. Se ha leído el código de los seis contra el texto fijado y no se ha
encontrado divergencia, atajo anti-conflicto ni redondeo encadenado. Dos lecturas que se comprobaron a mano por
ser las que más se prestan a error:

- **`W6-LGT-02`, `interest_excluded_by_surcharge`.** El párrafo segundo del art. 27.2 excluye «las sanciones
  (…) y los intereses de demora devengados hasta la presentación»; el párrafo tercero, el del 15 por ciento,
  excluye **solo** las sanciones. La salida vale `not (twelve_months_elapsed)`, que es la traducción literal de
  esa asimetría.
- **`W6-LGT-05`, art. 66 bis.2.** Los diez años cuelgan del 66 bis.1 como `exception` encadenada sobre el plazo
  general de cuatro años, sin condición negativa y sin duplicar la cifra; el día inicial es
  `Date.add_round_down of filing_deadline_date, 1 day`, que es el «día siguiente» del precepto.

## 5. Dudas que quedan abiertas

Ninguna exige ADR y ninguna es de severidad `alta`, que son las dos únicas que bloquean
(`collect_reports.py --strict`). Reparto por ticket y rol, tal como queda en `docs/ticket_reports/`:

| Ticket | Planner | Coder | Oracle | Auditor |
| :--- | :--- | :--- | :--- | :--- |
| W6-LGT-02 | 1 `media` | 0 | 4 `media` + 3 `baja` | 3 `baja` |
| W6-LGT-03 | 1 `baja` | 2 `baja` + 1 `media` | 2 `media` + 1 `baja` | 2 `baja` |
| W6-LGT-04 | 1 `media` | 3 `baja` | 3 `baja` | 2 `baja` |
| W6-LGT-05 | 1 `baja` | 1 `baja` | 1 `media` + 1 `baja` | 3 `baja` |
| W6-SAN-01 | 1 `media` | 2 `baja` | 3 `media` + 3 `baja` | 2 `baja` |
| W6-SAN-02 | 1 `media` + 1 `baja` | 2 `baja` | 2 `media` + 2 `baja` | 1 `media` + 1 `baja` |

Las tres que conviene que lea quien revise la PR, porque son las que sí cambian algo si se recongela:

1. **`W6-SAN-02`, `LgtInfringementClass` sin productor** (duda `media` del Auditor). La enumeración se declara
   pero ningún scope la publica, así que `unitary_classification` es una salida constante `true` y no informa de
   la clase. Es coherente con el alcance del ticket —las clases concretas son los arts. 191 a 206— y no se ha
   inventado un campo para rellenarlo, pero un consumidor que necesite la clase tendrá que recongelar la spec.
2. **`W6-LGT-02`, suelo `Money.max of $0`** (duda `baja` del Auditor). El ADR 003 §4.1 dice que los importes
   negativos solo se recortan donde la ley lo manda y que las precondiciones del llamador se documentan, no se
   enmascaran. El art. 27.2 no pone suelo. Dentro del dominio declarado no cambia ningún resultado.
3. **`W6-LGT-02`, el párrafo del art. 27.2 que prohíbe impedir la comprobación**
   (`sources/lgt_58_2003/2026/BOE-A-2003-23186.md:566`) no está transcrito ni declarado fuera de alcance. Es
   omisión documental: el `source_lines` congelado del ticket fija 554-564.

## 6. Por qué `W6-LGT-01` y `W6-LGT-07` no entran, y cuál es la ruta siguiente

Los dos son los únicos tickets de la oleada cuyo `target_file` no tiene código Catala: son esqueletos con la
`catala-metadata` congelada y el cuerpo en «Pendiente.» (`check_boundaries.py` los lista como «sin módulo
implementado en src/»). Implementarlos aquí choca con dos cosas:

- **Contrato roto por dependencia mutua.** El interés de demora del art. 26 se calcula sobre la deuda y su
  período, y el art. 26.2.b) remite al período ejecutivo del art. 28 (ya implementado en `W6-LGT-03`), pero la
  deuda regularizada necesita el reinicio del cómputo del art. 68.7, que es `W6-LGT-07`. `W6-LGT-01` no tiene
  contrato que consumir mientras el 68 no exista.
- **Hay trabajo pendiente que recuperar antes de escribir.** `W6-LGT-07` **ya está implementado**: 504 líneas
  en `archive/adr029/wave-2c/W6-LGT-07/coder` (`3ca409f8`) y 36 escenarios de Oracle en
  `archive/adr029/wave-2c/W6-LGT-07/oracle` (`d3e8791d`), más el cierre del Coder (`d3480369`,
  `a841a98e`). Ninguna de esas ramas está fusionada en `main` y **ninguna tiene cierre de auditoría**.

Ruta siguiente, en este orden:

1. **Recuperar `W6-LGT-07`** desde las dos ramas archivadas, reejecutar `cross_check_wave2.py` contra la
   `catala-metadata` vigente tras el ADR 029 y pasar el auditor. El artefacto ya existe: no hace falta reescribir
   el art. 68, hace falta probarlo y auditarlo.
2. **`W6-LGT-06` y `W6-SAN-04`:** cerrar su auditoría. Tienen módulo con código y Coder y Oracle cerrados; lo que
   falta es el cuarto informe, y sin él `collect_reports.py` no los deja entrar en `auditado`.
3. **`W6-SAN-03`:** confirmar contra el art. 191 que `:320` (`not (prior_requirement_for_same_concepts_and_periods)`)
   es literal del BOE y no un atajo, y auditarlo. Es la única condición negativa avisada en `src/lgt/`.
4. **`W6-LGT-01`** solo después del paso 1.

## 7. Límites de esta revisión

- **No hay AEAT.** Ningún fichero de `tests/golden_aeat/` recorre un módulo de LGT y no hay perfil de fuzzing
  sobre él, así que el techo de estos tickets es `auditado`. `validado_aeat` no se toca.
- **Cuatro backends, no cinco.** Java no se ha podido ejecutar por falta de JDK.
- **No se ha tocado el código.** Esta rama cambia `docs/COVERAGE.md` en las dos secciones de la oleada 6 y añade
  este informe. No toca módulos, tests, backlog, `clerk.toml`, `docs/PLAN.md`, el scheduler ni la cola.
- **No se ha tocado ningún fichero global ajeno:** en `docs/COVERAGE.md` solo se editan las dos secciones de la
  oleada 6A y solo las filas de sus catorce tickets.
- **Los cuatro tickets que siguen `pendiente` con cuatro cierres** (`W6-SAN-03`, `W6-SAN-05`, `W6-SAN-06`,
  `W6-SAN-07`) no se han auditado en esta rama. Que la suite los ejecute no es auditarlos.
- **CI bloqueado por facturación.** Las puertas se han corrido en local; ninguna se declara verde en GitHub
  Actions porque no hay ejecución de GitHub Actions.
