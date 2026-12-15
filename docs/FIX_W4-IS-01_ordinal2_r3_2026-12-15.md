# Fix r3 de `W4-IS-01` — ordinal 2.º del art. 13.1 (alcance, evidencia y límites)

Informe de la rama `review-fix/is01-ordinal2-r3-20261215`, base `origin/main` `438e3c3d`. Responde a
la revisión personal de la PR #23 (revisión `6352541714`): de aquella PR se extrae **solo** el fix
determinista del ordinal 2.º del art. 13.1, con sus pruebas de Coder y de Oracle, y nada más.
**No es validación AEAT, no es auditoría de `W4-IS-01` y no mueve la cola.**

## 1. Qué entra y qué no

| Pieza | Origen | Estado aquí |
| :--- | :--- | :--- |
| Conjunción del «salvo» del ordinal 2.º en el módulo | `92fa2934` de la PR #23 | **entra**, cherry-pick `-x` → `6c79ea65` |
| Dos combinaciones que faltaban en el test del Coder | `92fa2934` | **entra**, en el mismo commit |
| Matriz de las cuatro combinaciones en el test del Oracle | `9c268348` de la rama ciega `review-fix/is01-oracle-r2-20261215` | **entra**, cherry-pick `-x` → `60e5cf4e` |
| Retirada del blindaje del divisor del art. 12.1.b) y sus tests | `a52d3d0b` | **no entra**: el art. 12.1.b) queda pendiente |
| Cierres y documentos de la PR #23 (`016302c4`, `19608368`) | rama de la PR #23 | **no se copian**: el documento de propuesta y este informe se redactan de nuevo para esta rama |
| Informe de rechazo de la PR #19 y sus cierres | rama de la PR #19 (`docs/AUDIT_W4-IS-01_2026-12-15.md`, commit `4764e210`, que no está en `main`) | **no se tocan**: siguen siendo la evidencia de los defectos |

Ficheros que cambia la rama, y solo estos tres de código:

- `src/lis/2026/lis_value_corrections.catala_en.md` — la condición del ordinal 2.º (líneas
  649-655) y la nota 4 (línea 550).
- `src/lis/tests/test_lis_value_corrections.catala_en.md` — dos casos nuevos (líneas 737 y 761) y
  los comentarios de combinación de los dos que ya había.
- `src/lis/tests/test_lis_value_corrections_oracle.catala_en.md` — la matriz y dos casos
  (líneas 1609-1677). No se toca ningún caso anterior, tampoco el de cero años.

Ni la `catala-metadata` congelada, ni `produces`/`consumes`, ni `docs/COVERAGE.md`, ni el backlog, ni
el scheduler, ni `docs/PLAN.md`.

## 2. El defecto y las cuatro combinaciones

El texto fijado pide **dos** hechos: «salvo que estén en situación de concurso **y** se haya
producido la apertura de la fase de liquidación por el juez, en los términos establecidos en la Ley
22/2003, de 9 de julio, Concursal»
(`sources/lis_27_2014/2026/BOE-A-2014-12328.md:592`). El módulo fusionado modelaba uno solo
(`credit_owed_by_related_party and not (related_party_liquidation_phase_opened)`), de modo que la
apertura de la fase de liquidación **sin** declaración de concurso abría la deducción.

| Concurso | Apertura de la fase de liquidación | Antes | Ahora | Caso del Coder | Caso del Oracle |
| :---: | :---: | :--- | :--- | :--- | :--- |
| No | No | excluye → 0,00 deducible | excluye → 0,00 | `..._RelatedPartyNoInsolvency` | `..._Related_Party_Excluded` |
| Sí | No | excluye → 0,00 | excluye → 0,00 | `..._RelatedParty` | `..._Related_Party_Insolvency_Only` |
| **No** | **Sí** | **deducía → 1.000,00 (defecto)** | **excluye → 0,00** | `..._RelatedPartyLiquidationWithoutInsolvency` | `..._Related_Party_Liquidation_Only` |
| Sí | Sí | deduce → 1.000,00 | deduce → 1.000,00 | `..._RelatedPartyLiquidation` | `..._Related_Party_Exception` |

La condición nueva es la conjunción de los dos hechos que el contrato congelado ya declaraba:

```catala
    or (credit_owed_by_related_party
        and not (debtor_declared_in_insolvency_proceedings
                 and related_party_liquidation_phase_opened))
```

