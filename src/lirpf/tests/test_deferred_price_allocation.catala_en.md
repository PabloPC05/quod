> Using Deferred_price_allocation
> Using Fiscal_types

# Tests ART-14-2-D — reparto por exigibilidad del precio aplazado (art. 14.2.d) LIRPF)

- Contrato congelado r2.2: `docs/ADR/060-recongelado-art-14-2-d-exigibilidad-y-redondeo-acumulado.md`. Cada valor
  esperado va con su aritmética a mano al lado: no se ha copiado de la implementación.
- Notación de las cuentas: la entrega es `|2026-03-01|` (año de la alteración 2026 por el art. 14.1.c), `fin(y)` es el
  31 de diciembre de `y`, y `acumulado(f) = renta × (exigible_hasta(f) ÷ precio)` con **un solo** redondeo a `money`
  (mitad alejándose de cero). El importe del año es `acumulado(fin(año)) − acumulado(fin(año − 1))`.
- Fronteras monetarias con los cuatro puntos `0`, `u − 0.01`, `u`, `u + 0.01`: el umbral `u = $0.00` aparece en
  `total_price` (`$0.00`, `-$0.01`, `$0.01`, `$0.02`), en `instalment_amount` (`-$0.01`, `$0.00`, `$0.01`) y en
  `collected_amount` (`-$0.01`, `$0.00`, `$0.01`). El umbral de plazo se prueba en el día exacto y en el día siguiente
  (`|2027-03-01|` frente a `|2027-03-02|`), porque la comparación del art. 14.2.d es estricta.
- Los inputs no citados en cada caso no existen: todos los tests fijan las trece entradas del contrato.

## 1. Operación de referencia (tres plazos anuales — art. 14.2.d)

Precio `$3,000.00`, renta `$1,000.00`, tres plazos de `$1,000.00` a `|2027-03-01|`, `|2028-03-01|` y `|2029-03-01|`,
entrega `|2026-03-01|`. El último plazo (`|2029-03-01|`) está a más de un año de la entrega, así que la condición del
art. 14.2.d es `true` y la opción se ejerce.

- 2026: `exigible_hasta(fin 2026) = $0.00` → `acumulado = 1,000.00 × (0 ÷ 3,000.00) = $0.00`; el anterior también
  `$0.00` → importe `$0.00`; pendiente `1,000.00 − 0.00 = $1,000.00`.
- 2027: `exigible_hasta(fin 2027) = $1,000.00` → `1,000.00 × (1,000.00 ÷ 3,000.00) = 1,000.00 × 0,3333… = 333,33…`
  → `$333.33`; importe `333.33 − 0.00 = $333.33`; pendiente `$666.67`.
- 2028: `exigible_hasta(fin 2028) = $2,000.00` → `1,000.00 × 0,6666… = 666,66…` → `$666.67`; importe
  `666.67 − 333.33 = $333.34` (el céntimo que el redondeo de 2027 no se llevó); pendiente `$333.33`.
- 2029: `exigible_hasta(fin 2029) = $3,000.00` → `1,000.00 × 1 = $1,000.00`; importe `1,000.00 − 666.67 = $333.33`;
  pendiente `$0.00`.
- I1: `0,00 + 333,33 + 333,34 + 333,33 = 1.000,00`. Clase E11 en 2026 (entrega sin vencimiento ese año), clase E3 en
  2028 y 2029 (residuo de un céntimo entre dos años).

```catala
#[test]
declaration scope Test_Referencia_2026_Sin_Vencimiento_En_La_Entrega:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Referencia_2027_Acumulado_Un_Tercio:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Referencia_2028_Residuo_De_Un_Centimo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Referencia_2029_Cierra_La_Suma:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_Referencia_2026_Sin_Vencimiento_En_La_Entrega:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 1,000.00 × (0 ÷ 3,000.00) = $0.00; importe $0.00 − $0.00; pendiente $1,000.00 − $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.00
    -- income_pending_after_period: $1,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_Referencia_2027_Acumulado_Un_Tercio:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 1,000.00 × (1,000.00 ÷ 3,000.00) = 1,000,00 × 0,3333… = 333,33… → $333.33; importe $333.33 − $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $333.33
    -- income_imputable_through_period: $333.33
    -- income_pending_after_period: $666.67
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_Referencia_2028_Residuo_De_Un_Centimo:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 1,000.00 × (2,000.00 ÷ 3,000.00) = 666,66… → $666.67; importe $666.67 − $333.33 = $333.34.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $333.34
    -- income_imputable_through_period: $666.67
    -- income_pending_after_period: $333.33
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_Referencia_2029_Cierra_La_Suma:
  definition result.tax_year equals 2029
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 1,000.00 × (3,000.00 ÷ 3,000.00) = $1,000.00; importe $1,000.00 − $666.67 = $333.33; pendiente $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $333.33
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })
```

## 2. Invariante I1 — la serie telescopa sobre los años con vencimiento más el año de la alteración

Cuatro liquidaciones de la operación de referencia, una por año de `{2026} ∪ {2027, 2028, 2029}`, incluida **2026**,
que no tiene ningún vencimiento. La suma de los cuatro importes del período es la renta total:
`0,00 + 333,33 + 333,34 + 333,33 = $1,000.00`.

```catala
#[test]
declaration scope Test_I1_Suma_Igual_A_La_Renta_Total:
  output y2026 scope Deferred_price_allocation.DeferredPriceIncomeAllocation
  output y2027 scope Deferred_price_allocation.DeferredPriceIncomeAllocation
  output y2028 scope Deferred_price_allocation.DeferredPriceIncomeAllocation
  output y2029 scope Deferred_price_allocation.DeferredPriceIncomeAllocation
  internal importe_2026 content money
  internal importe_2027 content money
  internal importe_2028 content money
  internal importe_2029 content money
  internal suma_de_los_anios content money
```

