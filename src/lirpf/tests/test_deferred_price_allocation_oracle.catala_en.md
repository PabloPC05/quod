> Using Deferred_price_allocation

# Tests (Oracle ciego) — reparto por exigibilidad del precio aplazado (LIRPF art. 14.2.d)

Oracle ciego del *scope* `DeferredPriceIncomeAllocation` del módulo
`Deferred_price_allocation`, contra el contrato **congelado r2.4** de
`docs/ADR/060-recongelado-art-14-2-d-exigibilidad-y-redondeo-acumulado.md` (bloque
`catala-metadata` con `sha256`
`2baa96cf434a8a68d5d94f5769f6999b0353b630050871161f604e0849dfbb53`, comprobado con `sha256sum`
sobre el texto del ADR después de cada recongelado). Las revisiones posteriores no tocan el bloque: r2.1
cambió el ejercicio liquidado (`context period` → `input tax_year`), r2.2 aclaró que
`ElectionNotAccredited` solo se nombra si la operación es a plazo y r2.3 fijó que la ausencia de renta se
nombra también cuando no hay plazo, que con la lista de plazos vacía no se comprueba la coherencia con
`TemporalImputation` y el orden en que se nombran las tres exclusiones del §9; r2.4 limita las dos
exclusiones del art. 14.2.d a las operaciones a plazo y publica la caja también en el estado del art.
14.1.c. Este fichero no usa `Fiscal_types`: el *scope* recibe `tax_year` como `integer` y no un
`TaxPeriod`.

Cada valor esperado de este fichero está deducido **a mano** del texto legal fijado y del contrato, con
la aritmética escrita al lado del caso; **no** procede de ninguna ejecución del módulo ni de la lectura
del código del Coder ni de sus tests (`AGENTS.md` §2 y §5.2). Ningún esperado se ha ajustado a una
implementación: si un caso falla, se escala con su bloque y su causa, no se retoca.

Texto fijado, `sources/lirpf_35_2006/2026/BOE-A-2006-20764.md`:

- art. 14.2.d), párrafo primero — **línea 560**:
  «En el caso de operaciones a plazos o con precio aplazado, el contribuyente podrá optar por imputar
  proporcionalmente las rentas obtenidas en tales operaciones, a medida que **se hagan exigibles** los
  cobros correspondientes. Se considerarán operaciones a plazos o con precio aplazado aquellas cuyo
  precio se perciba, total o parcialmente, mediante pagos sucesivos, siempre que el período transcurrido
  entre la entrega o la puesta a disposición y el vencimiento del último plazo sea superior al año.»
- art. 14.2.d), párrafo segundo — **línea 562**: efectos cambiarios transmitidos en firme antes del
  vencimiento (supuesto excluido y nombrado, §9.1 del ADR).
- art. 14.2.d), párrafo tercero — **línea 564**: rentas vitalicias o temporales (supuesto excluido y
  nombrado, §9.2 del ADR).
- art. 14.1.c) — **línea 548**: la regla general que se aplica cuando no hay reparto.
- art. 14.3 — **línea 622**: pérdida de residencia (supuesto excluido y nombrado, §9.3 del ADR).

Las cuatro operaciones con las que se calculan todos los importes (ADR 060 §3):

1. `exigible_hasta(f)` = suma de `instalment_amount` de los plazos con `due_date <= f`.
2. `acumulado(fin(y))` = `total_income × exigible_hasta(fin(y)) / total_price`, en una sola conversión a
   `money` y con el redondeo de `Fiscal_types` §4.2 (al céntimo, la mitad alejándose de cero).
3. `income_imputable_to_period` = `acumulado(fin(y)) − acumulado(fin(y−1))`, resta exacta de dos
   `money` ya redondeados.
4. `income_pending_after_period` = `total_income − income_imputable_through_period`, resta exacta.

Ningún caso reparte a partes iguales por número de plazos ni da residuo al último año: el último año
cierra por diferencia de acumulados.

## 0. Nota sobre la forma de las aserciones

- Cada `#[test]` liquida **un** ejercicio: el *scope* recibe `tax_year` como entrada y devuelve el
  importe de ese año, así que una serie de reparto se fija con un test por año.
- En los casos de reparto, el último año de la serie afirma `income_imputable_through_period` igual a la
  renta total y `income_pending_after_period` igual a `$0.00`. Por telescopaje eso es exactamente **I1**
  (`Σ income_imputable_to_period` sobre los años con vencimiento más el año de la alteración =
  `total_income`): la suma de los importes anuales afirmados es el acumulado del último año.
- Todo importe se afirma dentro de `DeferredAllocationAmounts`, campo a campo, o como `Absent` cuando el
  estado no publica cifra (**I8**). No se usa ningún `$0.00` de relleno para representar una ausencia.

## 1. Casos