La tercera fila es un estado que el proceso concursal no produce —la apertura de la fase de
liquidación presupone el concurso— y el módulo no la resuelve con una condición artificial ni la
convierte en deducible: la resuelve con la conjunción del texto. Que el contrato declare esa
implicación (o rechace la pareja) es decisión del Planner, propuesta en
`docs/wave4_backlog/W4-IS-01_recongelado_art_12_1_b.md` §4.

## 3. Separación Coder / Oracle

- El test del Coder y el del Oracle son **independientes en implementación y en valores esperados**:
  el del Coder usa importes de `1.000,00` con devengo en `2026-07-31`/`2026-08-01`; el del Oracle usa
  `10.000,00` con vencimiento `2025-01-15` y devengo `2025-07-16`, y calcula el resultado a mano
  desde el BOE.
- La matriz del Oracle viene de la pasada ciega de la PR #23: worktree y rama disjuntos
  (`review-fix/is01-oracle-r2-20261215`, commit `9c268348`), en la que el agente Oracle solo leyó el
  BOE, la `catala-metadata` congelada, su propio fichero y ADR 003, sin abrir el módulo ni el test
  del Coder. Esta rama **no reescribe** esos casos: los recoge tal cual.
- Ninguna expectativa se ha ajustado para obtener verde, y las dos que aporta cada rol coinciden en
  el resultado sin haberse visto.

## 4. Evidencia local (Nix + Catala 1.3.2, `scripts/clerk_slot.sh`)

Medido en esta rama, con `HEAD` `60e5cf4e` (sin los documentos posteriores, que no afectan al código):

| Puerta | Comando | Resultado |
| :--- | :--- | :--- |
| `clerk typecheck` | `clerk typecheck` | OK (solo avisos previos, p. ej. `maximum_amortisation_years` sin uso) |
| Coder + Oracle, `interpret` | `clerk test --backend interpret <2 ficheros>` | **187 de 187** (66 + 121) |
| Coder + Oracle, `ocaml` | `clerk test --backend ocaml <2 ficheros>` | **187 de 187** |
| Coder + Oracle, `python` | `clerk test --backend python <2 ficheros>` | **187 de 187** |
| Coder + Oracle, `c` | `clerk test --backend c <2 ficheros>` | **187 de 187** |
| Control negativo | condición del módulo revertida a la de `origin/main`, `interpret` sobre el Oracle | **120 de 121**: falla solo `..._Related_Party_Liquidation_Only` (`$10,000.00 ≠ $0.00`) |
| Texto legal | `python3 scripts/check_legal_text.py --file src/lis/2026/lis_value_corrections.catala_en.md` | OK: 96 párrafos, 83 idénticos byte a byte, 2 avisos (condiciones negativas literales del art. 13.1) |
| Contratos | `python3 scripts/check_contracts.py` | OK: 105 mismatch, 709 pending, 28 avisos registrados |
| Fronteras | `python3 scripts/check_boundaries.py` | OK: 238/244 con las tres fronteras, 301/301 con sus clases de entrada |
| Cierres | `python3 scripts/collect_reports.py --strict` | OK: 789 informes, 0 dudas altas, 0 que exijan ADR, 0 errores |
| Repositorio | `python3 scripts/check_repo.py` | OK (avisos previos, ninguno de esta rama) |

El control negativo es la prueba de que el defecto era real y de que el caso ciego lo detecta: con
la condición anterior, el único rojo de 121 es la combinación (concurso = no, liquidación = sí).

## 5. El caso histórico de cero años del Oracle: se conserva y no vale como derecho

`Test_Oracle_LIS_W4IS01_Constant_Years_0_Divisor_Safe`
(`src/lis/tests/test_lis_value_corrections_oracle.catala_en.md:825-834`) asevera `1,5` con un período
de 0 años. **No se ha tocado, no se ha arreglado y no se ha retirado**, y sigue en verde porque el
blindaje `Integer.max of (amortisation_years, 1)`
(`src/lis/2026/lis_value_corrections.catala_en.md:411`) sigue exactamente como estaba en `main`.

Ese verde **no es evidencia de corrección**: el `1,5` es un dato fuera de dominio publicado como
cifra (ADR 003 §4.4) y está fuera de la convención «un tipo es una fracción en `[0, 1]`» (ADR 003
§3.e.2). Por eso:

- el cálculo del art. 12.1.b) queda **bloqueado y excluido de uso decisional** —no se usa para
  liquidar, ni para comparar con una autoatribución, ni como aval de nada—;
- **el problema de amortización sigue pendiente** y no lo cierra esta rama;
- las opciones de contrato (período, elegibilidad, dato inválido) y el alta de la fuente
  reglamentaria están propuestas, sin aprobar y sin aplicar, en
  `docs/wave4_backlog/W4-IS-01_recongelado_art_12_1_b.md`.

