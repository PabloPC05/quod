# Oracle ciego r2 — reparto por exigibilidad del precio aplazado (`ART-14-2-D`)

- **Rol:** Oracle ciego. Los casos se calculan **a mano** desde el texto legal fijado y desde el
  contrato congelado. No se ha leído —ni existe en este *worktree*—
  `src/lirpf/2026/deferred_price_allocation.catala_en.md`, ni `engine/`, ni `tests/engine/`, ni la rama
  del Coder. Ninguna cifra de este documento procede de una ejecución del módulo.
- **Contrato:** `docs/ADR/060-recongelado-art-14-2-d-exigibilidad-y-redondeo-acumulado.md`, **revisión
  r2.4**. Cuatro recongelados del Planner sobre la misma base: r2.1 cambió el ejercicio liquidado de
  `context period content Fiscal_types.TaxPeriod` a `input tax_year content integer`; r2.2 aclaró que
  `ElectionNotAccredited` se nombra únicamente si la operación es a plazo; r2.3 fijó que la ausencia de
  renta se nombra también cuando no hay plazo, que con la lista de plazos vacía no se comprueba la
  coherencia con `TemporalImputation` y el orden en que se nombran las tres exclusiones del §9 (§12);
  r2.4 limita las dos exclusiones del art. 14.2.d a las operaciones a plazo y publica la caja también en
  el estado del art. 14.1.c (§13). Ninguno de los cuatro toca el `catala-metadata`: el `sha256` del
  bloque es, en los cuatro,
  **`2baa96cf434a8a68d5d94f5769f6999b0353b630050871161f604e0849dfbb53`**, y lo he comprobado yo sobre el
  texto del ADR después de cada recongelado (§10).
- **Texto legal fijado:** `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`.
  - art. 14.1.c), **línea 548**: «Las ganancias y pérdidas patrimoniales se imputarán al período
    impositivo en que tenga lugar la alteración patrimonial.»
  - art. 14.2.d), párrafo primero, **línea 560**: «… el contribuyente podrá optar por imputar
    proporcionalmente las rentas obtenidas en tales operaciones, a medida que **se hagan exigibles** los
    cobros correspondientes. Se considerarán operaciones a plazos o con precio aplazado aquellas cuyo
    precio se perciba, total o parcialmente, mediante pagos sucesivos, siempre que el período
    transcurrido entre la entrega o la puesta a disposición y el vencimiento del último plazo sea
    superior al año.»
  - art. 14.2.d), párrafo segundo, **línea 562** (efectos cambiarios); párrafo tercero, **línea 564**
    (rentas vitalicias o temporales).
  - art. 14.3, **línea 622** (pérdida de residencia).
- **Ficheros de este Oracle:**
  - `src/lirpf/tests/test_deferred_price_allocation_oracle.catala_en.md` — **72 `#[test]`** sobre 44
    escenarios.
  - `docs/vertical/oracle_art14_2_d_cases_r2.json` — los mismos casos legibles por máquina, en céntimos.
  - este documento.
- **Estado:** casos **congelados y no ejecutables en esta rama**. El módulo
  `Deferred_price_allocation` no está registrado en el target `lirpf_2026` de `clerk.toml` mientras el
  Coder no lo cree, y `src/lirpf/tests/` se compila entero con ese target: cualquier `clerk typecheck`
  fallaría en el `> Using`, que es lo normal en el rol ciego. No se ha ejecutado `clerk`.

## 1. Lo que se congela (resumen operativo del r2.4)

1. **Año de la alteración:** `alteration_year = temporal_imputation_imputed_tax_year`; el *scope* no
   recibe un año aparte.
2. **Coherencia con `TemporalImputation`:** se recalcula `ultimo > Date.add_round_down(delivery_date, 1
   year)` y se exige que la bandera publicada coincida, y que `imputed_tax_year = year(delivery_date)`.
   Cualquier discrepancia es `TemporalImputationFactsIncoherent`.
3. **Precedencia de estados:** incoherencia → guardas del calendario (precio, lista vacía, importe
   negativo, suma, entrega, orden, caja negativa) → opción no acreditada → renta ausente → las tres
   exclusiones del §9 → desenlace.
   **Aclaración de r2.2:** la opción no acreditada **solo** se nombra si la operación es a plazo
   (`temporal_imputation_deferral_exceeds_one_year = true`). Si no lo es, el art. 14.2.d) no llega a
   aplicarse, no hay opción que ejercer y manda el art. 14.1.c **con independencia de la opción**
   (`E1b`, `E6b`).
   **Precisiones de r2.3:** (i) `IncomeNotDetermined` **no depende del plazo**, así que una operación de
   un solo pago con la renta ausente sigue publicando `IncomeNotDetermined` y no la regla general
   (`E21c`, `E21d`); (ii) con `instalments` vacía **no se comprueba** la coherencia con
   `TemporalImputation`, porque no hay máximo de vencimientos, y el estado es `NoInstalment` (`E15`);
   (iii) las tres exclusiones del §9 se nombran **en el orden en que se listan**.
4. **Sin reparto (art. 14.1.c):** renta entera al año de la alteración; los años posteriores acumulan la
   renta y no imputan; los anteriores no imputan nada.
5. **Supuestos excluidos (§9, precisión de r2.4):** efectos cambiarios y renta vitalicia o temporal
   **solo se nombran si la operación es a plazo**; la pérdida de residencia (art. 14.3) se nombra
   siempre.
6. **Reparto por exigibilidad (art. 14.2.d):** `cuota = exigible_hasta(fin y) / precio` en `decimal`,
   **un solo** producto `money × decimal` por año, e importe del año = diferencia exacta de acumulados.
   No hay residuo al último plazo ni prorrateo por número de plazos.
7. **Caja separada:** `collections` solo se publica si `cash_calendar` está acreditado, con el signo que
   resulte (positivo = impago, negativo = anticipo), y **nunca** mueve la renta. Desde r2.4 los dos
   campos de caja se publican en **los dos** estados que llevan importe, también en
   `IncomeImputedAtAlterationYear` (`E6c`).
8. **Ningún estado inventa importe:** `amounts = Absent` en los trece estados que no son
   `DeferredAllocationComputed` ni `IncomeImputedAtAlterationYear`.

## 2. Cómo se calcula cada cifra (y qué redondeo se usa)

Cuatro operaciones, todas verificables con papel:

1. `exigible_hasta(f)` = suma de `instalment_amount` de los plazos con `due_date <= f`.
2. `acumulado(fin y)` = `total_income × exigible_hasta(fin y) / total_price`, calculado como **una sola**
   multiplicación de `money` por un `decimal` y redondeado **una sola vez**, al céntimo y con la mitad
   alejándose de cero (`Fiscal_types` §4.2: `$0.05 / 2 = $0.03`, `-$1 / 8 = -$0.13`).
