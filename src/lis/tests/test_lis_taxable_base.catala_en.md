> Using Lis_taxable_base

# Tests (Coder) — W4-IS-07 Base imponible certificada, renta de la operación a plazos y ordinal 2.º del art. 11.3.1.º

Cubre los tres `scope` del módulo con casos calculados a mano desde el texto fijado de los arts. 10,
11, 26.1 y 28 de la LIS (`sources/lis_27_2014/2026/BOE-A-2014-12328.md`), sobre la `catala-metadata`
congelada con huella `e3b42581398017f758ad01835602996486555a508c17f701a1ac22211a0d25d4` (revisiones
r6 y r7 del 2026-12-15: la materialidad del ordinal 2.º del art. 11.3.1.º se decide entre períodos
impositivos, la evidencia de cuotas tiene que ser exactamente el conjunto afectado y la pertenencia de cada
fecha a su período se declara por ramas —dentro, después o antes del período calculado—; ADR 038 §18 y
§18.1).

Umbrales y clases del backlog:

- **`$0`.** Se prueba en `$0.00` y en `$0.01`, en las tres magnitudes donde el ticket lo declara: la
  base imponible del art. 10.1 (base que se anula y base de un céntimo), la contraprestación total del
  art. 11.4 como divisor (`zero_divisor`) y el importe del ítem del art. 11.3.1.º. Los cobros exigibles
  cero de un período se prueban con la operación de un céntimo, cuyo acumulado del primer cierre es
  `$0.00` y su renta del período también.
- **`1 año`.** El corte del art. 11.4, párrafo segundo, se prueba en el aniversario exacto del devengo
  con `Date.add_round_down` (no es una operación a plazos), un día más (sí lo es) y un día menos (no lo
  es), con los cierres a fin de mes (`boundary_dates`).
- **`negative_money`.** La base imponible negativa que conserva el signo (art. 10.1 con el art. 26.1) y
  una renta de operación negativa, que se imputa con su signo y sin suelo en cero.
- **`empty_and_singleton_list`.** Lista de correcciones vacía, de vencimientos vacía y de un solo
  vencimiento, y evidencia de cuotas y períodos afectados vacía.
- **`zero_divisor`.** `total_consideration` en `$0.00`: no hay cociente y el estado es
  `NotADeferredPriceOperation`, sin `$0.00` que pueda pasar por renta.
- **Frontera de período impositivo del art. 11.3.1.º.** La materialidad del par asimétrico del párrafo
  segundo se decide por período impositivo y no por fecha: con el devengo y el registro contable dentro
  del mismo período que se calcula —gasto e ingreso, los dos casos— no hay excepción que acreditar y el
  ítem se imputa por la regla general; con el devengo en el cierre del período anterior y el registro en
  el calculado, la excepción sigue siendo material y opera. Los tres casos son la frontera del defecto
  corregido en la r5 y el control de que la corrección no se lleva por delante la materialidad real. La
  r6 y r7 añaden las fronteras del cierre declarado en sus tres ramas —la fecha dentro del período
  calculado con su cierre, la fecha posterior con un cierre posterior, y los cierres imposibles: anterior a
  su propia fecha, metido entre el cierre anterior y el que se calcula, o posterior al que se calcula con
  una fecha que no lo es—, el período impositivo que no coincide con el año natural, y el par de la
  evidencia ajena: con la fila de un ejercicio que no es de ninguno de los dos, la deducción de período no
  se mueve.

Los dos períodos del ejemplo del ADR 038 §4 bis están aquí y encajan con la base: resultado contable
`$400.00` con ajuste `-$200.00` da base `$200.00` en Y, y resultado contable `$0.00` con ajuste
`+$200.00` da base `$200.00` en Y+1. El ajuste que publica la operación a plazos es `-$200.00` en Y y
`+$200.00` en Y+1: la suma de la serie es cero y no se ha duplicado la renta. Con la diferencia de
valoración de `W4-IS-04` en la lista el residuo de la base es exactamente esa diferencia.

## 1. `LisTaxableBase` (art. 10.1 y 10.3)

### `Test_W4IS07_Base_Certificada_Periodo_Y`

Periodo Y del ejemplo del ADR 038 §4 bis: el resultado contable de `$400.00` ya incluye la renta de
la operación a plazos y la corrección es el ajuste de imputación de `-$200.00`, de modo que la renta
del período antes de la compensación es `$200.00` y la base también. Sumar la renta fiscal —`$200.00`—
en lugar del delta daría `$600.00`, que es la duplicación que el contrato prohíbe.

```catala
#[test]
declaration scope Test_W4IS07_Base_Certificada_Periodo_Y:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Certificada_Periodo_Y:
  definition result.accounting_result equals $400.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts { -- income_before_loss_offset: $200.00 -- taxable_base: $200.00 })
```

### `Test_W4IS07_Base_Certificada_Periodo_Y_Mas_1`

Periodo Y+1 del mismo ejemplo: no hay resultado contable nuevo y el ajuste es `+$200.00`. La suma de
los dos ajustes de la serie es cero y la renta total imputada —`$400.00`— es la que la operación
generó, sin duplicación y sin períodos que absorban un residuo.

```catala
#[test]
declaration scope Test_W4IS07_Base_Certificada_Periodo_Y_Mas_1:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Certificada_Periodo_Y_Mas_1:
  definition result.accounting_result equals $0.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $200.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts { -- income_before_loss_offset: $200.00 -- taxable_base: $200.00 })
```

### `Test_W4IS07_Base_Con_Ajuste_De_Valoracion`

Delta de imputación más la diferencia de valoración de los arts. 16 a 18 —que publica `W4-IS-04`—:
los dos conceptos entran como correcciones distintas y el residuo de la serie de ajustes es
exactamente el de valoración (`$50.00`), no el delta (ADR 038 §4 bis y §13 bis).

```catala
#[test]
declaration scope Test_W4IS07_Base_Con_Ajuste_De_Valoracion:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Con_Ajuste_De_Valoracion:
  definition result.accounting_result equals $400.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 };
     Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: $50.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts { -- income_before_loss_offset: $250.00 -- taxable_base: $250.00 })
```

### `Test_W4IS07_Base_Igual_A_Cero`

