# ADR-039: **Propuesta** — el techo del 1 por 100, la reversión de la letra l) y el contrato del art. 11.5

- **Fecha:** 2026-12-15
- **Numeración:** este documento se numeró **038** en la primera redacción del 2026-12-15 y pasa a
  **039**; el **038 queda reservado** al recongelado de `W4-IS-07` (`docs/ADR/038-recongelado-w4-is-07-renta-y-devengo.md`,
  PR #20). La renumeración no cambia ninguna de las dos lecturas ni sus importes; lo que se añade después
  es el contrato del art. 11.5 (§3 a §6), que tampoco se aprueba aquí. Las referencias del módulo, de los
  tests y de los cierres se actualizan a `039`.
- **Estado:** **Propuesta, sin arbitrar.** Este documento **no decide**: deja por escrito lo que el
  texto fijado no cierra, lo que el módulo implementa hoy y lo que se recomienda, para que el
  orquestador (revisión personal de ChatGPT) arbitre antes de fusionar la rama
  `review-fix/is03-fix-r2-20261215` y antes de mover `W4-IS-03` de `pendiente` en
  `docs/COVERAGE.md`. Mientras no haya arbitraje, el cálculo afectado **no se declara validado** y el
  cierre del Coder registra la duda con `needs_adr: true`. **Ninguna de las lecturas de este
  documento —ni A ni B ni la que aquí se recomienda— se aprueba aquí**, y el contrato del art. 11.5
  que diseña §3 **no se implementa** hasta que haya revisión.
- **Ámbito:** LIS art. 15.e), párrafo tercero (límite del 1 por 100 del importe neto de la cifra de
  negocios), art. 15.l) (disminuciones de valor por valor razonable), art. 15.i) (indemnizaciones por
  extinción, solo en cuanto a su reversión) y **art. 11.5** (reversión de gastos que no hayan sido
  fiscalmente deducibles), con la frontera de los arts. 11.6 y 11.7. El contrato afectado es el del
  módulo `src/lis/2026/lis_non_deductible_expenses.catala_en.md` (ticket `W4-IS-03`) y, **por
  contrato y sin tocar su rama**, el del bloque de reversión de `W4-IS-07`
  (`LisAccountingImputation`). No se reabre la interfaz congelada de `W4-IS-03`, ni el reparto de la
  letra i) (ADR 028 §7.1), ni el umbral del millón, ni el redondeo único del límite (ADR 028 §7.3),
  ni el suelo del gasto, que ya está decidido (§0).
