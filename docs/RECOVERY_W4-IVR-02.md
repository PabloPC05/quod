# Recuperación de W4-IVR-02 (2026-12-15)

Nota de recuperación del ticket `W4-IVR-02` (`Iva_simplified_settlement`, art. 123 LIVA y arts. 38, 39
y 42 RIVA). No sustituye a los cierres de rol de `docs/ticket_reports/`: deja a la vista qué entregas
se recuperaron, qué defectos tenían, a qué rol se remite cada uno y con qué se verificó. **Nada de
esto es validación AEAT**: el ticket sigue `pendiente` en `docs/COVERAGE.md` y no tiene auditoría
vigente del estado actual.

## 1. Entregas recuperadas

| Entrega | Rama local | Commits | Ficheros |
| :--- | :--- | :--- | :--- |
| Coder (r1) | `archive/adr027/wave-2c/W4-IVR-02/coder` | `dcd88d33`, `ea4d37a7` | el módulo, `test_iva_simplified_settlement.catala_en.md`, `W4-IVR-02__coder.json` |
| Oracle (r1 a r3) | `archive/adr027/wave-2c/W4-IVR-02/oracle` | `43ace057`, `0c99450b`, `1feb4f8c` | `test_iva_simplified_settlement_oracle.catala_en.md`, `W4-IVR-02__oracle.json` |
| Auditor (rechazo) | `wave-2c/W4-IVR-02/auditor` | `7cc2596d` | `W4-IVR-02__auditor.json` |
| Árbitro | `origin/main` | ADR 027, Parte 4 (§4.1 a §4.5) | `docs/ADR/027-arbitraje-iva-regimenes.md:360-479` |
| Coder (r2) | `wave-2c/W4-IVR-02/coder` | `ae7fd4a2` | el módulo y el test del Coder |
| Oracle (r4) | `wave-2c/W4-IVR-02/oracle` | `96f7c905` | su fichero de test |

Las seis referencias son **ancestras de `origin/main` en `657b40b2`** (`git merge-base --is-ancestor`,
comprobado para `ea4d37a7`, `1feb4f8c`, `ae7fd4a2` y `96f7c905`), así que la recuperación no re-integra
nada: no hubo `cherry-pick`, ni conflicto, ni fichero reescrito. La entrega del Auditor es la única que
no está fusionada —vive en su rama, con base anterior, y su rechazo es un veredicto, no un cierre— y su
contenido ya se ejecutó en `main` por la vía del ADR 027, Parte 4.

## 2. Los 33 errores de `typecheck`: reproducción y diagnóstico

**Reproducción exacta.** En un worktree desechable sobre `96f7c905` —el tip de la rama del Oracle, el
estado en que el ticket confesaba el rojo— se ejecutó un solo `clerk typecheck` global dentro de
`scripts/clerk_slot.sh`: `rc 123`, **33 `[ERROR]`**, **los 33 en
`src/iva/tests/test_iva_simplified_settlement_oracle.catala_en.md`**, todos con el mismo mensaje:

```
"input_vat_on_common_acquisitions": unknown identifier for a variable of scope
Iva_simplified_settlement.IvaSimplifiedAnnualSettlement
```

Uno por cada `definition result.input_vat_on_common_acquisitions` del fichero (33 líneas: 346, 378, 411,
443, 481, 516, 551, 587, 617, 656, 680, 704, 728, 769, 800, 829, 860, …). No hay ni un error en el
módulo, ni en el test del Coder, ni en ningún otro fichero del proyecto.

**Causa.** En ese commit el módulo es el anterior al ADR 027: `grep -c
input_vat_on_common_acquisitions src/iva/2026/iva_simplified_settlement.catala_en.md` da **0**, mientras
que el fichero del Oracle, escrito contra la `catala-metadata` recongelada, lo define **33** veces. La
interfaz congelada declara la entrada y el módulo no la había entregado todavía.

**Atribución, defecto por defecto.**

| Defecto | Medición | Rol al que se remite | Estado |
| :--- | :--- | :--- | :--- |
| 33 × `unknown identifier` por `input_vat_on_common_acquisitions` | 33 errores, todos en el fichero del Oracle, sobre el módulo sin la entrada declarada | **Coder**: falta en su módulo una entrada que la metadata congelada exige | Cerrado por `ae7fd4a2` (declara la entrada y la usa en las letras a) y c) y en el suelo de la letra C)) |
| 1 × «This subscope variable is a mandatory input but no definition was provided» en `test_iva_simplified_settlement_oracle.catala_en.md:307` | el que el cierre del Coder midió en su rama | **Oracle**: su fichero era el de la interfaz anterior y no definía la entrada que el módulo ya declaraba | Cerrado por `96f7c905` |
| Reparto de la causa: prorrateo de la letra c) sobre toda la base corriente y falta del suelo `$0` en la letra C) | cierre del Auditor `7cc2596d`, dos dudas (`alta`, `needs_adr`) | **Planner** (contrato) y después Coder | Cerrado por ADR 027, Parte 4, y por `ae7fd4a2` |