Frontera inferior del umbral `$0`: con un resultado contable de `$200.00` y una corrección de
`-$200.00` la renta del período y la base son `$0.00`, y el `$0.00` es una cifra determinada, no un
hueco: el estado es el determinado y el bloque de importes está presente.

```catala
#[test]
declaration scope Test_W4IS07_Base_Igual_A_Cero:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Igual_A_Cero:
  definition result.accounting_result equals $200.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts { -- income_before_loss_offset: $0.00 -- taxable_base: $0.00 })
```

### `Test_W4IS07_Base_Un_Centimo`

Frontera superior del umbral `$0`: la base es `$0.01` y se conserva el céntimo, sin acotar en cero.
Una suma de `money` no redondea, así que el importe es exacto.

```catala
#[test]
declaration scope Test_W4IS07_Base_Un_Centimo:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Un_Centimo:
  definition result.accounting_result equals $200.01
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts { -- income_before_loss_offset: $0.01 -- taxable_base: $0.01 })
```

### `Test_W4IS07_Base_Negativa_Sin_Ajustes`

`negative_money` y lista de correcciones vacía: la base imponible es negativa y el signo se conserva
(ADR 003 §4.1). El art. 26.1 habla de «bases imponibles negativas» que se compensan en períodos
siguientes, de modo que acotar la base en `$0.00` sería inventar una regla que el art. 10.1 no tiene.

```catala
#[test]
declaration scope Test_W4IS07_Base_Negativa_Sin_Ajustes:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Negativa_Sin_Ajustes:
  definition result.accounting_result equals -$1,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts { -- income_before_loss_offset: -$1,000.00 -- taxable_base: -$1,000.00 })
```

### `Test_W4IS07_Base_Compensacion_Acotada`

La compensación entra ya con el límite del art. 26.1 aplicado por su dueño (`W4-IS-05`): este scope
no lo recalcula ni lo presume, solo resta. La renta del período antes de la compensación queda a la
vista para que el consumidor pueda auditar la resta.

```catala
#[test]
declaration scope Test_W4IS07_Base_Compensacion_Acotada:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Compensacion_Acotada:
  definition result.accounting_result equals $1,000.00
  definition result.tax_adjustments equals []
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $600.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.BaseDeterminedFromCertifiedInputs
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisTaxableBaseAmounts { -- income_before_loss_offset: $1,000.00 -- taxable_base: $400.00 })
```

### `Test_W4IS07_Base_Agregado_Incompleto`

El llamador declara que al agregado de correcciones le falta alguna de las que publican `W4-IS-01` a
`W4-IS-04`: aunque los números estén, la base no se publica y el bloque es `Absent` (ADR 038 §17.2).
Ningún consumidor puede leer un `$0.00` en su lugar.

```catala
#[test]
declaration scope Test_W4IS07_Base_Agregado_Incompleto:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Agregado_Incompleto:
  definition result.accounting_result equals $600.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedIncomplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals LossOffsetLimitCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.AdjustmentsNotCertifiedComplete
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Base_Limite_No_Acreditado`

El agregado está completo pero la compensación no acredita que su importe venga de `LisLossOffset` con
el límite del art. 26.1 ya aplicado (`ADR 025 §2`): sin esa acreditación no hay base, y el estado lo
dice en vez de devolver una cifra que parezca validada.

```catala
#[test]
declaration scope Test_W4IS07_Base_Limite_No_Acreditado:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Limite_No_Acreditado:
  definition result.accounting_result equals $600.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedComplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals
    Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.LossOffsetLimitNotCertified
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Base_Dos_Certificaciones_Incompletas`

Con las dos certificaciones incompletas el estado publica la del agregado de correcciones, que es la
que el llamador puede completar con su propia lista; el orden está documentado en el `scope` y no
cambia el hecho de que no hay importe.

## 2. `LisDeferredPriceOperation` (art. 11.4, párrafos primero a tercero)

```catala
#[test]
declaration scope Test_W4IS07_Base_Dos_Certificaciones_Incompletas:
  output result scope Lis_taxable_base.LisTaxableBase

scope Test_W4IS07_Base_Dos_Certificaciones_Incompletas:
  definition result.accounting_result equals $600.00
  definition result.tax_adjustments equals
    [Lis_taxable_base.LisTaxAdjustment { -- adjustment_amount: -$200.00 }]
  definition result.adjustments_certification equals AdjustmentsCertifiedIncomplete
  definition result.prior_period_loss_offset equals $0.00
  definition result.loss_offset_limit_certification equals
    Lis_taxable_base.LisLossOffsetLimitCertification.LossOffsetLimitNotCertified
  assertion result.outcome.base_status = Lis_taxable_base.LisTaxableBaseStatus.AdjustmentsNotCertifiedComplete
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Periodo_Y`

Coste distinto de cero: la contraprestación es `$1,000.00` y la renta de la operación `$400.00`.
Vencimientos de `$500.00` a `|2026-06-30|` y `|2027-06-30|`, devengo de la operación `|2025-12-31|` y
cierre del período `|2026-12-31|`. Los cobros exigibles hasta el cierre son `$500.00`, la proporción es
el 50 por ciento y la renta imputable acumulada `$200.00`. Lo contabilizado en el período es `$400.00`
—la renta entera se reconoció en la venta—, así que el ajuste es `$200.00 − $400.00 = -$200.00` y no
`$200.00`. Es la primera mitad del ejemplo del ADR 038 §4 bis.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Periodo_Y:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Periodo_Y:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $400.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: $200.00 -- pending_rent_not_integrated: $200.00 -- tax_adjustment_amount: -$200.00 })
```

### `Test_W4IS07_Diferido_Periodo_Y_Mas_1`

Segundo período de la misma operación: el acumulado hasta `|2027-12-31|` es el 100 por cien de la
renta (`$400.00`) y el acumulado anterior era `$200.00`, así que la renta del período es `$200.00` y no
los `$400.00` acumulados. No se contabilizó nada en el período, de modo que el ajuste es `+$200.00` y la
suma de la serie de ajustes es cero.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Periodo_Y_Mas_1:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Periodo_Y_Mas_1:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: $200.00 -- pending_rent_not_integrated: $0.00 -- tax_adjustment_amount: $200.00 })
```

