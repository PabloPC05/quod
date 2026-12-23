# QFAST19 · Navarra: preparación de los 17 tickets candidatos (2026-12-19)

Rama `fix/qfast19-navarra` en el worktree de Luffy. Se integra `origin/fix/qnext19-navarra`
(fast-forward sobre `45d8f388`, 4 ficheros) y se implementa la **preparación** de los 17 tickets
que el informe de QNEXT19 deja «realmente desbloqueables»: dependencias verificadas, vigencia
medida contra la instantánea fijada del `MANIFEST` y dudas cruzadas contra la clasificación del
ADR-2C. La siembra se prueba **solo** en copias temporales: **no se ha sembrado nada en vivo, no
se ha recongelado ningún fragmento y no se ha firmado ninguna entrada del ADR**.

## 1. Base y límites comprobados

| Comprobación | Resultado |
| :--- | :--- |
| `git fetch origin` | sin novedades en `main`: `origin/main` = `45d8f388` |
| Rama integrada | `origin/fix/qnext19-navarra` = `1e283f1d`, fast-forward, sin conflictos |
| Fragmento del Planner | `docs/wave2_backlog/navarra.json`, SHA-256 `246437e0…5558`, **solo lectura** |
| Norma fijada | `MANIFEST#CCAA_NAVARRA` = DFL 4/2008, `tax_year` 2026, consolidación 2026-04-20, 628.535 bytes, SHA-256 `685bf13d…4222` |
| Módulos de Navarra en `src/` | ninguno (`src/ccaa/2026/navarra/` no existe): nada sembrado |
| Procesos pesados | `check_repo.py` (23 s) y la suite de `scripts/tests` (82 s); el resto, focalizado |
| Pilotos | no ejecutados: no hay módulos de Navarra que pilotar |
| Dev-machine (SSH) | no usada: todo lo necesario está en este checkout, y el acceso es solo de lectura |

No se ha tocado `main`, ni staging, ni la cola real, ni `clerk.toml` vivo, ni `docs/COVERAGE.md`
vivo, ni credenciales, ni servicios. Sin `--force`, sin PR y sin ratificar el ADR.

## 2. Qué se entrega

| Fichero | Qué es |
| :--- | :--- |
| `scripts/qfast19_navarra_prepare.py` | El comando: verifica, planifica, siembra (idempotente) y deshace |
| `scripts/tests/test_qfast19_navarra_prepare.py` | 25 pruebas: repo sintético (semántica) y Planner congelado real |
| `docs/reports/qfast19_navarra_preparacion_20261219.md` | Este informe |

Los esqueletos, el registro en `clerk.toml` y las filas de `COVERAGE.md` los genera **el mismo
código** que `scripts/wire_wave2.py` (`module_skeleton`, `test_skeleton`, `register_modules`,
`add_coverage_rows`): el subconjunto no puede separarse del cableado oficial mientras el resto
sigue bloqueado, y la simulación lo comprueba comparando los 51 ficheros con los de
`wire_wave2.py navarra` en un tercer árbol temporal.

## 3. Los 17 candidatos (y por qué los otros 28 no lo son)

Regla del informe de QNEXT19 (§4): *lanzable* (cierre transitivo de `depends_on` vacío) **y**
*cerrable* (ninguna duda `alta` abierta, ni por la columna del ADR ni por el cruce por artículos).

| Ticket | Lote | Módulo | Ronda |
| :--- | :--- | :--- | ---: |
| `W2-NA-01` | W2-A | `Navarre_taxable_event` | 0 |
| `W2-NA-02` | W2-A | `Navarre_exempt_income` | 0 |
| `W2-NA-04` | W2-A | `Navarre_personal_scope` | 0 |
| `W2-NA-07` | W2-A | `Navarre_in_kind_employment` | 0 |
| `W2-NA-09` | W2-A | `Navarre_capital_income` | 0 |
| `W2-NA-11` | W2-A | `Navarre_movable_capital_gross` | 0 |
| `W2-NA-13` | W2-A | `Navarre_income_individualization` | 0 |
| `W2-NA-16` | W2-A | `Navarre_business_assets` | 0 |
| `W2-NA-18` | W2-A | `Navarre_capital_gains_valuation` | 0 |
| `W2-NA-19` | W2-A | `Navarre_capital_gains_specifics` | 0 |
| `W2-NA-22` | W2-A | `Navarre_transparency` | 0 |
| `W2-NA-23` | W2-A | `Navarre_collective_investment_and_image_rights` | 0 |
| `W2-NA-29` | W2-B | `Navarre_unions_and_parties_deduction` | 4 |
| `W2-NA-31` | W2-B | `Navarre_care_deduction` | 4 |
| `W2-NA-32` | W2-B | `Navarre_employee_shareholding_deduction` | 4 |
| `W2-NA-34` | W2-B | `Navarre_energy_efficiency_deduction` | 4 |
| `W2-NA-41` | W2-C | `Navarre_energy_and_birth_deductions` | 7 |

