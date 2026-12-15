# W4-IS-03 — Plan de recongelado del art. 11.5 (reversión de gastos no deducibles)

Estado: **plan, sin ejecutar**. Este documento dice qué habría que recongelar, con qué contrato y con
qué casos, para que el art. 11.5 tenga un propietario único. **No implementa nada, no edita la spec
congelada, no crea el ticket, no fusiona y no marca ningún ticket como validado.** La decisión de
ejecutarlo es de la revisión personal; hasta entonces, `W4-IS-03` sigue en `pendiente` en
`docs/COVERAGE.md`.

- Base del plan: `8a160d8b` (`review-fix/is03-fix-r2-20261215`), sobre `origin/main` `438e3c3d`.
- Razón y discusión: `docs/ADR/039-propuesta-techo-y-reversion.md` (§1 a §6).
- Contratos afectados: `W4-IS-03` (art. 15, no se reabre), `W4-IS-07` (`LisAccountingImputation`, por
  contrato, sin tocar su rama) y un ticket sucesor `W4-IS-10` (nuevo, art. 11.5).
- PR relacionadas: #18 (auditoría NO-GO, intacta), #20 (`W4-IS-07`, intacta), #14 y #15 (`W4-IS-07`
  Coder y Oracle, ya anuladas por el recongelado de #20), #25 (base de esta rama, intacta).

## 1. Por qué hace falta recongelar y no basta con arreglar el código

El defecto no es de implementación: es de contrato. La `catala-metadata` congelada de `W4-IS-03`
(`f936598d7af2e7cf15611dca89021ebcf9b2f98f1c73c232b9e8759b2ab36968`) no lleva **ninguna** magnitud que
distinga lo que se dedujo de lo que no: `LisExpenseItem` tiene `expense_amount`, la clase, siete hechos y
`prior_increase_in_taxable_base`. Con esas entradas, el reparto que el art. 11.5 exige
(«No se integrará en la base imponible la reversión de gastos que no hayan sido fiscalmente deducibles»,
`BOE-A-2014-12328.md:422`) **no es calculable**: no hay de dónde sacarlo.

Y un arreglo de código no lo resuelve porque las tres alternativas que caben en el contrato actual son
todas falsas (ADR 039 §1): deducir la reversión entera (lo que hace hoy), acotarla por
`prior_increase_in_taxable_base` —que es el **techo** de la deducción de la letra l) y no el importe
deducido— o no deducir nada. Las tres inventan el dato que falta. Recongelar es añadir la evidencia.

## 2. Qué hay que recongelar

**Nada de `W4-IS-03`.** Su contrato del art. 15 se queda como está: el defecto del art. 11.5 no vive en
sus entradas, y el §3.2 del ADR fija que una **reversión de un gasto de un período anterior** no se
entrega a `LisNonDeductibleExpenses` —la recibe el scope del art. 11.5—, mientras que una **rectificación
del gasto del período** sigue entrando con su signo en el art. 15. Así el ticket conserva su clase de
entrada `negative_money` y su huella, y el reparto de la reversión no puede contarse dos veces.

**Ticket sucesor `W4-IS-10` — `Lis_non_deductible_expense_reversal` (art. 11.5).** El `W4-IS-09` está
reservado por el ADR-038 de `W4-IS-07` (`Lis_accounting_policy_change`, art. 11.3.2.º), así que el
sucesor es el 10. Contrato propuesto, con la huella calculada como en `scripts/backlog_fragments.py:107`
(`sha256` del texto en UTF-8, sin el salto de línea final):

- `catala_metadata_sha256` = `774a53941f33d6a1b374d1b34f03e450bb4b91ef22ef8611324e81624bc5aa4c`
- `articles`: `["LIS 11.5"]`; `additional_articles`: `["LIS 11.6", "LIS 11.7"]`.
- `depends_on`: `["W4-IS-03", "W4-IS-07"]`, dependencia **de contrato**, no de interfaz: no cambia las
  salidas de ninguno de los dos.
- `source_lines`: `reversion_art_11_5`: `sources/lis_27_2014/2026/BOE-A-2014-12328.md:422`; `11_6` en
  `:424`; `11_7` en `:426`; `letra_l_art_15`: `:716`; `atenciones_art_15_e`: `:688`; `indemnizaciones_art_15_i`:
  `:698-706`.