### `Test_W4IS07_Diferido_Periodo_Y_Mas_2`

Tercer período: la renta ya está imputada entera y el período publica `$0.00` de renta, `$0.00` de
pendiente y `$0.00` de ajuste. La suma `$200.00 + $200.00 + $0.00` telescopa exactamente al último
acumulado, sin céntimos que absorba el período de cierre.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Periodo_Y_Mas_2:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Periodo_Y_Mas_2:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2028-12-31|
  definition result.previous_period_end_date equals |2027-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: $0.00 -- pending_rent_not_integrated: $0.00 -- tax_adjustment_amount: $0.00 })
```

### `Test_W4IS07_Diferido_Frontera_Anio_Exacto`

Frontera del año en el punto exacto: `Date.add_round_down of |2025-12-31|, 1 year` es
`|2026-12-31|`, y el párrafo segundo exige que el período transcurrido sea «superior al año», así que
con el vencimiento justo en el aniversario la operación no es a plazos (`boundary_dates`). No hay
importe y el criterio publicado es el del devengo, que es el único que el núcleo puede afirmar para una
operación que no entra en el art. 11.4.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Frontera_Anio_Exacto:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Frontera_Anio_Exacto:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-12-31| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = NotADeferredPriceOperation
  assertion result.outcome.imputation_criterion = AccrualNotADeferredOperation
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Frontera_Anio_Un_Dia_Mas`

Un día más que el aniversario: la operación sí es a plazos y el período imputa la mitad de la renta
(`$500.00` exigibles de `$1,000.00`). Sin renta contabilizada en el período, el ajuste es la renta
fiscal del período, `+$200.00`.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Frontera_Anio_Un_Dia_Mas:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Frontera_Anio_Un_Dia_Mas:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-01-01| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-01-01|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: $200.00 -- pending_rent_not_integrated: $200.00 -- tax_adjustment_amount: $200.00 })
```

### `Test_W4IS07_Diferido_Frontera_Anio_Un_Dia_Menos`

Un día menos que el aniversario: tampoco es una operación a plazos. La frontera se cierra por los
dos lados con el mismo cómputo del ADR 003 §2.1.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Frontera_Anio_Un_Dia_Menos:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Frontera_Anio_Un_Dia_Menos:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-12-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2026-12-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = NotADeferredPriceOperation
  assertion result.outcome.imputation_criterion = AccrualNotADeferredOperation
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Divisor_Cero`

`zero_divisor`: con `total_consideration` de `$0.00` no hay cobros que repartir y la proporción no
se calcula; el estado es `NotADeferredPriceOperation` y no hay `$0.00` que pueda pasar por renta
(ADR 038 §10.5).

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Divisor_Cero:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Divisor_Cero:
  definition result.total_consideration equals $0.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals []
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = NotADeferredPriceOperation
  assertion result.outcome.imputation_criterion = AccrualNotADeferredOperation
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Contraprestacion_Un_Centimo`

Frontera `$0.01` con cobros exigibles cero en el período: el único vencimiento es posterior al
cierre, la proporción es el 0 por ciento y la renta del período es `$0.00` —una cifra determinada— con
`$0.01` pendiente de integrar. El céntimo no se redondea a nada.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Contraprestacion_Un_Centimo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Contraprestacion_Un_Centimo:
  definition result.total_consideration equals $0.01
  definition result.operation_rent equals $0.01
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $0.01 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: $0.00 -- pending_rent_not_integrated: $0.01 -- tax_adjustment_amount: $0.00 })
```

### `Test_W4IS07_Diferido_Lista_Vacia`

`empty_and_singleton_list`, extremo vacío: una lista de vencimientos vacía suma `$0.00` y no
reparte una contraprestación de `$1,000.00`. El estado lo publica en vez de devolver una renta cero.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Lista_Vacia:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Lista_Vacia:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals []
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeferredPriceInputsIncoherent
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Un_Solo_Vencimiento`

`empty_and_singleton_list`, extremo de un elemento: un solo pago, exigible después del cierre del
período, deja la renta del período en `$0.00` y los `$400.00` enteros pendientes.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Un_Solo_Vencimiento:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Un_Solo_Vencimiento:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $1,000.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: $0.00 -- pending_rent_not_integrated: $400.00 -- tax_adjustment_amount: $0.00 })
```

### `Test_W4IS07_Diferido_Suma_Incoherente`

Los vencimientos suman `$900.00` y la contraprestación es `$1,000.00`: el calendario no reparte la
contraprestación entera y el estado es `DeferredPriceInputsIncoherent`. El tope del 100 por cien no
convierte la entrada en una cifra publicable (ADR 038 §3 y §10.6).

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Suma_Incoherente:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Suma_Incoherente:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $400.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeferredPriceInputsIncoherent
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Vencimiento_Antes_Del_Devengo`

Un vencimiento anterior al devengo de la operación describe una operación que no existe: el estado
publica la incoherencia y no hay importe.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Vencimiento_Antes_Del_Devengo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Vencimiento_Antes_Del_Devengo:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2025-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeferredPriceInputsIncoherent
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Vencimientos_Desordenados`

La lista trae los dos vencimientos en orden decreciente: la del primer período no es el reparto de
una operación a plazos y el estado lo declara en vez de sumarlos como si el orden diese igual.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Vencimientos_Desordenados:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Vencimientos_Desordenados:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeferredPriceInputsIncoherent
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Ultimo_Plazo_No_Es_El_Maximo`

El llamador declara como último plazo `|2027-06-30|`, que no es el máximo de la lista: el corte del
año se estaría midiendo sobre una fecha que no es la de la operación, así que el estado es
`DeferredPriceInputsIncoherent`.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Ultimo_Plazo_No_Es_El_Maximo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Ultimo_Plazo_No_Es_El_Maximo:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-12-31| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeferredPriceInputsIncoherent
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Renta_Negativa`