## 6. El segundo defecto: fuente reglamentaria y contrato (documento separable)

La revisión pedía investigar la norma reglamentaria pertinente. Resultado en fuentes fijadas:

- `sources/MANIFEST.json` tiene 41 normas y **ninguna es el RIS** (RD 634/2015); los reglamentos
  fijados son de otros tributos. El repositorio ya lo tenía registrado como deuda documental abierta
  en `docs/ADR/011-dudas-planner-sociedades.md:214` y `:299`.
- La remisión es material: el art. 12.1.a) in fine permite al reglamento modificar coeficientes y
  períodos (`sources/lis_27_2014/2026/BOE-A-2014-12328.md:518`) y el art. 12.1.b) obtiene el
  coeficiente lineal «según tablas de amortización oficialmente aprobadas» (`:522`).

Por eso **no se cita ningún artículo del RIS**: no hay texto fijado del que sacarlo y este informe no
lo escribe de memoria. En su lugar, el documento separable del §5 propone el alta versionada
(`scripts/fetch_norm.sh --add` + `--verify`, con `source_updated_at`/`source_effective_date` como
vigencia y el SHA-256 calculado sobre la copia descargada) y el contrato de período, elegibilidad y
dato inválido para el Planner. No modifica la implementación de amortización.

## 7. Lo que esta rama NO hace

- No audita `W4-IS-01`: no hay cierre de auditor ni se presenta como tal. La revisión del diff es
  personal y queda fuera de la rama.
- No resuelve el art. 12.1.b) ni reinterpreta el `0` como un tipo del cero por ciento, ni recorta a
  cien, ni toca la implementación de amortización.
- No toca la auditoría de la PR #19 ni los cierres de la #23: se conservan como evidencia de los
  defectos y de sus dudas, sin reescribirlas. El informe de rechazo de la #19 no está en `main`
  (vive en su rama, commit `4764e210`) y esta rama no lo trae: no se presenta como si estuviera
  integrado.
- No mueve la cola: `docs/COVERAGE.md` deja `W4-IS-01` en `pendiente`, y no se toca el estado de
  ningún ticket.
- No toca el suelo de las pérdidas por deterioro más allá de lo que ya hace el módulo: la auditoría
  del suelo que pide la revisión (ADR 003 §4.1) es una pasada aparte y **no** se ha hecho aquí.
- No fusiona, no cierra PR y no modifica `docs/PLAN.md`, el scheduler, la facturación ni ninguna
  protección.

## 8. Límites de la verificación

- GitHub Actions sigue bloqueado por facturación: **todo lo del §4 es local**, con Nix, Catala 1.3.2
  y las dos plazas de `scripts/clerk_slot.sh`.
- No hay shard de fuzzing para `src/lis/`: no había nada que ejecutar de `QUOD_FUZZ_PROFILE`.
- No se ha ejecutado `tests/golden_aeat/` ni el contraste con el Manual: eso es Wave Gate 3 y
  `validado_aeat`, y no se declara.
- **No se declara validación AEAT ni auditado** nada: ni el ticket, ni el módulo, ni el ordinal 2.º.
  Lo que se declara es un cambio determinista verde en sus puertas locales, con el alcance del §1 y
  el rojo del control negativo del §4 a la vista.

## 9. Reproducción

```bash
BASE=438e3c3d89c87f3427dbef115ea920b7e5f0d8d8
git fetch origin && git switch -c review-fix/is01-ordinal2-r3-20261215 "$BASE"
git cherry-pick -x 92fa29346dc2af2b9e2c7ac77909bae1c32c34b7   # módulo + test del Coder
git cherry-pick -x 9c268348fe06dc49305f8664b616dd902c84bead   # test del Oracle (ciego, #23)

LD_LIBRARY_PATH= nix develop --command scripts/clerk_slot.sh bash -euo pipefail -c '
  clerk typecheck &&
  for b in interpret ocaml python c; do
    clerk test --backend "$b" --color=never \
      src/lis/tests/test_lis_value_corrections.catala_en.md \
      src/lis/tests/test_lis_value_corrections_oracle.catala_en.md
  done'

python3 scripts/check_legal_text.py --file src/lis/2026/lis_value_corrections.catala_en.md
python3 scripts/check_contracts.py
python3 scripts/check_boundaries.py
python3 scripts/collect_reports.py --strict
python3 scripts/check_repo.py
```
