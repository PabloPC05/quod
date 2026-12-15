# Cobertura de La Rioja: cuatro tickets que pasan a `auditado`

- **Fecha:** 2026-12-15
- **Base:** `origin/main` = `f1f4ead0990d2d27756ec99584a2b5743b179ef8` (sin commits locales previos).
- **Rama:** `coverage/ccaa-rioja-20261215`, worktree propio.
- **Alcance:** Oleada 2, `docs/wave2_backlog/la_rioja.json` (16 tickets `W2-LR-*`). Solo se tocan las
  filas de `docs/COVERAGE.md` de los tickets verificados en esta pasada y este informe.

## 1. Punto de partida

De los 16 tickets de La Rioja, 12 estaban en `pendiente` y 4 en `auditado` (W2-LR-05, 08, 15 y 16).
La existencia de cierres de Coder, Oracle y Auditor en `docs/ticket_reports/` **no** se ha tomado
como prueba: se ha comprobado el código, los tests, la spec congelada, la fuente y el estado actual
del repositorio. Nueve tickets tienen los tres cierres (`01`, `02`, `03`, `04`, `06`, `07`, `09`,
`10` y `12`) y ninguno de esos cierres abre dudas de severidad `alta` ni con `needs_adr`.

Se cierran los cuatro que, además de tener los tres cierres, no arrastran ninguna duda material
sobre el módulo:

| Ticket | Módulo | SHA-256 de la spec congelada | Tests Coder + Oracle | `ocaml` / `python` / `c` |
| :--- | :--- | :--- | :--- | :--- |
| W2-LR-02 | `LaRioja_minimum` | `18a7fc51e88b8511f13c645642920dc7a315fe1d1b8ba0b56c4fcc243faa7169` | 14 + 32 = 46 | 46/46 · 46/46 · 46/46 |
| W2-LR-03 | `LaRioja_deduction_limits` | `376a452400d7e0b98e3197eb28902d0d0713f3fd78c49d2d080cbc8f1c9fd750` | 20 + 26 = 46 | 46/46 · 46/46 · 46/46 |
| W2-LR-07 | `LaRioja_foster_care_deduction` | `5cf06ea9966fb8b02cbdb4a00b71048f5444648f5e8d1fdbb888ac938efd7ec3` | 25 + 37 = 62 | 62/62 · 62/62 · 62/62 |
| W2-LR-10 | `LaRioja_young_home_deductions` | `4113c76e4837d68811e2250c9b012625b6d51b126004de39a55bf58c00c38fe5` | 39 + 54 = 93 | 93/93 · 93/93 · 93/93 |

Ninguno se marca `validado_aeat`: falta el contraste al céntimo contra Renta WEB o el Manual para
las magnitudes compuestas y falta el shard de fuzzing de la Wave Gate 3.

## 2. Qué se comprobó, ticket a ticket

### 2.1 Spec congelada intacta