`negative_money`: una renta de operación de `-$400.00` se imputa negativa, sin suelo en cero, y el
pendiente de integrar también es negativo. La contraprestación es positiva y la proporción es el 50 por
ciento: el signo de la renta no altera el reparto (ADR 003 §4.1 y ADR 038 §10.4).

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Renta_Negativa:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Renta_Negativa:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals -$400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: -$200.00 -- pending_rent_not_integrated: -$200.00 -- tax_adjustment_amount: -$200.00 })
```

### `Test_W4IS07_Diferido_Componente_Financiero`

El precio aplazado tiene componente financiero explícito o implícito: el núcleo no lo reparte y no
da cifra (O-1, `W4-IS-10`). El componente financiero no se cuela en `operation_rent` ni infla el
denominador.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Componente_Financiero:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Componente_Financiero:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals true
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = FinancialComponentNotSeparable
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Opcion_Devengo`

La entidad ha decidido aplicar el criterio del devengo: la forma, el plazo y la irrevocabilidad de
la opción no están en el texto fijado, así que el estado es `AccrualElectionNotAccredited` y no hay
importe (O-3). No se presume el criterio ni se publica como criterio de imputación.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Opcion_Devengo:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Opcion_Devengo:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals true
  definition result.early_realisation_date equals Absent
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = AccrualElectionNotAccredited
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Anticipo_Parcial`

Endoso, descuento o cobro anticipado que no alcanza a todos los importes aplazados: el párrafo
tercero no fija el reparto y el contrato no lo inventa (O-4). Sin cifra.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Anticipo_Parcial:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Anticipo_Parcial:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2026-09-30|
  definition result.early_realisation_covers_all_deferred_amounts equals false
  assertion result.outcome.outcome_status = PartialEarlyRealisationNotDeterminable
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Absent
```

### `Test_W4IS07_Diferido_Anticipo_Total`

El suceso alcanza a todos los importes aplazados: se entiende obtenida toda la renta pendiente en el
período del suceso, `$400.00`, y queda `$0.00` pendiente. El importe del endoso no entra en el cálculo.

```catala
#[test]
declaration scope Test_W4IS07_Diferido_Anticipo_Total:
  output result scope Lis_taxable_base.LisDeferredPriceOperation

scope Test_W4IS07_Diferido_Anticipo_Total:
  definition result.total_consideration equals $1,000.00
  definition result.operation_rent equals $400.00
  definition result.accounting_rent_in_period equals $0.00
  definition result.instalments equals
    [Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2026-06-30| };
     Lis_taxable_base.LisDeferredInstalment { -- instalment_amount: $500.00 -- instalment_due_date: |2027-06-30| }]
  definition result.operation_accrual_date equals |2025-12-31|
  definition result.last_or_only_instalment_due_date equals |2027-06-30|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.deferred_price_has_financial_component equals false
  definition result.entity_applies_accrual_criterion equals false
  definition result.early_realisation_date equals Present content |2026-09-30|
  definition result.early_realisation_covers_all_deferred_amounts equals true
  assertion result.outcome.outcome_status = DeterministicRentComputed
  assertion result.outcome.imputation_criterion = DueInstalmentsOfDeferredPrice
  assertion result.outcome.amounts = Present content (Lis_taxable_base.LisDeferredRentAmounts { -- period_rent: $400.00 -- pending_rent_not_integrated: $0.00 -- tax_adjustment_amount: $400.00 })
```

### `Test_W4IS07_Diferido_Anticipo_Total_Periodo_Posterior`

El período siguiente al suceso total no vuelve a imputar la renta: el acumulado ya era el 100 por
ciento, la renta del período es `$0.00` y el ajuste también. Es la prueba de que el suceso no se cuenta
dos veces.

## 3. `LisAccountingImputation` (art. 11.3.1.º, párrafos primero y segundo)

La revisión r6 (ADR 038 §18) cambia la materialidad de este `scope`: lo que el párrafo segundo compara es
el PERÍODO IMPOSITIVO y no la fecha, así que cada fecha entra con el cierre del período al que
pertenece —`accrual_period_end_date` y `accounting_record_period_end_date`— y el conjunto afectado
(`affected_period_ends`) es un interno derivado de los dos cierres que el llamador ya no declara. Con los
dos cierres iguales no hay excepción del párrafo segundo ni prueba de cuotas que aportar; con cierres
distintos y el par asimétrico, la evidencia tiene que ser exactamente el conjunto afectado y la prueba se
calcula solo sobre esas comparaciones.

La revisión r7 (§18.1) escribe la pertenencia al período por ramas, porque del período que se calcula solo
se conocen su cierre y el anterior. La fecha que cae en `(previous_period_end_date, period_end_date]`
lleva el cierre del período calculado; la fecha posterior al período calculado lleva un cierre posterior a
`period_end_date` —es el período en el que el gasto se registra más tarde, el supuesto que el párrafo
segundo nombra—; y en el resto el cierre no es posterior a `previous_period_end_date` ni anterior a la
propia fecha. Un cierre anterior a su propia fecha, un cierre metido en el hueco entre el cierre anterior y
el que se calcula, un cierre posterior al que se calcula para una fecha que no lo es, o un cierre que no
es posterior cuando la fecha sí lo es, devuelven `ImputationDatesIncoherent` con `determination` `Absent`.

El ítem que se devenga en el período que se calcula y se contabiliza en uno posterior tiene aquí sus dos
períodos: en el del devengo publica `ImputedInAnotherPeriod` con deducción `$0.00` —la excepción lo lleva
al período del registro— y en el del registro contable deduce el importe con
`ImputedInPeriodByAccountingRecord`. El par `Gasto_Registrado_En_Periodo_Posterior` /
`Gasto_En_El_Periodo_Del_Registro` recorre los dos y su suma es el importe del ítem, no el doble. Los casos
que la r5 tenía para el registro contabilizado antes y después se conservan con sus aserciones de
calificación y de estado de la excepción.

Los dos hallazgos de la revisión #66 tienen su regresión aquí: A-1 en
`Gasto_Dos_Fechas_Fuera_En_El_Mismo_Periodo` —dos fechas fuera del período calculado y en el mismo
período, sin prueba que aportar y con el ítem en otro período— y A-3 en
`Gasto_Registrado_En_Periodo_Posterior_Con_Periodo_Aliado` y `Evidencia_Con_Periodo_Aliado`, donde la
fila de un ejercicio ajeno con cuota inferior no puede mover la deducción de período.