Los dos rojos que el ticket arrastraba son de roles distintos y de direcciones distintas: el de 33
errores es del Coder (módulo), el de una línea es del Oracle (fichero propio). Ninguno se arregla
tocando el artefacto del otro.

## 3. El fix, y por qué no toca expectativas ajenas

- **Coder (`ae7fd4a2`).** Declara `input_vat_on_common_acquisitions` en el módulo, prorratea solo la
  bolsa común con `effective_use_share_of_common_acquisitions` y añade el suelo `$0` al sumando de la
  letra C), que es lo que el Auditor pidió. Define la entrada nueva en su propio test (30
  apariciones). Todo el cambio cae en sus tres ficheros.
- **Oracle (`96f7c905`).** Reescribe su propio fichero contra la metadata recongelada: los 33 casos del
  `scope` anual declaran la entrada nueva y los cuatro que el ADR 027 §4.4.2 manda separar quedan
  separados. **Ningún valor esperado del Coder se toca y ningún valor del Oracle se ajusta a la salida
  del módulo**: los casos se recalculan desde el BOE.
- **No hay ADR nuevo.** ADR 027, Parte 4, ya decidió el reparto («el prorrateo de la letra c) alcanza a
  las adquisiciones comunes, y el suelo de la letra C)») y dio indicaciones separadas al Coder (§4.3) y
  al Oracle (§4.4). Lo que faltaba era ejecutarlas, no decidirlas otra vez.

Nota de contrato: la nota congelada de `input_vat_on_current_operations` ya no dice «con el prorrateo de
la letra c) ya aplicado» —dice que excluye la letra a) cuando la actividad se desarrolla en local
determinado y que **no** incluye el prorrateo, que calcula el módulo sobre la bolsa común—, con lo que
la duda `media` que el Coder dejó abierta en su primer cierre queda sin objeto.

## 4. Verificación en la base de esta tanda (`657b40b2`)

| Puerta | Comando | Resultado |
| :--- | :--- | :--- |
| Tipado del proyecto | `clerk typecheck` (una sola vez, dentro de `scripts/clerk_slot.sh`) | `Typechecking successful!` · rc 0 |
| Suite del ticket, intérprete | `clerk test --backend interpret <coder> <oracle>` | 77/77 · 0 fallos |
| Suite del ticket, `ocaml` | `clerk test --backend ocaml …` | 77/77 · 0 fallos |
| Suite del ticket, `python` | `clerk test --backend python …` | 77/77 · 0 fallos |
| Suite del ticket, `c` | `clerk test --backend c …` | 77/77 · 0 fallos |

Las cifras son las de los dos ficheros sumados (34 del Coder y 43 del Oracle; `#[test]` exactos dentro
de bloques `catala`, con las dos únicas menciones en prosa del fichero del Oracle descontadas).

## 5. Qué queda abierto, y por qué no se cierra el ticket

1. **No hay auditoría vigente del estado actual.** El único cierre de Auditor del ticket es el rechazo
   `7cc2596d`, que ordenó precisamente el cambio que ya está en `main`. Cerrar exige una auditoría nueva
   del módulo y de los dos ficheros tal como están hoy, con su cierre JSON. No se deposita aquí: no hay
   auditoría y sin ella no se marca nada.
2. **Cuatro dudas `media` de los cierres siguen vivas** y no las resuelve esta recuperación:
   las tres salidas superpuestas (`settlement_result`, `amount_to_be_paid` y la interna
   `settlement_result_before_the_minimum`) sobre una sola magnitud legal; que la exclusión de la letra a)
   sobre la bolsa común sea inobservable con la interfaz actual; el empate de redondeo `$0.50 × 0,01 =
   $0.005`; y el signo del ingreso a cuenta cuando el resultado anual es negativo, que depende de una
   práctica administrativa que no está en `sources/`. Las tres primeras no cambian ningún resultado; la
   cuarta sí, y su sitio es una fuente oficial o una decisión del Planner, no un ajuste del test.
3. **La fila de `docs/COVERAGE.md` sigue `pendiente`.** Integrar no es auditar y auditar no es validar.