- `edge_classes`: `empty_and_singleton_list` y `negative_money`, con `edge_classes_strict: true`. No entra
  `zero_divisor` porque el scope no divide: solo suma y resta importes en `money`. Tampoco entra
  `boundary_dates`: el contrato no lleva fechas y no las necesita, porque el período de origen se
  identifica por sus importes y no por su fecha.
- `boundary_thresholds`: `$0` (reversión nula y saldo de origen agotado: TC2 con saldo 0), `1 %` (techo de
  la atención de origen, TC8) y `$1,000,000.00` (umbral de la indemnización de origen, TC9).

```catala-metadata
declaration enumeration LisReversalOriginEvidence:
  # Art. 11.5: lo que el llamador puede acreditar del gasto de origen que ahora revierte. No se
  # presume: sin evidencia no hay reparto y el scope no publica cifra.
  -- ReversalOriginDeterminedByExpenseClass
  -- ReversalOriginEvidenced
  -- ReversalOriginNotAvailable
  -- ReversalOriginInconsistent

declaration enumeration LisReversalAttribution:
  # Art. 11.5: a qué parte del gasto de origen se imputa la reversión. `AttributionNotTraceable` no
  # es una atribución: bloquea la cifra en lugar de repartirla por una regla proporcional que el
  # texto no contiene.
  -- AttributedToDeductedPart
  -- AttributedToNonDeductedPart
  -- AttributedToBothParts
  -- AttributionNotTraceable

declaration structure LisReversalOrigin:
  # Art. 11.5: el gasto de origen y lo que en su día resultó deducible.
  data origin_expense_amount content money
  data origin_deducted_amount content money
  data origin_non_deducted_amount content money
  data origin_deduction_cap content money
  data already_reversed_deducted_amount content money
  data already_reversed_non_deducted_amount content money
  data origin_evidence content LisReversalOriginEvidence

declaration structure LisExpenseReversal:
  # Art. 11.5: una reversión del período con el gasto de origen al que corresponde.
  data reversal_amount content money
  data reversal_expense_class content LisNonDeductibleExpenseClass
  data reversal_attribution content LisReversalAttribution
  data origin content LisReversalOrigin

declaration enumeration LisReversalDeterminationStatus:
  # Art. 11.5: si el reparto se ha podido determinar o por qué no.
  -- ReversalDetermined
  -- ReversalBlockedByMissingOriginEvidence
  -- ReversalBlockedByUntraceableAttribution
  -- ReversalBlockedByInconsistentAmounts

declaration scope LisNonDeductibleExpenseReversal:
  # Arts. 10.3 y 11.5: la parte de la reversión de un gasto no deducible que no se integra en la
  # base imponible. Único propietario del ajuste: ningún otro scope ni el llamador lo recalcula.
  input reversals content list of LisExpenseReversal
  internal reversal_input_status content LisReversalDeterminationStatus
  output non_integrated_reversal_amount content money
  output integrable_reversal_amount content money
  output reversal_status content LisReversalDeterminationStatus
```

**Dos decisiones que la spec no puede tomar sola y quedan al Planner** (ADR 039 §9.3 y §9.5):

1. `reversal_expense_class` reutiliza `LisNonDeductibleExpenseClass` de `Lis_non_deductible_expenses`
   (dependencia entre módulos) o la enumeración sube a `src/core/fiscal_types.catala_en.md`. Las dos
   opciones cambian la huella y ninguna cambia la semántica.
2. Estado frente a `optional`: el ADR recomienda la enumeración; si se elige `optional`, el `Absent` se
   trata como `ReversalOriginNotAvailable` y **nunca** como `$0.00`.

**Delta de `W4-IS-07`** (solo si el Planner lo acepta; este plan no toca su rama ni su PR): el booleano
`reversal_of_non_deductible_expense` no puede expresar una reversión parcial ni una con reversiones
previas, así que su sitio lo ocupa el importe del art. 11.5. Las dos formas posibles —delta mínimo y delta
limpio— están en ADR 039 §5, con lo que cuesta cada una en los casos de #14/#15.

## 3. Casos que las dos suites nuevas deben cubrir