### `Test_W4IS07_Ordinal2_Gasto_Contabilizado_Despues_Prueba_Positiva`

Gasto devengado en `|2025-11-30|`, en el período que cierra el `|2025-12-31|`, y contabilizado en
`|2026-03-31|`, en el que cierra el `|2026-12-31|`: es el par asimétrico del párrafo segundo, con
registro en la cuenta de pérdidas y ganancias y la prueba de no tributación inferior acreditada período a
período por las cuotas de los dos períodos afectados —todas las cuotas del registro contable son iguales
o superiores—. La excepción opera y el gasto se imputa en el período del registro contable,
`|2026-12-31|`, que es el que se está calculando.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Contabilizado_Despues_Prueba_Positiva:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Contabilizado_Despues_Prueba_Positiva:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $1,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccountingRecord -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Gasto_Dos_Fechas_Fuera_En_El_Mismo_Periodo`

Regresión del hallazgo A-1 de la revisión #66. Gasto de `$1,000.00` devengado el `|2024-11-15|` y
registrado el `|2024-12-20|`, los dos en el período impositivo que cierra el `|2024-12-31|`, y evaluado
en el período que cierra el `|2026-12-31|` (anterior `|2025-12-31|`). Las dos fechas caen fuera del
período que se calcula y en el MISMO período impositivo, así que sus dos cierres son iguales y el
conjunto afectado tiene un solo elemento: no hay excepción del párrafo segundo que acreditar, no se pide
prueba de cuotas y decide la regla general del apartado 1, que imputa el ítem en el período de su devengo
—otro— y no en el que se calcula. El contrato lo determina con `ImputedInAnotherPeriod` y deducción
`$0.00`; antes de la r6 comparaba fechas sueltas, no podía saber que las dos caían en el mismo período y
devolvía `ImputationEvidenceIncomplete` con `determination` `Absent`.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Dos_Fechas_Fuera_En_El_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Dos_Fechas_Fuera_En_El_Mismo_Periodo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accrual_period_end_date equals |2024-12-31|
  definition result.accounting_record_date equals |2024-12-20|
  definition result.accounting_record_period_end_date equals |2024-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInAnotherPeriod -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Ingreso_Dos_Fechas_Fuera_En_El_Mismo_Periodo`

La misma frontera del hallazgo A-1 en la dirección del ingreso, que es la que antes disparaba el par
asimétrico con más facilidad: ingreso de `$500.00` devengado el `|2024-11-15|` y registrado el
`|2024-12-20|`, los dos en el período que cierra el `|2024-12-31|`, y evaluado en el que cierra el
`|2026-12-31|`. Con los dos cierres iguales no hay «ingreso imputado en un período impositivo anterior»:
no hay excepción ni prueba que aportar, y el ingreso se integra en el período de su devengo, que no es
éste.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Ingreso_Dos_Fechas_Fuera_En_El_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Ingreso_Dos_Fechas_Fuera_En_El_Mismo_Periodo:
  definition result.item_is_expense equals false
  definition result.item_amount equals $500.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accrual_period_end_date equals |2024-12-31|
  definition result.accounting_record_date equals |2024-12-20|
  definition result.accounting_record_period_end_date equals |2024-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInAnotherPeriod -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Evidencia_Exacta_Determina`

Control del hallazgo A-3, sin la fila ajena: el caso material de siempre —gasto devengado el
`|2025-11-30|` en el período que cierra el `|2025-12-31|` y contabilizado el `|2026-03-31|` en el que
cierra el `|2026-12-31|`, evaluado en este último—, con una comparación por cada período afectado y
ninguna de más. La prueba está completa, no hay cuota inferior siguiendo el registro contable, la
excepción del párrafo segundo opera y el gasto se deduce en el período del registro contable. Es el
término de comparación de `Evidencia_Con_Periodo_Aliado`: los mismos datos con una fila de más.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Evidencia_Exacta_Determina:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Evidencia_Exacta_Determina:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $90.00 -- quota_under_accounting_record: $100.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $1,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccountingRecord -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Evidencia_Con_Periodo_Aliado`

Regresión del hallazgo A-3 de la revisión #66, con los mismos datos que
`Evidencia_Exacta_Determina` y una fila de más: la comparación del período `|2027-12-31|`, que no es de
ninguno de los dos cierres afectados, con cuota inferior siguiendo el registro contable (`$10.00` frente
a `$50.00` por los apartados anteriores). Esa cuota no puede mover la deducción de período: la evidencia
tiene que ser exactamente el conjunto afectado, el estado es `ImputationEvidenceIncomplete` con
`determination` `Absent` y la prueba no se publica como superada. Antes de la r6 la prueba recorría toda
la lista, encontraba la cuota inferior del ejercicio ajeno y publicaba `ProvenLowerTaxation`, con lo que
la excepción del párrafo segundo quedaba rechazada por la cuota de un período que no es de ninguno de los
dos.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Evidencia_Con_Periodo_Aliado:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Evidencia_Con_Periodo_Aliado:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $90.00 -- quota_under_accounting_record: $100.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2027-12-31| -- quota_under_preceding_apartados: $50.00 -- quota_under_accounting_record: $10.00 }]
  assertion result.outcome.outcome_status = ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Gasto_Excepcion_Opera_Fuera_Del_Periodo`

Gasto devengado el `|2024-11-15|`, en el período que cierra el `|2024-12-31|`, y contabilizado el
`|2025-03-31|`, en el que cierra el `|2025-12-31|` —el período anterior al que se calcula—. La excepción
del párrafo segundo opera, con la prueba de no tributación inferior de los dos períodos afectados, pero
el período del registro contable no es el que se calcula: aquí no se integra nada y el importe del
período es `$0.00`. Recorriendo los dos períodos afectados el importe aparece en uno solo: no hay doble
imputación.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Excepcion_Opera_Fuera_Del_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Excepcion_Opera_Fuera_Del_Periodo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accrual_period_end_date equals |2024-12-31|
  definition result.accounting_record_date equals |2025-03-31|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2024-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInAnotherPeriod -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Gasto_Prueba_Negativa`