3. `income_imputable_to_period(y)` = `acumulado(fin y) − acumulado(fin (y−1))`, resta exacta de dos
   `money` ya redondeados.
4. `income_pending_after_period` = `total_income − income_imputable_through_period`, resta exacta.

Las cuotas exigibles de los casos son fracciones sencillas (1/2, 1/4, 2/4, 3/4, 4/10, 1/3, 1/7, 3/7) y
las que no son exactas se escriben abajo con la división a la vista. Los tres casos que caen justo en el
medio céntimo (`E9`, `E5b` y `E10`) usan cuotas exactamente representables (0,5; 0,25; 0,75), así que el
empate no depende de la precisión con que se represente el `decimal`.

## 3. Cobertura de las clases de frontera del ADR 060 §6

| clase | caso(s) | estado esperado |
| :--- | :--- | :--- |
| `E1` último plazo a un año exacto | `E1`, `E1b` (opción no acreditada) | `IncomeImputedAtAlterationYear` |
| `E2` un año y un día | `E2` | `DeferredAllocationComputed` |
| `E3` residuo de un céntimo | `E3` | `DeferredAllocationComputed` |
| `E4` renta cero | `E4` | `DeferredAllocationComputed` |
| `E5` pérdida | `E5`, `E5b` | `DeferredAllocationComputed` |
| `E6` contado | `E6`, `E6b` (opción no acreditada), `E6c` (caja acreditada) | `IncomeImputedAtAlterationYear` |
| `E7` año intermedio sin vencimiento | `E7` | `DeferredAllocationComputed` |
| `E8` suma distinta del precio | `E8` | `TotalPriceMismatch` |
| `E9` medio céntimo | `E9`, `E5b`, `E10` | `DeferredAllocationComputed` |
| `E10` renta 0,02 / precio 0,04 en cuatro plazos | `E10` | `DeferredAllocationComputed` |
| `E11` año de la alteración sin vencimiento | `E11a` (con opción), `E11b` (sin opción) | reparto / `IncomeImputedAtAlterationYear` |
| `E12` último vencimiento de importe cero | `E12` | `DeferredAllocationComputed` |
| `E13` opción no acreditada | `E13`, `E13b` (a plazo), `E1b`/`E6b` (no a plazo), `E13c` (a plazo con precio nulo) | `ElectionNotAccredited` solo a plazo; si no, art. 14.1.c; con precio nulo, `PriceNotPositive` |
| `E14` precio no positivo | `E14`, `G_Precio0_ListaVacia`, `E13c` | `PriceNotPositive` |
| `E15` lista de plazos vacía | `E15` | `NoInstalment` |
| `E16` importe de plazo negativo | `E16`, `G_Negativo_SumaDistinta` | `InstalmentAmountNegative` |
| `E17` vencimiento anterior a la entrega | `E17` | `DeliveryNotCoherent` |
| `E18` vencimientos desordenados | `E18` | `CalendarNotOrdered` |
| `E19` hechos de `TemporalImputation` incoherentes | `E19a`, `E19b`, `E19c` | `TemporalImputationFactsIncoherent` |
| `E20` caja distinta de la exigibilidad | `E20a`, `E20b`, `E20c` | `DeferredAllocationComputed` (I7) |
| `E21` renta ausente | `E21`, `E21b`, `E21c`/`E21d` (sin plazo) | `IncomeNotDetermined` |
| `E22` efectos cambiarios | `E22` (a plazo), `E22b` (sin plazo) | `BillsOfExchangeRuleNotModeled` / art. 14.1.c |
| `E23` renta vitalicia o temporal | `E23` (a plazo), `E23b` (sin plazo) | `LifeAnnuityConsiderationNotModeled` / art. 14.1.c |
| `E24` pérdida de residencia | `E24` (a plazo), `E24b` (sin plazo) | `ResidencyChangeNotModeled` en los dos |
| guarda de caja no listada como clase | `E25` | `CashCalendarAmountNegative` |

Los **quince** constructores de `DeferredAllocationStatus` quedan cubiertos: los trece estados sin
importe, los dos con importe, y además `CashCalendarAmountNegative`, que el ADR no enumera como clase de
frontera pero sí como guarda ejecutable.

## 4. Entradas de los casos