- **Fuentes:**
  - LIS (`legalize-es`), fijada en `sources/MANIFEST.json` como `LIS_27_2014`:
    `sources/lis_27_2014/2026/BOE-A-2014-12328.md`, BOE-A-2014-12328, commit
    `c6bcc005446b5bcac10ac4994040d0e6d7af09c1`. Art. 15 en `:668`; letra e) en `:680`, su párrafo
    segundo —las cinco exclusiones— en `:684`, el párrafo tercero —«serán deducibles con el límite del
    1 por ciento del importe neto de la cifra de negocios del período impositivo»— en `:688` y el
    párrafo cuarto en `:690`; letra i) en `:698`-`:706`; letra l) en `:716`. Art. 10.3 en `:396`;
    art. 11.3.1.º en `:406`; **art. 11.5 en `:422`** («No se integrará en la base imponible la
    reversión de gastos que no hayan sido fiscalmente deducibles»); art. 11.6 en `:424`; art. 11.7 en
    `:426` («su importe se integrará en la base imponible de la entidad que las hubiese dotado, en la
    medida en que dicha dotación se hubiese considerado gasto deducible»).
  - `docs/wave4_backlog/sociedades.json`, ticket `W4-IS-03`: `boundary_thresholds` (`$0`,
    `$1,000,000.00`, `1 %`), `edge_classes` (`empty_and_singleton_list`, `negative_money`, con
    `edge_classes_strict: true`), `rounding_notes` y la `catala_metadata` congelada, huella
    `f936598d7af2e7cf15611dca89021ebcf9b2f98f1c73c232b9e8759b2ab36968`; `articles: ["LIS 15"]` y
    `additional_articles: ["LIS 11.3.1.º"]`, es decir, **el 11.5 no está en el ámbito congelado de
    este ticket**. Ticket `W4-IS-07`: `articles: ["LIS 10", "LIS 11"]`, `scopes` con
    `LisAccountingImputation` (`reversal_amount`, `reversal_of_non_deductible_expense`,
    `imputable_reversal_income`), `source_lines.reversion_art_11_5_y_11_6` y la nota de
    `consumes.tax_adjustments`, que ya convierte «cada importe deducible y no deducible» de
    `W4-IS-03` en una entrada de la lista.
  - `docs/ADR/003-convenciones-de-modelado.md` §4.1 («solo se acota a `$0` donde la ley lo dice», la
    regla de las deducciones limitada a la deducción **en cuota**, y la conservación del signo fuera de
    esos casos).
  - `docs/ADR/023-dudas-oracle-sociedades.md` §2.1, §2.2 y §2.3 (el reparto del art. 14 conserva el
    signo; el art. 11.5 necesita ver la reversión con su signo para no integrarla).
  - `docs/ADR/028-arbitraje-ss-pf-is.md` §0.2 (tabla del suelo `$0`), §7.2 (la letra l) deduce hasta el
    importe integrado, con la fórmula `min(mayor(0, disminución), mayor(0, incremento previo))`) y §7.3
    (el límite del 1 por 100 en `money`, sin divergencia de redondeo).
  - La rama y la PR de `W4-IS-07` (`review-fix/…`, PR #20, ADR-038 de ese ticket) se leen **solo**
    como contrato ajeno: su §13.2 conserva el bloque de reversión «con los mismos nombres y tipos»
    porque «su lectura no tenía defecto». §5 de este documento discrepa **solo** en ese punto y no
    edita ni esa rama ni esa PR.

## 0. Lo que ya está decidido y esta propuesta no reabre

El suelo `$0` no alcanza a un gasto de la base ni a sus componentes: solo a la deducción **en cuota** y a
cada sumando suyo, y a los importes con cláusula de no negatividad propia (ADR 003 §4.1, ADR 023 §2.1,
ADR 028 §0.2). Con ese criterio, la revisión r2 retira los ocho suelos que el módulo aplicaba al gasto
(`:288`, `:293`, `:310`, `:314`, `:318`, `:322`, `:332` y `:364`) y conserva los dos que no son del gasto:
el del techo del 1 por 100 y el del `prior_increase_in_taxable_base` que fija ADR 028 §7.2.

Tampoco se reabre el contrato congelado de `W4-IS-03`: este ADR **no** edita su spec, ni su código, ni
sus tests, ni sus cierres. Lo que hace es dejar escrito qué hace falta para que el art. 11.5 tenga un
único propietario (§5). La coordinación de la revisión de #29, #28 y #26 sí crea ese ticket
—`W4-IS-11`, bloqueado y sin congelar— y aplica el delta limpio del §5 en `W4-IS-07`; lo que hace cada
cosa se dice en el §10, y ninguna de las dos toca `W4-IS-03`.

## 1. Abierto — la reversión de la letra l) no se cierra con A ni con B: el art. 11.5 pide el importe deducido en origen

**El hecho.** La letra l) regula «las disminuciones de valor originadas por aplicación del criterio del
valor razonable […] que se imputen en la cuenta de pérdidas y ganancias» (`:716`). Una anotación de signo
contrario —un incremento de valor que revierte la disminución anterior— no es una «disminución de valor»:
la letra no la contempla, y quien la gobierna es el **art. 11.5**: «No se integrará en la base imponible
la reversión de gastos que no hayan sido fiscalmente deducibles» (`:422`). La letra l) y el art. 11.5 no
son la misma regla: la letra l) acota **la deducción de la disminución**; el 11.5 decide **qué parte de la
reversión no entra en la base**. El módulo de hoy aplica la fórmula de la letra l) al importe de la
reversión, que es como aplicar el tope de la ida al viaje de vuelta.

**Las dos lecturas en liza, y por qué ninguna se puede aprobar.**

| | Fórmula | Reversión de 500,00 con 200,00 integrados antes | Integrable / no integrado |
| :--- | :--- | :--- | :--- |
| **A (implementada)** | `min(importe, mayor(0, incremento previo))` | `-500,00 / 0,00` | no mira el origen: deduce la reversión entera |
| **B (acotar en valor absoluto)** | `signo(importe) × min(abs(importe), mayor(0, incremento previo))` | `-200,00 / -300,00` | usa el incremento previo **como si fuera** el importe deducido |
| **C (recomendada, §3)** | reparto por la evidencia de origen | `-200,00 / -300,00` con la evidencia `deducido 200 / no deducido 300` | atribuye la reversión a la parte que de verdad se dedujo |

- **A no se puede aprobar** porque no aplica el art. 11.5 en absoluto: devuelve la reversión entera como
  deducible, de modo que una reversión de un gasto que nunca fue deducible **minoraría** la base, que es
  justo lo que el precepto prohíbe. Que conserve el signo (ADR 023 §2.1, ADR 028 §0.2) es necesario y no
  es suficiente: el signo dice que la anotación es un abono, no cuánto de ella se dedujo en su día.
- **B tampoco se puede aprobar, aunque su importe coincida con C en el caso de la tabla.** B toma
  `prior_increase_in_taxable_base` —el incremento de valor «que con carácter previo se haya integrado en
  la base imponible», es decir, **el techo de la deducción de la disminución**— y lo usa como si fuera el
  importe efectivamente deducido. No lo es, por tres motivos que el texto permite construir sin salir de
  él:
  1. **El techo puede no haberse agotado.** Con un incremento previo de 500,00 y una disminución
     imputada de solo 120,00, la deducción del período de origen fue 120,00 y no 500,00. Mientras la
     reversión no pase de esos 120,00 los dos caminos dan el mismo importe —no hay nada más que
     integrar—, pero la magnitud con la que mide B no es la deducción, y el error se ve en cuanto hay una
     reversión anterior (TC5 del §6).
  2. **Puede haber reversiones anteriores.** Si de los 200,00 deducidos ya se revirtieron e integraron
     150,00, el saldo deducible que queda es 50,00; B sigue acotando contra el incremento previo de
     200,00 y vuelve a integrar 200,00 de una reversión de 350,00 (TC5 del §6): integra 150,00 que en su
     día no se dedujeron.
  3. **El incremento previo no existe en las clases que no son la letra l).** Una atención a clientes por
     encima del 1 por 100, una indemnización por encima del umbral del art. 15.i) o un gasto de la letra
     e) que el llamador no correlacionó con ingresos se dedujeron **en parte** sin que haya ningún
     `prior_increase_in_taxable_base` que lo mida: en esas clases B no tiene ni con qué empezar.