Prueba negativa: la cuota del período `|2026-12-31|` siguiendo el registro contable es `$80.00` y la
de los apartados anteriores `$90.00`, de modo que seguir el registro contable tributa menos y la
excepción no opera. El gasto se imputa por su devengo, en el período que cierra el `|2025-12-31|`, y el
estado de la excepción publica el motivo del rechazo, que no es el mismo que la ausencia de prueba.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Prueba_Negativa:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Prueba_Negativa:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $90.00 -- quota_under_accounting_record: $80.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInAnotherPeriod -- exception_status: AccountingRecordExceptionRejectedLowerTaxation })
```

### `Test_W4IS07_Ordinal2_Periodo_Ausente`

La evidencia trae una sola comparación, la del período `|2026-12-31|`, y falta la del período del
devengo, `|2025-12-31|`. El período ausente no se suple con otro: §17.9 prevalece sobre la lectura
conservadora de §8.c y el contrato publica `ImputationEvidenceIncomplete` con la determinación `Absent`,
sin presumir la regla general ni publicar una cifra.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Periodo_Ausente:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Periodo_Ausente:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $90.00 -- quota_under_accounting_record: $100.00 }]
  assertion result.outcome.outcome_status = ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Periodo_Aliado_Solo`

`empty_and_singleton_list`, y la evidencia que solo trae un período ajeno: la única comparación es del
período `|2028-12-31|`, que no es de ninguno de los dos cierres afectados. Faltan las dos comparaciones
afectadas y sobra la ajena, de modo que la prueba no está completa y el estado es
`ImputationEvidenceIncomplete` con `determination` `Absent`, aunque la cuota ajena sea inferior.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Periodo_Aliado_Solo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Periodo_Aliado_Solo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2028-12-31| -- quota_under_preceding_apartados: $5,000.00 -- quota_under_accounting_record: $100.00 }]
  assertion result.outcome.outcome_status = ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Periodo_Repetido`

Período repetido: dos comparaciones del mismo cierre no son dos períodos comparados. Falla la
distinción de los períodos de la evidencia y también la cobertura del `|2026-12-31|`, y el estado es
`ImputationEvidenceIncomplete`.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Periodo_Repetido:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Periodo_Repetido:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Sin_Evidencia`

`empty_and_singleton_list`, extremo vacío de la evidencia: la excepción es material y no hay ninguna
cuota comparada. `ProofNotAvailable` es un estado propio de la prueba y no se transforma en la prueba
negativa.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Sin_Evidencia:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Sin_Evidencia:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Ingreso_Contabilizado_Despues`

Ingreso devengado el `|2025-11-30|`, en el período que cierra el `|2025-12-31|`, y contabilizado
después, el `|2026-03-31|`, en el que cierra el `|2026-12-31|`: la excepción del párrafo segundo solo
alcanza al gasto contabilizado después y al ingreso contabilizado antes, así que en esta dirección manda
la regla general y la falta de evidencia no impide determinar el período. El ingreso se integra por su
devengo, en el período anterior, y aquí no hay importe.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Ingreso_Contabilizado_Despues:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Ingreso_Contabilizado_Despues:
  definition result.item_is_expense equals false
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInAnotherPeriod -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Ingreso_Contabilizado_Antes`

La otra dirección del par asimétrico: ingreso devengado el `|2026-03-31|`, en el período que se
calcula, y contabilizado antes, el `|2025-11-30|`, en el que cierra el `|2025-12-31|`, con la prueba de no
tributación inferior superada. La excepción adelanta el ingreso al período del registro contable, que es
uno anterior: en el período que se calcula no se integra nada y el importe es `$0.00`.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Ingreso_Contabilizado_Antes:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Ingreso_Contabilizado_Antes:
  definition result.item_is_expense equals false
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2025-11-30|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInAnotherPeriod -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Ingreso_Prueba_Negativa_Integra_Por_Devengo`

Ingreso devengado el `|2026-03-31|`, en el período que se calcula, y contabilizado antes, el
`|2025-11-30|`, con una cuota inferior siguiendo el registro contable en el período calculado (`$80.00`
frente a `$90.00`): la prueba negativa rechaza la excepción del párrafo segundo y el ingreso se integra
por su devengo, en el período que se calcula. El importe del período es el del ítem y el estado de la
excepción publica el motivo del rechazo.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Ingreso_Prueba_Negativa_Integra_Por_Devengo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Ingreso_Prueba_Negativa_Integra_Por_Devengo:
  definition result.item_is_expense equals false
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-03-31|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2025-11-30|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $90.00 -- quota_under_accounting_record: $80.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $1,000.00 -- imputation_outcome: ImputedInPeriodByAccrual -- exception_status: AccountingRecordExceptionRejectedLowerTaxation })
```

### `Test_W4IS07_Ordinal2_Gasto_No_Registrado`

Un gasto que no se ha imputado contablemente no es deducible (art. 11.3.1.º, párrafo primero), y no
hay importe deducible en el período. El estado de la excepción no es un rechazo por la prueba: la
excepción simplemente no es aplicable.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_No_Registrado:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_No_Registrado:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals NotRecordedInAccounts
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2025-11-30|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ExpenseNotDeductible -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Gasto_En_Reservas_Sin_Norma`

Registro en una cuenta de reservas que no está amparada por una norma legal o reglamentaria: no
cumple el requisito del párrafo primero y el gasto no es deducible.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_En_Reservas_Sin_Norma:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_En_Reservas_Sin_Norma:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ReserveAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2025-11-30|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ExpenseNotDeductible -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Gasto_En_Reservas_Con_Norma`

El registro en reservas lo establece una norma legal o reglamentaria, así que cumple el requisito del
párrafo primero y el ítem entra en el par asimétrico como cualquier gasto contabilizado en un período
posterior al del devengo.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_En_Reservas_Con_Norma:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_En_Reservas_Con_Norma:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ReserveAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals true
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $1,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccountingRecord -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Amortizable_Libremente`

La excepción del párrafo primero para los elementos patrimoniales que puedan amortizarse libremente o
de forma acelerada: el gasto es deducible aunque no esté registrado, se imputa por su devengo y el
requisito de registro no se exige.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Amortizable_Libremente:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Amortizable_Libremente:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals NotRecordedInAccounts
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals true
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2025-11-30|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2025-12-31|
  definition result.previous_period_end_date equals |2024-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $1,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccrual -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Fechas_Incoherentes`