Para los cuatro módulos, el bloque ` ```catala-metadata ` del fichero es **byte a byte** igual al
`catala_metadata` del ticket en `docs/wave2_backlog/la_rioja.json`, y el SHA-256 de ese texto
coincide con el `catala_metadata_sha256` declarado (tabla de §1). El `> Module` de cada fichero casa
con `module_header`.

Tres tickets del fragmento **no** cumplen esto y quedan fuera por esa razón: `W2-LR-11`,
`W2-LR-13` y `W2-LR-14` tienen el bloque de metadata desviado del congelado (coinciden en el SHA del
congelado, pero no en el texto del módulo). Son, además, los tres únicos sin cierre de Auditor.

### 2.2 Texto literal

`python3 scripts/check_legal_text.py --file <módulo>` en verde y con **0 avisos** en los cuatro:

| Módulo | Párrafos revisados | Idénticos byte a byte al BOE |
| :--- | ---: | ---: |
| `larioja_minimum` | 26 | 18 |
| `larioja_deduction_limits` | 8 | 3 |
| `larioja_foster_care_deduction` | 9 | 5 |
| `larioja_young_home_deductions` | 47 | 41 |

Fuente fijada: `sources/ccaa/2026/la_rioja/BOE-A-2017-13750.md` (norma `CCAA_LA_RIOJA` del
`sources/MANIFEST.json`). Las cuantías del código se han cotejado a mano contra el texto:

- art. 31 bis (`:417-421`): 3.300 € y 9.900 € con grado ≥ 65 %, y «no se modifica la cuantía del
  concepto gastos de asistencia» del art. 60.2 LIRPF (3.000 €) → `LaRioja_minimum`.
- art. 32.3/32.6/32.12.5.º (`:620`): 18.030 € individual / 30.050 € conjunta y 1.800 € de base del
  ahorro, con «no exceda» y «no supere» como `<=` → `LaRioja_deduction_limits`.
- art. 32.4 (`:489-497`): 300 € y 150 €, «183 o más días», «inferior a 183 y superior a 90», bolsa
  de estancias cortas y exclusión del menor adoptado en el periodo → `LaRioja_foster_care_deduction`.
- arts. 32.11 y 32.12 (`:623-668`): 15 % con base máxima de 9.000 €, 10 % con 300 € y 20 % con 400 €
  por contrato, menores de 36 años e incompatibilidades → `LaRioja_young_home_deductions`.

### 2.3 Sin atajos anti-conflicto ni redondeos encadenados

Lectura del código Catala de los cuatro (no del extracto del BOE, que cubre `check_legal_text.py`):

- Las excepciones legales van con `label`/`exception` encadenadas en el orden del precepto y con
  condición **positiva**: la incompatibilidad del art. 32.11.3 y del 32.12.4.º prevalece sobre el
  derecho (la regla del derecho es `exception` de la general y la de incompatibilidad es `exception`
  del derecho), que es lo que afirman los casos `..._Deduccion_Transitoria` y los del Oracle.
- Ninguna condición negativa en los cuatro módulos: `grep 'not ('` no devuelve nada en sus ficheros
  (sí aparece en `larioja_scale`, `larioja_tax_liability` y `larioja_vehicle_deductions`, que no se
  tocan en esta pasada).
- Redondeo único (ADR 003 §3.d): los porcentajes y prorrateos se componen en `decimal` y hay una
  sola conversión a `money` al cerrar la cadena. En `LaRioja_minimum` la lista
  `descendants_disability_amounts` lleva los importes **legales** en `money` y el prorrateo se hace
  en una lista de `decimal`, que es exactamente lo que pedía el Oracle.
- Suelo en `$0` en las deducciones en cuota y divisor blindado con `Integer.max of (…, 1)`; ninguna
  entrada negativa puede aumentar la cuota ni dividir por cero.

### 2.4 Pruebas ejecutadas sobre `main`

Todo con `scripts/clerk_slot.sh` (dos plazas globales) y `LD_LIBRARY_PATH=`:

| Comando | Resultado | Tiempo |
| :--- | :--- | ---: |
| `clerk typecheck` (proyecto entero) | rc=0 | 181 s |
| `clerk test --backend ocaml|python|c` de `LaRioja_minimum` (Coder + Oracle) | rc=0, 46/46 en cada backend | 346 / 4 / 7 s |
| idem `LaRioja_deduction_limits` | rc=0, 46/46 en cada backend | 254 / 13 / 5 s |
| idem `LaRioja_foster_care_deduction` | rc=0, 62/62 en cada backend | 10 / 11 / 24 s |
| idem `LaRioja_young_home_deductions` | rc=0, 93/93 en cada backend | 12 / 8 / 16 s |
| `python3 scripts/check_repo.py` | rc=0, 49 avisos heredados | — |
| `python3 scripts/check_boundaries.py` | rc=0, 238/244 con las tres fronteras | — |
| `python3 scripts/collect_reports.py --strict` | rc=0, 0 errores y 0 avisos | — |

`clerk typecheck` emite dos avisos que ya estaban y que no cambian ninguna salida: la
`catala-metadata` congelada de `W2-LR-02` declara `accrual_date` en
`LaRiojaDescendantsDisabilityAllowance` sin que ninguna cuantía del art. 31 bis dependa de la fecha
(recogido como duda en el cierre del Coder), y el resto de avisos son de módulos de otras oleadas.

### 2.5 Historial y roles

- Los cuatro módulos y sus dos ficheros de test **no han cambiado** desde la base de las auditorías
  (`91b1410c`, `1060c0ca`): `git log 91b1410c..origin/main -- <fichero>` sale vacío, así que el
  cierre del Auditor sigue describiendo el código que se está cerrando.
- Auditorías: los cuatro tickets tienen cierre con `role: auditor` en `docs/ticket_reports/`
  (`W2-LR-0{2,3,7}__auditor.json` y `W2-LR-10__auditor.json`). El JSON no identifica al agente, así
  que la independencia se ha comprobado por el contenido: los cierres citan el BOE, `sources/` y el
  diff, y no el cierre del Coder. `W2-LR-10` es la única de las cuatro sin ninguna duda abierta.
- Cero dudas de severidad `alta` y cero `needs_adr` en los tres cierres de los cuatro tickets.

## 3. Dudas que se arrastran (no bloquean `auditado`, sí el contraste con la AEAT)

- **W2-LR-10, tope de 400 € total del art. 32.12**: no está en el texto del precepto, lo añade el
  Manual de Renta (fuente autorizada nº 2) y la spec congelada lo incorpora. Con todos los contratos
  en municipios del anexo I, el tope total absorbe el límite por contrato. Es una decisión de spec,
  documentada en el módulo (decisión 6), y se marca para el contraste con Renta WEB.
- **W2-LR-10, prorrateo y base máxima en conjunta**: el texto reparte «por partes iguales» en
  gananciales y no dice si la base máxima de 9.000 € es por declaración o por contribuyente. El
  `scope` recibe la cantidad ya atribuida y el divisor del llamador: queda como criterio del
  integrador de la cuota líquida, no del módulo.
- **W2-LR-07, más de dos contribuyentes con derecho**: la spec modela el reparto como
  `1 / max(n, 1)`, que reproduce el 50 % legal con dos declarantes; con tres o más el texto no dice
  si cada uno aplica su 50 %. Pendiente de contraste oficial.
- **W2-LR-02, descendiente fallecido**: los casos del Oracle asumen que el fallecido conserva las
  cuantías del art. 60.2 LIRPF; queda por confirmar que `Minimo_personal` (W1-11) no lo excluya.
- **W2-LR-03, contrato con la Oleada 1**: el límite solo es correcto si `TaxableBases` (W1-14)
  entrega bases **liquidables** del art. 50 LIRPF, que es lo que la spec nombra. Pendiente de
  contraste con Renta WEB.

## 4. Tickets con evidencia que **no** se cierran

| Ticket | Motivo por el que queda `pendiente` |
| :--- | :--- |
| W2-LR-01 | Tres dudas de severidad `media` sobre la división del art. 74.2 bajo la especialidad del art. 75 (¿base completa o resto tras anualidades?), la base liquidable general negativa y la doble entrega del mínimo en la spec. El Oracle además se saltó el test `ocaml` en su cierre. Duda material: no se cierra. |
| W2-LR-04 | El propio fichero del Oracle se contradice: los casos 2.2 a 2.15 afirman la mitad (300,00 / 375,00) sobre entradas con `other_parent_child_order: Absent` y divisor 2, mientras el caso 2.12 con `Absent` y divisor 1 da el importe íntegro. El hallazgo es del fichero del Oracle o de la fila del contrato, y hay que decidirlo antes de cerrar. |
| W2-LR-06 | La frontera «de 0 a 3 años» no se ejerce en ningún `#[test]`: los meses llegan contados y las fechas solo viven en comentarios, y `check_boundaries.py` da la clase por cubierta con cualquier fecha literal. Además una única lista de gastos sirve a dos bases legales distintas (art. 32.3 con cuidadora y art. 32.6 sin ella). |
| W2-LR-09 | El contrato de la entrada dice «ya atribuidos al declarante» y el código prorratea entre convivientes: un llamador que lo lea al pie de la letra divide dos veces. El Auditor propone cerrarlo cambiando esa frase, y ese cambio no entra en esta pasada. |
| W2-LR-12 | El comentario del módulo afirma que el prorrateo del tope «se hace en `decimal`» y el código prorratea el límite en `money` (`$300.00 * (1.0 / n)`). Divergencia entre la nota de redondeo y el código, con efecto en el céntimo: no se cierra hasta unificarlo. |
| W2-LR-11, 13, 14 | El bloque `catala-metadata` del módulo no es byte a byte el congelado del ticket y no hay cierre de Auditor. |

