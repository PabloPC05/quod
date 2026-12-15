# `W4-IS-07` — materialidad del ordinal 2.º del art. 11.3.1.º: respuesta a la revisión #66

Informe de **integración**, no cierre de rol. Los cierres de rol de esta entrega son
`docs/ticket_reports/W4-IS-07__coder.json` y `docs/ticket_reports/W4-IS-07__oracle.json`, y cada uno
viaja en su propio commit, comprobado con `verify-scope --role` y su `--base`. Este fichero está en
`docs/reports/` porque es un artefacto del Integrador —como el resto de los informes de cruce del
repositorio— y no un cambio de rol: `AGENTS.md` §5.8 solo admite el cierre JSON del auditor, y por eso
la puerta `verify-scope --role auditor` **no se ejecuta ni se toca** en esta entrega.

- **Fecha:** 2026-12-15.
- **Base:** `8a4e6e9a8b7fe97c18ac0781c20b7ecdd9e62db0`, `origin/main` en el momento de empezar (idéntica
  a la base pedida, comprobada con `git merge-base --is-ancestor`).
- **Revisión que se atiende:** `6358194205` del PR #66, que acepta A-1, A-2 y A-3 y autoriza al Planner
  una recongelación mínima.
- **Alcance:** solo el contrato de `LisAccountingImputation`. `LisTaxableBase`,
  `LisDeferredPriceOperation`, la letra de los arts. 10, 11.3.1.º y 11.4 y el contrato de cuotas
  (`LisLowerTaxationComparison`) no cambian.

## 1. Qué pedía la revisión y qué se ha hecho

| Hallazgo | Qué pedía la revisión | Qué se ha hecho |
| :--- | :--- | :--- |
| **A-1**, material | Identificar el período de cada fecha por su cierre acreditado, validar la pertenencia a intervalos reales sin presuponer el año natural y derivar la materialidad por períodos | Dos entradas `date` nuevas (`accrual_period_end_date`, `accounting_record_period_end_date`); `affected_period_ends` deja de ser entrada y se deriva; `dates_are_coherent` valida la pertenencia por ramas; `exception_is_material` compara cierres. Con los dos cierres iguales el ítem está en el mismo período y decide la regla general |
| **A-2**, trazabilidad | Se cierra con A-1 | Ya no hay que declarar dos períodos para salir de `Absent`: la etiqueta es `AccountingRecordExceptionNotApplicable` cuando la excepción no puede operar |
| **A-3**, material | Evidencia y períodos afectados tienen que ser exactamente el mismo conjunto, sin extras ni duplicados, y nunca usarse la cuota de un ejercicio no afectado para mover la deducción | `evidence_has_no_unaffected_period` se suma a las dos condiciones de §17.9, y la prueba se evalúa solo sobre las comparaciones de los períodos afectados |

Y lo que la revisión pedía **no** tocar: los arts. 10, 11.3.1.º y 11.4 siguen literalmente iguales
(`check_legal_text.py --file` → 0 avisos), `W4-IS-10` y `W4-IS-11` no se tocan ni se leen, y no hay
`validado_aeat`, ni golden AEAT, ni fuzzing: `docs/COVERAGE.md` sigue con la fila en `pendiente`.

## 2. Fases y commits

| Fase | Commit | Contenido |
| :--- | :--- | :--- |
| Planner (r6) | `c7c05843` | `docs/wave4_backlog/sociedades.json`: spec del ordinal 2.º por períodos, con huella `fdd56383…` |
| Planner (r7) | `7012b4bc` | Corrección de redacción de la pertenencia (tres ramas), huella `e3b42581…` y fragmento `580fdfb5…` |
| Coder (r6) | `ae398b8c` | Módulo (metadata pegada + definiciones del scope) y tests del Coder |
| Coder (r7) | `57a33a6e` | `dates_are_coherent` por ramas y regresión A-3 literal |
| Oracle (ciega) | `bbb561f2` (traído como `d11c085d`) | 62 casos ciegos y su cierre |
| Oracle (r7) | `30a690cf` (traído como el siguiente) | Alinea la prosa y el cierre con la r7: **0 casos añadidos, retirados ni reajustados**, 24 coherentes y 3 incoherentes revisados uno a uno |

Las fases corrieron en **worktrees aislados** (`pazos/is07-r6-coder`, `pazos/is07-r6-oracle`), las dos
simultáneamente y sin verse: el Oracle no leyó el módulo, ni los tests del Coder, ni los informes del
Coder ni del auditor, y sus esperados se calcularon a mano desde el BOE y la spec congelada.