**Lo que el texto sí da.** El 11.5 nombra la magnitud: «la reversión de **gastos que no hayan sido
fiscalmente deducibles**». El art. 11.6, en el apartado siguiente, integra la reversión del deterioro que
**sí** fue deducible, y el art. 11.7 integra la eliminación de provisiones «**en la medida en que** dicha
dotación se hubiese considerado gasto deducible» (`:426`). Es decir: cuando el legislador quiere medir por
lo deducido, lo dice y lo mide por lo deducido. La consecuencia para la letra l) es que el importe que
decide el reparto de la reversión es el que en su día resultó deducible, y ese importe **no está en la
interfaz congelada**: solo está el incremento previo, que es su techo.

**Estado en la rama.** El módulo implementa **A** y los tests **solo aseveran la conservación**
(`Test_W4IS03_Coder_Reversion_Disminucion_Valor_Solo_Conservacion`, `:911` del test del Coder): el reparto
no se asevera. A se queda como marcador de posición de la implementación, **no como lectura aprobada**, y
el cierre registra la duda con `needs_adr: true`.

**Recomendación del que propone.** **Ni A ni B.** El reparto necesita la evidencia de origen del §3, y
mientras el contrato no la transporte la salida honesta para una reversión cuyo origen no es determinable
por la clase no es A: es el **estado bloqueado**, sin cifra. Si el orquestador prefiere no bloquear y
mantener A como lectura provisional, tiene que decirlo por escrito, porque entonces el módulo está
declarando deducible una reversión que el 11.5 manda no integrar y la base puede quedar por debajo de la
legal.

## 2. Abierto — el techo del 1 por 100 con una cifra de negocios negativa

**El hecho.** El párrafo tercero de la letra e) limita la deducción de las atenciones a clientes o
proveedores al «1 por ciento del importe neto de la cifra de negocios del período impositivo» (`:688`).
El importe neto de la cifra de negocios se determina con los apartados 2 y 3 del art. 101 y puede ser
negativo; el ticket declara `negative_money` entre sus clases de entrada. El 1 por 100 de un importe
negativo es negativo, y el precepto no dice qué es un límite negativo.

**Las tres lecturas posibles.**

| | Lectura | Atención de 500,00 con cifra de negocios de −50.000,00 |
| :--- | :--- | :--- |
| **A (implementada)** | el techo se acota en `$0` y no hay atención deducible | `0,00` deducible / `500,00` no deducible |
| **B** | el techo se arrastra con su signo | `-500,00` deducible / `1.000,00` no deducible: una minoración **mayor** que el gasto |
| **C** | sin cifra de negocios positiva no hay límite y la atención es deducible entera | `500,00` deducible / `0,00` no deducible |

**Por qué no se cierra sin arbitraje.** Ninguna de las tres tiene cita: ADR 003 §4.1 manda acotar solo
donde la ley lo dice y aquí la ley no lo dice. **B** produce un deducible negativo mayor en magnitud que
el gasto —una minoración que excede lo minorado—, que el párrafo no autoriza; **C** deja sin efecto el
límite justo cuando la cifra de negocios no lo sostiene. **A** es la única que mantiene el techo como
techo, y por eso es la implementada, pero es una lectura del módulo y no una cita del precepto.

**Estado en la rama y qué hay que corregir.** El módulo acota **el techo** en `$0` y nunca el gasto
(decisión 13 del módulo); `Test_W4IS03_Coder_Cifra_De_Negocios_Negativa` sella A. Como no hay fuente
—ni el art. 15.e), ni el art. 101, ni el Manual Práctico fijado dicen qué es un límite negativo—, la
duda **no se cierra por conveniencia**:

- la severidad pasa de `media` a **`alta`** en el cierre, porque puede cambiar un resultado (500,00 frente
  a 0,00 de deducible) y la definición del esquema lo dice así; y `needs_adr` pasa a **`true`**;
- el caso afectado **se bloquea**: deja de aseverar el reparto y solo conserva la suma, hasta que haya
  arbitraje o fuente. Sellar A es declarar validada una lectura que este ADR dice que está abierta.

Ese cambio de severidad y el desbloqueo del caso son parte del plan (§8 del
`docs/reports/W4-IS-03_reversion_11_5_contrato_plan.md`), no de esta PR, que no toca expectativas.

## 3. Contrato del art. 11.5 — hechos, evidencia de origen y estados de bloqueo

**Qué se puede determinar sin evidencia y qué no.** Es la clave de todo el diseño y sale del propio
art. 15, que ya está modelado:

| Clase de gasto | ¿La deducibilidad de origen se decide con la clase sola? | Consecuencia para la reversión |
| :--- | :--- | :--- |
| `OwnFundsRemuneration`, `CorporateIncomeTaxAccounting`, `FinesAndPenalties`, `GamblingLosses`, `ActsContraryToLegalOrder`, `EquityImpairmentLosses`, `DocumentedLegalActsDuty`, `Article38BisDeductedExpenses` | **sí**: la letra las declara no deducibles sin ningún hecho ni límite | la reversión es **íntegramente** no integrable; no hace falta evidencia |
| `GiftsAndLiberalities` sin ninguna de las cinco excepciones | **sí**: es liberalidad pura | ídem |
| `GiftsAndLiberalities` con atención, usos y costumbres, promoción, correlación o alta dirección | **no**: hay excepción y, en las atenciones, techo del 1 por 100 | **evidencia de origen o bloqueo** |
| `TaxHavenServices` y `IntragroupAcquisitionFinancingExpenses` | **no**: dependen de la prueba de las letras g) y h) | evidencia o bloqueo |
| `FairValueDecreases` | **no**: el techo es el incremento previo de la letra l) | evidencia o bloqueo |
| Indemnizaciones del art. 15.i) | **no**: el umbral es por perceptor y por extinción | evidencia o bloqueo |

**Regla, en una frase:** la clase decide la reversión solo cuando la clase declara el gasto no deducible
**sin hechos ni límites**; en cualquier otro caso el reparto se toma de la evidencia del llamador y, si no
la hay, el scope **no publica cifra**.

### 3.1. Los hechos y su estado

La evidencia es un **hecho del llamador** —lo que en el período de origen se declaró deducible y no
deducible, con su soporte—, no un cálculo de este período: el módulo no puede reejecutar la liquidación
anterior sin sus entradas. Por eso el contrato la recibe como estructura y la **valida**, no la infiere.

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

declaration structure LisReversalAmounts:
  # Art. 11.5: las dos partes del abono, con el signo del abono, y su reconciliación. Solo existen
  # cuando el estado es ReversalDetermined.
  data non_integrated_reversal_amount content money
  data integrable_reversal_amount content money

declaration structure LisReversalOutcome:
  # Art. 11.5: resultado discriminado. `amounts` es `Absent` en todo estado distinto del determinado:
  # no hay cifras ficticias que un consumidor pueda leer como reparto.
  data reversal_status content LisReversalDeterminationStatus
  data amounts content optional of LisReversalAmounts

declaration scope LisNonDeductibleExpenseReversal:
  # Arts. 10.3 y 11.5: la parte de la reversión de un gasto no deducible que no se integra en la
  # base imponible. Único propietario del ajuste: ningún otro scope ni el llamador lo recalcula.
  input reversals content list of LisExpenseReversal
  internal reversal_input_status content LisReversalDeterminationStatus
  internal outcome_when_determined content LisReversalOutcome
  output outcome content LisReversalOutcome