| caso | clase | renta / precio | plazos (vencimiento: importe) | estado esperado |
| :--- | :--- | ---: | :--- | :--- |
| `E1` | E1 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-06-30|: $50,000.00 | `IncomeImputedAtAlterationYear` |
| `E1b` | E1/E13 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-06-30|: $50,000.00 | `IncomeImputedAtAlterationYear` |
| `E6b` | E6/E13 | $30,000.00 / $100,000.00 | |2026-06-30|: $100,000.00 | `IncomeImputedAtAlterationYear` |
| `E2` | E2 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-07-01|: $50,000.00 | `DeferredAllocationComputed` |
| `E3` | E3 | $2,000.00 / $700.00 | |2026-03-31|: $100.00; |2027-03-31|: $200.00; |2028-03-31|: $400.00 | `DeferredAllocationComputed` |
| `E4` | E4 | $0.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `DeferredAllocationComputed` |
| `E5` | E5 | -$30,000.00 / $100,000.00 | |2026-09-30|: $40,000.00; |2027-09-30|: $60,000.00 | `DeferredAllocationComputed` |
| `E5b` | E5/E9 | -$10.01 / $200.00 | |2026-09-30|: $100.00; |2027-09-30|: $100.00 | `DeferredAllocationComputed` |
| `E6` | E6 | $30,000.00 / $100,000.00 | |2026-06-30|: $100,000.00 | `IncomeImputedAtAlterationYear` |
| `E7` | E7 | $30,000.00 / $100,000.00 | |2026-03-31|: $30,000.00; |2028-03-31|: $70,000.00 | `DeferredAllocationComputed` |
| `E8` | E8 | $30,000.00 / $100,000.00 | |2026-09-30|: $30,000.00; |2027-12-31|: $60,000.00 | `TotalPriceMismatch` |
| `E9` | E9 | $10.01 / $200.00 | |2026-03-31|: $100.00; |2027-03-31|: $100.00 | `DeferredAllocationComputed` |
| `E10` | E10 | $0.02 / $0.04 | |2026-03-31|: $0.01; |2027-03-31|: $0.01; |2028-03-31|: $0.01; |2029-03-31|: $0.01 | `DeferredAllocationComputed` |
| `E11a` | E11 | $30,000.00 / $100,000.00 | |2027-06-30|: $40,000.00; |2028-03-31|: $60,000.00 | `DeferredAllocationComputed` |
| `E11b` | E11 | $30,000.00 / $100,000.00 | |2027-06-30|: $40,000.00; |2028-03-31|: $60,000.00 | `IncomeImputedAtAlterationYear` |
| `E12` | E12 | $30,000.00 / $100,000.00 | |2026-03-31|: $40,000.00; |2027-01-15|: $60,000.00; |2028-03-31|: $0.00 | `DeferredAllocationComputed` |
| `E13` | E13 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `ElectionNotAccredited` |
| `E13b` | E13 | `Absent` / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `ElectionNotAccredited` |
| `E13c` | E13 | $30,000.00 / $0.00 | |2026-06-30|: $0.00; |2027-12-31|: $0.00 | `PriceNotPositive` |
| `E14` | E14 | $30,000.00 / $0.00 | |2026-06-30|: $0.00 | `PriceNotPositive` |
| `E15` | E15 | $30,000.00 / $100,000.00 | (vacía) | `NoInstalment` |
| `E16` | E16 | $30,000.00 / $100,000.00 | |2026-09-30|: $120,000.00; |2027-12-31|: -$20,000.00 | `InstalmentAmountNegative` |
| `E17` | E17 | $30,000.00 / $100,000.00 | |2026-05-31|: $50,000.00; |2027-07-01|: $50,000.00 | `DeliveryNotCoherent` |
| `E18` | E18 | $30,000.00 / $100,000.00 | |2027-07-01|: $50,000.00; |2026-07-01|: $50,000.00 | `CalendarNotOrdered` |
| `E19a` | E19 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `TemporalImputationFactsIncoherent` |
| `E19b` | E19 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `TemporalImputationFactsIncoherent` |
| `E19c` | E19 | $30,000.00 / $0.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `TemporalImputationFactsIncoherent` |
| `G_Precio0_ListaVacia` | Guarda (orden) | $30,000.00 / $0.00 | (vacía) | `PriceNotPositive` |
| `G_Negativo_SumaDistinta` | Guarda (orden) | $30,000.00 / $100,000.00 | |2026-09-30|: $50,000.00; |2027-12-31|: -$10,000.00 | `InstalmentAmountNegative` |
| `E21` | E21 | `Absent` / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `IncomeNotDetermined` |
| `E21b` | E21 | `Absent` / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `IncomeNotDetermined` |
| `E21c` | E21 | `Absent` / $100,000.00 | |2026-06-30|: $100,000.00 | `IncomeNotDetermined` |
| `E21d` | E21/E13 | `Absent` / $100,000.00 | |2026-06-30|: $100,000.00 | `IncomeNotDetermined` |
| `E22` | E22 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `BillsOfExchangeRuleNotModeled` |
| `E23` | E23 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `LifeAnnuityConsiderationNotModeled` |
| `E24` | E24 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-12-31|: $50,000.00 | `ResidencyChangeNotModeled` |
| `E22b` | E22 | $30,000.00 / $100,000.00 | |2026-06-30|: $100,000.00 | `IncomeImputedAtAlterationYear` |
| `E23b` | E23 | $30,000.00 / $100,000.00 | |2026-06-30|: $100,000.00 | `IncomeImputedAtAlterationYear` |
| `E24b` | E24 | $30,000.00 / $100,000.00 | |2026-06-30|: $100,000.00 | `ResidencyChangeNotModeled` |
| `E6c` | E6/I7 | $30,000.00 / $100,000.00 | |2026-06-30|: $100,000.00 | `IncomeImputedAtAlterationYear` |
| `E20a` | E20/I7 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-07-01|: $50,000.00 | `DeferredAllocationComputed` |
| `E20b` | E20/I7 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-07-01|: $50,000.00 | `DeferredAllocationComputed` |
| `E20c` | E20/I7 | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-07-01|: $50,000.00 | `DeferredAllocationComputed` |
| `E25` | Guarda (caja) | $30,000.00 / $100,000.00 | |2026-06-30|: $50,000.00; |2027-07-01|: $50,000.00 | `CashCalendarAmountNegative` |

## 5. Importes esperados, año por año

| caso | ejercicio | `income_imputable_to_period` | `income_imputable_through_period` | `income_pending_after_period` | caja publicada |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `E1` | 2025 | $0.00 | $0.00 | $30,000.00 | `Absent` |
| `E1` | 2026 | $30,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E1` | 2027 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E1b` | 2026 | $30,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E1b` | 2027 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E6b` | 2026 | $30,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E6b` | 2027 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E2` | 2026 | $15,000.00 | $15,000.00 | $15,000.00 | `Absent` |
| `E2` | 2027 | $15,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E3` | 2026 | $285.71 | $285.71 | $1,714.29 | `Absent` |
| `E3` | 2027 | $571.43 | $857.14 | $1,142.86 | `Absent` |
| `E3` | 2028 | $1,142.86 | $2,000.00 | $0.00 | `Absent` |
| `E4` | 2026 | $0.00 | $0.00 | $0.00 | `Absent` |
| `E4` | 2027 | $0.00 | $0.00 | $0.00 | `Absent` |
| `E5` | 2026 | -$12,000.00 | -$12,000.00 | -$18,000.00 | `Absent` |
| `E5` | 2027 | -$18,000.00 | -$30,000.00 | $0.00 | `Absent` |
| `E5b` | 2026 | -$5.01 | -$5.01 | -$5.00 | `Absent` |
| `E5b` | 2027 | -$5.00 | -$10.01 | $0.00 | `Absent` |
| `E6` | 2026 | $30,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E6` | 2027 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E7` | 2026 | $9,000.00 | $9,000.00 | $21,000.00 | `Absent` |
| `E7` | 2027 | $0.00 | $9,000.00 | $21,000.00 | `Absent` |
| `E7` | 2028 | $21,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E9` | 2026 | $5.01 | $5.01 | $5.00 | `Absent` |
| `E9` | 2027 | $5.00 | $10.01 | $0.00 | `Absent` |
| `E10` | 2026 | $0.01 | $0.01 | $0.01 | `Absent` |
| `E10` | 2027 | $0.00 | $0.01 | $0.01 | `Absent` |
| `E10` | 2028 | $0.01 | $0.02 | $0.00 | `Absent` |
| `E10` | 2029 | $0.00 | $0.02 | $0.00 | `Absent` |
| `E11a` | 2026 | $0.00 | $0.00 | $30,000.00 | `Absent` |
| `E11a` | 2027 | $12,000.00 | $12,000.00 | $18,000.00 | `Absent` |
| `E11a` | 2028 | $18,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E11b` | 2026 | $30,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E11b` | 2027 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E12` | 2026 | $12,000.00 | $12,000.00 | $18,000.00 | `Absent` |
| `E12` | 2027 | $18,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E12` | 2028 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E22b` | 2026 | $30,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E22b` | 2027 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E23b` | 2026 | $30,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E23b` | 2027 | $0.00 | $30,000.00 | $0.00 | `Absent` |
| `E6c` | 2026 | $30,000.00 | $30,000.00 | $0.00 | cobrado $40,000.00, diferencia $60,000.00 |
| `E6c` | 2027 | $0.00 | $30,000.00 | $0.00 | cobrado $0.00, diferencia $60,000.00 |
| `E20a` | 2026 | $15,000.00 | $15,000.00 | $15,000.00 | `Absent` |
| `E20a` | 2027 | $15,000.00 | $30,000.00 | $0.00 | `Absent` |
| `E20b` | 2026 | $15,000.00 | $15,000.00 | $15,000.00 | cobrado $20,000.00, diferencia $30,000.00 |
| `E20b` | 2027 | $15,000.00 | $30,000.00 | $0.00 | cobrado $0.00, diferencia $80,000.00 |
| `E20c` | 2026 | $15,000.00 | $15,000.00 | $15,000.00 | cobrado $80,000.00, diferencia -$30,000.00 |
| `E20c` | 2027 | $15,000.00 | $30,000.00 | $0.00 | cobrado $0.00, diferencia $20,000.00 |