### 2.1 Por qué hay una r7

La primera congelación de la revisión (r6) redactó la pertenencia con una sola rama —«su cierre no
puede ser posterior a `previous_period_end_date` ni anterior a la propia fecha»— y, leída como
conjunción, dejaba **sin cierre posible** toda fecha posterior al período calculado: con el registro
contable del `|2027-03-31|` y el período cerrando el `|2026-12-31|`, su cierre real es el
`|2027-12-31|`, que incumplía la regla y devolvía `ImputationDatesIncoherent` en el caso central del
párrafo segundo. **Lo encontraron por separado el Coder y el Oracle ciego de la r6**, sin hablarse.
La r7 lo corrige declarando las tres ramas y no cambia ninguna declaración, entrada ni salida; está
documentado en `docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md` §18.1.

## 3. Evidencia ejecutada

### 3.1 Metadata congelada

El bloque `catala-metadata` del módulo es byte a byte el `catala_metadata` del ticket `W4-IS-07`, y su
SHA-256 es el declarado: `e3b42581398017f758ad01835602996486555a508c17f701a1ac22211a0d25d4`
(`catala_metadata_sha256`), con el fragmento en
`580fdfb595a0dca15ff6fbf6e542ce70d4eaf1e353b0133bb87140fe930a3a6c`.

### 3.2 Cruce ciego, cuatro backends

```
$ python3 scripts/cross_check_wave2.py W4-IS-07 --coder-branch pazos/is07-r6-coder \
    --oracle-branch pazos/is07-r6-oracle --json
{
  "ok": true, "ticket": "W4-IS-07", "module": "Lis_taxable_base",
  "typecheck": {"status": "ok", "exit_code": 0},
  "contract_problems": [], "boundaries": {"problems": []},
  "files": {
    "coder":  {"ocaml": 60/60, "python": 60/60, "c": 60/60},
    "oracle": {"ocaml": 62/62, "python": 62/62, "c": 62/62}
  },
  "worktree": {"created": true, "removed": true}
}
```

Cuarto backend, sobre el árbol de entrega ya fusionado:

```
$ clerk test --backend interpret src/lis/tests/test_lis_taxable_base.catala_en.md          → 60/60, 0 fallos
$ clerk test --backend interpret src/lis/tests/test_lis_taxable_base_oracle.catala_en.md   → 62/62, 0 fallos
```

Los dos ficheros se ejecutan en `interpret`, `ocaml`, `python` y `c`: **60 / 0** el del Coder y
**62 / 0** el del Oracle en cada backend. Cero fallos sobre cero casos no acredita nada, así que se
comprueba el total de cada ejecución.

### 3.3 Puertas

```
$ python3 scripts/check_repo.py
check_repo.py OK: …; texto legal y fronteras en regla (59 avisos preexistentes, ajenos)

$ python3 scripts/collect_reports.py --strict
collect_reports.py OK (estricto): 800 informes, 0 errores, 0 avisos, 0 dudas «alta», 0 `needs_adr`

$ python3 scripts/check_contracts.py
check_contracts.py OK: contratos coherentes con el código (105 mismatch, 735 pending, 28 avisos registrados)

$ python3 scripts/check_boundaries.py
check_boundaries.py OK: 239/245 con las tres fronteras, 304/304 con sus clases de entrada

$ python3 scripts/check_legal_text.py --file src/lis/2026/lis_taxable_base.catala_en.md
check_legal_text.py OK: 22 párrafos revisados, 11 idénticos byte a byte al BOE, 0 avisos

$ python3 scripts/generate_symbol_index.py
generate_symbol_index.py OK: índice escrito con 351 módulos, 776 scopes, 947 símbolos

$ env LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c 'clerk typecheck'
Typechecking successful!
```

### 3.4 Puerta de rol, dicha como sale, con la base de cada fase

```
$ python3 scripts/orchestrate_wave2.py verify-scope sociedades --role planner --base 8a4e6e9a
OK [sociedades] rol 'planner': cambios acotados a ['docs/wave4_backlog/sociedades.json']

$ python3 scripts/orchestrate_wave2.py verify-scope sociedades --role planner --base c7c05843
OK [sociedades] rol 'planner': cambios acotados a ['docs/wave4_backlog/sociedades.json']

$ python3 scripts/orchestrate_wave2.py verify-scope W4-IS-07 --role coder --base 7012b4bc
OK [W4-IS-07] rol 'coder': cambios acotados a ['src/lis/2026/lis_taxable_base.catala_en.md',
   'src/lis/tests/test_lis_taxable_base.catala_en.md', 'docs/ticket_reports/W4-IS-07__coder.json',
   'docs/glossary_proposals/W4-IS-07.md']

$ python3 scripts/orchestrate_wave2.py verify-scope W4-IS-07 --role oracle --base 57a33a6e
OK [W4-IS-07] rol 'oracle': cambios acotados a ['src/lis/tests/test_lis_taxable_base_oracle.catala_en.md',
   'docs/ticket_reports/W4-IS-07__oracle.json']
```