```

`LisNonDeductibleExpenseClass` se reutiliza del módulo del art. 15: si el Planner prefiere no crear una
dependencia entre módulos, la enumeración sube a `src/core/fiscal_types.catala_en.md` (AGENTS.md §1.3),
que es donde viven los tipos compartidos. Es una decisión suya y está abierta.

**Semántica de los importes, en el signo del art. 10.3:**

- `reversal_amount` llega **con el signo del abono**: −500,00 para la reversión de un gasto de 500,00.
- `non_integrated_reversal_amount` es la parte del abono que **no** se integra en la base, **con el signo
  del abono**: −300,00 en el caso de la tabla. El signo sale de la aritmética del art. 10.3: el abono de
  500,00 ya está en el resultado contable —como ingreso de +500,00—, y la base solo puede bajar 200,00, así
  que la parte no integrada se le suma al resultado contable con el signo del gasto, −300,00 (+500,00 −
  300,00 deja 200,00 de renta). Se publica con signo y no en valor absoluto para que la suma con la parte
  integrable devuelva el importe de la reversión y ninguna parte se pierda ni se cuente dos veces.
- `integrable_reversal_amount` es la parte que **sí** queda integrada: −200,00. No es una salida de
  conveniencia: es la reconciliación, y su invariante es
  `integrable_reversal_amount + non_integrated_reversal_amount = reversal_amount`.

**Estado obligatorio y bloque de importes `optional`, sin cifras ficticias.** La revisión de #28 lo pide
con esas palabras: «Resultado obligatorio discriminado con bloque de importes optional (estado y
ausencia), no cifras ficticias». La salida del scope es `LisReversalOutcome`: un `reversal_status`
obligatorio y un `amounts content optional of LisReversalAmounts`. Con
`ReversalBlockedByMissingOriginEvidence`, `ReversalBlockedByUntraceableAttribution` o
`ReversalBlockedByInconsistentAmounts` el bloque es `Absent` y **no hay** importes que un consumidor pueda
leer como reparto; un `$0.00` con estado sería una cifra que el contrato no puede respaldar. Los dos
motivos se conservan separados porque se corrigen de forma distinta, y el plan (§4) exige un caso por
estado en las dos suites.

### 3.2. Invariantes: qué se rechaza y qué se bloquea

Un importe incoherente no se corrige: se rechaza y se bloquea el cálculo.

| # | Invariante | Si no se cumple |
| :-: | :--- | :--- |
| R1 | `origin_expense_amount > $0.00`, `reversal_amount` con el signo contrario al del gasto de origen y `abs(reversal_amount) ≤ origin_expense_amount − already_reversed_total` | `ReversalBlockedByInconsistentAmounts` |

La cota de R1 es una **decisión de contrato y no una cita**: un abono mayor que el gasto que revierte no es
la reversión de ese gasto —es un ingreso de valoración del elemento, que no pertenece al art. 11.5— y por
eso el contrato lo rechaza en vez de repartirlo. Queda como pregunta al Planner (§9.6).
| R2 | `origin_deducted_amount + origin_non_deducted_amount = origin_expense_amount`, y las dos ≥ `$0.00` | idem |
| R3 | `0 ≤ already_reversed_deducted_amount ≤ origin_deducted_amount` y lo mismo en la parte no deducida | idem |
| R4 | `origin_deducted_amount ≤ origin_deduction_cap` cuando la clase es `FairValueDecreases` y el techo se conoce | idem |
| R5 | `AttributedToDeductedPart` exige `abs(reversal_amount) ≤ origin_deducted_amount − already_reversed_deducted_amount`; `AttributedToNonDeductedPart`, lo mismo sobre la parte no deducida; `AttributedToBothParts` exige `abs(reversal_amount)` igual al saldo total y las dos partes con saldo | idem |
| R6 | `ReversalOriginNotAvailable` o `AttributionNotTraceable` ⇒ bloqueo | `ReversalBlockedByMissingOriginEvidence` / `…ByUntraceableAttribution` |
| R7 | La clase sola determina el gasto no deducible (§3) ⇒ `ReversalOriginDeterminedByExpenseClass`, `non_integrated_reversal_amount = reversal_amount` y no se leen los importes de origen | `ReversalBlockedByInconsistentAmounts` si trae un reparto de origen contradictorio |

**Prohibiciones explícitas, que son el corazón del punto:**

1. **No se infiere la deducibilidad original del signo.** Que `expense_amount` sea negativo dice que la
   anotación es un abono; no dice que el gasto de origen se hubiera deducido entero ni en parte. El
   contrato de hoy (y el test del Oracle, `test_lis_non_deductible_expenses_oracle.catala_en.md:1486`)
   dice que el llamador «necesita verla con su signo para aplicar el art. 11.5»: el signo es condición
   **necesaria** y no suficiente.
2. **No se infiere del incremento previo.** `prior_increase_in_taxable_base` es el techo de la deducción
   de la letra l) y no el importe deducido (§1); usarlo como magnitud es la lectura B, que este documento
   no aprueba.
3. **No se presume que la reversión corresponda a la parte deducida.** Es el error que hace A: deduce
   siempre el 100 por 100 del abono. La presunción contraria —no deducir nunca nada— tampoco vale: es tan
   inventada como la primera.
4. **No se reparte en proporción.** Una asignación parcial (una devolución de 120,00 sobre un gasto de
   500,00 con 200,00 deducidos) **necesita trazabilidad**: saber a qué parte del gasto de origen
   corresponde el abono, con el soporte documental o contable que lo acredite. El texto del 11.5 no
   contiene ninguna regla de prorrateo y el art. 11.7 —«en la medida en que dicha dotación se hubiese
   considerado gasto deducible»— es otro supuesto de hecho (eliminación de provisiones), no una regla
   general de reparto: usarlo aquí sería una analogía presentada como cita. Sin traza, el estado es
   `AttributionNotTraceable` y no hay cifra.
5. **No se neta la reversión contra el gasto del período.** La reversión de un gasto de un período
   anterior no es un gasto del período: va al scope del art. 11.5 y no a `LisNonDeductibleExpenses`
   (§4). Una **rectificación** del gasto del propio período sí es un gasto del período y sigue entrando
   con su signo en el art. 15: la distinción es el período de origen, no el signo.

## 4. Atenciones e indemnizaciones con devoluciones de partidas antes no deducidas

Los dos casos que el contrato de hoy resuelve mal, y que el 11.5 obliga a separar:

**Atenciones a clientes o proveedores (art. 15.e), párrafo tercero).** El módulo suma las atenciones con
su signo y aplica el techo del 1 por 100 al agregado (decisión 8). Una devolución de una atención de un
período anterior entra así en el agregado del período y **libera techo**: si la atención de origen fue de
500,00 con un techo de 200,00, sus 300,00 no deducidos volvieron al llamador como no deducibles, y al
devolverse reducen el agregado y permiten deducir otras atenciones del período. El art. 11.5 prohíbe
integrar esa reversión, y el techo del período no se recalcula por una devolución que no fue gasto del
período. **Qué hay que hacer:** la devolución se entrega al scope del art. 11.5 —que publica −300,00 de
parte no integrada, con el signo del abono— y **no** se entrega a `LisNonDeductibleExpenses`; el agregado
de atenciones del período queda con las atenciones del período. Es la prohibición 5 del §3.2 y es lo que evita que el techo se libere por un
camino que el precepto no abre.

**Indemnizaciones por extinción (art. 15.i)).** Hoy una indemnización negativa de −1.000,00 pasa por
`Money.min of payment, deductible_threshold_per_recipient` y devuelve `-1.000,00` deducibles: es la
presunción de que **todo** lo devuelto se había deducido. Con el umbral del millón y la cuantía del
Estatuto, una indemnización de origen de 500,00 con umbral de 200,00 dejó 300,00 no deducidos; si la
devolución corresponde a esos 300,00, el 11.5 manda no integrarla y el módulo la deduce entera. **Qué hay
que hacer:** la devolución va al scope del art. 11.5 con la evidencia por perceptor del período de
origen; el umbral del art. 15.i) no se vuelve a aplicar a la devolución, porque el umbral ya se aplicó al
gasto y aplicarlo dos veces es el doble cómputo que la decisión 6 del módulo evita.

**Suelo del techo de la letra e), para no mezclar dos puntos abiertos.** El techo acotado en `$0` (§2) y
la devolución de una atención (§4) son cosas distintas: el primero es una lectura del límite; la segunda
es un reparto de origen. Este documento no resuelve el primero a través del segundo.

## 5. Propietario único del ajuste del art. 11.5 y coordinación con `W4-IS-07`

**El doble cómputo que hay hoy en el contrato, y no en el código.** Los dos contratos congelados, leídos
juntos, permiten contar la misma reversión dos veces:

1. `W4-IS-07` (`LisAccountingImputation`) publica `imputable_reversal_income` a partir de
   `reversal_amount` y del booleano `reversal_of_non_deductible_expense`; ese importe entra en la base por
   el camino de la imputación temporal.
2. La nota de `consumes.tax_adjustments` del mismo ticket dice que el llamador convierte «cada importe
   deducible y no deducible» que publica `W4-IS-03` (art. 15) en una entrada de la lista de ajustes. Un
   `non_deductible_expenses` negativo por una devolución es, en esa lectura, un ajuste negativo.

Con las dos puertas abiertas, la reversión de un gasto no deducible puede entrar dos veces: una como
`imputable_reversal_income` y otra como ajuste derivado del art. 15. Nada en los dos contratos dice cuál
manda, y por eso hoy no hay doble cómputo **solo** porque el módulo del art. 11 no está implementado.

**La regla que se propone: un solo propietario.** El ajuste del art. 11.5 lo publica **un** scope
—`LisNonDeductibleExpenseReversal` en el §3—, con nombre propio, y nadie más lo recalcula:

- `W4-IS-03` no publica ningún ajuste por reversión: sus salidas siguen siendo las del gasto del período
  (arts. 15) y una devolución no entra en ellas (§3.2, prohibición 5 y §4).
- `W4-IS-07` **deja de calcular** `imputable_reversal_income` a partir del booleano. El booleano no puede
  expresar ni una reversión parcial ni una reversión con reversiones previas —las dos cosas que el 11.5
  obliga a mirar—, así que su sitio lo ocupa el importe que publica el 11.5. Dos deltas posibles, los dos
  del Planner:

```catala-metadata
# Delta mínimo: el booleano pasa a ser el importe que publica el art. 11.5.
declaration scope LisAccountingImputation:
  input expense_amount content money
  input expense_recorded_in_profit_and_loss_account content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  input reversal_amount content money
  input non_integrated_reversal_amount content money
  output deductible_expense content money
  output imputable_reversal_income content money