```catala
# ============================================================================================
# E1 · Último plazo exactamente a un año de la entrega — ejercicio 2025
# ============================================================================================
# Último vencimiento |2027-06-30| = entrega + 1 año exacto: la comparación del art. 14.2.d) es
# estricta (`>`), así que la condición es falsa y manda el art. 14.1.c).
#
# Entrega |2026-06-30| + 1 año = |2027-06-30|; |2027-06-30| > |2027-06-30| es falso → no es
# operación a plazo, aunque el contribuyente haya ejercido la opción. Renta entera al año de la
# alteración: $30,000.00.
#[test]
declaration scope Test_ART142D_E1_S2025:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E1_S2025:
  definition result.tax_year equals 2025
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.00
    -- income_pending_after_period: $30,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E1 · Último plazo exactamente a un año de la entrega — ejercicio 2026
# ============================================================================================
# Último vencimiento |2027-06-30| = entrega + 1 año exacto: la comparación del art. 14.2.d) es
# estricta (`>`), así que la condición es falsa y manda el art. 14.1.c).
#
# Entrega |2026-06-30| + 1 año = |2027-06-30|; |2027-06-30| > |2027-06-30| es falso → no es
# operación a plazo, aunque el contribuyente haya ejercido la opción. Renta entera al año de la
# alteración: $30,000.00.
#[test]
declaration scope Test_ART142D_E1_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E1_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E1 · Último plazo exactamente a un año de la entrega — ejercicio 2027
# ============================================================================================
# Último vencimiento |2027-06-30| = entrega + 1 año exacto: la comparación del art. 14.2.d) es
# estricta (`>`), así que la condición es falsa y manda el art. 14.1.c).
#
# Entrega |2026-06-30| + 1 año = |2027-06-30|; |2027-06-30| > |2027-06-30| es falso → no es
# operación a plazo, aunque el contribuyente haya ejercido la opción. Renta entera al año de la
# alteración: $30,000.00.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E1_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E1_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E1b · Año exacto con la opción no acreditada: la opción no se consulta — ejercicio 2026
# ============================================================================================
# Si la operación no es a plazo, el art. 14.2.d) no llega a aplicarse y no hay opción que ejercer:
# manda el art. 14.1.c con independencia de la opción (ADR 060 §3.3.3 y §3.4).
#
# Recálculo de la condición: |2027-06-30| > |2027-06-30| es falso → no es operación a plazo, así
# que `ElectionNotAccredited` no se nombra y la renta entera va a 2026: $30,000.00, con 2027 a
# $0.00 (I2).
#[test]
declaration scope Test_ART142D_E1b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E1b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E1b · Año exacto con la opción no acreditada: la opción no se consulta — ejercicio 2027
# ============================================================================================
# Si la operación no es a plazo, el art. 14.2.d) no llega a aplicarse y no hay opción que ejercer:
# manda el art. 14.1.c con independencia de la opción (ADR 060 §3.3.3 y §3.4).
#
# Recálculo de la condición: |2027-06-30| > |2027-06-30| es falso → no es operación a plazo, así
# que `ElectionNotAccredited` no se nombra y la renta entera va a 2026: $30,000.00, con 2027 a
# $0.00 (I2).
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E1b_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E1b_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E6b · Contado con la opción no acreditada: la opción no se consulta — ejercicio 2026
# ============================================================================================
# Un solo pago: tampoco aquí se consulta la opción, y la falta de acreditación no bloquea la regla
# general (ADR 060 §3.4).
#
# Un único vencimiento igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027
# a $0.00.
#[test]
declaration scope Test_ART142D_E6b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E6b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E6b · Contado con la opción no acreditada: la opción no se consulta — ejercicio 2027
# ============================================================================================
# Un solo pago: tampoco aquí se consulta la opción, y la falta de acreditación no bloquea la regla
# general (ADR 060 §3.4).
#
# Un único vencimiento igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027
# a $0.00.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E6b_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E6b_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E2 · Último plazo a un año y un día — ejercicio 2026
# ============================================================================================
# Un día más que E1: la condición se abre y el reparto se mide por vencimientos.
#
# |2027-07-01| > |2027-06-30| → condición verdadera.
# 2026: exigible 50.000 de 100.000 = 1/2; 30.000 × 0,5 = $15,000.00 (exacto).
# 2027: exigible 100.000 → 30.000 × 1 = $30,000.00; importe del año = 30.000 − 15.000 =
# $15,000.00.
# I1: 15.000 + 15.000 = 30.000.
#[test]
declaration scope Test_ART142D_E2_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E2_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $15,000.00
    -- income_pending_after_period: $15,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E2 · Último plazo a un año y un día — ejercicio 2027
# ============================================================================================
# Un día más que E1: la condición se abre y el reparto se mide por vencimientos.
#
# |2027-07-01| > |2027-06-30| → condición verdadera.
# 2026: exigible 50.000 de 100.000 = 1/2; 30.000 × 0,5 = $15,000.00 (exacto).
# 2027: exigible 100.000 → 30.000 × 1 = $30,000.00; importe del año = 30.000 − 15.000 =
# $15,000.00.
# I1: 15.000 + 15.000 = 30.000.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E2_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E2_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E3 · Residuo de un céntimo entre tres años — ejercicio 2026
# ============================================================================================
# Precio 700,00 y renta 2.000,00: las cuotas 1/7 y 3/7 no son exactas y el último año cierra por
# diferencia de acumulados, no por reparto propio.
#
# 2026: 2.000 × 100/700 = 200.000/700 = 285,714285… → $285.71
# 2027: 2.000 × 300/700 = 600.000/700 = 857,142857… → $857.14; importe = 857,14 − 285,71 = $571.43
# 2028: 2.000 × 700/700 = $2,000.00; importe = 2.000,00 − 857,14 = $1,142.86
# I1: 285,71 + 571,43 + 1.142,86 = $2,000.00. I5: |285,71 − 285,714285…| = 0,004285… ≤ 0,01.
#[test]
declaration scope Test_ART142D_E3_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E3_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $2,000.00
  definition result.total_price equals $700.00
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $100.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $200.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $400.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $285.71
    -- income_imputable_through_period: $285.71
    -- income_pending_after_period: $1,714.29
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E3 · Residuo de un céntimo entre tres años — ejercicio 2027
# ============================================================================================
# Precio 700,00 y renta 2.000,00: las cuotas 1/7 y 3/7 no son exactas y el último año cierra por
# diferencia de acumulados, no por reparto propio.
#
# 2026: 2.000 × 100/700 = 200.000/700 = 285,714285… → $285.71
# 2027: 2.000 × 300/700 = 600.000/700 = 857,142857… → $857.14; importe = 857,14 − 285,71 = $571.43
# 2028: 2.000 × 700/700 = $2,000.00; importe = 2.000,00 − 857,14 = $1,142.86
# I1: 285,71 + 571,43 + 1.142,86 = $2,000.00. I5: |285,71 − 285,714285…| = 0,004285… ≤ 0,01.
#[test]
declaration scope Test_ART142D_E3_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E3_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $2,000.00
  definition result.total_price equals $700.00
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $100.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $200.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $400.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $571.43
    -- income_imputable_through_period: $857.14
    -- income_pending_after_period: $1,142.86
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E3 · Residuo de un céntimo entre tres años — ejercicio 2028
# ============================================================================================
# Precio 700,00 y renta 2.000,00: las cuotas 1/7 y 3/7 no son exactas y el último año cierra por
# diferencia de acumulados, no por reparto propio.
#
# 2026: 2.000 × 100/700 = 200.000/700 = 285,714285… → $285.71
# 2027: 2.000 × 300/700 = 600.000/700 = 857,142857… → $857.14; importe = 857,14 − 285,71 = $571.43
# 2028: 2.000 × 700/700 = $2,000.00; importe = 2.000,00 − 857,14 = $1,142.86
# I1: 285,71 + 571,43 + 1.142,86 = $2,000.00. I5: |285,71 − 285,714285…| = 0,004285… ≤ 0,01.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $2,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E3_S2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E3_S2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $2,000.00
  definition result.total_price equals $700.00
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $100.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $200.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $400.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,142.86
    -- income_imputable_through_period: $2,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E4 · Renta total de cero con reparto aplicable — ejercicio 2026
# ============================================================================================
# Renta de cero: el estado es de reparto (la operación es a plazo y hay opción) y todos los
# importes son cero exactos; no es un estado sin importe.
#
# Cualquier producto 0,00 × cuota = $0.00; importes del año 0,00 − 0,00 = $0.00 y pendiente 0,00 −
# 0,00 = $0.00 en los dos años. I1: 0 + 0 = 0.
#[test]
declaration scope Test_ART142D_E4_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E4_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $0.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E4 · Renta total de cero con reparto aplicable — ejercicio 2027
# ============================================================================================
# Renta de cero: el estado es de reparto (la operación es a plazo y hay opción) y todos los
# importes son cero exactos; no es un estado sin importe.
#
# Cualquier producto 0,00 × cuota = $0.00; importes del año 0,00 − 0,00 = $0.00 y pendiente 0,00 −
# 0,00 = $0.00 en los dos años. I1: 0 + 0 = 0.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $0.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E4_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E4_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $0.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E5 · Renta total negativa (pérdida) — ejercicio 2026
# ============================================================================================
# Pérdida: el reparto conserva el signo (I3) y el pendiente también es negativo.
#
# 2026: −30.000 × 40.000/100.000 = −30.000 × 0,4 = −$12,000.00
# 2027: −30.000 × 1 = −$30,000.00; importe = −30.000 − (−12.000) = −$18,000.00
# I3: |−12.000| y |−18.000| ≤ |−30.000|, signo negativo en los dos años. I1: −12.000 + (−18.000) =
# −30.000.
#[test]
declaration scope Test_ART142D_E5_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E5_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content -$30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-02-10|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-09-30|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-09-30|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$12,000.00
    -- income_imputable_through_period: -$12,000.00
    -- income_pending_after_period: -$18,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E5 · Renta total negativa (pérdida) — ejercicio 2027
# ============================================================================================
# Pérdida: el reparto conserva el signo (I3) y el pendiente también es negativo.
#
# 2026: −30.000 × 40.000/100.000 = −30.000 × 0,4 = −$12,000.00
# 2027: −30.000 × 1 = −$30,000.00; importe = −30.000 − (−12.000) = −$18,000.00
# I3: |−12.000| y |−18.000| ≤ |−30.000|, signo negativo en los dos años. I1: −12.000 + (−18.000) =
# −30.000.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale -$30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E5_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E5_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content -$30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-02-10|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-09-30|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-09-30|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$18,000.00
    -- income_imputable_through_period: -$30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E5b · Pérdida con medio céntimo exacto: redondeo alejándose de cero — ejercicio 2026
# ============================================================================================
# Medio céntimo con signo negativo: −10,01 × 1/2 = −5,005 → −$5.01 (alejándose de cero, no −5,00).
#
# 2026: −10,01 × 0,5 = −5,005 → −$5.01
# 2027: −10,01 × 1 = −$10,011 → −$10.01; importe = −10,01 − (−5,01) = −$5.00
# I1: −5,01 + (−5,00) = −10,01. I3: |−5,01| ≤ |−10,01|.
#[test]
declaration scope Test_ART142D_E5b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E5b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content -$10.01
  definition result.total_price equals $200.00
  definition result.delivery_date equals |2026-02-10|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-09-30|
      -- instalment_amount: $100.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-09-30|
      -- instalment_amount: $100.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$5.01
    -- income_imputable_through_period: -$5.01
    -- income_pending_after_period: -$5.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E5b · Pérdida con medio céntimo exacto: redondeo alejándose de cero — ejercicio 2027
# ============================================================================================
# Medio céntimo con signo negativo: −10,01 × 1/2 = −5,005 → −$5.01 (alejándose de cero, no −5,00).
#
# 2026: −10,01 × 0,5 = −5,005 → −$5.01
# 2027: −10,01 × 1 = −$10,011 → −$10.01; importe = −10,01 − (−5,01) = −$5.00
# I1: −5,01 + (−5,00) = −10,01. I3: |−5,01| ≤ |−10,01|.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale -$10.01, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E5b_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E5b_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content -$10.01
  definition result.total_price equals $200.00
  definition result.delivery_date equals |2026-02-10|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-09-30|
      -- instalment_amount: $100.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-09-30|
      -- instalment_amount: $100.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$5.00
    -- income_imputable_through_period: -$10.01
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E6 · Un solo plazo: contado — ejercicio 2026
# ============================================================================================
# Un único pago en la fecha de entrega: no hay «pagos sucesivos» ni período superior al año.
#
# Último (y único) vencimiento |2026-06-30| = entrega → condición falsa. Renta entera a 2026:
# $30,000.00; 2027 no imputa nada.
#[test]
declaration scope Test_ART142D_E6_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E6_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E6 · Un solo plazo: contado — ejercicio 2027
# ============================================================================================
# Un único pago en la fecha de entrega: no hay «pagos sucesivos» ni período superior al año.
#
# Último (y único) vencimiento |2026-06-30| = entrega → condición falsa. Renta entera a 2026:
# $30,000.00; 2027 no imputa nada.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E6_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E6_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E7 · Año intermedio sin ningún vencimiento — ejercicio 2026
# ============================================================================================
# Hueco en 2027: sin vencimiento, el exigible no cambia y el importe del año es cero exacto (I4).
#
# 2026: 30.000 × 3/10 = $9,000.00
# 2027: exigible igual que a cierre de 2026 → acumulado $9,000.00; importe = 9.000 − 9.000 = $0.00
# (I4)
# 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 9.000 = $21,000.00
# I1: 9.000 + 0 + 21.000 = 30.000.
#[test]
declaration scope Test_ART142D_E7_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E7_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-01-20|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $30,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $70,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $9,000.00
    -- income_imputable_through_period: $9,000.00
    -- income_pending_after_period: $21,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E7 · Año intermedio sin ningún vencimiento — ejercicio 2027
# ============================================================================================
# Hueco en 2027: sin vencimiento, el exigible no cambia y el importe del año es cero exacto (I4).
#
# 2026: 30.000 × 3/10 = $9,000.00
# 2027: exigible igual que a cierre de 2026 → acumulado $9,000.00; importe = 9.000 − 9.000 = $0.00
# (I4)
# 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 9.000 = $21,000.00
# I1: 9.000 + 0 + 21.000 = 30.000.
#[test]
declaration scope Test_ART142D_E7_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E7_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-01-20|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $30,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $70,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $9,000.00
    -- income_pending_after_period: $21,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E7 · Año intermedio sin ningún vencimiento — ejercicio 2028
# ============================================================================================
# Hueco en 2027: sin vencimiento, el exigible no cambia y el importe del año es cero exacto (I4).
#
# 2026: 30.000 × 3/10 = $9,000.00
# 2027: exigible igual que a cierre de 2026 → acumulado $9,000.00; importe = 9.000 − 9.000 = $0.00
# (I4)
# 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 9.000 = $21,000.00
# I1: 9.000 + 0 + 21.000 = 30.000.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E7_S2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E7_S2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-01-20|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $30,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $70,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $21,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E8 · Los plazos no suman el precio — ejercicio 2026
# ============================================================================================
# 30.000 + 60.000 = 90.000 ≠ 100.000: se rechaza; no se ajusta el precio ni se reparte lo que hay.
#
# Σ plazos = $90,000.00 ≠ $100,000.00 de precio pactado → TotalPriceMismatch, sin importes.
#[test]
declaration scope Test_ART142D_E8_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E8_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-09-30|
      -- instalment_amount: $30,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.TotalPriceMismatch
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E9 · Medio céntimo exacto al alza — ejercicio 2026
# ============================================================================================
# 10,01 × 1/2 = 5,005: el céntimo de la mitad se va al alza (Fiscal_types §4.2) y el último año
# cierra exacto.
#
# 2026: 10,01 × 0,5 = 5,005 → $5.01
# 2027: 10,01 × 1 = $10.01; importe = 10,01 − 5,01 = $5.00
# I1: 5,01 + 5,00 = 10,01.
#[test]
declaration scope Test_ART142D_E9_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E9_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $10.01
  definition result.total_price equals $200.00
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $100.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $100.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $5.01
    -- income_imputable_through_period: $5.01
    -- income_pending_after_period: $5.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E9 · Medio céntimo exacto al alza — ejercicio 2027
# ============================================================================================
# 10,01 × 1/2 = 5,005: el céntimo de la mitad se va al alza (Fiscal_types §4.2) y el último año
# cierra exacto.
#
# 2026: 10,01 × 0,5 = 5,005 → $5.01
# 2027: 10,01 × 1 = $10.01; importe = 10,01 − 5,01 = $5.00
# I1: 5,01 + 5,00 = 10,01.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $10.01, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E9_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E9_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $10.01
  definition result.total_price equals $200.00
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $100.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $100.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $5.00
    -- income_imputable_through_period: $10.01
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E10 · Renta 0,02 con cuatro plazos iguales de precio 0,01 — ejercicio 2026
# ============================================================================================
# El contraejemplo que bloqueó el r1: ningún año es negativo y el último no absorbe ningún
# residuo.
#
# Cuotas 1/4, 2/4, 3/4, 4/4.
# 2026: 0,02 × 0,25 = 0,005 → $0.01
# 2027: 0,02 × 0,50 = $0.01; importe = 0,01 − 0,01 = $0.00
# 2028: 0,02 × 0,75 = 0,015 → $0.02; importe = 0,02 − 0,01 = $0.01
# 2029: 0,02 × 1 = $0.02; importe = 0,02 − 0,02 = $0.00
# I1: 0,01 + 0 + 0,01 + 0 = 0,02. I3: máximo 0,01 ≤ 0,02 y ningún negativo. I6: pendientes 0,01;
# 0,01; 0,00; 0,00.
#[test]
declaration scope Test_ART142D_E10_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E10_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2029-03-31|
      -- instalment_amount: $0.01
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.01
    -- income_imputable_through_period: $0.01
    -- income_pending_after_period: $0.01
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E10 · Renta 0,02 con cuatro plazos iguales de precio 0,01 — ejercicio 2027
# ============================================================================================
# El contraejemplo que bloqueó el r1: ningún año es negativo y el último no absorbe ningún
# residuo.
#
# Cuotas 1/4, 2/4, 3/4, 4/4.
# 2026: 0,02 × 0,25 = 0,005 → $0.01
# 2027: 0,02 × 0,50 = $0.01; importe = 0,01 − 0,01 = $0.00
# 2028: 0,02 × 0,75 = 0,015 → $0.02; importe = 0,02 − 0,01 = $0.01
# 2029: 0,02 × 1 = $0.02; importe = 0,02 − 0,02 = $0.00
# I1: 0,01 + 0 + 0,01 + 0 = 0,02. I3: máximo 0,01 ≤ 0,02 y ningún negativo. I6: pendientes 0,01;
# 0,01; 0,00; 0,00.
#[test]
declaration scope Test_ART142D_E10_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E10_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2029-03-31|
      -- instalment_amount: $0.01
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.01
    -- income_pending_after_period: $0.01
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E10 · Renta 0,02 con cuatro plazos iguales de precio 0,01 — ejercicio 2028
# ============================================================================================
# El contraejemplo que bloqueó el r1: ningún año es negativo y el último no absorbe ningún
# residuo.
#
# Cuotas 1/4, 2/4, 3/4, 4/4.
# 2026: 0,02 × 0,25 = 0,005 → $0.01
# 2027: 0,02 × 0,50 = $0.01; importe = 0,01 − 0,01 = $0.00
# 2028: 0,02 × 0,75 = 0,015 → $0.02; importe = 0,02 − 0,01 = $0.01
# 2029: 0,02 × 1 = $0.02; importe = 0,02 − 0,02 = $0.00
# I1: 0,01 + 0 + 0,01 + 0 = 0,02. I3: máximo 0,01 ≤ 0,02 y ningún negativo. I6: pendientes 0,01;
# 0,01; 0,00; 0,00.
#[test]
declaration scope Test_ART142D_E10_S2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E10_S2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2029-03-31|
      -- instalment_amount: $0.01
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.01
    -- income_imputable_through_period: $0.02
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E10 · Renta 0,02 con cuatro plazos iguales de precio 0,01 — ejercicio 2029
# ============================================================================================
# El contraejemplo que bloqueó el r1: ningún año es negativo y el último no absorbe ningún
# residuo.
#
# Cuotas 1/4, 2/4, 3/4, 4/4.
# 2026: 0,02 × 0,25 = 0,005 → $0.01
# 2027: 0,02 × 0,50 = $0.01; importe = 0,01 − 0,01 = $0.00
# 2028: 0,02 × 0,75 = 0,015 → $0.02; importe = 0,02 − 0,01 = $0.01
# 2029: 0,02 × 1 = $0.02; importe = 0,02 − 0,02 = $0.00
# I1: 0,01 + 0 + 0,01 + 0 = 0,02. I3: máximo 0,01 ≤ 0,02 y ningún negativo. I6: pendientes 0,01;
# 0,01; 0,00; 0,00.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $0.02, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E10_S2029:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E10_S2029:
  definition result.tax_year equals 2029
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-01-15|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $0.01
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2029-03-31|
      -- instalment_amount: $0.01
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.02
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E11a · Año de la alteración sin vencimiento, con opción ejercida — ejercicio 2026
# ============================================================================================
# La entrega (2026) no tiene ningún vencimiento: con opción, ese año imputa cero y sigue entrando
# en la serie.
#
# 2026: exigible 0 → 30.000 × 0 = $0.00
# 2027: 30.000 × 4/10 = $12,000.00; importe = 12.000 − 0 = $12,000.00
# 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
# I1: 0 + 12.000 + 18.000 = 30.000 (el año de la alteración entra aunque no tenga vencimiento).
#[test]
declaration scope Test_ART142D_E11a_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E11a_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.00
    -- income_pending_after_period: $30,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E11a · Año de la alteración sin vencimiento, con opción ejercida — ejercicio 2027
# ============================================================================================
# La entrega (2026) no tiene ningún vencimiento: con opción, ese año imputa cero y sigue entrando
# en la serie.
#
# 2026: exigible 0 → 30.000 × 0 = $0.00
# 2027: 30.000 × 4/10 = $12,000.00; importe = 12.000 − 0 = $12,000.00
# 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
# I1: 0 + 12.000 + 18.000 = 30.000 (el año de la alteración entra aunque no tenga vencimiento).
#[test]
declaration scope Test_ART142D_E11a_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E11a_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $12,000.00
    -- income_imputable_through_period: $12,000.00
    -- income_pending_after_period: $18,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E11a · Año de la alteración sin vencimiento, con opción ejercida — ejercicio 2028
# ============================================================================================
# La entrega (2026) no tiene ningún vencimiento: con opción, ese año imputa cero y sigue entrando
# en la serie.
#
# 2026: exigible 0 → 30.000 × 0 = $0.00
# 2027: 30.000 × 4/10 = $12,000.00; importe = 12.000 − 0 = $12,000.00
# 2028: 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
# I1: 0 + 12.000 + 18.000 = 30.000 (el año de la alteración entra aunque no tenga vencimiento).
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E11a_S2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E11a_S2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $18,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E11b · Año de la alteración sin vencimiento, sin opción — ejercicio 2026
# ============================================================================================
# Misma operación sin la opción: manda el art. 14.1.c y la renta entera cae en 2026, el año que no
# tiene ningún vencimiento.
#
# 2026: $30,000.00 (el año de la alteración, aunque no venza ningún plazo); pendiente $0.00
# 2027: $0.00; acumulado $30,000.00 y pendiente $0.00
#[test]
declaration scope Test_ART142D_E11b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E11b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E11b · Año de la alteración sin vencimiento, sin opción — ejercicio 2027
# ============================================================================================
# Misma operación sin la opción: manda el art. 14.1.c y la renta entera cae en 2026, el año que no
# tiene ningún vencimiento.
#
# 2026: $30,000.00 (el año de la alteración, aunque no venza ningún plazo); pendiente $0.00
# 2027: $0.00; acumulado $30,000.00 y pendiente $0.00
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E11b_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E11b_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-06-30|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $60,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E12 · Último vencimiento de importe cero — ejercicio 2026
# ============================================================================================
# El último vencimiento tiene importe cero y es el único que supera el año de la entrega: cuenta
# para la condición de plazo (es el «vencimiento del último plazo») pero no aporta cuota exigible,
# así que su año imputa cero exacto (I4).
#
# Entrega |2026-01-20| + 1 año = |2027-01-20|. El último vencimiento con importe es |2027-01-15|,
# que NO supera esa fecha; el que la supera es el plazo de importe cero de |2028-03-31|: por eso
# la operación es a plazo (ADR 060 §5.5), no por el importe de ese plazo sino por su vencimiento.
# 2026: exigible 40.000 de 100.000 = 0,4; 30.000 × 0,4 = $12,000.00
# 2027: exigible 100.000 → 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
# 2028: exigible igual que a cierre de 2027 → acumulado $30,000.00; importe = 30.000 − 30.000 =
# $0.00 (I4)
# I1: 12.000 + 18.000 + 0 = 30.000. I6: pendientes 18.000; 0; 0.
#[test]
declaration scope Test_ART142D_E12_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E12_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-01-20|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-01-15|
      -- instalment_amount: $60,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $0.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $12,000.00
    -- income_imputable_through_period: $12,000.00
    -- income_pending_after_period: $18,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E12 · Último vencimiento de importe cero — ejercicio 2027
# ============================================================================================
# El último vencimiento tiene importe cero y es el único que supera el año de la entrega: cuenta
# para la condición de plazo (es el «vencimiento del último plazo») pero no aporta cuota exigible,
# así que su año imputa cero exacto (I4).
#
# Entrega |2026-01-20| + 1 año = |2027-01-20|. El último vencimiento con importe es |2027-01-15|,
# que NO supera esa fecha; el que la supera es el plazo de importe cero de |2028-03-31|: por eso
# la operación es a plazo (ADR 060 §5.5), no por el importe de ese plazo sino por su vencimiento.
# 2026: exigible 40.000 de 100.000 = 0,4; 30.000 × 0,4 = $12,000.00
# 2027: exigible 100.000 → 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
# 2028: exigible igual que a cierre de 2027 → acumulado $30,000.00; importe = 30.000 − 30.000 =
# $0.00 (I4)
# I1: 12.000 + 18.000 + 0 = 30.000. I6: pendientes 18.000; 0; 0.
#[test]
declaration scope Test_ART142D_E12_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E12_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-01-20|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-01-15|
      -- instalment_amount: $60,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $0.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $18,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E12 · Último vencimiento de importe cero — ejercicio 2028
# ============================================================================================
# El último vencimiento tiene importe cero y es el único que supera el año de la entrega: cuenta
# para la condición de plazo (es el «vencimiento del último plazo») pero no aporta cuota exigible,
# así que su año imputa cero exacto (I4).
#
# Entrega |2026-01-20| + 1 año = |2027-01-20|. El último vencimiento con importe es |2027-01-15|,
# que NO supera esa fecha; el que la supera es el plazo de importe cero de |2028-03-31|: por eso
# la operación es a plazo (ADR 060 §5.5), no por el importe de ese plazo sino por su vencimiento.
# 2026: exigible 40.000 de 100.000 = 0,4; 30.000 × 0,4 = $12,000.00
# 2027: exigible 100.000 → 30.000 × 1 = $30,000.00; importe = 30.000 − 12.000 = $18,000.00
# 2028: exigible igual que a cierre de 2027 → acumulado $30,000.00; importe = 30.000 − 30.000 =
# $0.00 (I4)
# I1: 12.000 + 18.000 + 0 = 30.000. I6: pendientes 18.000; 0; 0.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E12_S2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E12_S2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-01-20|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-03-31|
      -- instalment_amount: $40,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-01-15|
      -- instalment_amount: $60,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2028-03-31|
      -- instalment_amount: $0.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E13 · Opción no acreditada — ejercicio 2026
# ============================================================================================
# No consta si optó: no se lee como «no optó», se nombra el estado y no se publica importe.
#
# Sin aritmética: el estado no publica cifra.
#[test]
declaration scope Test_ART142D_E13_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E13_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.ElectionNotAccredited
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E13b · Opción no acreditada con la renta ausente: manda la opción — ejercicio 2026
# ============================================================================================
# Un hecho acreditado (la opción) se nombra antes que un importe que aún no existe (ADR 060 §3.3).
#[test]
declaration scope Test_ART142D_E13b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E13b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Absent
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.ElectionNotAccredited
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E13c · Opción no acreditada con precio nulo: mandan las guardas — ejercicio 2026
# ============================================================================================
# Un calendario imposible se nombra antes que la falta de opción (ADR 060 §3.3.2 antes del
# §3.3.3). La operación sí es a plazo (|2027-12-31| supera el año), así que las dos guardas están
# vivas y la que se nombra es la del precio.
#
# Sin aritmética: el estado no publica cifra.
#[test]
declaration scope Test_ART142D_E13c_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E13c_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $0.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $0.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $0.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.PriceNotPositive
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E14 · Precio no positivo — ejercicio 2026
# ============================================================================================
# Precio $0.00: no hay divisor y el reparto sería una división por cero.
#
# Precio $0.00 ≤ $0.00 → PriceNotPositive.
#[test]
declaration scope Test_ART142D_E14_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E14_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $0.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $0.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.PriceNotPositive
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E15 · Lista de plazos vacía — ejercicio 2026
# ============================================================================================
# Sin ningún plazo no hay operación a plazo y la lista vacía tiene su propio estado. La coherencia
# con TemporalImputation no se comprueba aquí: necesita el máximo de los vencimientos y no existe
# (ADR 060 §3.3, precisión de r2.3).
#
# Sin plazos: no hay reparto posible → NoInstalment.
#[test]
declaration scope Test_ART142D_E15_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E15_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals []
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.NoInstalment
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E16 · Importe de plazo negativo — ejercicio 2026
# ============================================================================================
# La suma cuadra (120.000 − 20.000 = 100.000) pero un plazo con importe negativo no es un cobro.
#
# 120.000 + (−20.000) = 100.000 = precio, pero −$20,000.00 < $0.00 → InstalmentAmountNegative.
#[test]
declaration scope Test_ART142D_E16_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E16_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-09-30|
      -- instalment_amount: $120,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: -$20,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.InstalmentAmountNegative
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E17 · Vencimiento anterior a la entrega — ejercicio 2026
# ============================================================================================
# Un plazo exigible antes de la entrega contradice el párrafo primero.
#
# |2026-05-31| < |2026-06-30| → DeliveryNotCoherent.
#[test]
declaration scope Test_ART142D_E17_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E17_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-05-31|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeliveryNotCoherent
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E18 · Vencimientos desordenados — ejercicio 2026
# ============================================================================================
# Los dos vencimientos son posteriores a la entrega y la suma cuadra, pero la lista no es no
# decreciente.
#
# |2027-07-01| seguido de |2026-07-01| → CalendarNotOrdered (el máximo no cambia, así que la
# condición de plazo cuadra).
#[test]
declaration scope Test_ART142D_E18_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E18_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.CalendarNotOrdered
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E19a · Condición de TemporalImputation incoherente — ejercicio 2026
# ============================================================================================
# El llamador publica «no es operación a plazo» pero el último vencimiento la desmiente: no se
# corrige con la rama que parezca buena.
#
# Recálculo: |2027-12-31| > |2027-06-30| = true ≠ false publicado →
# TemporalImputationFactsIncoherent.
#[test]
declaration scope Test_ART142D_E19a_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E19a_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.TemporalImputationFactsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E19b · Año de la alteración incoherente — ejercicio 2026
# ============================================================================================
# El año publicado por TemporalImputation no es el de la entrega: dos verdades sobre la misma
# fecha.
#
# Date.get_year |2026-06-30| = 2026 ≠ 2025 publicado → TemporalImputationFactsIncoherent.
#[test]
declaration scope Test_ART142D_E19b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E19b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2025
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.TemporalImputationFactsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E19c · Incoherencia con TemporalImputation junto a un precio nulo: manda la incoherencia — ejercicio 2026
# ============================================================================================
# La interfaz rota con el módulo auditado se nombra antes que cualquier guarda de calendario (ADR
# 060 §3.3.1).
#[test]
declaration scope Test_ART142D_E19c_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E19c_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $0.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.TemporalImputationFactsIncoherent
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# G_Precio0_ListaVacia · Precio nulo con lista vacía: manda el precio — ejercicio 2026
# ============================================================================================
# Orden congelado dentro del grupo de guardas: PriceNotPositive va antes que NoInstalment.
#[test]
declaration scope Test_ART142D_G_Precio0_ListaVacia_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_G_Precio0_ListaVacia_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $0.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals []
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.PriceNotPositive
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# G_Negativo_SumaDistinta · Importe negativo y suma distinta: manda el importe negativo — ejercicio 2026
# ============================================================================================
# Orden congelado: InstalmentAmountNegative va antes que TotalPriceMismatch (aquí la suma da
# 40.000 ≠ 100.000).
#
# Σ = $40,000.00 ≠ $100,000.00, pero el importe negativo se nombra primero.
#[test]
declaration scope Test_ART142D_G_Negativo_SumaDistinta_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_G_Negativo_SumaDistinta_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-09-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: -$10,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.InstalmentAmountNegative
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E21 · Renta ausente — ejercicio 2026
# ============================================================================================
# La renta es de otro contrato: si no está, entra como Absent y no como cero.
#[test]
declaration scope Test_ART142D_E21_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E21_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Absent
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeNotDetermined
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E21b · Renta ausente con efectos cambiarios: manda la renta — ejercicio 2026
# ============================================================================================
# Orden congelado: IncomeNotDetermined (paso 4) va antes que las exclusiones del §9 (paso 5).
#[test]
declaration scope Test_ART142D_E21b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E21b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Absent
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals true
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeNotDetermined
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E21c · Renta ausente en una operación que no es a plazo — ejercicio 2026
# ============================================================================================
# Sin renta no hay ni reparto ni imputación en la alteración que publicar: el estado nombra la
# ausencia de la renta y no una rama, así que es `IncomeNotDetermined` también cuando la operación
# no es a plazo (ADR 060 §3.3, precisión de r2.3).
#
# Sin aritmética: el estado no publica cifra.
#[test]
declaration scope Test_ART142D_E21c_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E21c_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Absent
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeNotDetermined
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E21d · Renta ausente y opción no acreditada en una operación que no es a plazo — ejercicio 2026
# ============================================================================================
# Las dos precisiones nuevas actúan a la vez: la opción no se consulta porque no hay operación a
# plazo (r2.2) y la ausencia de renta se nombra igualmente (r2.3), de modo que el estado es
# `IncomeNotDetermined` y no `ElectionNotAccredited` ni la regla general.
#
# Sin aritmética: el estado no publica cifra.
#[test]
declaration scope Test_ART142D_E21d_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E21d_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Absent
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeNotDetermined
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E22 · Efectos cambiarios transmitidos antes del vencimiento — ejercicio 2026
# ============================================================================================
# Art. 14.2.d) párrafo segundo: la renta iría al período de la transmisión, hecho que este scope
# no recibe.
#[test]
declaration scope Test_ART142D_E22_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E22_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals true
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.BillsOfExchangeRuleNotModeled
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E23 · Contraprestación en renta vitalicia o temporal — ejercicio 2026
# ============================================================================================
# Art. 14.2.d) párrafo tercero: «en ningún caso tendrán este tratamiento».
#[test]
declaration scope Test_ART142D_E23_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E23_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals true
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.LifeAnnuityConsiderationNotModeled
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E24 · Pérdida de residencia antes de imputar todo — ejercicio 2026
# ============================================================================================
# Art. 14.3: exige el reglamento; `income_pending_after_period` es la magnitud que necesitará,
# pero aquí no se aplica.
#[test]
declaration scope Test_ART142D_E24_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E24_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-12-31|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals true
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.ResidencyChangeNotModeled
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E22b · Efectos cambiarios en una operación que no es a plazo — ejercicio 2026
# ============================================================================================
# Con un solo pago no hay plazo superior al año y el párrafo segundo del art. 14.2.d no llega a
# aplicarse: no hay tratamiento especial que excluir, así que manda el art. 14.1.c con la renta
# entera en el año de la alteración (ADR 060 §9, r2.4).
#
# Único vencimiento igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 a
# $0.00 (I2).
#[test]
declaration scope Test_ART142D_E22b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E22b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals true
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E22b · Efectos cambiarios en una operación que no es a plazo — ejercicio 2027
# ============================================================================================
# Con un solo pago no hay plazo superior al año y el párrafo segundo del art. 14.2.d no llega a
# aplicarse: no hay tratamiento especial que excluir, así que manda el art. 14.1.c con la renta
# entera en el año de la alteración (ADR 060 §9, r2.4).
#
# Único vencimiento igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 a
# $0.00 (I2).
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E22b_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E22b_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals true
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E23b · Renta vitalicia en una operación que no es a plazo — ejercicio 2026
# ============================================================================================
# El párrafo tercero del art. 14.2.d («en ningún caso tendrán este tratamiento») presupone un
# tratamiento del que excluir; sin plazo superior al año no se nombra y manda el art. 14.1.c (ADR
# 060 §9, r2.4).
#
# Un solo plazo igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 a
# $0.00.
#[test]
declaration scope Test_ART142D_E23b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E23b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals true
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E23b · Renta vitalicia en una operación que no es a plazo — ejercicio 2027
# ============================================================================================
# El párrafo tercero del art. 14.2.d («en ningún caso tendrán este tratamiento») presupone un
# tratamiento del que excluir; sin plazo superior al año no se nombra y manda el art. 14.1.c (ADR
# 060 §9, r2.4).
#
# Un solo plazo igual a la entrega → condición falsa. Renta entera a 2026: $30,000.00; 2027 a
# $0.00.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E23b_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E23b_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals true
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E24b · Pérdida de residencia en una operación que no es a plazo — ejercicio 2026
# ============================================================================================
# El art. 14.3 no depende de la condición de plazo: la pérdida de residencia se nombra igual con
# un solo pago (ADR 060 §9, r2.4).
#
# Sin aritmética: el estado no publica cifra.
#[test]
declaration scope Test_ART142D_E24b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E24b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals true
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.ResidencyChangeNotModeled
  assertion result.outcome.amounts = Absent
```

