# ADR-057: reparto por cobros del art. 14.2.d) LIRPF (contrato mínimo del *scope* que falta)

- **Fecha:** 2026-12-16
- **Estado:** Aceptado como **contrato congelado**; el *scope* **no** está implementado. Cierra el
  hueco `G-04` de `engine/vertical_gaps.py` en su parte de contrato y deja la implementación a un
  Coder y sus casos ciegos a un Oracle (`docs/vertical/ORACLE_ART14_2_D.md`).
- **Ámbito:** LIRPF 35/2006, art. 14.1.c) y 14.2.d). Añade **un** módulo (`Deferred_price_allocation`)
  y **no** modifica ningún `.catala_en.md` existente, ni `TemporalImputation`, ni
  `Capital_gains_rules`, ni las congelaciones de ninguna oleada.
- **Número:** el ADR más alto del repositorio es el 056 (`docs/ADR/056-contrato-del-consumidor-w4-is-03.md`
  en su rama). El 057 está libre en todas las ramas publicadas a fecha de este ADR.
- **Fuentes:**
  - LIRPF (`legalize-es`) fijada en `sources/MANIFEST.json` como `LIRPF_35_2006`:
    `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, art. 14.2.d) en la **línea 560** (idéntica en la
    instantánea `pre2027`). Texto literal:

    > d) En el caso de operaciones a plazos o con precio aplazado, el contribuyente podrá optar por
    > imputar proporcionalmente las rentas obtenidas en tales operaciones, a medida que se hagan
    > exigibles los cobros correspondientes. Se considerarán operaciones a plazos o con precio
    > aplazado aquellas cuyo precio se perciba, total o parcialmente, mediante pagos sucesivos,
    > siempre que el período transcurrido entre la entrega o la puesta a disposición y el vencimiento
    > del último plazo sea superior al año.

    Y el art. 14.1.c), que es la regla general a la que vuelve quien no ejerce la opción:

    > c) Las ganancias y pérdidas patrimoniales se imputarán al período impositivo en que tenga lugar
    > la alteración patrimonial.
  - `src/lirpf/2026/exemptions_and_accrual.catala_en.md` §3 (transcripción del art. 14) y
    `TemporalImputation`, que ya publica `installment_price_deferral_exceeds_one_year` e
    `imputed_tax_year` (W1-01, `auditado`).
  - `docs/ADR/003-convenciones-de-modelado.md` §3.d (redondeo único: la magnitud compuesta se arrastra
    en `decimal` y se convierte a `money` una sola vez, en el último paso).
  - `engine/vertical_share_transfer.py` (PR #78): el consumidor que hoy publica el hueco con su motivo.

## 1. El hueco, medido

`TemporalImputation` publica **siete** salidas: `period`, `imputation_date`, `imputed_tax_year`,
`imputation_within_tax_period`, `installment_price_deferral_exceeds_one_year`,
`complementary_self_assessment_required` y `pending_income_imputed_to_final_period`. Ninguna es el
importe de la renta de cada período. Con la opción ejercida, `imputed_tax_year` sigue devolviendo el
año de la alteración patrimonial (art. 14.1.c), de modo que **no** sirve como reparto: usarlo como
cifra imputaría la renta entera al ejercicio de la venta, que es lo contrario de lo que la opción
pide.

Consecuencias hoy, y por eso no basta con documentarlo:

1. Una venta con precio aplazado en dos ejercicios no puede publicar la cuota de **ningún** año: sin
   renta imputable no hay base del ahorro, ni tramo, ni cuota.
2. Prorratear en Python (`renta × cobro / precio`) sería reimplementar el precepto en el motor, que es
   justo lo que el repositorio prohíbe, y además escondería el redondeo: el reparto tiene que sumar
   exactamente la renta total, y una división en coma flotante no lo garantiza.
3. Sin contrato, dos implementaciones razonables (reparto por cobros frente a reparto por plazos)
   darían cuotas distintas para el mismo caso.

## 2. Decisión

Se congela **un** `scope` nuevo, `DeferredPriceIncomeAllocation`, en un módulo nuevo
`src/lirpf/2026/deferred_price_allocation.catala_en.md` (`> Module Deferred_price_allocation`,
`> Using Fiscal_types`), registrado en el target `lirpf_2026`. No se amplía `TemporalImputation`
porque su contrato está auditado y su salida es de condición y fecha, no de importe: ampliarlo
cambiaría un contrato cerrado y obligaría a recongelarlo.

```catala-metadata
declaration structure PriceInstalment:
  data due_date content date
  data amount content money