```catala
scope Test_I1_Suma_Igual_A_La_Renta_Total:
  definition y2026.tax_year equals 2026
  definition y2026.total_income equals Present content $1,000.00
  definition y2026.total_price equals $3,000.00
  definition y2026.delivery_date equals |2026-03-01|
  definition y2026.temporal_imputation_imputed_tax_year equals 2026
  definition y2026.temporal_imputation_deferral_exceeds_one_year equals true
  definition y2026.election equals ElectionExercised
  definition y2026.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition y2026.cash_calendar equals CashCalendarNotAccredited
  definition y2026.collections equals []
  definition y2026.bills_of_exchange_transmitted_before_maturity equals false
  definition y2026.consideration_is_life_or_temporary_annuity equals false
  definition y2026.loses_residence_before_full_imputation equals false

  definition y2027.tax_year equals 2027
  definition y2027.total_income equals Present content $1,000.00
  definition y2027.total_price equals $3,000.00
  definition y2027.delivery_date equals |2026-03-01|
  definition y2027.temporal_imputation_imputed_tax_year equals 2026
  definition y2027.temporal_imputation_deferral_exceeds_one_year equals true
  definition y2027.election equals ElectionExercised
  definition y2027.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition y2027.cash_calendar equals CashCalendarNotAccredited
  definition y2027.collections equals []
  definition y2027.bills_of_exchange_transmitted_before_maturity equals false
  definition y2027.consideration_is_life_or_temporary_annuity equals false
  definition y2027.loses_residence_before_full_imputation equals false

  definition y2028.tax_year equals 2028
  definition y2028.total_income equals Present content $1,000.00
  definition y2028.total_price equals $3,000.00
  definition y2028.delivery_date equals |2026-03-01|
  definition y2028.temporal_imputation_imputed_tax_year equals 2026
  definition y2028.temporal_imputation_deferral_exceeds_one_year equals true
  definition y2028.election equals ElectionExercised
  definition y2028.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition y2028.cash_calendar equals CashCalendarNotAccredited
  definition y2028.collections equals []
  definition y2028.bills_of_exchange_transmitted_before_maturity equals false
  definition y2028.consideration_is_life_or_temporary_annuity equals false
  definition y2028.loses_residence_before_full_imputation equals false

  definition y2029.tax_year equals 2029
  definition y2029.total_income equals Present content $1,000.00
  definition y2029.total_price equals $3,000.00
  definition y2029.delivery_date equals |2026-03-01|
  definition y2029.temporal_imputation_imputed_tax_year equals 2026
  definition y2029.temporal_imputation_deferral_exceeds_one_year equals true
  definition y2029.election equals ElectionExercised
  definition y2029.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition y2029.cash_calendar equals CashCalendarNotAccredited
  definition y2029.collections equals []
  definition y2029.bills_of_exchange_transmitted_before_maturity equals false
  definition y2029.consideration_is_life_or_temporary_annuity equals false
  definition y2029.loses_residence_before_full_imputation equals false

  # Cada año publica importe: si alguno no lo publicara, el `$0.00` de la rama `Absent` haría
  # fallar la suma y no pasaría por buena.
  definition importe_2026 equals
    match y2026.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_to_period
  definition importe_2027 equals
    match y2027.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_to_period
  definition importe_2028 equals
    match y2028.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_to_period
  definition importe_2029 equals
    match y2029.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_to_period
  definition suma_de_los_anios equals
    importe_2026 + importe_2027 + importe_2028 + importe_2029

  assertion y2026.outcome.allocation_status = DeferredAllocationComputed
  assertion y2027.outcome.allocation_status = DeferredAllocationComputed
  assertion y2028.outcome.allocation_status = DeferredAllocationComputed
  assertion y2029.outcome.allocation_status = DeferredAllocationComputed
  assertion importe_2027 = $333.33
  assertion importe_2028 = $333.34
  assertion importe_2029 = $333.33
  # 0,00 + 333,33 + 333,34 + 333,33 = 1.000,00
  assertion suma_de_los_anios = $1,000.00
```

## 3. Fronteras del plazo del art. 14.2.d (E1, E2, E6)

Entrega `|2026-03-01|`; el corte del año es `Date.add_round_down of |2026-03-01|, 1 year = |2027-03-01|` y la
comparación es estricta (`>`).

- **E1** último plazo exactamente `|2027-03-01|`: `|2027-03-01| > |2027-03-01|` es `false` → manda el art. 14.1.c).
  Precio `$1,000.00`, plazos de `$500.00` a `|2026-09-01|` y `|2027-03-01|`, renta `$1,000.00`, ejercicio 2026 →
  importe `$1,000.00`, acumulado `$1,000.00`, pendiente `$0.00`. Con la opción ejercida y con la opción sin acreditar
  el desenlace es el mismo (r2.2: sin plazo superior al año la opción no se consulta).
- **E2** último plazo `|2027-03-02|` (un día más): `true` → reparto. 2026: `exigible = $500.00` →
  `1,000.00 × (500,00 ÷ 1.000,00) = 1,000.00 × 0,5 = $500.00`; importe `$500.00`, pendiente `$500.00`. 2027:
  `exigible = $1,000.00` → `$1,000.00`; importe `1.000,00 − 500,00 = $500.00`, pendiente `$0.00`.