```catala
# ============================================================================================
# E6c · Contado con el calendario de caja acreditado y un impago — ejercicio 2026
# ============================================================================================
# La caja se publica también en el estado del art. 14.1.c: es un hecho del calendario y no un
# subproducto del reparto (ADR 060 §3.6, r2.4).
#
# Renta: 2026 $30,000.00 y 2027 $0.00 (I2). Caja: en 2026 se cobran $40,000.00 y lo exigible a
# |2026-12-31| es el precio entero ($100,000.00), así que la diferencia es +$60,000.00 (impago);
# en 2027 no hay cobros y la diferencia sigue en +$60,000.00.
#[test]
declaration scope Test_ART142D_E6c_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E6c_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarAccredited
  definition result.collections equals [
    Deferred_price_allocation.PriceCollection {
      -- collection_date: |2026-12-20|
      -- collected_amount: $40,000.00
    }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $30,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Present content $40,000.00
    -- cash_gap_through_period: Present content $60,000.00 }

# ============================================================================================
# E6c · Contado con el calendario de caja acreditado y un impago — ejercicio 2027
# ============================================================================================
# La caja se publica también en el estado del art. 14.1.c: es un hecho del calendario y no un
# subproducto del reparto (ADR 060 §3.6, r2.4).
#
# Renta: 2026 $30,000.00 y 2027 $0.00 (I2). Caja: en 2026 se cobran $40,000.00 y lo exigible a
# |2026-12-31| es el precio entero ($100,000.00), así que la diferencia es +$60,000.00 (impago);
# en 2027 no hay cobros y la diferencia sigue en +$60,000.00.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E6c_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E6c_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $100,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarAccredited
  definition result.collections equals [
    Deferred_price_allocation.PriceCollection {
      -- collection_date: |2026-12-20|
      -- collected_amount: $40,000.00
    }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Present content $0.00
    -- cash_gap_through_period: Present content $60,000.00 }
```