Los dos cierres de período coinciden, así que no hay período que calcular: el estado es
`ImputationDatesIncoherent` y `determination` es `Absent`. La incoherencia de fechas se declara antes que
cualquier otra cosa, porque sin período no hay nada que comparar.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Fechas_Incoherentes:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Fechas_Incoherentes:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDatesIncoherent
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Cierre_Anterior_A_Su_Fecha`

Cierre declarado incoherente, primer caso: el devengo es del `|2024-11-15|` y se declara en un período
que cierra el `|2024-06-30|`, es decir, antes de la propia fecha. Ese período no existe para una fecha de
noviembre y el contrato lo rechaza con `ImputationDatesIncoherent` y `determination` `Absent` en vez de
derivar de él un conjunto afectado inventado.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Cierre_Anterior_A_Su_Fecha:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Cierre_Anterior_A_Su_Fecha:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2024-11-15|
  definition result.accrual_period_end_date equals |2024-06-30|
  definition result.accounting_record_date equals |2024-12-20|
  definition result.accounting_record_period_end_date equals |2024-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2024-06-30| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2024-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDatesIncoherent
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Cierre_Dentro_Del_Periodo_Calculado`

Cierre declarado incoherente, segundo caso: la fecha del registro contable, `|2026-11-30|`, cae dentro
del período que se calcula —el intervalo `(|2025-12-31|, |2026-12-31|]`— y se declara con el cierre del
período anterior. Entre los dos cierres conocidos no cierra ningún período, así que el cierre declarado no
describe ninguno y tampoco puede ser anterior a su propia fecha: el estado es `ImputationDatesIncoherent`
con `determination` `Absent`.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Cierre_Dentro_Del_Periodo_Calculado:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Cierre_Dentro_Del_Periodo_Calculado:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-11-30|
  definition result.accounting_record_period_end_date equals |2025-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDatesIncoherent
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Gasto_Registrado_En_Periodo_Posterior`

Regresión del hallazgo A-3 con el caso material literal: gasto de `$10,000.00` devengado el
`|2026-11-30|` —cierre `|2026-12-31|`, que es el período que se calcula— y contabilizado en la cuenta de
pérdidas y ganancias el `|2027-03-31|`, en el período que cierra el `|2027-12-31|`, posterior al
calculado. La r7 admite esa declaración a propósito: es el supuesto que el párrafo segundo nombra. Con una
comparación por cada período afectado y ninguna cuota inferior siguiendo el registro contable, la prueba es
`ProvenNoLowerTaxation`, la excepción opera y lleva el ítem al período del registro contable: en el período
del devengo no se integra nada y la deducción es `$0.00`.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Registrado_En_Periodo_Posterior:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Registrado_En_Periodo_Posterior:
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $2,500.00 -- quota_under_accounting_record: $2,500.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2027-12-31| -- quota_under_preceding_apartados: $2,500.00 -- quota_under_accounting_record: $3,500.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInAnotherPeriod -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Gasto_Registrado_En_Periodo_Posterior_Con_Periodo_Aliado`

El mismo ítem y la misma prueba, con una fila de más: la comparación del período `|2028-12-31|`, que no
es de ninguno de los dos cierres afectados, con cuota inferior siguiendo el registro contable (`$100.00`
frente a `$5,000.00` por los apartados anteriores). Esa cuota no puede mover la deducción de período: la
evidencia tiene que ser exactamente el conjunto afectado, el estado es `ImputationEvidenceIncomplete` con
`determination` `Absent` y la prueba no se publica como superada. Es la regresión de A-3 en la forma que el
hallazgo describía —la lista recorrida entera—, con el caso material literal de la r7.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Registrado_En_Periodo_Posterior_Con_Periodo_Aliado:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Registrado_En_Periodo_Posterior_Con_Periodo_Aliado:
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $2,500.00 -- quota_under_accounting_record: $2,500.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2027-12-31| -- quota_under_preceding_apartados: $2,500.00 -- quota_under_accounting_record: $3,500.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2028-12-31| -- quota_under_preceding_apartados: $5,000.00 -- quota_under_accounting_record: $100.00 }]
  assertion result.outcome.outcome_status = ImputationEvidenceIncomplete
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Gasto_En_El_Periodo_Del_Registro`

El mismo ítem evaluado en el período del registro contable, `|2027-12-31|` (anterior `|2026-12-31|`):
ahora el cierre del registro contable es el del período que se calcula, el del devengo queda en el período
anterior y la excepción material del párrafo segundo acredita la deducción aquí. El gasto se deduce entero,
`$10,000.00`, con `ImputedInPeriodByAccountingRecord`; recorriendo los dos períodos afectados el importe
aparece una sola vez y su suma es el del ítem, no el doble.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_En_El_Periodo_Del_Registro:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_En_El_Periodo_Del_Registro:
  definition result.item_is_expense equals true
  definition result.item_amount equals $10,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-11-30|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2027-03-31|
  definition result.accounting_record_period_end_date equals |2027-12-31|
  definition result.period_end_date equals |2027-12-31|
  definition result.previous_period_end_date equals |2026-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $2,500.00 -- quota_under_accounting_record: $2,500.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2027-12-31| -- quota_under_preceding_apartados: $2,500.00 -- quota_under_accounting_record: $3,500.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $10,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccountingRecord -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Cierre_Futuro_Con_Fecha_Pasada`

Cierre declarado incoherente: el devengo es del `|2025-11-30|`, que no es posterior al período que se
calcula, y se declara en un período que cerraría el `|2027-06-30|`, posterior al que se calcula. La rama
segunda de la r7 es una doble implicación: un cierre posterior a `period_end_date` exige una fecha también
posterior, y aquí no lo es. El estado es `ImputationDatesIncoherent` con `determination` `Absent`.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Cierre_Futuro_Con_Fecha_Pasada:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Cierre_Futuro_Con_Fecha_Pasada:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2027-06-30|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDatesIncoherent
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Cierre_Intermedio_Imposible`

Cierre declarado incoherente, tercer caso: el gasto se devenga el `|2025-06-15|`, antes del cierre
anterior, y se declara en un período que cerraría el `|2026-06-30|`, es decir, entre `|2025-12-31|` y
`|2026-12-31|`. Entre los dos cierres conocidos no cierra ningún período impositivo, así que esa fecha no
pertenece al período declarado y el estado es `ImputationDatesIncoherent` con `determination` `Absent`.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Cierre_Intermedio_Imposible:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Cierre_Intermedio_Imposible:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-06-15|
  definition result.accrual_period_end_date equals |2026-06-30|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDatesIncoherent
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Absent
```