- **E6** un solo plazo de contado `|2026-05-01|`: `|2026-05-01| > |2027-03-01|` es `false` → art. 14.1.c). En 2026,
  importe `$1,000.00`, acumulado `$1,000.00`, pendiente `$0.00`; en 2027, importe `$0.00`, acumulado `$1,000.00`,
  pendiente `$0.00`. La opción va sin acreditar y no bloquea (r2.2).

```catala
#[test]
declaration scope Test_E1_Ultimo_Plazo_Justo_Un_Anio:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E1_Ultimo_Plazo_Justo_Un_Anio_Opcion_Sin_Acreditar:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E2_Ultimo_Plazo_Un_Anio_Y_Un_Dia_2026:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E2_Ultimo_Plazo_Un_Anio_Y_Un_Dia_2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E6_Un_Solo_Plazo_Contado:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E6_Un_Solo_Plazo_Anio_Posterior:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E1_Ultimo_Plazo_Justo_Un_Anio:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Art. 14.1.c): renta entera en 2026 → 1.000,00 / 1.000,00 / 0,00.
  assertion result.outcome.allocation_status = IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E1_Ultimo_Plazo_Justo_Un_Anio_Opcion_Sin_Acreditar:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # r2.2: sin plazo superior al año el art. 14.2.d no se aplica y la opción no bloquea → art. 14.1.c).
  assertion result.outcome.allocation_status = IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E2_Ultimo_Plazo_Un_Anio_Y_Un_Dia_2026:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 1.000,00 × (500,00 ÷ 1.000,00) = 500,00; importe 500,00 − 0,00; pendiente 1.000,00 − 500,00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $500.00
    -- income_pending_after_period: $500.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E2_Ultimo_Plazo_Un_Anio_Y_Un_Dia_2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 1.000,00 × (1.000,00 ÷ 1.000,00) = 1.000,00; importe 1.000,00 − 500,00 = 500,00; pendiente 0,00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E6_Un_Solo_Plazo_Contado:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-05-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Art. 14.1.c): 1.000,00 en el año de la alteración; la opción sin acreditar no bloquea (r2.2).
  assertion result.outcome.allocation_status = IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E6_Un_Solo_Plazo_Anio_Posterior:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-05-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,00 en el año posterior; lo ya imputado sigue siendo 1.000,00 y nada queda pendiente.
  assertion result.outcome.allocation_status = IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })
```

## 4. Redondeo acumulado (E9 y E10)

- **E9** medio céntimo exacto al alza: precio `$2.00`, renta `$0.01`, plazos de `$1.00` a `|2027-06-30|` y
  `|2028-06-30|`. En 2027: `0,01 × (1,00 ÷ 2,00) = 0,01 × 0,5 = 0,005` → `money` redondea a `$0.01` alejándose de cero
  (`src/core/fiscal_types.catala_en.md` §4.2); importe `0,01 − 0,00 = $0.01`, pendiente `$0.00`.
- **E9 con pérdida**: la misma operación con renta `-$0.01`: `-0,005` → `-$0.01` (alejándose de cero, no hacia cero).
- **E10** contraejemplo del ADR §5.4: renta `$0.02`, precio `$0.04`, cuatro plazos de `$0.01` a `|2027-12-31|`,
  `|2028-12-31|`, `|2029-12-31|` y `|2030-12-31|`. Acumulados: `0,005 → 0,01`; `0,01`; `0,015 → 0,02`; `0,02`.
  Importes del año: `0,01`; `0,00`; `0,01`; `0,00`, y ningún año queda negativo (el r1 daba `-$0.01` en el último).

```catala
#[test]
declaration scope Test_E9_Medio_Centimo_Al_Alza:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E9_Medio_Centimo_Al_Alza_Con_Perdida:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E10_Contraejemplo_2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E10_Contraejemplo_2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E10_Contraejemplo_2029:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E10_Contraejemplo_2030:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E9_Medio_Centimo_Al_Alza:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $0.01
  definition result.total_price equals $2.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $1.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: $1.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,01 × 0,5 = 0,005 → $0.01; importe $0.01 − $0.00; pendiente $0.01 − $0.01 = $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.01
    -- income_imputable_through_period: $0.01
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E9_Medio_Centimo_Al_Alza_Con_Perdida:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content -$0.01
  definition result.total_price equals $2.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $1.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: $1.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # -0,01 × 0,5 = -0,005 → -$0.01; importe -$0.01; pendiente -0,01 + 0,01 = $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$0.01
    -- income_imputable_through_period: -$0.01
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E10_Contraejemplo_2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-12-31| -- instalment_amount: $0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,02 × (0,01 ÷ 0,04) = 0,02 × 0,25 = 0,005 → $0.01; importe $0.01; pendiente $0.01.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.01
    -- income_imputable_through_period: $0.01
    -- income_pending_after_period: $0.01
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E10_Contraejemplo_2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-12-31| -- instalment_amount: $0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,02 × 0,5 = $0.01; importe $0.01 − $0.01 = $0.00 (el r1 daba $0.01 y rompía I3/I6).
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.01
    -- income_pending_after_period: $0.01
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E10_Contraejemplo_2029:
  definition result.tax_year equals 2029
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-12-31| -- instalment_amount: $0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,02 × 0,75 = 0,015 → $0.02; importe $0.02 − $0.01 = $0.01; pendiente $0.02 − $0.02 = $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.01
    -- income_imputable_through_period: $0.02
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E10_Contraejemplo_2030:
  definition result.tax_year equals 2030
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.04
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-12-31| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-12-31| -- instalment_amount: $0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,02 × 1 = $0.02; importe $0.02 − $0.02 = $0.00 y no -$0.01; pendiente $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.02
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })
```

## 5. Pérdida (E5), renta cero (E4), año sin vencimiento (E7) y último vencimiento de importe cero (E12)