## 6. Aritmética a mano, caso por caso

Cada bloque repite la entrada, la condición de plazo recalculada y la cuenta del céntimo.

#### `E1` — Último plazo exactamente a un año de la entrega

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Entrega |2026-06-30| + 1 año = |2027-06-30|; |2027-06-30| > |2027-06-30| es falso → no es operación a plazo, aunque el contribuyente haya ejercido la opción. Renta entera al año de la alteración: $30,000.00.

#### `E1b` — Año exacto con la opción no acreditada: la opción no se consulta

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionNotAccredited`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Recálculo de la condición: |2027-06-30| > |2027-06-30| es falso → no es operación a plazo, así que `ElectionNotAccredited` no se nombra y la renta entera va a 2026: $30,000.00, con 2027 a $0.00 (I2).

#### `E6b` — Contado con la opción no acreditada: la opción no se consulta

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionNotAccredited`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Un único vencimiento igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 a $0.00.

#### `E2` — Último plazo a un año y un día

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- |2027-07-01| > |2027-06-30| → condición verdadera.
- 2026: exigible 50.000 de 100.000 = 1/2; 30.000 × 0,5 = $15,000.00 (exacto).
- 2027: exigible 100.000 → 30.000 × 1 = $30,000.00; importe del año = 30.000 − 15.000 = $15,000.00.
- I1: 15.000 + 15.000 = 30.000.

#### `E3` — Residuo de un céntimo entre tres años

Entrada: renta $2,000.00, precio $700.00, entrega |2026-01-15|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 2026: 2.000 × 100/700 = 200.000/700 = 285,714285… → $285.71
- 2027: 2.000 × 300/700 = 600.000/700 = 857,142857… → $857.14; importe = 857,14 − 285,71 = $571.43
- 2028: 2.000 × 700/700 = $2,000.00; importe = 2.000,00 − 857,14 = $1,142.86
- I1: 285,71 + 571,43 + 1.142,86 = $2,000.00. I5: |285,71 − 285,714285…| = 0,004285… ≤ 0,01.

#### `E4` — Renta total de cero con reparto aplicable

Entrada: renta $0.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Cualquier producto 0,00 × cuota = $0.00; importes del año 0,00 − 0,00 = $0.00 y pendiente 0,00 − 0,00 = $0.00 en los dos años. I1: 0 + 0 = 0.

#### `E5` — Renta total negativa (pérdida)

Entrada: renta -$30,000.00, precio $100,000.00, entrega |2026-02-10|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 2026: −30.000 × 40.000/100.000 = −30.000 × 0,4 = −$12,000.00
- 2027: −30.000 × 1 = −$30,000.00; importe = −30.000 − (−12.000) = −$18,000.00
- I3: |−12.000| y |−18.000| ≤ |−30.000|, signo negativo en los dos años. I1: −12.000 + (−18.000) = −30.000.

#### `E5b` — Pérdida con medio céntimo exacto: redondeo alejándose de cero

Entrada: renta -$10.01, precio $200.00, entrega |2026-02-10|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 2026: −10,01 × 0,5 = −5,005 → −$5.01
- 2027: −10,01 × 1 = −$10,011 → −$10.01; importe = −10,01 − (−5,01) = −$5.00
- I1: −5,01 + (−5,00) = −10,01. I3: |−5,01| ≤ |−10,01|.

#### `E6` — Un solo plazo: contado

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Último (y único) vencimiento |2026-06-30| = entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 no imputa nada.

#### `E7` — Año intermedio sin ningún vencimiento

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-01-20|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 2026: 30.000 × 3/10 = $9,000.00
- 2027: exigible igual que a cierre de 2026 → acumulado $9,000.00; importe = 9.000 − 9.000 = $0.00 (I4)
- 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 9.000 = $21,000.00
- I1: 9.000 + 0 + 21.000 = 30.000.

#### `E8` — Los plazos no suman el precio

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Σ plazos = $90,000.00 ≠ $100,000.00 de precio pactado → TotalPriceMismatch, sin importes.

#### `E9` — Medio céntimo exacto al alza

Entrada: renta $10.01, precio $200.00, entrega |2026-01-15|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 2026: 10,01 × 0,5 = 5,005 → $5.01
- 2027: 10,01 × 1 = $10.01; importe = 10,01 − 5,01 = $5.00
- I1: 5,01 + 5,00 = 10,01.

#### `E10` — Renta 0,02 con cuatro plazos iguales de precio 0,01

Entrada: renta $0.02, precio $0.04, entrega |2026-01-15|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Cuotas 1/4, 2/4, 3/4, 4/4.
- 2026: 0,02 × 0,25 = 0,005 → $0.01
- 2027: 0,02 × 0,50 = $0.01; importe = 0,01 − 0,01 = $0.00
- 2028: 0,02 × 0,75 = 0,015 → $0.02; importe = 0,02 − 0,01 = $0.01
- 2029: 0,02 × 1 = $0.02; importe = 0,02 − 0,02 = $0.00
- I1: 0,01 + 0 + 0,01 + 0 = 0,02. I3: máximo 0,01 ≤ 0,02 y ningún negativo. I6: pendientes 0,01; 0,01; 0,00; 0,00.