# Delta limpio (recomendado): la imputación temporal del art. 11.3.1.º se queda sola y el ajuste del
# art. 11.5 vive solo en su scope.
declaration scope LisAccountingImputation:
  input expense_amount content money
  input expense_recorded_in_profit_and_loss_account content boolean
  input freely_or_accelerated_depreciable_asset content boolean
  output deductible_expense content money
```

**Qué implica cada uno.** El delta mínimo cambia una entrada y conserva la salida; el limpio quita la
salida `imputable_reversal_income` y con ella los casos de #14/#15 que la asertaban. Los dos obligan a
recalcular parte de esas dos suites, que ya están anuladas por el recongelado de `W4-IS-07` y su plan de
migración (PR #20, `docs/reports/W4-IS-07_recongelado_migracion.md`). **No se elige aquí**: lo decide el
Planner, y este documento no edita `docs/wave4_backlog/sociedades.json`, ni la rama, ni la PR de `W4-IS-07`.

**Dónde vive el scope nuevo.** El art. 11.5 no está en el ámbito congelado de `W4-IS-03` (`articles: LIS
15`, `additional_articles: LIS 11.3.1.º`) y sí en el de `W4-IS-07` (`articles: LIS 10 y LIS 11`). Las dos
salidas honestas:

| Opción | Qué se toca | Coste |
| :--- | :--- | :--- |
| **(a) Ampliar `W4-IS-03`** | `additional_articles += LIS 11.5`, un scope nuevo y su huella | reabre el contrato congelado de un ticket en revisión y cambia su `catala_metadata_sha256` |
| **(b) Ticket sucesor `W4-IS-11`** (recomendada y ejecutada) | un ticket nuevo con `depends_on: [W4-IS-03, W4-IS-07]`, su propia spec y su huella | no reabre nada; el 09 está reservado por el ADR-038 de `W4-IS-07` (`Lis_accounting_policy_change`, art. 11.3.2.º) y el 10 por las cuestiones interpretativas del art. 11.4 (`Lis_deferred_price_open_interpretations`) |

En la coordinación de esta PR el Planner elige (b) **con el delta limpio**: `LisAccountingImputation`
se queda con la imputación temporal del art. 11.3.1.º y el ajuste del art. 11.5 vive solo en
`LisNonDeductibleExpenseReversal` (ADR 038 §17.3). El delta mínimo se descarta porque conserva una
salida de reversión en un scope que no la posee, que es el doble propietario que la revisión pide
eliminar.

Con (b) el reparto de papeles queda: `W4-IS-03` califica el gasto **del período** (arts. 15) y publica lo
que el 11.5 necesita para validar la evidencia; `W4-IS-11` reparte la **reversión**; `W4-IS-07` imputa y
suma los ajustes. La evidencia de origen la aporta el llamador en los tres casos, porque es un hecho de
un período cerrado.

## 6. Casos sintéticos que fijan el reparto

Gasto de origen 500,00 con **200,00 deducidos** y **300,00 no deducidos** —el caso que pide la revisión—,
en todas sus formas. La columna «no integrado» es `non_integrated_reversal_amount` **con el signo del
abono** (negativo, porque la reversión es un abono) y la columna «integrable» es
`integrable_reversal_amount`; las dos suman el importe de la reversión.

| # | Caso | Reversión | Atribución | No integrado | Integrable | Estado |
| :-: | :--- | ---: | :--- | ---: | ---: | :--- |
| TC1 | reversión **total** | −500,00 | `AttributedToBothParts` | **−300,00** | −200,00 | determinado |
| TC2 | **parcial** trazada a la parte deducida | −120,00 | `AttributedToDeductedPart` | 0,00 | −120,00 | determinado |
| TC3 | **parcial** trazada a la parte no deducida | −120,00 | `AttributedToNonDeductedPart` | **−120,00** | 0,00 | determinado |
| TC4 | **parcial** sin traza | −120,00 | `AttributionNotTraceable` | — | — | `…UntraceableAttribution` |
| TC5 | total de **lo que queda**, con 150,00 ya revertidos de la parte deducida | −350,00 | `AttributedToBothParts` | **−300,00** | −50,00 | determinado |
| TC6 | importe que excede el gasto de origen | −600,00 | `AttributedToBothParts` | — | — | `…InconsistentAmounts` |
| TC7 | **sin evidencia** de origen | −500,00 | `AttributedToBothParts` | — | — | `…MissingOriginEvidence` |
| TC8 | atención de 500,00 con techo de 200,00 y devolución en el período siguiente | −500,00 | `AttributedToBothParts` | **−300,00** | −200,00 | determinado; el agregado del período **no** la recibe |
| TC9 | indemnización de 500,00 con umbral de 200,00 y devolución de 120,00 de la parte no deducida | −120,00 | `AttributedToNonDeductedPart` | **−120,00** | 0,00 | determinado |
| TC10 | letra l): disminución imputada de 120,00 con incremento previo de 500,00 (techo no agotado) | −120,00 | `AttributedToDeductedPart` | 0,00 | −120,00 | determinado; caso de control, A, B y C coinciden |

**Cómo se leen los casos contra las lecturas de §1.** TC1 es el caso de la tabla de §1: A da
`−500,00 / 0,00`, B da `−200,00 / −300,00` y C da `−200,00` integrables y `−300,00` no integrados, que es
el mismo reparto que B **solo porque** en TC1 lo deducido iguala al techo y no hay reversiones previas; esa
coincidencia es la razón de que B parezca razonable en los casos fáciles.

Los casos que **separan B de C** son otros dos, y por dos motivos distintos:

- **TC5, por las reversiones previas.** Con 150,00 ya revertidos de la parte deducida solo quedaban
  50,00 por revertir de ella, y la reversión de −350,00 se reparte en 300,00 no integrables y 50,00
  integrables. B acota por el incremento previo de 200,00 e integra 200,00: **integra 150,00 de un gasto
  que en su día no se dedujo**.
- **TC8, porque en las demás clases no hay incremento previo que acotar.** Una atención con techo del
  1 por 100 no tiene `prior_increase_in_taxable_base`; B acota contra `$0.00` y declara no integrable la
  reversión entera, aunque 200,00 sí se dedujeron. Es el caso que demuestra que B no es una regla general
  del art. 11.5 sino un uso del techo de la letra l) fuera de su sitio.

TC10 es un **caso de control**, y se dice para que no se lea como discriminante: con una disminución
imputada de 120,00 y un incremento previo de 500,00, lo deducido es 120,00 y no 500,00, pero como la
reversión no puede pasar de 120,00, A, B y C dan el mismo importe. El caso existe para fijar la evidencia
—el techo **no** es el importe deducido— y para que la implementación no sustituya un dato por el otro.
TC9 y TC8 son las devoluciones de indemnizaciones y de atenciones del §4.

**Las dos identidades que los tests deben poder aseverar sin conocer el reparto:**
`integrable_reversal_amount + non_integrated_reversal_amount = reversal_amount` y, en el caso total,
`abs(non_integrated_reversal_amount) = origin_non_deducted_amount`. La segunda es el 11.5 escrito como
ecuación; la primera es la reconciliación que impide que una parte se pierda o se cuente dos veces.

## 7. Qué no se ha tocado

- El informe del auditor de `W4-IS-03` en la PR #18 (`docs/ticket_reports/W4-IS-03__auditor.json`) sigue
  **NO-GO**: no se ha editado, ni se ha convertido en aprobación, ni se ha cerrado la PR. Este ADR no lo
  sustituye.
- El módulo `src/lis/2026/lis_non_deductible_expenses.catala_en.md`, sus dos ficheros de tests y los
  cierres `W4-IS-03__coder.json` y `W4-IS-03__oracle.json`: **no** entran en la coordinación. La pila roja
  de #25 y #26 no se fusiona; lo que entra de #28 es este ADR y su plan, sin el código provisional.
- `docs/COVERAGE.md`: `W4-IS-03` sigue en `pendiente`. Nada queda validado AEAT ni auditado, y ninguna
  severidad cambia: la del art. 15.l) y la del techo del 1 por ciento siguen donde estaban, con su
  `needs_adr` en el cierre del Coder.
- Los esperados del Oracle que no dependen de estos puntos, y sus casos previos: se conservan.

## 8. Evidencia ejecutada de esta revisión

**Esta sección sustituye a la de la rama de #28**, cuyos códigos de salida (`collect_reports.py --strict`
en 1 y `check_repo.py` en 1) correspondían a la pila roja que esta coordinación **no** incorpora. Sobre la
base `f1f4ead0` y con este diff, que es documental y de contrato:

| Comando | Salida | Resultado |
| :--- | :---: | :--- |
| `python3 scripts/check_repo.py` | **0** | estructura, texto legal, fronteras, contratos e índice de símbolos en orden; ningún error |
| `python3 scripts/collect_reports.py --strict` | **0** | 789 informes, 0 errores: al no entrar los cierres de #25/#26, la duda del art. 15.l) sigue en el cierre del Coder de `W4-IS-03`, que esta PR no toca |
| `python3 scripts/check_contracts.py` | **0** | 105 `mismatch`, 733 `pending` y 28 avisos ya registrados |
| `python3 scripts/check_boundaries.py` | **0** | 238/244 fronteras y 301/301 clases |
| `python3 scripts/generate_symbol_index.py --check` | **0** | índice al día; esta PR no añade símbolos porque **no implementa** el contrato |
| `clerk typecheck` (proyecto entero, con `scripts/clerk_slot.sh`) | **0** | «Typechecking successful!» |
| `clerk test --backend ocaml|python|c lis_2026` | **0** en los tres | ocaml 623/623 casos; python y c «ALL TESTS PASSED» |
| `python3 -m unittest discover -s scripts/tests -p test_contract_states.py` | **0** | 35 pruebas de las puertas de contrato |

`clerk` se ejecuta con `scripts/clerk_slot.sh` y una sola plaza. CI de GitHub sigue bloqueado por
facturación: las puertas anteriores son ejecuciones locales y no se declaran verdes en remoto.

## 9. Lo que hay que arbitrar antes de aprobar

1. **§1:** ¿se aprueba C —reparto por evidencia de origen, con bloqueo cuando falte— y se retira A, o se
   mantiene A como lectura provisional con su consecuencia escrita (la reversión de un gasto no deducible
   minoraría la base)?
2. **§2:** ¿A, B o C para el techo del 1 por 100 con cifra de negocios negativa? La recomendación es A,
   con la duda en severidad `alta` y el caso bloqueado hasta que haya fuente.
3. **§3, ya resuelto en la coordinación:** el contrato se escribe con estado obligatorio **y** bloque de
   importes `optional` —no son alternativas—, y con `Absent` en todo estado no determinado. Sigue
   abierto si se aceptan las invariantes R1 a R7 tal como están y qué se hace con una evidencia de
   origen que no cuadra con sus propios importes.
4. **§5, ya resuelto en la coordinación:** delta limpio en `LisAccountingImputation` y ticket sucesor
   `W4-IS-11` (b), bloqueado y sin congelar. No se amplía `W4-IS-03`.
5. **§3 y §5, nombres:** ¿la enumeración del art. 15 se reutiliza desde `Lis_non_deductible_expenses` o
   sube a `Fiscal_types`?
6. **§3.2, R1:** ¿se acepta que una reversión no pueda exceder el gasto de origen —un abono mayor es un
   ingreso de valoración y no una reversión del art. 11.5—, o se prefiere admitir el exceso y repartirlo
   también por evidencia?

Ninguna se cierra por silencio ni por conveniencia de una suite en verde. Las abiertas —§9.1, §9.2,
§9.3 (R1 a R7) y §9.5— siguen siéndolo: mientras lo estén, `W4-IS-03` y `W4-IS-11` no pasan de
`pendiente`, `W4-IS-11` no se congela y ninguna cifra de reversión se declara auditada ni validada.