- **E5** renta `-$1,000.00`, precio `$3,000.00`, tres plazos de `$1,000.00`: 2027 `-1.000,00 × 0,3333… = -333,33` →
  `-333.33`; pendiente `-1.000,00 + 333,33 = -$666.67`. 2028 `-666,67` → importe `-666,67 + 333,33 = -$333.34`;
  pendiente `-$333.33`. 2029 `-$1,000.00` → importe `-$333.33`; pendiente `$0.00`. El signo se conserva y ningún
  importe supera en valor absoluto la renta (I3).
- **E4** renta `$0.00`: reparto de ceros, estado `DeferredAllocationComputed` (no `IncomeNotDetermined`: la renta está
  determinada y vale cero).
- **E7** año intermedio sin vencimiento: precio `$3,000.00`, renta `$3,000.00`, plazos de `$1,000.00` a `|2027-03-01|`,
  `|2029-03-01|` y `|2030-03-01|`. En 2028 el exigible no cambia (`$1,000.00` como en 2027), así que el importe es
  `1.000,00 − 1.000,00 = $0.00` exacto (I4).
- **E12** último vencimiento de importe `$0.00`: precio `$1,000.00`, plazos de `$1,000.00` a `|2027-06-30|` y `$0.00` a
  `|2028-06-30|`. La condición de plazo se mide con la **fecha** del último plazo (`|2028-06-30|` > `|2027-03-01|`), no
  con su importe, y el año 2028 imputa `$0.00` exacto cerrando la suma.

```catala
#[test]
declaration scope Test_E5_Perdida_2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E5_Perdida_2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E5_Perdida_2029_Cierra:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E4_Renta_Cero:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2029:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2030:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E12_Ultimo_Vencimiento_Importe_Cero_2027:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E12_Ultimo_Vencimiento_Importe_Cero_2028:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E5_Perdida_2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content -$1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # -1.000,00 × (1.000,00 ÷ 3.000,00) = -333,33… → -$333.33; pendiente -1.000,00 + 333,33 = -$666.67.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$333.33
    -- income_imputable_through_period: -$333.33
    -- income_pending_after_period: -$666.67
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E5_Perdida_2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content -$1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # -1.000,00 × 0,6666… = -666,66… → -$666.67; importe -666,67 + 333,33 = -$333.34.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$333.34
    -- income_imputable_through_period: -$666.67
    -- income_pending_after_period: -$333.33
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E5_Perdida_2029_Cierra:
  definition result.tax_year equals 2029
  definition result.total_income equals Present content -$1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # -1.000,00 × 1 = -$1,000.00; importe -1.000,00 + 666,67 = -$333.33; pendiente $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: -$333.33
    -- income_imputable_through_period: -$1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E4_Renta_Cero:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $0.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,00 × 0,5 = $0.00: reparto de ceros con estado de reparto, no IncomeNotDetermined.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $0.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $3,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 3.000,00 × (1.000,00 ÷ 3.000,00) = $1,000.00; pendiente $2,000.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $2,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $3,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Sin vencimiento en 2028: exigible 1.000,00 como en 2027 → importe 1.000,00 − 1.000,00 = $0.00 exacto.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $2,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2029:
  definition result.tax_year equals 2029
  definition result.total_income equals Present content $3,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 3.000,00 × (2.000,00 ÷ 3.000,00) = $2,000.00; importe 2.000,00 − 1.000,00 = $1,000.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $2,000.00
    -- income_pending_after_period: $1,000.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E7_Anio_Intermedio_Sin_Vencimiento_2030:
  definition result.tax_year equals 2030
  definition result.total_income equals Present content $3,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2030-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 3.000,00 × 1 = $3,000.00; importe 3.000,00 − 2.000,00 = $1,000.00; pendiente $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $3,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E12_Ultimo_Vencimiento_Importe_Cero_2027:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: $0.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # La condición de plazo se mide con la fecha |2028-06-30|, no con el importe $0.00: hay reparto.
  # 1.000,00 × (1.000,00 ÷ 1.000,00) = $1,000.00; pendiente $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E12_Ultimo_Vencimiento_Importe_Cero_2028:
  definition result.tax_year equals 2028
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: $0.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # El plazo de importe $0.00 no aporta cuota exigible: importe 1.000,00 − 1.000,00 = $0.00 exacto.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })
```

## 6. Guardas del calendario y orden de precedencia

El umbral `u = $0.00` se prueba en sus cuatro puntos en las tres magnitudes monetarias que tienen guarda:

- `total_price`: `$0.00` (E14), `-$0.01` (`u − 0.01`), `$0.01` (`u + 0.01`) y `$0.02` (primer precio con divisor
  holgado). Con precio `$0.01` y un plazo de `$0.01`, la cuota exigible es el 100 por cien y la renta `$0.01` entra
  entera; con `$0.02` y dos plazos de `$0.01`, en 2027 entra `0,02 × 0,5 = $0.01`.
- `instalment_amount`: `-$0.01` bloquea (E16) y `$0.00` no (E12, un plazo de importe cero no es negativo).
- `collected_amount`: `-$0.01` bloquea, `$0.00` y `$0.01` no. Con la operación de E2 en 2026
  (`exigible_hasta(fin 2026) = $500.00`), el hueco de caja es `500,00 − 0,00 = $500.00` y `500,00 − 0,01 = $499.99`.

E8 (`Σ plazos ≠ total_price`), E17 (vencimiento anterior a la entrega) y E18 (vencimientos desordenados) se prueban
con el resto de hechos coherentes, para que el estado que se publique sea el que decide la guarda y no otro. Las dos
últimas secciones de este apartado fijan el orden del §3.3 del ADR: la guarda del calendario se nombra antes que la
opción no acreditada, y la incoherencia con `TemporalImputation` antes que cualquier guarda del calendario.