Los 28 bloqueados se reparten así (motivos calculados por el propio comando, no a mano):

| Motivo | Tickets |
| :--- | ---: |
| Solo dependencias pendientes (10) | `W2-NA-05`, `W2-NA-06`, `W2-NA-08`, `W2-NA-12`, `W2-NA-17`, `W2-NA-20`, `W2-NA-21`, `W2-NA-26`, `W2-NA-36`, `W2-NA-38` |
| Solo dudas `alta` abiertas (13) | `W2-NA-03`, `W2-NA-10`, `W2-NA-14`, `W2-NA-24`, `W2-NA-27`, `W2-NA-30`, `W2-NA-33`, `W2-NA-35`, `W2-NA-40`, `W2-NA-42`, `W2-NA-43`, `W2-NA-44`, `W2-NA-45` |
| Las dos cosas (5) | `W2-NA-15`, `W2-NA-25`, `W2-NA-28`, `W2-NA-37`, `W2-NA-39` |

## 4. Verificación contra el Planner congelado

| Comprobación | Resultado |
| :--- | :--- |
| Fragmento vs fichero de decisiones (SHA-256) | casa: `246437e0…5558` |
| Ids y DAG | `W2-NA-01` … `W2-NA-45` consecutivos, sin ciclos, ningún `depends_on` a un lote posterior |
| `source_lines` de los 45 tickets | 91 rangos, todos dentro de la instantánea fijada; ningún ticket sin ellos |
| Vigencia | `tax_year` 2026 y consolidación 2026-04-20 ≤ cierre de 2026: la instantánea es la vigente |
| Redacción 2027 | `excluded_2027_notes` vacío y la comprobación documentada en el fragmento |
| Dudas | 30 clasificadas (19 `alta`, 9 `media`, 2 `baja`), 30 con `needs_adr`; **0 dudas `alta` alcanzan a un candidato** |
| Recongelado | `W2-NA-10`, `W2-NA-25`, `W2-NA-35`, `W2-NA-42`: ninguno es candidato |
| `catala-metadata` | 17/17 con huella declarada igual a la del texto congelado |
| Nombres y contrato | 17/17 `target_file`/`test_file`/`oracle_test_file` casan con el módulo; `produces` no vacío; 17 `module_name` distintos |
| Discrepancias ADR ↔ artículos | 5 (D-1, D-6, D-15, D-28, D-29): se usa la **unión**, que es la lectura más estricta |

## 5. Simulación aislada (aislada, reproducible e idempotente)

```bash
python3 scripts/qfast19_navarra_prepare.py --simulate
```

Copia en `mktemp -d` las rutas que la preparación toca (1.096 ficheros: `clerk.toml`, `src/`,
`docs/wave2_backlog/`, `docs/COVERAGE.md`, `docs/SYMBOLS_INDEX.md`, el fichero de decisiones,
`MANIFEST` e instantánea de Navarra), prepara allí los 17, repite, intenta sembrar los 28
bloqueados uno a uno y deshace con `--rollback`. Nada de eso toca el repo vivo; los temporales se
borran siempre.

| Pasada | Creados | 2.ª pasada | Bloqueados rechazados | Clerk | COVERAGE | Rollback | Árbol restaurado | = `wire_wave2` |
| ---: | ---: | :--- | ---: | ---: | ---: | ---: | :--- | :--- |
| 1 | 51 | idempotente | 28 / 28 | 17 | 17 | 55 acciones | byte a byte igual | 51 / 51 |
| 2 | 51 | idempotente | 28 / 28 | 17 | 17 | 55 acciones | byte a byte igual | 51 / 51 |