declaration scope DeferredPriceIncomeAllocation:
  context period content Fiscal_types.TaxPeriod
  input total_income content money
  input total_price content money
  input alteration_year content integer
  input deferral_exceeds_one_year content boolean
  input election_exercised content boolean
  input instalments content list of PriceInstalment
  output allocation_applies content boolean
  output income_imputable_to_period content money
  output income_pending content money
```

`sha256` del texto del bloque anterior (contenido entre las vallas, con `\n` final de cada línea y sin
las vallas): **`20bc8f472258513c06c0e1f00ca5e0f1983827f2a2b4d3d9d10bc8534f7c0de8`**.

Cada entrada tiene un dueño declarado, y el *scope* no recalcula ninguna:

| entrada | quién la produce | por qué no se recalcula aquí |
| :--- | :--- | :--- |
| `total_income` | `Capital_gains_rules.CapitalGainOrLoss` (art. 37.1.b) o el *scope* de la renta de que se trate | el importe de la renta es de otro contrato auditado |
| `total_price` | hecho del llamador (precio pactado) | es un dato, no un cálculo |
| `alteration_year` | `TemporalImputation.imputed_tax_year` (art. 14.1.c) | el año de la alteración ya está decidido |
| `deferral_exceeds_one_year` | `TemporalImputation.installment_price_deferral_exceeds_one_year` | el plazo de un año ya está decidido por el módulo auditado |
| `election_exercised` | hecho del contribuyente (art. 14.2.d: «podrá optar») | la opción es un hecho con prueba, no una presunción |
| `instalments` | hecho del llamador (calendario de cobros) | son fechas e importes pactados |
| `period` | contexto `Fiscal_types.TaxPeriod` | el ejercicio se consume, no se redeclara |

## 3. Semántica congelada (lo que el Coder tiene que implementar)

Notación: `cobros(y)` es la suma de `amount` de los plazos cuyo `due_date.year` es `y`; `Y` es el
conjunto de años con al menos un plazo; `ultimo` es `max(Y)`.

1. `allocation_applies = deferral_exceeds_one_year && election_exercised`.
2. Si `allocation_applies` es **falso** (opción no ejercida, o la operación no es a plazo):
   `income_imputable_to_period = total_income` si `period.tax_year = alteration_year`, y `0` en
   cualquier otro año. Es la vuelta al art. 14.1.c), no un reparto.
3. Si `allocation_applies` es **verdadero**:
   - para `y ∈ Y`, `y < ultimo`:
     `income_imputable(y) = money(round_half_up((total_income × cobros(y)) / total_price))`, con el
     producto y la división en `decimal` exacto y **una sola** conversión a `money` (ADR 003 §3.d);
   - para `y = ultimo`: `income_imputable(ultimo) = total_income − Σ_{y' < ultimo} income_imputable(y')`,
     de modo que el último plazo absorbe el residuo del redondeo;
   - para cualquier otro año: `0`.
4. `income_pending = total_income − Σ_{y ≤ period.tax_year} income_imputable(y)`. Es lo que el
   art. 14.3 necesita para la pérdida de residencia y lo que un año posterior puede reclamar.
5. `round_half_up` es el redondeo al céntimo de `decimal` a `money`, al alza en el medio céntimo. El
   último plazo **no** se redondea: se obtiene por diferencia exacta.

Precondiciones que el *scope* tiene que **rechazar** (no corregir en silencio): `total_price > 0`;
`instalments` no vacía; `Σ instalments.amount = total_price`; `deferral_exceeds_one_year` coherente con
lo que publicó `TemporalImputation` (si difiere, el error es del llamador, no del *scope*).

## 4. Invariantes (el Oracle las usa como aserciones)

- **I1.** `Σ_{y ∈ Y} income_imputable(y) = total_income`, al céntimo, en todos los casos.
- **I2.** Si `¬allocation_applies`: `income_imputable(y) = 0` para todo `y ≠ alteration_year` e
  `income_imputable(alteration_year) = total_income`.
- **I3.** `income_imputable(y)` tiene el signo de `total_income` o es cero; `|income_imputable(y)| ≤
  |total_income|` salvo el último plazo, que absorbe el residuo.
- **I4.** Si `allocation_applies` y `cobros(y) = 0`, entonces `income_imputable(y) = 0` exacto.
- **I5.** El error de redondeo de cada plazo no último es menor o igual a medio céntimo.
- **I6.** `income_pending` es no negativo para renta positiva y su valor decrece con el año.

## 5. Clases de frontera congeladas

| clase | descripción | valor |
| :--- | :--- | :--- |
| `E1` | último plazo exactamente a un año de la entrega | `deferral_exceeds_one_year = false` → sin reparto |
| `E2` | último plazo a un año y un día | `deferral_exceeds_one_year = true` → reparto |
| `E3` | residuo de un céntimo | el último plazo lo absorbe |
| `E4` | renta total cero | todos los plazos `0`, `allocation_applies` puede ser `true` |
| `E5` | renta total negativa (pérdida) | reparto proporcional con signo |
| `E6` | un solo plazo (contado) | sin reparto |
| `E7` | cobro cero en un año intermedio | `0` exacto ese año, residuo al último |
| `E8` | `Σ plazos ≠ total_price` | precondición violada: rechazo, no ajuste |
| `E9` | medio céntimo exacto | redondeo al alza (I5) |

## 6. Lo que este ADR **no** decide

- **No** decide si la operación es a plazo: eso es `TemporalImputation`.
- **No** decide el importe de la renta: eso es `Capital_gains_rules` (o el *scope* de la renta).
- **No** modela la autoliquidación complementaria del art. 14.2.b) ni la pérdida de residencia del
  art. 14.3 más allá de `income_pending`.
- **No** aplica la normativa de 2027 ni posteriores: el reparto puede expresarse en años futuros, pero
  la **cuota** de esos años exige su propia redacción fijada en `sources/` y su escala auditada.
- **No** implementa nada: no hay `.catala_en.md` nuevo en esta PR, ni fila en `docs/COVERAGE.md`, ni
  cableado en `clerk.toml`. Un test de `src/lirpf/tests/` contra un *scope* inexistente rompería
  `clerk typecheck`, así que los casos ciegos viven en `docs/vertical/ORACLE_ART14_2_D.md` y en su
  JSON, listos para convertirse en `#[test]` cuando el módulo exista.