Ninguna de estas cinco filas se ha tocado en `docs/COVERAGE.md`.

## 5. Comunitat Valenciana: el ticket pendiente sin entrega

El único ticket de la Comunidad Valenciana sin entrega es **`W2-CV-24`** (`Valencia_tax_liability`,
`src/ccaa/2026/comunitat_valenciana/valencia_tax_liability.catala_en.md`): su fila de
`docs/COVERAGE.md:158` está en `pendiente`, en `docs/ticket_reports/` no hay ningún cierre suyo y en
`main` el módulo sigue siendo el esqueleto (59 líneas; los dos ficheros de test, 5 líneas cada uno).
`check_repo.py` lo confirma con el aviso «1 ticket(s) sin módulo implementado en src/ […]: W2-CV-24».

**Hay trabajo local recuperable y no se ha duplicado:**

| Rama | Commit | Contenido |
| :--- | :--- | :--- |
| `wave-2c/W2-CV-24/coder` | `884497477fac8743ac6549889595647e08cdc948` (2026-12-12) | módulo (+271 líneas), test del Coder (+367) y su cierre JSON (108) |
| `wave-2c/W2-CV-24/oracle` | `58831dba286d454a809b1e1918350046c2df847e` (2026-12-12) | test del Oracle (+1051) y su cierre JSON (141) |

Las dos ramas se fusionan **sin conflictos** sobre `main` y entre sí (`git merge-tree --write-tree`,
sin lista de conflictos). Falta el Auditor y la integración; no se ha abierto ninguna investigación
nueva ni se ha tocado el ticket en esta PR.

## 6. Lo que este informe no declara

- No se declara `validado_aeat` de ningún ticket: falta el contraste al céntimo contra ≥ 2 casos del
  Manual Práctico o de Renta WEB Open y falta el fuzzing de la Wave Gate 3.
- No se ha ejecutado fuzzing en esta pasada (`QUOD_FUZZ_PROFILE=fast`) ni se ha hecho testing
  diferencial.
- GitHub Actions sigue bloqueado por facturación: las puertas de arriba se han ejecutado en local y
  nadie declara CI verde.
- No se ha tocado ningún fichero compartido fuera de las cuatro filas de `docs/COVERAGE.md` y este
  informe; no hay cambios en `docs/PLAN.md`, `docs/WAVE2_BACKLOG.json` ni en el scheduler.
