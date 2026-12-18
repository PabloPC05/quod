# AGENTS.md — Reglas operativas de Quod

Este archivo rige el trabajo de todos los agentes en `quod` (`CLAUDE.md` es un enlace simbólico a este archivo).

## 1. Principios innegociables

1. **Nunca alterar el texto legal:** el texto en español incluido en `.catala_en.md` se copia literalmente desde `sources/`. Prohibido resumir o parafrasear el BOE.
2. **Prohibido ocultar conflictos:** las excepciones legales se modelan con `label` y `exception`. Prohibido usar condiciones negativas artificiales (`not condition_B`) para silenciar un `Conflict`.
3. **Cero duplicación de tipos base:** `money`, `decimal`, `date` y `duration` son nativos de Catala. Los tipos compartidos se definen únicamente en `src/core/fiscal_types.catala_en.md`.
4. **Vocabulario canónico obligatorio:** consultar `docs/GLOSSARY.md` antes de nombrar cualquier `scope`, campo o variable.
5. **Cero módulos huérfanos:** todo `.catala_en.md` en `src/` debe estar registrado en `clerk.toml` y en `docs/COVERAGE.md`.
6. **Aislamiento en paralelo:** cada tarea atómica corre en su propio `git worktree`; los pipelines compartidos se protegen con `flock`.

## 2. Flujo de trabajo en 4 roles

| Fase | Rol | Entrada | Salida | Regla de bloqueo |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Legal Planner** | `sources/` + `docs/GLOSSARY.md` | Spec de `scopes`, tipos, excepciones y nuevas entradas de glosario. | No escribe Catala. Si hay ambigüedad, exige `docs/ADR/`. |
| 2 | **Catala Coder** | Spec + texto literal BOE | `.catala_en.md` + tests de frontera (`src/lirpf/tests/`, `src/ccaa/tests/`). | Pasa `clerk typecheck` global, los tests de su módulo y `scripts/check_repo.py`. |
| 3 | **Blind Auditor** | Diff + `sources/` (sin historial del Coder) | Revisión literal, hacks anti-conflicto, redondeos y devengo. | Rechaza la PR ante divergencias o atajos prohibidos. |
| 4 | **Test & Oracle** | Spec congelada + texto literal (sin el código del Coder) | `test_<modulo>_oracle.catala_en.md` y `tests/golden_aeat/`/`tests/fuzzing/`. | 4 puntos de frontera por umbral (`0`, `u-0.01`, `u`, `u+0.01`) y las `edge_classes` del ticket. |

## 3. Definition of Done (`validado_aeat` en `docs/COVERAGE.md`)

- [ ] Texto literal verificado contra `sources/` y huella en `sources/MANIFEST.json`.
- [ ] `python3 scripts/check_repo.py` en verde.
- [ ] `clerk typecheck` y `clerk test` en verde (`ocaml`, `python`, `c`).
- [ ] Fronteras cubiertas (`0`, `u-0.01`, `u`, `u+0.01`) y cero `ConflictError` en fuzzing.
- [ ] Cierre JSON de cada rol en `docs/ticket_reports/` y `python3 scripts/collect_reports.py --strict` en verde (lo ejecuta también `check_repo.py`).
- [ ] Coincidencia al céntimo (casillas intermedias y final) contra ≥2 casos del Manual Práctico AEAT o Renta WEB Open.

## 4. Fuentes autorizadas
1. BOE consolidado (`legalize-es`, fijado en `sources/MANIFEST.json`).
2. Manual Práctico de Renta de la AEAT.
3. Consultas Vinculantes de la DGT (documentar en `docs/ADR/NNN-titulo.md`).
4. Territorios forales sin BOE consolidado (Bizkaia, Gipuzkoa, Álava): texto consolidado oficial de la Diputación Foral o de su boletín (BOB, BOG, BOTHA), con el original y su SHA-256 fijados en `sources/` (`source_kind: foral_official_pdf`, ADR 008).

## 5. Oleada 2 — reglas del protocolo territorial

La capa autonómica no se puede orquestar como la Oleada 1: el backlog **lo escribe el Planner
leyendo cada ley**, y cada ticket lo implementan en paralelo dos agentes que no se ven. Reglas:

1. **La `catala-metadata` la congela el Planner, y sin ella no se arranca.** El Planner lee
   `sources/ccaa/2026/<ccaa>/` y deja en `docs/wave2_backlog/<ccaa>.json` los `scopes`, los
   umbrales, las `edge_classes` (`edge_classes_strict: true`) y el texto exacto de la
   `catala-metadata` con su SHA-256. `scripts/orchestrate_wave2.py prompt-coder` y `prompt-oracle`
   se niegan a emitir el prompt de un ticket sin esa congelación: dos lecturas distintas de la
   misma ley producen dos modelos distintos del mismo artículo.

   La forma del fragmento es el contrato (`docs/WAVE2_BACKLOG.json` es la fusión que mantiene el
   Integrador y la que leen `check_repo.py` y `check_boundaries.py`):

   | Clave | Contenido |
   | :--- | :--- |
   | `ccaa`, `wave`, `source_norm` | Slug de la comunidad, `2` y el `id` del `MANIFEST` de su norma. |
   | `planner_freeze.catala_metadata` + `catala_metadata_sha256` | Spec congelada de los `scopes` y su huella. |
   | `tickets[].id` | `W2-<sigla de la comunidad>-NN` (único en todos los fragmentos). |
   | `tickets[].module_name`, `target_file` | Módulo (`src/ccaa/2026/<ccaa>/…`) y su nombre de `> Module`. |
   | `tickets[].test_file`, `oracle_test_file` | Tests del Coder y del Oracle, en `src/ccaa/tests/`. |
   | `tickets[].articles` | Los 1 a 3 artículos del ticket. |
   | `tickets[].boundary_thresholds`, `edge_classes`, `zero_divisor_fields` | Umbrales de frontera y clases de entrada. |
   | `tickets[].edge_classes_strict` | `true` obligatorio en la Oleada 2. |
   | `tickets[].produces`, `consumes` | Contrato de interfaz con la Oleada 1 (formato de `docs/WAVE1_BACKLOG.json`). |
2. **El Oracle no ve el código del Coder.** Su prompt solo lleva la spec congelada, el texto
   fijado y la ruta de su propio fichero `test_<modulo>_oracle.catala_en.md`. Prohibido leer,
   citar o deducir casos de la implementación: sus casos se calculan a mano desde el BOE. Si un
   caso falla, se escala con el cierre JSON, no se ajusta el caso.
3. **Un ticket son 1 a 3 artículos de un bloque homogéneo** (una escala, un mínimo, un bloque de
   deducciones con la misma estructura). `orchestrate_wave2.py` rechaza un ticket con más de 3.
4. **Redondeo único obligatorio (ADR 003 §3.d).** Toda magnitud compuesta de más de una operación
   se arrastra en `decimal` y se convierte a `money` una sola vez, en el último paso. Prohibido
   encadenar dos productos o divisiones sobre `money`; la AEAT redondea una vez al final y esa es
   la regla que la Oleada 2 hereda de la Oleada 1.
5. **Tests selectivos.** El `clerk typecheck` es del proyecto entero (siempre), pero el Coder corre
   `clerk test` **solo de su módulo**: los tests de los demás tickets no bloquean su entrega.
6. **Cierre JSON obligatorio.** Cada rol deposita `docs/ticket_reports/<ticket_id>__<role>.json`
   con el esquema de `docs/ticket_reports/schema.json` (`planner`, `coder`, `oracle`, `auditor`).
   `collect_reports.py --strict` es la puerta de la tanda: una duda con `needs_adr`, una duda de
   severidad `alta` o un `check` en `fail` impiden el cierre.
7. **Auditoría *streaming* por rama.** El auditor lee el diff de la rama mientras el agente sigue
   vivo y devuelve el hallazgo a la misma rama (con el contexto del Coder cargado), en lugar de
   esperar a la PR. Un hallazgo de redondeo o de texto literal vuelve al Coder en el acto.
8. **Contrato de archivos por rol.** `python3 scripts/orchestrate_wave2.py verify-scope <ticket>
   --role planner|coder|oracle|auditor` es la puerta: Planner solo su fragmento, Coder su módulo y
   su test, Oracle solo su test y su cierre, Auditor solo su cierre (`prompt-auditor <ticket>
   [--base]`). Cualquier otro cambio rechaza la entrega.