## 7. Consecuencias y trabajo que abre

1. **Coder:** crear el módulo con esta `catala-metadata` sin cambios, registrarlo en el target
   `lirpf_2026`, añadir su fila `pendiente`/`auditado` en `docs/COVERAGE.md` y regenerar
   `docs/SYMBOLS_INDEX.md`. Cualquier desviación del contrato exige recongelar este ADR, no ajustar el
   caso.
2. **Oracle ciego:** los casos de `docs/vertical/ORACLE_ART14_2_D.md` se transcriben a
   `src/lirpf/tests/test_deferred_price_allocation_oracle.catala_en.md` sin leer el código del Coder.
   Si un caso falla, se escala; no se ajusta el caso.
3. **Consumidor:** `engine/vertical_share_transfer.py` sustituye las filas `unavailable` del escenario
   aplazado por las que produzca el *scope*, y `engine/vertical_report.py` puede retirar el bloqueo
   `G-04`.
4. **Glosario:** `DeferredPriceIncomeAllocation`, `PriceInstalment`, `income_imputable_to_period` e
   `income_pending` se proponen en `docs/glossary_proposals/ART-14-2-D.md` en la PR de implementación,
   no aquí.

## 8. Alternativas descartadas

- **Prorratear en el motor Python.** Prohibido por AGENTS.md §1 y por el propio hueco: es la regla, no
  un cálculo de presentación.
- **Ampliar `TemporalImputation`.** Rompe un contrato auditado y su salida actual (condición y fecha)
  para colar un importe; además obliga a recongelar W1-01.
- **Repartir a partes iguales por número de plazos.** El precepto reparte «a medida que se hagan
  exigibles los cobros», no por plazos iguales: con cobros desiguales daría cifras distintas.
- **Tomar el reparto como hecho declarado por el contribuyente.** Sería aceptable como mal menor, pero
  deja sin comprobación la única magnitud que el precepto regula y no permite contrastar I1.