### `Test_W4IS07_Ordinal2_Importe_Un_Centimo`

Frontera `$0.01` del importe del ítem: el céntimo se imputa entero y no se redondea a cero. El resto
del caso es el del gasto contabilizado en el período que se calcula con la prueba superada.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Importe_Un_Centimo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Importe_Un_Centimo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $0.01
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-11-30|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-03-31|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.01 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccountingRecord -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Gasto_Mismo_Periodo`

Frontera del defecto corregido en la r5 y cerrada en la r6: el gasto se devenga el `|2026-01-15|` y se
contabiliza el `|2026-11-30|`, y las dos fechas caen en el período que se calcula, con el mismo cierre
`|2026-12-31|`. El párrafo segundo del art. 11.3.1.º habla de «gastos imputados contablemente … en un
período impositivo posterior», no de una fecha posterior: aquí no hay período distinto y la excepción no es
material. Manda la regla general del apartado 1, el gasto se imputa en este período por su devengo y no hay
prueba de cuotas que aportar: con un solo período afectado la evidencia va vacía y el estado es
determinado.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Mismo_Periodo:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-01-15|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-11-30|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $1,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccrual -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Ingreso_Mismo_Periodo`

La otra dirección del mismo caso: ingreso devengado el `|2026-08-01|` y contabilizado el `|2026-02-01|`,
los dos dentro del período que se calcula y con el mismo cierre. La excepción del párrafo segundo alcanza a
los «ingresos imputados en las mismas en un período impositivo anterior», y aquí no hay período anterior,
sino el mismo. El ingreso se integra en este período por su devengo —`$500.00`— y no hay excepción material
que acreditar.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Ingreso_Mismo_Periodo:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Ingreso_Mismo_Periodo:
  definition result.item_is_expense equals false
  definition result.item_amount equals $500.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-08-01|
  definition result.accrual_period_end_date equals |2026-12-31|
  definition result.accounting_record_date equals |2026-02-01|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals []
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProofNotAvailable
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $0.00 -- integrable_income: $500.00 -- imputation_outcome: ImputedInPeriodByAccrual -- exception_status: AccountingRecordExceptionNotApplicable })
```

### `Test_W4IS07_Ordinal2_Gasto_Devengo_En_El_Cierre_Anterior_Sigue_Material`

Control de la frontera anterior, con una sola fecha movida respecto de los dos casos de arriba: el
gasto se devenga el `|2025-12-31|`, que es el último día del período anterior —el intervalo del período que
se calcula empieza en ese cierre y no lo incluye—, y se contabiliza el `|2026-01-15|`, que ya cae en el
período calculado. Son dos períodos impositivos distintos y el par asimétrico es material: con la prueba de
no tributación inferior acreditada período a período, la excepción del párrafo segundo opera y el gasto se
imputa en el período del registro contable.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Gasto_Devengo_En_El_Cierre_Anterior_Sigue_Material:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Gasto_Devengo_En_El_Cierre_Anterior_Sigue_Material:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2025-12-31|
  definition result.accrual_period_end_date equals |2025-12-31|
  definition result.accounting_record_date equals |2026-01-15|
  definition result.accounting_record_period_end_date equals |2026-12-31|
  definition result.period_end_date equals |2026-12-31|
  definition result.previous_period_end_date equals |2025-12-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2025-12-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-12-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $1,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccountingRecord -- exception_status: AccountingRecordExceptionApplied })
```

### `Test_W4IS07_Ordinal2_Periodo_No_Anual`

Período impositivo que no coincide con el año natural, `|2027-03-31|` con el anterior `|2026-03-31|`:
gasto devengado el `|2026-02-10|`, en el período que cierra el `|2026-03-31|`, y contabilizado el
`|2026-11-05|`, en el que cierra el `|2027-03-31|`. El contrato no presupone el año natural —solo compara
cierres y fechas entre sí—, la excepción del párrafo segundo es material y, con la prueba de los dos
períodos, el gasto se deduce en este período, que es el del registro contable.

```catala
#[test]
declaration scope Test_W4IS07_Ordinal2_Periodo_No_Anual:
  output result scope Lis_taxable_base.LisAccountingImputation

scope Test_W4IS07_Ordinal2_Periodo_No_Anual:
  definition result.item_is_expense equals true
  definition result.item_amount equals $1,000.00
  definition result.accounting_record equals ProfitAndLossAccount
  definition result.reserve_account_backed_by_legal_or_regulatory_norm equals false
  definition result.freely_or_accelerated_depreciable_asset equals false
  definition result.accrual_date equals |2026-02-10|
  definition result.accrual_period_end_date equals |2026-03-31|
  definition result.accounting_record_date equals |2026-11-05|
  definition result.accounting_record_period_end_date equals |2027-03-31|
  definition result.period_end_date equals |2027-03-31|
  definition result.previous_period_end_date equals |2026-03-31|
  definition result.no_lower_taxation_evidence equals [Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2026-03-31| -- quota_under_preceding_apartados: $100.00 -- quota_under_accounting_record: $120.00 };
     Lis_taxable_base.LisLowerTaxationComparison { -- evidence_period_end: |2027-03-31| -- quota_under_preceding_apartados: $80.00 -- quota_under_accounting_record: $90.00 }]
  assertion result.outcome.outcome_status = ImputationDetermined
  assertion result.outcome.lower_taxation_proof = ProvenNoLowerTaxation
  assertion result.outcome.determination = Present content (Lis_taxable_base.LisAccountingImputationDetermination { -- deductible_expense: $1,000.00 -- integrable_income: $0.00 -- imputation_outcome: ImputedInPeriodByAccountingRecord -- exception_status: AccountingRecordExceptionApplied })
```