#### `E11a` — Año de la alteración sin vencimiento, con opción ejercida

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 2026: exigible 0 → 30.000 × 0 = $0.00
- 2027: 30.000 × 4/10 = $12,000.00; importe = 12.000 − 0 = $12,000.00
- 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
- I1: 0 + 12.000 + 18.000 = 30.000 (el año de la alteración entra aunque no tenga vencimiento).

#### `E11b` — Año de la alteración sin vencimiento, sin opción

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionNotExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 2026: $30,000.00 (el año de la alteración, aunque no venza ningún plazo); pendiente $0.00
- 2027: $0.00; acumulado $30,000.00 y pendiente $0.00

#### `E12` — Último vencimiento de importe cero

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-01-20|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Entrega |2026-01-20| + 1 año = |2027-01-20|. El último vencimiento con importe es |2027-01-15|, que NO supera esa fecha; el que la supera es el plazo de importe cero de |2028-03-31|: por eso la operación es a plazo (ADR 060 §5.5), no por el importe de ese plazo sino por su vencimiento.
- 2026: exigible 40.000 de 100.000 = 0,4; 30.000 × 0,4 = $12,000.00
- 2027: exigible 100.000 → 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
- 2028: exigible igual que a cierre de 2027 → acumulado $30,000.00; importe = 30.000 − 30.000 = $0.00 (I4)
- I1: 12.000 + 18.000 + 0 = 30.000. I6: pendientes 18.000; 0; 0.

#### `E13` — Opción no acreditada

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionNotAccredited`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética: el estado no publica cifra.

#### `E13b` — Opción no acreditada con la renta ausente: manda la opción

Entrada: renta `Absent`, precio $100,000.00, entrega |2026-06-30|, opción `ElectionNotAccredited`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `E13c` — Opción no acreditada con precio nulo: mandan las guardas

Entrada: renta $30,000.00, precio $0.00, entrega |2026-06-30|, opción `ElectionNotAccredited`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética: el estado no publica cifra.

#### `E14` — Precio no positivo

Entrada: renta $30,000.00, precio $0.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Precio $0.00 ≤ $0.00 → PriceNotPositive.

#### `E15` — Lista de plazos vacía

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Sin plazos: no hay reparto posible → NoInstalment.

#### `E16` — Importe de plazo negativo

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- 120.000 + (−20.000) = 100.000 = precio, pero −$20,000.00 < $0.00 → InstalmentAmountNegative.

#### `E17` — Vencimiento anterior a la entrega

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- |2026-05-31| < |2026-06-30| → DeliveryNotCoherent.

#### `E18` — Vencimientos desordenados

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- |2027-07-01| seguido de |2026-07-01| → CalendarNotOrdered (el máximo no cambia, así que la condición de plazo cuadra).

#### `E19a` — Condición de TemporalImputation incoherente

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Recálculo: |2027-12-31| > |2027-06-30| = true ≠ false publicado → TemporalImputationFactsIncoherent.

#### `E19b` — Año de la alteración incoherente

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2025, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Date.get_year |2026-06-30| = 2026 ≠ 2025 publicado → TemporalImputationFactsIncoherent.

#### `E19c` — Incoherencia con TemporalImputation junto a un precio nulo: manda la incoherencia

Entrada: renta $30,000.00, precio $0.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `G_Precio0_ListaVacia` — Precio nulo con lista vacía: manda el precio

Entrada: renta $30,000.00, precio $0.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `G_Negativo_SumaDistinta` — Importe negativo y suma distinta: manda el importe negativo

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Σ = $40,000.00 ≠ $100,000.00, pero el importe negativo se nombra primero.

#### `E21` — Renta ausente

Entrada: renta `Absent`, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `E21b` — Renta ausente con efectos cambiarios: manda la renta

Entrada: renta `Absent`, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `E21c` — Renta ausente en una operación que no es a plazo

Entrada: renta `Absent`, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Sin aritmética: el estado no publica cifra.

#### `E21d` — Renta ausente y opción no acreditada en una operación que no es a plazo

Entrada: renta `Absent`, precio $100,000.00, entrega |2026-06-30|, opción `ElectionNotAccredited`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Sin aritmética: el estado no publica cifra.

#### `E22` — Efectos cambiarios transmitidos antes del vencimiento

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `E23` — Contraprestación en renta vitalicia o temporal

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `E24` — Pérdida de residencia antes de imputar todo

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Sin aritmética.

#### `E22b` — Efectos cambiarios en una operación que no es a plazo

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Único vencimiento igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 a $0.00 (I2).

#### `E23b` — Renta vitalicia en una operación que no es a plazo

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Un solo plazo igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 a $0.00.

#### `E24b` — Pérdida de residencia en una operación que no es a plazo

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarNotAccredited`.

- Sin aritmética: el estado no publica cifra.

#### `E6c` — Contado con el calendario de caja acreditado y un impago

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = false, caja `CashCalendarAccredited`.

- Renta: 2026 $30,000.00 y 2027 $0.00 (I2). Caja: en 2026 se cobran $40,000.00 y lo exigible a |2026-12-31| es el precio entero ($100,000.00), así que la diferencia es +$60,000.00 (impago); en 2027 no hay cobros y la diferencia sigue en +$60,000.00.

#### `E20a` — Caja no acreditada: no se publica ningún cero

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarNotAccredited`.

- Reparto idéntico a E2: 2026 $15,000.00 / acumulado $15,000.00 / pendiente $15,000.00; caja Absent.

#### `E20b` — Impago: exigible vencido y no cobrado

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarAccredited`.

- Renta de 2026 idéntica a E2 ($15,000.00). Caja del período $20,000.00; diferencia = exigible a |2026-12-31| ($50,000.00) − caja hasta |2026-12-31| ($20,000.00) = +$30,000.00 (impago, no se acota a cero).

