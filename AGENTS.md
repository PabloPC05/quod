# AGENTS.md — Reglas operativas de Quod

Este archivo rige el trabajo de todos los agentes en `quod`. `CLAUDE.md` es un enlace simbólico a este archivo.

## 1. Principios innegociables

1. **Nunca alterar el texto legal:** el texto en español incluido en `.catala_en.md` se copia literalmente desde `sources/`. Prohibido resumir o parafrasear el BOE.
2. **Prohibido ocultar conflictos:** las excepciones legales se modelan con `label` y `exception`. Prohibido usar condiciones negativas artificiales (`not condition_B`) para silenciar un `Conflict`.
3. **Cero duplicación de tipos base:** `money`, `decimal`, `date` y `duration` son nativos de Catala. Los tipos compartidos se definen únicamente en `src/core/fiscal_types.catala_en.md`.
4. **Vocabulario canónico obligatorio:** consultar `docs/GLOSSARY.md` antes de nombrar cualquier `scope`, campo o variable.
5. **Cero módulos huérfanos:** todo `.catala_en.md` en `src/` debe estar registrado en `clerk.toml` y en `docs/COVERAGE.md`.
6. **Aislamiento en paralelo:** cada tarea atómica corre en su propio `git worktree`; los pipelines compartidos se protegen con `flock`.
7. **Catala es la única formalización.** Lean queda excluido como oráculo y como requisito.
8. **Auditoría y validación oficial tienen requisitos propios.** `auditado` acredita la auditoría
   registrada en la matriz. `validado_aeat` exige el contraste oficial al céntimo del §3.
9. **Oracle ciego.** El Oracle recibe la spec congelada y el texto literal fijado. Calcula sus
   resultados esperados desde la fuente y trabaja sin acceso al código ni a los tests del Coder.
10. **Redondeo único obligatorio (ADR 003 §3.d).** Toda magnitud compuesta de más de una operación
    se arrastra en `decimal` y se convierte a `money` una sola vez, en el último paso. Prohibido
    encadenar dos productos o divisiones sobre `money`.
11. **Reparar sin debilitar.** Cuando una puerta falla se corrige el módulo, nunca la puerta. Prohibido
    borrar, comentar o relajar un caso, un umbral o una aserción o cambiar un valor esperado para
    que cuadre con el código. Si el BOE contradice la spec o un caso, la duda se registra en
    `open_doubts` (con `needs_adr` cuando corresponde) y el ticket se escala.

## 2. Trabajo por cadenas verticales

Los perfiles y su prioridad están en [`docs/PLAN.md`](docs/PLAN.md). Cada cambio identifica el
perfil, el ejercicio, los módulos de la cadena y las salidas que debe contrastar. Trabajar en ramas
cortas desde `main`. Para integrar, serializar los cambios compartidos en el glosario, tipos,
contratos, registro de módulos e índices generados.

### Roles de un cambio de formalización

| Fase | Rol | Entrada | Salida | Regla de bloqueo |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Legal Planner** | `sources/` + `docs/GLOSSARY.md` | Spec de `scopes`, tipos, excepciones y nuevas entradas de glosario. | No escribe Catala. Si hay ambigüedad, exige `docs/ADR/`. |
| 2 | **Catala Coder** | Spec + texto literal BOE | `.catala_en.md` + tests de frontera (`src/lirpf/tests/`, `src/ccaa/tests/`). | Pasa `clerk typecheck` global, los tests de su módulo y `scripts/check_repo.py`. |
| 3 | **Blind Auditor** | Diff + `sources/` (sin historial del Coder) | Revisión literal, hacks anti-conflicto, redondeos y devengo. | Rechaza la PR ante divergencias o atajos prohibidos. |
| 4 | **Test & Oracle** | Spec congelada + texto literal (sin el código del Coder) | `test_<modulo>_oracle.catala_en.md` y `tests/golden_aeat/`/`tests/fuzzing/`. | 4 puntos de frontera por umbral (`0`, `u-0.01`, `u`, `u+0.01`) y las `edge_classes` del ticket. |

## 3. Verificación y cierre

Solo se marca `validado_aeat` en `docs/COVERAGE.md` cuando el cierre cumple todos los puntos:

- [ ] Texto literal verificado contra `sources/` y huella en `sources/MANIFEST.json`.
- [ ] `python3 scripts/check_repo.py` en verde.
- [ ] `clerk typecheck` y `clerk test` en verde (`ocaml`, `python`, `c`).
- [ ] Fronteras cubiertas (`0`, `u-0.01`, `u`, `u+0.01`) y cero `ConflictError` en fuzzing.
- [ ] Cierre de cada rol en `docs/AUDIT_REGISTRY.json`, sin comprobaciones en rojo ni dudas bloqueantes (lo comprueba `check_repo.py`).
- [ ] Coincidencia al céntimo (casillas intermedias y final) contra ≥2 casos del Manual Práctico AEAT o Renta WEB Open.

### Verificación local reproducible

```bash
nix develop
python3 scripts/check_repo.py
python3 scripts/check_contracts.py
python3 scripts/check_boundaries.py
python3 scripts/build_coverage.py --check
python3 -m unittest discover -s scripts/tests
scripts/clerk_slot.sh clerk typecheck
scripts/clerk_slot.sh clerk test --backend ocaml
scripts/clerk_slot.sh clerk test --backend python
scripts/clerk_slot.sh clerk test --backend c
```

Durante el desarrollo del módulo, ejecutar sus tests selectivos con `scripts/clerk_slot.sh` y el
`typecheck` global. Las tres suites de Catala se ejecutan para el cierre de formalización. Ejecutar
también `python3 -m pytest tests/engine -q` al cambiar una ruta vertical o el optimizador. Regenerar
la sección de progreso de la matriz y su artefacto con `python3 scripts/build_coverage.py` cuando
cambian sus entradas. Si GitHub Actions no puede ejecutar una puerta, ejecutarla en local y
registrar el resultado. Está prohibido desactivar checks obligatorios o saltárselos con permisos de
administrador.

Los pilotos de verificación (`tests/symbolic/`, `tests/mutation/`, `tests/trace/`) no son puertas
bloqueantes. Para presentar un nuevo piloto como disponible, una revisión en rama aislada debe
ejecutar sus tests, contrastar con `origin/main` y documentar sus límites. Una discrepancia fiscal se
resuelve con evidencia oficial.

### Contratos y registro de auditoría

- **`contracts/<área>.json`** declara, por ticket, el módulo, sus tests, los artículos que transcribe,
  los umbrales y clases de entrada que sus tests deben cubrir y su interfaz (`produces`, `consumes`).
  Lo leen `check_repo.py`, `check_boundaries.py`, `check_contracts.py` y `build_coverage.py`.
- **`docs/AUDIT_REGISTRY.json`** resume el cierre de cada rol (`planner`, `coder`, `oracle`,
  `auditor`): módulo, comprobaciones, dudas y SHA-256 del cierre íntegro. Los cierres anteriores al
  2026-12-31 se conservan en el tag que cita su clave `archive`. El de un ticket nuevo se adjunta a
  su PR.
- El repositorio contiene el motor, sus fuentes, sus tests y sus interfaces. Los informes, planes de
  tanda, colas y orquestadores de agentes no se integran en `main`. Las rutas retiradas que citan los
  ADR y `src/` se explican en [`docs/ADR/README.md`](docs/ADR/README.md).

## 4. Fuentes autorizadas

1. BOE consolidado (`legalize-es`, fijado en `sources/MANIFEST.json`).
2. Manual Práctico de Renta de la AEAT.
3. Consultas Vinculantes de la DGT (documentar en `docs/ADR/NNN-titulo.md`).
4. Territorios forales sin BOE consolidado (Bizkaia, Gipuzkoa, Álava): texto consolidado oficial de la Diputación Foral o de su boletín (BOB, BOG, BOTHA), con el original y su SHA-256 fijados en `sources/` (`source_kind: foral_official_pdf`, ADR 008).

## 5. Protocolo territorial de IRPF

Para los tickets territoriales que requiere una cadena vertical, el Planner lee la ley fijada de
cada comunidad y congela la spec. Coder y Oracle trabajan en paralelo con acceso separado.