```catala
#[test]
declaration scope Test_E14_Precio_Cero:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E14_Precio_Menos_Un_Centimo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E14_Precio_Un_Centimo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E14_Precio_Dos_Centimos:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E15_Lista_De_Plazos_Vacia:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E16_Importe_De_Plazo_Menos_Un_Centimo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E8_Plazos_No_Suman_El_Precio:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E17_Vencimiento_Anterior_A_La_Entrega:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E18_Vencimientos_Desordenados:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Caja_Importe_Menos_Un_Centimo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Caja_Importe_Cero:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Caja_Importe_Un_Centimo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Precedencia_Precio_Antes_Que_Opcion_No_Acreditada:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Precedencia_Calendario_Antes_Que_Opcion_No_Acreditada:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_Precedencia_Incoherencia_Antes_Que_Calendario:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E14_Precio_Cero:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $0.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $0.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Precio no positivo: no hay divisor y no hay cifra.
  assertion result.outcome.allocation_status = PriceNotPositive
  assertion result.outcome.amounts = Absent

scope Test_E14_Precio_Menos_Un_Centimo:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals -$0.01
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: -$0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # `u − 0.01`: el precio es negativo y la guarda del precio se nombra antes que la del importe del plazo.
  assertion result.outcome.allocation_status = PriceNotPositive
  assertion result.outcome.amounts = Absent

scope Test_E14_Precio_Un_Centimo:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $0.01
  definition result.total_price equals $0.01
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # `u + 0.01`: 0,01 × (0,01 ÷ 0,01) = $0.01; importe $0.01; pendiente $0.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.01
    -- income_imputable_through_period: $0.01
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E14_Precio_Dos_Centimos:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $0.02
  definition result.total_price equals $0.02
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $0.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: $0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # 0,02 × (0,01 ÷ 0,02) = $0.01; importe $0.01; pendiente $0.01.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $0.01
    -- income_imputable_through_period: $0.01
    -- income_pending_after_period: $0.01
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E15_Lista_De_Plazos_Vacia:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals []
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Sin ningún plazo no hay reparto ni cifra: `NoInstalment`, no una incoherencia de `TemporalImputation`.
  assertion result.outcome.allocation_status = NoInstalment
  assertion result.outcome.amounts = Absent

scope Test_E16_Importe_De_Plazo_Menos_Un_Centimo:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  # 1.000,01 − 0,01 = 1.000,00: la lista suma el precio y aun así hay un importe negativo.
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $1,000.01 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: -$0.01 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = InstalmentAmountNegative
  assertion result.outcome.amounts = Absent

scope Test_E8_Plazos_No_Suman_El_Precio:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  # 500,00 + 499,99 = 999,99 ≠ 1.000,00: falta un céntimo y por tanto no hay reparto.
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-06-30| -- instalment_amount: $499.99 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = TotalPriceMismatch
  assertion result.outcome.amounts = Absent

scope Test_E17_Vencimiento_Anterior_A_La_Entrega:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  # |2026-01-15| es anterior a la entrega |2026-03-01|: el plazo no puede vencer antes de la alteración.
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-01-15| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = DeliveryNotCoherent
  assertion result.outcome.amounts = Absent

scope Test_E18_Vencimientos_Desordenados:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  # La lista decrece (|2027-06-30| antes de |2026-09-01|): el máximo sigue siendo |2027-06-30|, así que la
  # condición de plazo es coherente y lo que falla es el orden del calendario.
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = CalendarNotOrdered
  assertion result.outcome.amounts = Absent

scope Test_Caja_Importe_Menos_Un_Centimo:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarAccredited
  definition result.collections equals
    [Deferred_price_allocation.PriceCollection { -- collection_date: |2026-06-01| -- collected_amount: -$0.01 }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Caja acreditada con un cobro negativo: no hay cifra que publicar, ni de renta ni de caja.
  assertion result.outcome.allocation_status = CashCalendarAmountNegative
  assertion result.outcome.amounts = Absent

scope Test_Caja_Importe_Cero:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarAccredited
  definition result.collections equals
    [Deferred_price_allocation.PriceCollection { -- collection_date: |2026-06-01| -- collected_amount: $0.00 }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Un cobro de importe cero no es negativo. Renta: 1.000,00 × 0,5 = $500.00. Caja del año: $0.00.
  # Hueco: exigible 500,00 − cobrado 0,00 = $500.00 (impago).
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $500.00
    -- income_pending_after_period: $500.00
    -- cash_collected_in_period: Present content $0.00
    -- cash_gap_through_period: Present content $500.00 })

scope Test_Caja_Importe_Un_Centimo:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarAccredited
  definition result.collections equals
    [Deferred_price_allocation.PriceCollection { -- collection_date: |2026-06-01| -- collected_amount: $0.01 }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # `u + 0.01`: caja de $0.01 y hueco 500,00 − 0,01 = $499.99; la renta sigue siendo $500.00.
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $500.00
    -- income_pending_after_period: $500.00
    -- cash_collected_in_period: Present content $0.01
    -- cash_gap_through_period: Present content $499.99 })

scope Test_Precedencia_Precio_Antes_Que_Opcion_No_Acreditada:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $0.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $0.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Coinciden un calendario imposible y una opción que no consta: se nombra la guarda (ADR §3.3).
  assertion result.outcome.allocation_status = PriceNotPositive
  assertion result.outcome.amounts = Absent

scope Test_Precedencia_Calendario_Antes_Que_Opcion_No_Acreditada:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # La guarda del calendario va antes que la opción (ADR §3.3: «las guardas 2 van antes de la 3»).
  assertion result.outcome.allocation_status = CalendarNotOrdered
  assertion result.outcome.amounts = Absent

scope Test_Precedencia_Incoherencia_Antes_Que_Calendario:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  # El máximo de los vencimientos es |2027-06-30| > |2027-03-01|, así que la condición recalculada es
  # `true` y la entrada dice `false`: la interfaz con el módulo auditado está rota.
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-06-30| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # La incoherencia con `TemporalImputation` es el primer estado del §3.3, aunque el calendario también falle.
  assertion result.outcome.allocation_status = TemporalImputationFactsIncoherent
  assertion result.outcome.amounts = Absent
```