#### `E20c` — Anticipo: caja por delante del vencimiento

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarAccredited`.

- Renta de 2026 idéntica a E2 ($15,000.00). Caja del período $80,000.00; diferencia = $50,000.00 − $80,000.00 = −$30,000.00 (anticipo).

#### `E25` — Importe cobrado negativo

Entrada: renta $30,000.00, precio $100,000.00, entrega |2026-06-30|, opción `ElectionExercised`, `temporal_imputation_imputed_tax_year` = 2026, `temporal_imputation_deferral_exceeds_one_year` = true, caja `CashCalendarAccredited`.

- Caja acreditada con −$10,000.00 < $0.00 → CashCalendarAmountNegative.

## 7. Invariantes: dónde se afirma cada una

| invariante | dónde se afirma | comentario |
| :--- | :--- | :--- |
| **I1** conservación | último año de cada serie: `income_imputable_through_period` = renta total y `income_pending_after_period` = `$0.00` | por telescopaje, `Σ income_imputable_to_period` sobre los años de la serie = acumulado del último año. La suma explícita de cada serie está en la tabla del §5 y en el JSON (`sum_income_imputable_cents`). |
| **I2** solo el año de la alteración | `E1` (2025 y 2027 a cero), `E1b`, `E6`, `E6b`, `E11b` | el año de la alteración vale la renta exacta y los demás cero. |
| **I3** signo y tope | `E5`, `E5b`, `E10` | pérdida repartida con signo negativo y `|importe del año| <= |renta|`; en `E10` el máximo anual es `$0.01` con renta `$0.02`. |
| **I4** año sin vencimiento o con vencimiento de `$0.00` | `E7` (2027), `E12` (2028) | `$0.00` exacto, no «lo que falte». |
| **I5** error de un céntimo por año | `E3`, `E9`, `E10` | las cuotas no exactas (1/7, 3/7, 1/4, 3/4) se redondean una sola vez por año. |
| **I6** pendiente monótono y cierre en el último año | todas las series | pendientes decrecientes en valor absoluto y `$0.00` en el último año (y en los posteriores, `E1`/`E11b` 2027). |
| **I7** la caja no mueve la renta | `E20a` (sin caja), `E20b` (impago), `E20c` (anticipo), `E6c` (caja en el estado del art. 14.1.c) | las tres entradas son idénticas salvo `collections`/`cash_calendar` y publican **los mismos** tres importes de renta. |
| **I8** `amounts` presente/ausente | los 13 estados sin importe afirman `amounts = Absent`; los dos con importe afirman la estructura completa | ningún estado intermedio. |

## 8. Correspondencia con los 13 escenarios del r1 (valores **recalculados**)

Los trece casos de `docs/vertical/oracle_art14_2_d_cases_r1.json` se conservan como historial. Ninguno se
ha copiado: los de abajo están recalculados con la semántica r2 a partir de los mismos hechos, y las
fechas que el r1 no fijaba (porque la condición de plazo era una entrada libre) se eligen aquí
coherentes con el calendario. Importes en céntimos.

| r1 | qué era | entrada del r1 | esperado del r1 | **recalculado en r2** | qué cambia |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `O1` | reparto básico | 139.000 / 200.000; plazos 100.000 y 100.000 | 6.950.000 / 6.950.000 | `E2`: **6.950.000 / 6.950.000** (mismos importes, con `|2027-12-31|`) | nada en las cifras; ahora hay estado publicado y la condición se contrasta con las fechas |
| `O2` | tres plazos | 139.000 / 200.000; 30.000 / 70.000 / 100.000 | 2.085.000 / 4.865.000 / 6.950.000 | **2.085.000 / 4.865.000 / 6.950.000** (`E3` usa otra entrada) | nada: las tres cuotas son exactas y ambas técnicas coinciden |
| `O3` | `E3` residuo | 10,00 / 3,00; 1,00 y 2,00 | 333 / 667 | **333 / 667** | con dos años, «residuo al último» y «diferencia de acumulados» son la misma cifra; sólo se separan con tres o más años (`E10`) |
| `O4` | opción no ejercida | como `O1` con `election = false` | 13.900.000 / 0 | `E11b`: **13.900.000 en 2026**, 0 en 2027 | el booleano pasa a enumeración de tres constructores; «no consta» (`E13`) es un estado propio que el r1 no tenía |
| `O5` | `E1` un año exacto | como `O1`, `deferral = false` | 13.900.000 | `E1`: **30.000,00 en 2026**, 0 en 2025 y 2027 (cifras propias) | la condición ya no es una entrada libre: hay que dar la fecha exacta `|2027-06-30|`; con los vencimientos a 31-12 del r1, publicar `false` habría sido `TemporalImputationFactsIncoherent` |
| `O6` | `E2` un año y un día | como `O1` con `|2027-07-01|` | 6.950.000 / 6.950.000 | `E2`: **15.000,00 / 15.000,00** (entrada propia) | nada conceptual: confirma la frontera estricta |
| `O7` | `E4` renta cero | 0 / 200.000 | 0 / 0 | `E4`: **0,00 / 0,00** con estado `DeferredAllocationComputed` | el r1 publicaba un booleano `allocation_applies`; el r2 publica estado y estructura de importes |
| `O8` | `E5` pérdida | −139.000 / 200.000 | −6.950.000 / −6.950.000 | `E5` y `E5b`: pérdida repartida con signo (**−12.000,00 / −18.000,00** y **−5,01 / −5,00**) | se añade el medio céntimo negativo, que el r1 no probaba |
| `O9` | `E7` «cobro cero intermedio» | 139.000 / 200.000; 50.000 / 0 / 150.000 | 3.475.000 / 0 / 10.425.000 | `E7`: **9.000,00 / 0,00 / 21.000,00**; `E12`: **12.000,00 / 18.000,00 / 0,00** | el r1 hablaba de *cobro* cero; el r2 distingue **vencimiento** de importe cero (`E12`, que además decide la condición de plazo) de **año sin vencimiento** (`E7`) y de **caja** (`E20`) |
| `O10` | `E6` contado | un plazo de 200.000 | 13.900.000 | `E6`: **30.000,00 en 2026**, 0 en 2027 | nada: un solo plazo no supera el año |
| `O11` | `E8` precondición | plazos 190.000 ≠ 200.000 | rechazo | `E8`: `TotalPriceMismatch` con `amounts = Absent` | el r1 no tenía sitio para el estado; el r2 lo nombra y añade `E14`–`E19` con el mismo mecanismo |
| `O12` | `E3` un céntimo | 1,00 / 3,00 | 33 / 67 | **33 / 67** | nada |
| `O13` | `E9` medio céntimo | 3,01 / 2,00 | 151 / 150 | `E9` (**5,01 / 5,00**) y `E5b` (−5,01 / −5,00) | mismo fenómeno y misma dirección del redondeo; cambian las cifras para no reutilizar el esperado del r1 |

**Conclusión de la comparación:** el recongelado r2 **no invalida ninguna de las trece cifras del r1**;
cambia la interfaz (año, opción, renta opcional), añade estados y guardas, y sustituye la técnica de
reparto. La única diferencia numérica posible entre «residuo al último plazo» y «diferencia de
acumulados» aparece con tres o más años cuyas cuotas no son exactas, y ese caso (`E10`, renta 0,02 y
precio 0,04 en cuatro plazos) **no existía en el r1**: allí habría dado −0,01 en el último año. Los trece
esperados se reproducen porque ninguna de sus cuotas intermedias se redondea al alza contra la siguiente.

## 9. Dudas, ambigüedades y hallazgos

1. **(Resuelta en r2.3 → §12.) «Siempre» el art. 14.1.c en operaciones que no son a plazo (r2.2), frente a las guardas previas.**
   La aclaración de r2.2 dice que, si la operación no es a plazo, el estado es «siempre»
   `IncomeImputedAtAlterationYear` con independencia de la opción. Leído al pie de la letra chocaría con
   los pasos 1 a 4 del §3.3, que van antes del desenlace: con `instalments` incoherentes, precio no
   positivo o `total_income` ausente no hay renta que publicar, y el §4 calcula los importes desde
   `total_income`. Mi lectura —y la que aplican mis casos— es que «siempre» acota **la precedencia de la
   guarda 3**, no las anteriores: una operación que no es a plazo y además tiene la renta ausente sigue
   publicando `IncomeNotDetermined`, porque el paso 4 del §3.3 precede al desenlace. **No he escrito
   ningún caso con esa combinación**, precisamente porque el contrato no la resuelve; si el Coder decide
   que la aclaración de r2.2 desplaza también al paso 4, el ADR necesita una frase que lo diga.
   En lo sustantivo estoy de acuerdo con la aclaración: el art. 14.2.d) solo se aplica a operaciones a
   plazos, y sin operación a plazo no hay nada que optar ni que acreditar.
2. **(Resuelta en r2.3 → §12.) Lista de plazos vacía contra la comprobación de coherencia (afecta a `E15`).** El ADR §3.2 manda
   recalcular `ultimo > entrega + 1 año`, pero con `instalments` vacía no existe `ultimo = max(Y*)`. El
   texto no dice si la comprobación se omite cuando no hay plazos (y se publica `NoInstalment`, guarda
   explícita del §3.3.2) o si la falta de `ultimo` se resuelve antes como incoherencia con
   `TemporalImputation` (§3.3.1). He fijado el caso con `temporal_imputation_deferral_exceeds_one_year =
   false` y `imputed_tax_year = year(entrega)` —los únicos valores que un llamador puede publicar cuando
   no hay último plazo— y espero `NoInstalment`. **Si el Coder publica
   `TemporalImputationFactsIncoherent`, el contrato necesita una frase que ordene ese cruce**; el caso no
   se ha retocado para taparlo.
3. **(Resuelta en r2.3 → §12.) Orden interno de las tres exclusiones del §9.** El §3.3 las mete en un mismo paso 5
   (`BillsOfExchangeRuleNotModeled`, `LifeAnnuityConsiderationNotModeled`, `ResidencyChangeNotModeled`)
   sin decir cuál se nombra si coinciden dos. Mis casos (`E22`, `E23`, `E24`) activan **una sola** cada
   uno, así que no dependen de ese orden; queda como hueco del contrato, no como error de los casos.
4. **Años anteriores al de la alteración en el estado de art. 14.1.c).** El §4 fija `through = renta` si
   `tax_year >= alteration_year` y `to_period = renta` sólo en el año exacto, así que un ejercicio anterior
   da `to_period = 0` y `pendiente = renta` (`E1`, ejercicio 2025). Es coherente, pero conviene notar que
   el *scope* acepta liquidar un año en el que la operación todavía no existía; el contrato no lo prohíbe.
5. **`cash_gap_through_period` no se cierra al terminar la serie.** Como es «exigible hasta el cierre
   menos caja hasta el cierre» y no una diferencia acumulada de signo único, en `E20b` el año 2027 publica
   `+$80,000.00` (impago) aunque todo el precio esté ya vencido, y en `E20c` el anticipo de 2026 se
   convierte en `+$20,000.00` en 2027. Es lo que dice la fórmula del §3.6 («con el signo que resulte») y
   por eso lo dejo afirmado en los dos años; si el Coder lo acota o lo acumula, el caso falla y el
   hallazgo es suyo, no mío.
6. **I1 no se puede escribir como suma dentro de un `#[test]`.** El *scope* liquida un ejercicio por
   invocación y Catala no permite operar sobre el contenido de un `optional`. Por eso I1 se afirma en su
   forma equivalente: en el último año de cada serie, `income_imputable_through_period` = renta total y
   `income_pending_after_period` = `$0.00`; la suma de los importes anuales afirmados es ese acumulado.
   La suma explícita, año por año, está en el §5 y en `sum_income_imputable_cents` del JSON. No es una
   desviación del contrato, es la forma ejecutable de la misma igualdad.