9. **Fuzzing siempre `QUOD_FUZZ_PROFILE=fast` y `-n auto` en los worktrees.** El perfil `default`
   (10.000 ejemplos, 18 min) es solo del cierre de la Wave Gate; `ci` es el de GitHub Actions.
10. **Redacción 2027 en las notas autonómicas.** Las leyes de Cataluña y de la Comunitat Valenciana
    traen la redacción con efectos 1 de enero de 2027 en notas «Téngase en cuenta»: se transcribe
    solo la vigente en 2026 y la nota se excluye citándola; en la Comunitat Valenciana la escala de
    2026 y la nota de 2027 entraron en el mismo commit, así que la escala se toma del cuerpo del
    art. 2, nunca de la nota. Si la redacción 2027 entra en el cuerpo (Cataluña, art. 684-2), se usa
    la instantánea `pre2027` del `MANIFEST`. La Ley 9/2008 de Castilla-La Mancha está derogada por la
    Ley 8/2013, cuyos arts. 1 a 12 nonies recogen las deducciones (ver `sources/README.md`).
11. **Glosario y símbolos.** Los nombres son los de `docs/GLOSSARY.md` (términos compartidos) y el
    inventario completo de símbolos está en `docs/SYMBOLS_INDEX.md`, autogenerado; un término nuevo
    se propone en `docs/glossary_proposals/<ticket>.md`.
12. **Cableado automático en cuanto el Planner congela.** `python3 scripts/wire_wave2.py <ccaa>` (idempotente; `--check` no escribe y falla si falta algo) crea los esqueletos de los tickets del fragmento con la `catala-metadata` congelada y los sub-scopes comentados, comprueba que el nombre de fichero casa con su módulo y que los tests no chocan con los de otra comunidad, registra los módulos en el target `ccaa_2026` de `clerk.toml`, añade las filas `pendiente` a `docs/COVERAGE.md` y regenera `docs/SYMBOLS_INDEX.md`; nunca toca `docs/WAVE2_BACKLOG.json`.
13. **Cruce ciego antes de la auditoría.** `python3 scripts/cross_check_wave2.py <ticket> --coder-branch <b1> --oracle-branch <b2> [--json]` fusiona las dos ramas en un worktree de `mktemp -d`, comprueba el `> Using` del Oracle y la marca propia de sus scopes, corre `clerk typecheck` y `clerk test --backend ocaml|python|c` de los dos ficheros, resume pasados/fallidos y aserciones fallidas, y borra siempre el worktree; nunca abre el código del Coder al Oracle (solo ejecuta y reporta).
14. **Reparar sin debilitar.** Cuando una puerta falla se corrige el módulo, nunca la puerta. Prohibido
    borrar, comentar o relajar un caso, un umbral o una aserción —o cambiar un valor esperado para que
    cuadre con el código— para obtener verde. Si el BOE no sostiene la spec o un caso, el cierre JSON
    lleva la duda (`open_doubts`, con `needs_adr` si pide ADR) y el ticket se escala. La guía operativa
    vive en `REPAIR_LOOP` (`scripts/orchestrate_wave2.py`) y en `coder_feedback` (`scripts/run_wave2_queue.py`).


## Política de verificación vigente (2026-12-14)

Catala es la única formalización de Quod; no usar Lean como oráculo ni requisito. Consultar [refuerzo de verificación](docs/AUDIT_2026-12-14.md), que es la fuente de verdad del estado de cada piloto. Los seis pilotos de la tanda del 14-12-2026 están **integrados y ninguno validado**: integrar no es validar, y ninguno es puerta bloqueante todavía. Un piloto nuevo se desarrolla en rama aislada y no se declara disponible sin revisión que ejecute sus tests, contraste contra `origin/main` y límites explícitos. Mantener separación coder/oracle, pruebas locales reproducibles con `scripts/clerk_slot.sh`, evidencia oficial para discrepancias y archivo de hilos solo tras integración o descarte confirmado. Las puertas que no se pueden ejecutar (GitHub Actions bloqueado por facturación) se ejecutan en local; ningún check obligatorio se desactiva ni se salta con permisos de administrador.