## 7. Coherencia con `TemporalImputation` (E19)

La condición del párrafo primero se recalcula con `ultimo > Date.add_round_down of delivery_date, 1 year`, donde
`ultimo` es el **máximo** de los vencimientos (no el último de la lista), y el año publicado tiene que ser el de la
entrega.

- E19 por la condición: la operación de referencia (máximo `|2029-03-01|` > `|2027-03-01|`) con la entrada
  `temporal_imputation_deferral_exceeds_one_year = false`.
- E19 por el año: la misma operación con `temporal_imputation_imputed_tax_year = 2025` y entrega en 2026.

En los dos casos el estado es `TemporalImputationFactsIncoherent` y no se publica importe: el error es del llamador y
el *scope* no lo corrige con la rama que «parezca» buena.

```catala
#[test]
declaration scope Test_E19_Condicion_Incoherente:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E19_Anio_Incoherente:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E19_Condicion_Incoherente:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Recalculado: |2029-03-01| > |2027-03-01| = true; la entrada dice false → interfaz rota.
  assertion result.outcome.allocation_status = TemporalImputationFactsIncoherent
  assertion result.outcome.amounts = Absent

scope Test_E19_Anio_Incoherente:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2025
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # `Date.get_year of |2026-03-01| = 2026` y la entrada publica 2025 → interfaz rota.
  assertion result.outcome.allocation_status = TemporalImputationFactsIncoherent
  assertion result.outcome.amounts = Absent
```

## 8. Opción y renta (E13 y E21)

- **E13** opción desconocida en una operación **a plazo**: la opción decide entre repartir y la regla general y no
  consta, así que se nombra `ElectionNotAccredited` y no se publica cifra (r2.2: solo se consulta si hay plazo
  superior al año).
- **E21** renta ausente: con `total_income = Absent` no hay ni reparto ni imputación que publicar. Se prueba en una
  operación a plazo (donde además falta decidir el régimen) y en una operación **no** aplazada, porque r2.3 aclara que
  `IncomeNotDetermined` no depende del plazo: nombra la ausencia de la renta.
- Cuando coinciden una opción sin acreditar y una renta ausente, manda la opción (§3.3 del ADR: el hecho acreditado se
  nombra antes que un importe que aún no existe).

```catala
#[test]
declaration scope Test_E13_Opcion_Desconocida_Con_Plazo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E21_Renta_Ausente_Con_Plazo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E21_Renta_Ausente_Sin_Plazo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E13_Opcion_Antes_Que_Renta_Ausente:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E13_Opcion_Desconocida_Con_Plazo:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.ElectionNotAccredited
  assertion result.outcome.amounts = Absent

scope Test_E21_Renta_Ausente_Con_Plazo:
  definition result.tax_year equals 2027
  definition result.total_income equals Absent
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Sin renta no hay cuota exigible que aplicar: el estado nombra la ausencia, no publica un cero.
  assertion result.outcome.allocation_status = IncomeNotDetermined
  assertion result.outcome.amounts = Absent

scope Test_E21_Renta_Ausente_Sin_Plazo:
  definition result.tax_year equals 2027
  definition result.total_income equals Absent
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  # Operación no aplazada: la opción no se consulta, pero la renta sigue sin estar determinada (r2.3).
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = IncomeNotDetermined
  assertion result.outcome.amounts = Absent

scope Test_E13_Opcion_Antes_Que_Renta_Ausente:
  definition result.tax_year equals 2027
  definition result.total_income equals Absent
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # El hecho acreditado (la opción) se nombra antes que un importe que aún no existe (§3.3).
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.ElectionNotAccredited
  assertion result.outcome.amounts = Absent
```

## 9. Supuestos especiales excluidos (E22, E23 y E24)

Los tres supuestos de §9 del ADR quedan fuera del alcance y se nombran con su estado, sin fallback a la regla general
y sin importe, en el orden en que los lista el ADR: efectos cambiarios (art. 14.2.d, párrafo segundo), renta vitalicia o
temporal (párrafo tercero) y pérdida de residencia (art. 14.3). La operación de las tres pruebas es la de referencia,
a plazo y con la opción ejercida, así que lo único que cambia es el hecho declarado. Los dos primeros son párrafos del art. 14.2.d y **solo se nombran si la
operación es a plazo** (ADR 060 §9, r2.4); los casos fuera del aplazamiento están en §11.