1. **El Planner congela el contrato, y sin él no se arranca.** Lee `sources/ccaa/2026/<ccaa>/` y deja
   en `contracts/irpf_<ccaa>.json` los artículos, los umbrales y las `edge_classes`, y en el módulo la
   `catala-metadata` con sus `scopes`: dos lecturas distintas de la misma ley producen dos modelos
   distintos del mismo artículo.

   | Clave | Contenido |
   | :--- | :--- |
   | `ccaa`, `wave`, `source_norm` | Slug de la comunidad, `2` y el `id` del `MANIFEST` de su norma. |
   | `tickets[].id` | `W2-<sigla de la comunidad>-NN` (único en todos los contratos). |
   | `tickets[].module_name`, `target_file` | Nombre de `> Module` y su fichero (`src/ccaa/2026/<ccaa>/…`). |
   | `tickets[].test_file`, `oracle_test_file` | Tests del Coder y del Oracle, en `src/ccaa/tests/`. |
   | `tickets[].articles` | Los 1 a 3 artículos del ticket. |
   | `tickets[].boundary_thresholds`, `edge_classes`, `zero_divisor_fields` | Umbrales de frontera y clases de entrada. |
   | `tickets[].edge_classes_strict` | `true` obligatorio. |
   | `tickets[].produces`, `consumes` | Interfaz con los demás módulos. |
   | `tickets[].amends` | Solo si el ticket enmienda el módulo de otro: el `id` del enmendado. |
2. **El Oracle no ve el código del Coder.** Solo recibe la spec congelada, el texto fijado y la ruta
   de su propio fichero `test_<modulo>_oracle.catala_en.md`. Prohibido leer, citar o deducir casos de
   la implementación: sus casos se calculan a mano desde el BOE. Si un caso falla, se escala, no se
   ajusta el caso.
3. **Un ticket son 1 a 3 artículos de un bloque homogéneo** (una escala, un mínimo, un bloque de
   deducciones con la misma estructura). `check_repo.py` rechaza un ticket con más de 3.
4. **Redondeo único.** Aplicar el ADR 003 §3.d y el principio del §1 en todos los tickets territoriales.
5. **Tests selectivos.** El `clerk typecheck` es del proyecto entero (siempre), pero el Coder corre
   `clerk test` **solo de su módulo**: los tests de los demás tickets no bloquean su entrega.
6. **Cierre obligatorio.** Cada rol cierra con las comprobaciones ejecutadas y sus dudas abiertas, y
   el Integrador lo anota en `docs/AUDIT_REGISTRY.json`. Una duda con `needs_adr`, una de severidad
   `alta` o una comprobación en `fail` impiden el cierre.
7. **Auditoría por rama.** El auditor revisa el diff contra `sources/` sin ver el historial del Coder
   y devuelve los hallazgos de literalidad o redondeo a la rama del ticket antes de integrar.
8. **Archivos por rol.** Planner solo su contrato y la `catala-metadata`, Coder su módulo y su test,
   Oracle solo su test. El auditor no modifica código. Cualquier otro cambio rechaza la entrega.
9. **Fuzzing siempre `QUOD_FUZZ_PROFILE=fast` y `-n auto` en los worktrees.** El perfil `default`
   (10.000 ejemplos) se usa para el cierre completo. `ci` es el perfil de GitHub Actions.
10. **Redacción 2027 en las notas autonómicas.** Las leyes de Cataluña y de la Comunitat Valenciana
    traen la redacción con efectos 1 de enero de 2027 en notas «Téngase en cuenta»: se transcribe
    solo la vigente en 2026 y la nota se excluye citándola; en la Comunitat Valenciana la escala de
    2026 y la nota de 2027 entraron en el mismo commit, así que la escala se toma del cuerpo del
    art. 2, nunca de la nota. Si la redacción 2027 entra en el cuerpo (Cataluña, art. 684-2), se usa
    la instantánea `pre2027` del `MANIFEST`. La Ley 9/2008 de Castilla-La Mancha está derogada por la
    Ley 8/2013, cuyos arts. 1 a 12 nonies recogen las deducciones (ver `sources/README.md`).
11. **Glosario y símbolos.** Los nombres son los de `docs/GLOSSARY.md` (términos compartidos) y el
    inventario completo de símbolos está en `docs/SYMBOLS_INDEX.md`, autogenerado; un término nuevo
    se propone en la PR.
12. **Alta de un módulo.** Registrarlo en el target de su área de `clerk.toml` y en
    `docs/COVERAGE.md`, y regenerar `docs/SYMBOLS_INDEX.md` con
    `python3 scripts/generate_symbol_index.py`.
13. **Cruce ciego antes de la auditoría.** Los tests del Coder y del Oracle se ejecutan juntos en los
    backends `ocaml`, `python` y `c`, en un worktree propio, sin abrir el código del Coder al Oracle.
14. **Reparar sin debilitar.** Aplicar el principio del §1 y escalar si se necesita un ADR. La
    [lista de comprobación territorial](https://github.com/PabloPC05/quod/blob/archive/2026-12/pre-limpieza-motor/docs/WAVE2C_SAFETY_NET.md)
    recoge los errores recurrentes y las referencias normativas.