```catala
# ============================================================================================
# E20a · Caja no acreditada: no se publica ningún cero — ejercicio 2026
# ============================================================================================
# Sin calendario de caja acreditado, los dos campos de caja son Absent.
#
# Reparto idéntico a E2: 2026 $15,000.00 / acumulado $15,000.00 / pendiente $15,000.00; caja
# Absent.
#[test]
declaration scope Test_ART142D_E20a_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E20a_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $15,000.00
    -- income_pending_after_period: $15,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }

# ============================================================================================
# E20a · Caja no acreditada: no se publica ningún cero — ejercicio 2027
# ============================================================================================
# Sin calendario de caja acreditado, los dos campos de caja son Absent.
#
# Reparto idéntico a E2: 2026 $15,000.00 / acumulado $15,000.00 / pendiente $15,000.00; caja
# Absent.
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E20a_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E20a_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent }
```

```catala
# ============================================================================================
# E20b · Impago: exigible vencido y no cobrado — ejercicio 2026
# ============================================================================================
# Un plazo vencido e impagado se imputa igual: la caja se publica pero no mueve la renta (I7).
#
# Renta de 2026 idéntica a E2 ($15,000.00). Caja del período $20,000.00; diferencia = exigible a
# |2026-12-31| ($50,000.00) − caja hasta |2026-12-31| ($20,000.00) = +$30,000.00 (impago, no se
# acota a cero).
#[test]
declaration scope Test_ART142D_E20b_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E20b_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarAccredited
  definition result.collections equals [
    Deferred_price_allocation.PriceCollection {
      -- collection_date: |2026-12-20|
      -- collected_amount: $20,000.00
    }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $15,000.00
    -- income_pending_after_period: $15,000.00
    -- cash_collected_in_period: Present content $20,000.00
    -- cash_gap_through_period: Present content $30,000.00 }

# ============================================================================================
# E20b · Impago: exigible vencido y no cobrado — ejercicio 2027
# ============================================================================================
# Un plazo vencido e impagado se imputa igual: la caja se publica pero no mueve la renta (I7).
#
# Renta de 2026 idéntica a E2 ($15,000.00). Caja del período $20,000.00; diferencia = exigible a
# |2026-12-31| ($50,000.00) − caja hasta |2026-12-31| ($20,000.00) = +$30,000.00 (impago, no se
# acota a cero).
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E20b_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E20b_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarAccredited
  definition result.collections equals [
    Deferred_price_allocation.PriceCollection {
      -- collection_date: |2026-12-20|
      -- collected_amount: $20,000.00
    }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Present content $0.00
    -- cash_gap_through_period: Present content $80,000.00 }
```