```catala
#[test]
declaration scope Test_E22_Efectos_Cambiarios_Transmitidos:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E22_Precedencia_Opcion_Antes_Que_Efectos_Cambiarios:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E23_Renta_Vitalicia_O_Temporal:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E24_Cambio_De_Residencia:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E22_Efectos_Cambiarios_Transmitidos:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  # Art. 14.2.d), párrafo segundo: el *scope* no recibe la fecha ni el importe de la transmisión.
  definition result.bills_of_exchange_transmitted_before_maturity equals true
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = BillsOfExchangeRuleNotModeled
  assertion result.outcome.amounts = Absent

scope Test_E22_Precedencia_Opcion_Antes_Que_Efectos_Cambiarios:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals Deferred_price_allocation.DeferredAllocationElection.ElectionNotAccredited
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals true
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # §3.3: la opción (paso 3) se nombra antes que los supuestos excluidos (paso 5).
  assertion result.outcome.allocation_status = Deferred_price_allocation.DeferredAllocationStatus.ElectionNotAccredited
  assertion result.outcome.amounts = Absent

scope Test_E23_Renta_Vitalicia_O_Temporal:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  # Art. 14.2.d), párrafo tercero: «En ningún caso tendrán este tratamiento».
  definition result.consideration_is_life_or_temporary_annuity equals true
  definition result.loses_residence_before_full_imputation equals false
  assertion result.outcome.allocation_status = LifeAnnuityConsiderationNotModeled
  assertion result.outcome.amounts = Absent

scope Test_E24_Cambio_De_Residencia:
  definition result.tax_year equals 2027
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $3,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2028-03-01| -- instalment_amount: $1,000.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2029-03-01| -- instalment_amount: $1,000.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  # Art. 14.3: exige el reglamento y el hecho del cambio de residencia, que no se modela aquí.
  definition result.loses_residence_before_full_imputation equals true
  assertion result.outcome.allocation_status = ResidencyChangeNotModeled
  assertion result.outcome.amounts = Absent
```

## 10. Caja separada (I7 y E20): la caja no mueve la renta

La operación es la de E2 (precio `$1,000.00`, renta `$1,000.00`, plazos de `$500.00` a `|2026-09-01|` y `|2027-03-02|`)
liquidada en 2026, donde `exigible_hasta(fin 2026) = $500.00` y la renta del año es `1.000,00 × 0,5 = $500.00` con
independencia de lo que se cobre.

- **Impago**: no se cobra nada (`collections` vacía). Caja del año `$0.00`; hueco `500,00 − 0,00 = $500.00` positivo.
- **Anticipo**: se cobran `$600.00` el `|2026-06-01|`, antes del vencimiento. Caja del año `$600.00`; hueco
  `500,00 − 600,00 = -$100.00`, negativo y **sin acotar a cero**.
- En los dos casos los tres importes de renta son los mismos que con el calendario de caja sin acreditar: `$500.00`,
  `$500.00` y `$500.00` (I7).
- La última prueba ejecuta las dos entradas en el mismo *scope* y compara los tres importes campo a campo.

```catala
#[test]
declaration scope Test_I7_Impago_No_Desplaza_La_Renta:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_I7_Anticipo_No_Adelanta_La_Renta:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_I7_Misma_Operacion_Con_Y_Sin_Caja:
  output sin_caja scope Deferred_price_allocation.DeferredPriceIncomeAllocation
  output con_caja scope Deferred_price_allocation.DeferredPriceIncomeAllocation
  internal renta_sin_caja_2026 content money
  internal renta_con_caja_2026 content money
  internal renta_sin_caja_acumulada content money
  internal renta_con_caja_acumulada content money
  internal renta_sin_caja_pendiente content money
  internal renta_con_caja_pendiente content money
```

```catala
scope Test_I7_Impago_No_Desplaza_La_Renta:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Renta 1.000,00 × 0,5 = $500.00; caja del año $0.00; hueco 500,00 − 0,00 = $500.00 (impago).
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $500.00
    -- income_pending_after_period: $500.00
    -- cash_collected_in_period: Present content $0.00
    -- cash_gap_through_period: Present content $500.00 })

scope Test_I7_Anticipo_No_Adelanta_La_Renta:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals true
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarAccredited
  definition result.collections equals
    [Deferred_price_allocation.PriceCollection { -- collection_date: |2026-06-01| -- collected_amount: $600.00 }]
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Renta igual: $500.00. Caja del año $600.00; hueco 500,00 − 600,00 = -$100.00 (anticipo).
  assertion result.outcome.allocation_status = DeferredAllocationComputed
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $500.00
    -- income_pending_after_period: $500.00
    -- cash_collected_in_period: Present content $600.00
    -- cash_gap_through_period: Present content -$100.00 })

scope Test_I7_Misma_Operacion_Con_Y_Sin_Caja:
  definition sin_caja.tax_year equals 2026
  definition sin_caja.total_income equals Present content $1,000.00
  definition sin_caja.total_price equals $1,000.00
  definition sin_caja.delivery_date equals |2026-03-01|
  definition sin_caja.temporal_imputation_imputed_tax_year equals 2026
  definition sin_caja.temporal_imputation_deferral_exceeds_one_year equals true
  definition sin_caja.election equals ElectionExercised
  definition sin_caja.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition sin_caja.cash_calendar equals CashCalendarNotAccredited
  definition sin_caja.collections equals []
  definition sin_caja.bills_of_exchange_transmitted_before_maturity equals false
  definition sin_caja.consideration_is_life_or_temporary_annuity equals false
  definition sin_caja.loses_residence_before_full_imputation equals false

  definition con_caja.tax_year equals 2026
  definition con_caja.total_income equals Present content $1,000.00
  definition con_caja.total_price equals $1,000.00
  definition con_caja.delivery_date equals |2026-03-01|
  definition con_caja.temporal_imputation_imputed_tax_year equals 2026
  definition con_caja.temporal_imputation_deferral_exceeds_one_year equals true
  definition con_caja.election equals ElectionExercised
  definition con_caja.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-02| -- instalment_amount: $500.00 }]
  definition con_caja.cash_calendar equals CashCalendarAccredited
  definition con_caja.collections equals
    [Deferred_price_allocation.PriceCollection { -- collection_date: |2026-06-01| -- collected_amount: $600.00 }]
  definition con_caja.bills_of_exchange_transmitted_before_maturity equals false
  definition con_caja.consideration_is_life_or_temporary_annuity equals false
  definition con_caja.loses_residence_before_full_imputation equals false

  definition renta_sin_caja_2026 equals
    match sin_caja.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_to_period
  definition renta_con_caja_2026 equals
    match con_caja.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_to_period
  definition renta_sin_caja_acumulada equals
    match sin_caja.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_through_period
  definition renta_con_caja_acumulada equals
    match con_caja.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_imputable_through_period
  definition renta_sin_caja_pendiente equals
    match sin_caja.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_pending_after_period
  definition renta_con_caja_pendiente equals
    match con_caja.outcome.amounts with pattern
    -- Absent: $0.00
    -- Present content a: a.income_pending_after_period

  # Las dos entradas publican importe y el estado es el de reparto.
  assertion sin_caja.outcome.allocation_status = DeferredAllocationComputed
  assertion con_caja.outcome.allocation_status = DeferredAllocationComputed
  # I7: los tres importes de renta son idénticos; lo único distinto es la caja.
  assertion renta_sin_caja_2026 = $500.00
  assertion renta_con_caja_2026 = $500.00
  assertion renta_sin_caja_2026 = renta_con_caja_2026
  assertion renta_sin_caja_acumulada = renta_con_caja_acumulada
  assertion renta_sin_caja_pendiente = renta_con_caja_pendiente
  # I8: sin caja acreditada no se publica ningún cero de caja.
  assertion sin_caja.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $500.00
    -- income_pending_after_period: $500.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })
  assertion con_caja.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $500.00
    -- income_imputable_through_period: $500.00
    -- income_pending_after_period: $500.00
    -- cash_collected_in_period: Present content $600.00
    -- cash_gap_through_period: Present content -$100.00 })
```