Los diez casos sintéticos de ADR 039 §6, que se repiten aquí con su esperado para que el Coder y el
Oracle no tengan que leer el ADR entero:

| # | Escenario | Reversión | Atribución | No integrado | Integrable | Estado |
| :-: | :--- | ---: | :--- | ---: | ---: | :--- |
| TC1 | total: 500,00 de origen, 200,00 deducidos, 300,00 no | −500,00 | ambas partes | **−300,00** | −200,00 | `ReversalDetermined` |
| TC2 | parcial trazada a lo deducido | −120,00 | parte deducida | 0,00 | −120,00 | `ReversalDetermined` |
| TC3 | parcial trazada a lo no deducido | −120,00 | parte no deducida | **−120,00** | 0,00 | `ReversalDetermined` |
| TC4 | parcial sin traza | −120,00 | no trazable | — | — | `…BlockedByUntraceableAttribution` |
| TC5 | total de lo que queda, con 150,00 ya revertidos de lo deducido | −350,00 | ambas partes | **−300,00** | −50,00 | `ReversalDetermined` |
| TC6 | excede el gasto de origen | −600,00 | ambas partes | — | — | `…BlockedByInconsistentAmounts` |
| TC7 | sin evidencia | −500,00 | ambas partes | — | — | `…BlockedByMissingOriginEvidence` |
| TC8 | atención con techo y devolución posterior | −500,00 | ambas partes | **−300,00** | −200,00 | `ReversalDetermined` |
| TC9 | indemnización con umbral y devolución parcial | −120,00 | parte no deducida | **−120,00** | 0,00 | `ReversalDetermined` |
| TC10 | letra l) con techo 500,00 no agotado y disminución imputada 120,00 (control) | −120,00 | parte deducida | 0,00 | −120,00 | `ReversalDetermined` |

TC5 y TC8 son los **discriminantes** frente a la lectura B (acotar por `prior_increase_in_taxable_base`): en
TC5 B integraría 200,00 cuando solo quedaban 50,00 por revertir de lo deducido; en TC8 no hay incremento
previo que acotar y B declararía no integrable la reversión entera, aunque 200,00 sí se dedujeron. TC10 es
un **control**: fija que lo deducido es 120,00 y no el techo de 500,00, y en ese caso A, B y C coinciden,
así que no sirve para discriminar y el test no debe presentarlo como si discriminara.

Más las fronteras del §2 y las clases de entrada: lista vacía, lista de un elemento, `$0` de reversión,
saldo de origen agotado (TC2 llevado a saldo 0), importe con signo contrario al esperado (una reversión
positiva, que es una anotación de gasto y no de abono → `…BlockedByInconsistentAmounts`).

**Las dos identidades que se aseveran siempre, incluso en los casos bloqueados:**
`integrable_reversal_amount + non_integrated_reversal_amount = reversal_amount` y, en el caso total,
`abs(non_integrated_reversal_amount) = origin_non_deducted_amount`. En los casos bloqueados las dos cifras
son `$0.00` y lo que informa es el estado: **el test no puede presentar el cero como reparto**. La columna
«no integrado» va con el signo del abono (negativo), que es a la vez el signo del ajuste del art. 10.3: el
abono ya está en el resultado contable y la parte excluida se le suma con el signo del gasto.

## 4. Encargo del Coder nuevo

Se lanza sobre la spec recongelada de `W4-IS-10`, en rama aislada y sin ver los casos del Oracle nuevo.

1. Copia la `catala-metadata` **completa y sin cambios** desde `docs/wave4_backlog/sociedades.json` cuando
   el Planner la congele; la huella `774a5394…` es la del §2 y solo vale si el texto no cambia.
2. Implementa los invariantes R1 a R7 de ADR 039 §3.2 **como condiciones**, no como comentarios: un
   importe incoherente publica `…BlockedByInconsistentAmounts` y **no** se corrige.
3. No infiere: ni del signo, ni de `prior_increase_in_taxable_base`, ni de la clase cuando la clase admite
   hechos, pruebas o límites (ADR 039 §3, tabla).
4. La clase sola determina el reparto solo en las ocho clases que el art. 15 declara no deducibles sin
   hechos ni límites; en las demás, evidencia o bloqueo.