7. **`> Using Fiscal_types` retirado.** Tras el recongelado r2.1 el *scope* ya no recibe
   `Fiscal_types.TaxPeriod`, así que el fichero de tests no usaba ese módulo: la cabecera se queda solo
   con `> Using Deferred_price_allocation` para no dejar un `> Using` decorativo. La cita del redondeo
   (`Fiscal_types` §4.2) sigue en el texto como referencia documental, no como dependencia.
8. **Línea del art. 14.1.c): la correcta es la 548.** El encargo inicial la situaba en la 554; comprobado
   con `grep -n` sobre `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`, el 14.1.c) está en la **548** y
   la 554 es el art. 14.2.b) (autoliquidación complementaria por percepción posterior), que este
   contrato no modela. Todas las citas de este documento y del fichero de tests usan la 548.
9. **Precisión del `decimal` en cuotas periódicas.** `E3` usa 1/7 y 3/7: si la implementación truncase la
   cuota antes de multiplicar, el producto podría separarse un céntimo del esperado sólo si el valor
   cayera a menos de 10⁻¹⁵ de la frontera del medio céntimo. Mis cifras quedan lejos de esa frontera, y
   los empates (`E9`, `E5b`, `E10`) usan cuotas exactas (0,5; 0,25; 0,75), así que el redondeo esperado no
   depende de la representación interna.

## 10. Verificación de la huella y de la sintaxis

- **Huella del contrato.** Extraído el bloque `catala-metadata` del ADR 060 con Python y calculado su
  `sha256` con `\n` final por línea y sin las vallas:
  `2baa96cf434a8a68d5d94f5769f6999b0353b630050871161f604e0849dfbb53`. Coincide con la que declaran las
  revisiones r2.1, r2.2, r2.3 y r2.4; la de r2.0 (`2db3d889…`) corresponde al bloque con
  `context period`. Los recongelados r2.2, r2.3 y r2.4 no cambian el bloque ni, por tanto, la huella.