## 11. Supuestos excluidos sin plazo superior al año (r2.4)

Los dos primeros supuestos de §9 son párrafos del art. 14.2.d y, por el mismo razonamiento que la opción, **solo se
nombran si la operación es a plazo** (ADR 060 §9, r2.4). Fuera del aplazamiento manda el art. 14.1.c) aunque el hecho
esté declarado: la renta entera se imputa al año de la alteración y no se publica ningún estado de exclusión. La
pérdida de residencia (art. 14.3) **no** depende de esa condición y se sigue nombrando.

Operación no aplazada de las tres pruebas: precio `$1,000.00`, renta `$1,000.00`, plazos de `$500.00` a `|2026-09-01|`
y `|2027-03-01|` (último exactamente a un año de la entrega `|2026-03-01|`, así que
`temporal_imputation_deferral_exceeds_one_year = false`), ejercicio 2026 → importe `$1,000.00`, acumulado `$1,000.00`,
pendiente `$0.00`.

```catala
#[test]
declaration scope Test_E22_Efectos_Cambiarios_Sin_Plazo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E23_Renta_Vitalicia_Sin_Plazo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation

#[test]
declaration scope Test_E24_Cambio_De_Residencia_Sin_Plazo:
  output result scope Deferred_price_allocation.DeferredPriceIncomeAllocation
```

```catala
scope Test_E22_Efectos_Cambiarios_Sin_Plazo:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  # El hecho está declarado, pero el art. 14.2.d no llega a aplicarse: art. 14.1.c).
  definition result.bills_of_exchange_transmitted_before_maturity equals true
  definition result.consideration_is_life_or_temporary_annuity equals false
  definition result.loses_residence_before_full_imputation equals false
  # Renta entera en el año de la alteración: 1.000,00 / 1.000,00 / 0,00.
  assertion result.outcome.allocation_status = IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E23_Renta_Vitalicia_Sin_Plazo:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  # Renta vitalicia declarada sin plazo superior al año: tampoco se nombra la exclusión del párrafo tercero.
  definition result.consideration_is_life_or_temporary_annuity equals true
  definition result.loses_residence_before_full_imputation equals false
  # Renta entera en el año de la alteración: 1.000,00 / 1.000,00 / 0,00.
  assertion result.outcome.allocation_status = IncomeImputedAtAlterationYear
  assertion result.outcome.amounts = Present content (Deferred_price_allocation.DeferredAllocationAmounts {
    -- income_imputable_to_period: $1,000.00
    -- income_imputable_through_period: $1,000.00
    -- income_pending_after_period: $0.00
    -- cash_collected_in_period: Absent
    -- cash_gap_through_period: Absent })

scope Test_E24_Cambio_De_Residencia_Sin_Plazo:
  definition result.tax_year equals 2026
  definition result.total_income equals Present content $1,000.00
  definition result.total_price equals $1,000.00
  definition result.delivery_date equals |2026-03-01|
  definition result.temporal_imputation_imputed_tax_year equals 2026
  definition result.temporal_imputation_deferral_exceeds_one_year equals false
  definition result.election equals ElectionExercised
  definition result.instalments equals
    [Deferred_price_allocation.PriceInstalment { -- due_date: |2026-09-01| -- instalment_amount: $500.00 };
     Deferred_price_allocation.PriceInstalment { -- due_date: |2027-03-01| -- instalment_amount: $500.00 }]
  definition result.cash_calendar equals CashCalendarNotAccredited
  definition result.collections equals []
  definition result.bills_of_exchange_transmitted_before_maturity equals false
  definition result.consideration_is_life_or_temporary_annuity equals false
  # Art. 14.3: la exclusión no depende de la condición de plazo y se sigue nombrando.
  definition result.loses_residence_before_full_imputation equals true
  assertion result.outcome.allocation_status = ResidencyChangeNotModeled
  assertion result.outcome.amounts = Absent
```