5. No reparte en proporción. Una reversión parcial sin traza es `AttributionNotTraceable`, no un prorrateo.
6. Redondeo: aquí no hay producto ni división; las magnitudes son sumas y restas de `money` y el ajuste se
   publica con el signo del art. 10.3. Si alguna composición necesitara `decimal`, se convierte a `money`
   una sola vez (ADR 003 §3.d).
7. Tests: los diez casos del §3 con los cuatro puntos de frontera por umbral, las dos identidades y un caso
   por estado bloqueado.

## 5. Encargo del Oracle ciego

Solo recibe la spec congelada, el texto fijado (`:422`, `:424`, `:426`, `:688`, `:698-706`, `:716`), las
`edge_classes` y la ruta de su fichero. **No** lee el módulo, ni el test del Coder, ni el ADR 039 más allá
del contrato, ni los esperados de esta rama.

- Sus casos se calculan a mano desde el BOE y desde la evidencia de origen de cada escenario, no desde el
  código.
- Debe incluir un caso en el que la lectura B (acotar por `prior_increase_in_taxable_base`) y la lectura C
  (reparto por evidencia) **discrepen**: TC10, donde B da `−300,00` y C da `0,00` de ajuste. Es el caso que
  mide si el contrato nuevo aplica el art. 11.5 o sigue aplicando la letra l) al revés.
- Si un caso discrepa, se escala con su cierre; no se ajusta el caso ni se ajusta el código.

## 6. Qué se conserva y qué se anula de lo entregado

| Pieza | Qué pasa |
| :--- | :--- |
| Contrato del art. 15 (`LisNonDeductibleExpenses`, `LisSeverancePaymentDeduction`) | **se conserva** con sus nombres, tipos y huella `f936598d…` |
| Módulo `src/lis/2026/lis_non_deductible_expenses.catala_en.md` | **se conserva**; el 11.5 no lo reabre |
| Test del Coder y test del Oracle de `W4-IS-03` | **se conservan** como regresión del art. 15; en la implementación del plan, los dos casos afectados dejan de sellar el reparto (severidad de §7) |
| `LisAccountingImputation` de `W4-IS-07` | **cambia por contrato** si el Planner acepta el §5 del ADR; los casos de #14/#15 que asertaban `imputable_reversal_income` se recalculan, no se rebasan (están anulados por el recongelado de #20) |
| Cierres de `W4-IS-03` (`coder`, `oracle`, `auditor`) | **se conservan**; el recongelado añade un cierre nuevo por rol para `W4-IS-10`, no reescribe los de este ticket |

## 7. Los dos casos que hoy sellan una lectura abierta

Estos dos son los que hay que desbloquear en la implementación, no en este plan:

1. **`Test_W4IS03_Coder_Cifra_De_Negocios_Negativa`** (`test_lis_non_deductible_expenses.catala_en.md:402`)
   sella la lectura A del techo con cifra de negocios negativa mientras ADR 039 §2 la declara abierta y sin
   fuente. Pasa a aseverar **solo la conservación** (`deducible + no deducible = importe entregado`) y el
   reparto queda bloqueado.
2. **`Test_Oracle_W4IS03_Negative_Entertainment_Keeps_Its_Sign`** y el del mismo signo en indemnizaciones
   aseveran la conservación del signo, que es correcta, pero su comentario afirma que con el signo «el
   llamador aplica el art. 11.5». Se corrige el comentario: el signo es necesario y **no suficiente**; la
   parte no integrada exige la evidencia del §2. No se cambia ningún esperado.

El histórico de las dos aserciones del Oracle que fijaban el suelo `$0` en un importe negativo
(`:1387` y `:1689` de la rama r2) queda en `git log` y en el cuerpo de la PR #25: se corrigieron con su
razón legal (ADR 023 §2, ADR 028 §0.2) y no se reintroducen.

## 8. Los cambios de cierre que el plan exige

Mientras no haya arbitraje, el cierre del ticket no puede quedar en verde por una severidad rebajada:

| Duda | Hoy | Con este plan | Por qué |
| :--- | :--- | :--- | :--- |
| Reversión de la letra l) / art. 11.5 | `media`, `needs_adr: true` | `media`, `needs_adr: true` (se mantiene) | sigue abierta en §1 y §3 |
| Techo del 1 por 100 con cifra de negocios negativa | `media`, `needs_adr: false` | **`alta`, `needs_adr: true`** | puede cambiar un resultado (500,00 frente a 0,00) y no hay fuente; dejarlo en `media` es lo que mantendría el caso sellado |
| Reversión en atenciones e indemnizaciones | no consta | duda nueva, `alta`, `needs_adr: true` | §4 del ADR: hoy se netea y se presume, contra el art. 11.5 |

Consecuencia: `collect_reports.py --strict` y `check_repo.py` **siguen en rojo**, y ahora por tres motivos
reales en vez de por uno. No se rebaja ninguna severidad para compensar y no se borra ninguna duda.

## 9. Coordinación con `W4-IS-07` (PR #20) y con #14/#15

- **Por contrato, no por rama.** Este plan no edita `docs/wave4_backlog/sociedades.json`, ni la rama
  `priority/is07-planner-20261215`, ni su ADR-038, ni las PR #14, #15 y #20. Lo que necesita de `W4-IS-07`
  es una frase en su recongelado: que `imputable_reversal_income` **no** se calcule desde un booleano y que
  el ajuste del art. 11.5 venga del scope que lo posee (§5 del ADR).
- **El punto de discrepancia, aislado.** El §13.2 del ADR-038 de `W4-IS-07` conserva el bloque de reversión
  «con los mismos nombres y tipos» porque «su lectura no tenía defecto». La única discrepancia es esa
  frase: el booleano `reversal_of_non_deductible_expense` no puede expresar ni la reversión parcial ni las
  reversiones previas, que son las dos cosas que el 11.5 obliga a mirar. Nada más del recongelado de
  `W4-IS-07` se discute aquí.
- **Doble cómputo.** Con el reparto de papeles del §2 —`W4-IS-03` no recibe reversiones de períodos
  anteriores, `W4-IS-10` publica el ajuste y solo él, `W4-IS-07` suma— la misma reversión no puede entrar
  dos veces. Sin ese reparto, hoy puede: `tax_adjustments` admite un ajuste derivado del art. 15 y
  `imputable_reversal_income` existe por separado (ADR 039 §5).

## 10. Puertas ejecutadas sobre esta rama

| Comando | Salida | Resultado |
| :--- | :---: | :--- |
| `python3 scripts/collect_reports.py --strict` | **1** | 2 errores: la duda `needs_adr` del art. 15.l) y la comprobación de esa misma puerta declarada en `fail` en el cierre del Coder |
| `python3 scripts/check_repo.py` | **1** | los mismos 2 errores de cierre; resto de la estructura en orden |
| `python3 scripts/check_boundaries.py` | 0 | 238/244 fronteras, 301/301 clases |
| `python3 scripts/check_contracts.py` | 0 | 105 `mismatch`, 709 `pending`, 28 avisos registrados |
| `python3 scripts/generate_symbol_index.py --check` | 0 | índice al día (926 símbolos); este plan no añade símbolos |
| `python3 scripts/check_legal_text.py --file src/lis/2026/lis_non_deductible_expenses.catala_en.md` | 0 | 31 párrafos, 26 byte a byte, 0 avisos |

`clerk typecheck` y `clerk test` no se ejecutan: el diff no toca código Catala. Cuando el plan se
implemente, la puerta es la de siempre —`scripts/clerk_slot.sh clerk typecheck` global y
`clerk test --backend ocaml|python|c` del target `lis_2026`— con sus códigos de salida en el cuerpo de la
PR de implementación.

## 11. Lo que queda bloqueado hasta la revisión personal

1. La implementación del contrato del §2: no se abre PR de código.
2. El recongelado de `docs/wave4_backlog/sociedades.json` y la creación de `W4-IS-10`: no se crean.
3. El cambio de severidad y el desbloqueo de casos del §7 y §8: no se aplican a los ficheros del Coder ni
   del Oracle en esta rama, para no mezclar la revisión del contrato con la de las expectativas.
4. Cualquier cifra nueva del art. 11.5: no se declara validada AEAT ni auditada. Hoy no hay ni un caso
   ejecutado del contrato nuevo, y este documento no lo presenta como si lo hubiera.