Los artefactos de integración de este commit (este informe, `docs/ADR/038` §18,
`docs/COVERAGE.md`, `docs/SYMBOLS_INDEX.md` y `docs/W4-IS-07_INTERFAZ_VERTICAL.md`) van **fuera** de
los commits de rol, que es la separación que la revisión pedía: no se ha borrado ninguna prueba para
ocultar el fallo de la puerta del auditor en #66 ni se ha relajado ninguna guarda. El PR #66 sigue
abierto y en borrador, con sus dos ficheros de `docs/reports/` y sus 49 casos intactos, como evidencia
del estado de la r5.

## 4. La regresión del hallazgo, caso por caso

Los dos roles añadieron casos propios; ninguno ajustó un esperado a una ejecución. Los del Coder están
en `src/lis/tests/test_lis_taxable_base.catala_en.md` y los del Oracle en su fichero ciego.

| Caso | Qué fija |
| :--- | :--- |
| Gasto devengado `|2024-11-15|` y registrado `|2024-12-20|`, los dos cierres `|2024-12-31|`, período que cierra el `|2026-12-31|` | A-1: `ImputationDetermined`, `ImputedInAnotherPeriod`, deducción `$0.00`, `AccountingRecordExceptionNotApplicable`, sin evidencia. Antes era `Absent` |
| Gasto devengado `|2026-11-30|` (cierre `|2026-12-31|`) y registrado `|2027-03-31|` (cierre `|2027-12-31|`), con la evidencia exacta de los dos períodos | La excepción opera y el ítem se imputa en el período del registro; en el del devengo publica `$0.00` |
| El mismo ítem con una fila **extra** de `|2028-12-31|` y cuota inferior | A-3: `ImputationEvidenceIncomplete` y `determination` `Absent`; la cuota de un ejercicio ajeno no mueve la deducción |
| Evidencia con un período afectado de menos, con un período repetido, o con solo un período ajeno | `ImputationEvidenceIncomplete` / `Absent` en los tres |
| Cierre declarado imposible: dentro del período calculado sin que la fecha caiga en él, entre el cierre anterior y el calculado, o anterior a su propia fecha | `ImputationDatesIncoherent` / `Absent` |
| Período impositivo que no es el año natural (`|2027-03-31|` con anterior `|2026-03-31|`) | La imputación se decide igual, sin suponer el año natural |

## 5. Riesgos y lo que no se afirma

1. **No hay `validado_aeat`, ni golden AEAT, ni fuzzing**, y `docs/COVERAGE.md` no sube de estado: la
   fila sigue en `pendiente`. Implementar, cruzar y revisar no es auditar.
2. **`launch` sigue en `false`** y `W4-IS-10` y `W4-IS-11` siguen bloqueados. No se ha tocado la cola,
   el pool, el *scheduler* vivo, `PLAN.md`, `engine/`, las protecciones ni billing; no hay *force
   push*, ni *merge*, ni cierre de PR.
3. **El cambio de contrato es incompatible con la r5**: un llamador que pase `affected_period_ends` no
   compila. Es intencional (el conjunto afectado deja de ser una afirmación del llamador) y obliga a
   rehacer cualquier consumo de la r5; no hay ningún consumidor en `main` fuera de los tests del
   ticket.
4. **La duda `media` del Oracle sobre la redacción quedó resuelta por la r7** y el Oracle la movió
   de `open_doubts` a decisión con su commit `30a690cf`, tras revisar los 62 casos contra la regla
   por ramas; las dudas que siguen abiertas son de severidad `baja` y ninguna exige ADR
   (`collect_reports.py --strict` en verde).
5. **No se ha hecho una auditoría general nueva** ni se ha emitido cierre de auditor: la revisión
   independiente de esta corrección es el Oracle ciego (62 casos desde el BOE) más este cruce. Si el
   revisor quiere el veredicto del rol auditor sobre la r6-r7, es una entrega aparte.
6. Nada de esto es una declaración ante la AEAT ni una base certificada.