```catala
# ============================================================================================
# E20c · Anticipo: caja por delante del vencimiento — ejercicio 2026
# ============================================================================================
# Cobrar antes del vencimiento no adelanta la renta: la diferencia sale negativa y el reparto no
# se mueve (I7).
#
# Renta de 2026 idéntica a E2 ($15,000.00). Caja del período $80,000.00; diferencia = $50,000.00 −
# $80,000.00 = −$30,000.00 (anticipo).
#[test]
declaration scope Test_ART142D_E20c_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E20c_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarAccredited
  definition result.collections equals [
    Deferred_price_allocation.PriceCollection {
      -- collection_date: |2026-03-15|
      -- collected_amount: $80,000.00
    }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $15,000.00
    -- income_pending_after_period: $15,000.00
    -- cash_collected_in_period: Present content $80,000.00
    -- cash_gap_through_period: Present content -$30,000.00 }

# ============================================================================================
# E20c · Anticipo: caja por delante del vencimiento — ejercicio 2027
# ============================================================================================
# Cobrar antes del vencimiento no adelanta la renta: la diferencia sale negativa y el reparto no
# se mueve (I7).
#
# Renta de 2026 idéntica a E2 ($15,000.00). Caja del período $80,000.00; diferencia = $50,000.00 −
# $80,000.00 = −$30,000.00 (anticipo).
#
# I1: la suma de los importes de todos los años de la serie (los que tienen
# vencimiento más el año de la alteración) es la renta total; por telescopaje equivale
# a `income_imputable_through_period` del último año, que aquí vale $30,000.00, con pendiente
# $0.00. I6: el pendiente no crece y se cierra en el último año.
#[test]
declaration scope Test_ART142D_E20c_S2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E20c_S2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarAccredited
  definition result.collections equals [
    Deferred_price_allocation.PriceCollection {
      -- collection_date: |2026-03-15|
      -- collected_amount: $80,000.00
    }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.DeferredAllocationComputed
  assertion result.outcome.amounts = Present content Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $15,000.00
    -- income_imputable_through_period: $30,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Present content $0.00
    -- cash_gap_through_period: Present content $20,000.00 }
```

```catala
# ============================================================================================
# E25 · Importe cobrado negativo — ejercicio 2026
# ============================================================================================
# Una devolución no acreditada con signo negativo no es un cobro: se rechaza la entrada de caja
# entera.
#
# Caja acreditada con −$10,000.00 < $0.00 → CashCalendarAmountNegative.
#[test]
declaration scope Test_ART142D_E25_S2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

scope Test_ART142D_E25_S2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $30,000.00
  definition result.total_price equals $100,000.00
  definition result.delivery_date equals |2026-06-30|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionExercised
  definition result.instalments equals [
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2026-06-30|
      -- instalment_amount: $50,000.00
    };
    Deferred_price_allocation.PriceInstalment {
      -- due_date: |2027-07-01|
      -- instalment_amount: $50,000.00
    }]
  definition result.cash_calendar equals Deferred_price_allocation.CashCalendarAccreditation.CashCalendarAccredited
  definition result.collections equals [
    Deferred_price_allocation.PriceCollection {
      -- collection_date: |2026-12-20|
      -- collected_amount: -$10,000.00
    }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.CashCalendarAmountNegative
  assertion result.outcome.amounts = Absent
```