- **Plan**: `deca45b6…3166e`, idéntico en las dos pasadas e idéntico entre ejecuciones (3,5 s en total).
- **Ficheros**: 17 módulos + 17 tests del Coder + 17 tests del Oracle; la `catala-metadata` escrita
  se compara línea a línea con `comment_subscopes(catala_metadata)` del Planner.
- **Bloqueados**: los 28 se rechazan con su motivo (`dependencias pendientes…`, `dudas altas
  abiertas: N-D-…`) y el árbol no cambia tras ningún rechazo.
- **Rollback**: 51 borrados + 3 restauraciones + el directorio vacío; el manifiesto de huellas
  antes/después no tiene ni un fichero de más, de menos o cambiado.

## 6. Comando y rollback de la siembra real (verificados, no ejecutados)

La siembra real requiere autorización del Integrador y el ADR-2C en firme; queda fuera de este
encargo. Los tres comandos se han ejecutado de punta a punta **sobre una copia temporal** con
`--root`, y el rollback deja esa copia byte a byte como estaba:

```bash
# 1) Verificar sin escribir (0 problemas = los 17 se pueden preparar)
python3 scripts/qfast19_navarra_prepare.py --check

# 2) Sembrar (idempotente; deja estado y copias junto al fichero de estado)
python3 scripts/qfast19_navarra_prepare.py --prepare --state "${TMPDIR}/qfast19_navarra_estado.json"

# 3) Deshacer exactamente lo sembrado
python3 scripts/qfast19_navarra_prepare.py --rollback --state "${TMPDIR}/qfast19_navarra_estado.json"
```

`--prepare` sin `--state` no arranca (no habría forma de deshacer). El rollback solo borra ficheros
que siguen teniendo la huella con la que se crearon: si el Coder ya escribió en un módulo, se
niega con la lista de ficheros modificados en vez de perder trabajo.

## 7. Pruebas ejecutadas

| Prueba | Comando | Resultado |
| :--- | :--- | :--- |
| Tests nuevos | `python3 -m unittest scripts.tests.test_qfast19_navarra_prepare` | 25 OK (0,3 s) |
| Suite de los comprobadores | `python3 -m unittest discover -s scripts/tests` | 1.151 tests: 11 fallos **preexistentes y ambientales**, idénticos sin mis ficheros |
| Integridad del repo | `python3 scripts/check_repo.py` | OK (23 s, 152 avisos, los mismos que la base) |
| Simulación aislada | `python3 scripts/qfast19_navarra_prepare.py --simulate` | 2/2 pasadas sin problemas |
| Mutaciones de las puertas | guarda de bloqueados, ausencia en vivo y restauración del rollback anuladas | las tres las detectan los tests (1 fallo cada una) |

Los 11 fallos de la suite son de `test_aeat_evidence_registry` (7), `test_clerk_slot` (3) y
`test_wave2c_scheduler` (1): `tempfile` devuelve `/var/…` y `Path.resolve()` `/private/var/…` en
este macOS, y `clerk` no está instalado (código 127). Se reproducen igual **sin** los ficheros de
este encargo, así que no son una regresión de esta rama. `clerk typecheck` no se ha ejecutado: no
hay binario en el host y no hay módulos nuevos en el repo que compilar mientras no se siembre.

## 8. Límites

- Solo se preparan 17 de 45. Los 28 restantes necesitan cerrar una duda `alta` (ADR-2C firmado) o
  fusionar sus dependencias; el comando los rechaza aunque se le pasen a mano con `--tickets`.
- El escenario es `hoy`: cerrar dudas de clase `texto` ampliaría la lista, pero exige recongelar el
  fragmento (`AGENTS.md` §5.1) y volver a leerlo; el SHA-256 fijado hace que la preparación falle
  antes de sembrar nada si el Planner cambia.
- No se ha firmado ninguna entrada del ADR-2C ni se ha tocado `open_doubts`, `needs_adr` ni
  `docs/WAVE2_BACKLOG.json`.
- La siembra real no se ha ejecutado: lo verificado es la ruta completa en una copia temporal.
- `wire_wave2.py navarra` (los 45 de una vez) sigue siendo el comando de cierre de la oleada; este
  subconjunto no lo sustituye, solo adelanta lo que ya está desbloqueado.