- **Estructura del fichero de tests.** Comprobado con un script propio sobre el fichero generado: 72
  `#[test]`, 72 declaraciones y 72 cuerpos de `scope` con el mismo nombre (sin duplicados), cada cuerpo
  con las **13** entradas definidas y exactamente **2** aserciones (estado y `amounts`), llaves
  equilibradas y todo `money` con dos decimales. El JSON se ha validado con `json.load`.
- **Lo que no se ha podido ejecutar:** `clerk typecheck` y `clerk test` (el módulo no existe en esta
  rama y `src/lirpf/tests/` se compila con el target `lirpf_2026`). No hay por tanto números de tests
  pasados: este Oracle entrega casos congelados, no una ejecución. La sintaxis sigue el estilo de los
  tests ya presentes en `src/lis/tests/` y `src/lirpf/tests/` (literal de estructura `Módulo.Tipo { -- campo: valor }`,
  lista `[a; b]`, `Present content …`, `Absent`, `assertion` sobre el camino `result.outcome.amounts`) y
  el único punto sin precedente en el repositorio era el `context`, que el recongelado r2.1 ha eliminado.

## 11. Lo que este Oracle no hace

- No decide si la operación es a plazo: `E1`/`E2`/`E6` entran como hechos y se contrastan, no se
  recalculan como regla propia.
- No calcula la renta total: es de `Capital_gains_rules` (art. 37.1.b) o del *scope* de la renta de que
  se trate; aquí es un dato y su ausencia entra como `Absent` (`E21`), nunca como cero.
- No modela el art. 14.2.b) (autoliquidación complementaria) ni el 14.4 (fallecimiento).
- No calcula la cuota de ningún año: la normativa de 2027 y posteriores no está fijada como escala
  auditada en `sources/` para este contrato.
- No acredita nada ante la AEAT ni cierra cobertura: todos los datos son sintéticos.

## 12. Historial y regla r2.3

El contrato se ha recongelado tres veces sobre la misma base y **sin tocar el `catala-metadata`**: r2.1
(`tax_year` como entrada en lugar de `context period`), r2.2 (la opción no acreditada solo se nombra si
la operación es a plazo) y r2.3, que cierra las tres ambigüedades que este Oracle había reportado:

1. **`IncomeNotDetermined` no depende del plazo.** Sin renta no hay ni reparto ni imputación en la
   alteración que publicar, así que el estado es `IncomeNotDetermined` también cuando la operación no es
   a plazo y la opción no se consulta: el paso 4 del §3.3 se aplica en ese caso. Casos: `E21c` (un solo
   pago, renta ausente) y `E21d` (un solo pago, renta ausente y opción no acreditada, donde actúan a la
   vez la regla de r2.2 y esta).
2. **Con `instalments` vacía no se comprueba la coherencia con `TemporalImputation`**: esa comprobación
   necesita el máximo de los vencimientos y no existe. El estado es `NoInstalment`, que es un error de
   hechos del llamador. Caso: `E15`, que ya lo esperaba así.
3. **Las tres exclusiones del §9 se nombran en el orden en que se listan**: efectos cambiarios, renta
   vitalicia o temporal y pérdida de residencia. Los casos `E22`, `E23` y `E24` activan una sola cada
   uno, así que no dependen del orden, pero queda fijado para cuando coincidan dos.

**Aviso sobre `E10`.** El caso de renta `$0.02` con precio `$0.04` en cuatro plazos iguales de `$0.01`
(`E10`, años 2026 a 2029, importes `$0.01 / $0.00 / $0.01 / $0.00`) es **exactamente el que el contrato
r1 habría publicado como `-$0.01` en el último año**: con reparto por plazo y residuo al último año, los
tres primeros ejercicios redondean `0,005` al alza a `0,01` y el cierre resta `0,02 − 0,03 = −0,01`, con
una renta negativa que la ley no autoriza y con I3 e I6 rotas. El r1 no tenía ningún caso con tres o más
años de cuotas no exactas, por eso sus trece esperados no lo detectaron; `E10` es la prueba de que la
técnica de acumulados del r2 no es un cambio cosmético.

## 13. Historial y regla r2.4

Cuarto recongelado, otra vez **sin tocar el `catala-metadata`** (la huella sigue siendo
`2baa96cf…`). Dos cambios, los dos con caso propio:

1. **Las exclusiones del art. 14.2.d solo se nombran si la operación es a plazo.** Los párrafos segundo
   (efectos cambiarios) y tercero (rentas vitalicias o temporales) pertenecen al art. 14.2.d: sin plazo
   superior al año ese apartado no llega a aplicarse y no hay tratamiento especial que excluir, así que
   manda el art. 14.1.c. `ResidencyChangeNotModeled` (art. 14.3) sigue siendo **incondicional**.
   - Casos ya existentes: `E22` y `E23` son operaciones **a plazo** (`|2027-12-31|` supera el año desde
     `|2026-06-30|`), así que conservan su estado; revisados y sin cambios de esperado.
   - Casos nuevos: `E22b` (un solo pago con efectos cambiarios) y `E23b` (un solo pago con
     contraprestación en renta vitalicia) publican `IncomeImputedAtAlterationYear` con la renta entera en
     el año de la alteración: `$30,000.00` en 2026 y `$0.00` en 2027, por el art. 14.1.c y no por el
     14.2.d.
   - Caso nuevo `E24b`: un solo pago con pérdida de residencia sigue nombrando
     `ResidencyChangeNotModeled`, que es la comprobación de que el art. 14.3 no se ha plegado a la
     condición de plazo.
2. **La caja se publica en los dos estados con importe**, no solo en el reparto. `E6c` lo fija: un solo
   pago de `$100,000.00` con entrega `|2026-06-30|`, renta `$30,000.00`, calendario acreditado y un cobro
   de `$40,000.00` el `|2026-12-20|`. El estado es `IncomeImputedAtAlterationYear` (2026:
   `$30,000.00`, 2027: `$0.00`) y la caja se publica igual: `cash_collected_in_period = $40,000.00` en
   2026 y `$0.00` en 2027, con `cash_gap_through_period = $100,000.00 − $40,000.00 = +$60,000.00`
   (impago) en los dos años.

Observación para el consumidor, no duda de contrato: en el estado del art. 14.1.c la diferencia de caja
se sigue midiendo contra `exigible_hasta`, que en una operación de contado es el precio entero ya vencido
en la entrega; por eso `E6c` mantiene el `+$60,000.00` en 2027 aunque no haya ningún cobro ese año. Es la
misma fórmula del §3.6 aplicada a otro estado, y acotarla o acumularla la rompería.
