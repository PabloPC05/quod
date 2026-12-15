> Using Lgt_late_payment_interest

# Tests (Oracle) — W6-LGT-01 Interés de demora: supuestos de exigencia, período de cómputo con sus exclusiones, tipo del período y cálculo por días

Oracle ciego: cada valor esperado está deducido a mano del texto legal fijado
(`sources/lgt_58_2003/2026/BOE-A-2003-23186.md`, art. 26, líneas 500-530) y de las convenciones del
ADR 003 §3, del ADR 018 §2 y §4 y del ADR 043 §4, sin ejecutar el módulo ni leer sus tests.

Fronteras del ticket: `$0` en `$0.00` y `$0.01`, y el incremento del `25 %` en el tipo resultante—
`3 %` incrementado da `3.75 %`, y el tipo de la Ley de Presupuestos se prueba en `3.74 %`, `3.75 %` y
`3.76 %`—. Los tipos son entradas del llamador: no se usan los históricos de las notas del BOE
(ADR 018 §4).

## 0. Texto fijado que se aplica

### supuestos_art_26_2 — líneas 506-518

```text
2\. El interés de demora se exigirá, entre otros, en los siguientes supuestos:

a) Cuando finalice el plazo establecido para el pago en período voluntario de una deuda resultante de una liquidación practicada por la Administración o del importe de una sanción, sin que el ingreso se hubiera efectuado.

b) Cuando finalice el plazo establecido para la presentación de una autoliquidación o declaración sin que hubiera sido presentada o hubiera sido presentada incorrectamente, salvo lo dispuesto en el apartado 2 del artículo 27 de esta ley relativo a la presentación de declaraciones extemporáneas sin requerimiento previo.

c) Cuando se suspenda la ejecución del acto, salvo en el supuesto de recursos y reclamaciones contra sanciones durante el tiempo que transcurra hasta la finalización del plazo de pago en período voluntario abierto por la notificación de la resolución que ponga fin a la vía administrativa.

d) Cuando se inicie el período ejecutivo, salvo lo dispuesto en el apartado 5 del artículo 28 de esta ley respecto a los intereses de demora cuando sea exigible el recargo ejecutivo o el recargo de apremio reducido.
```

### base_art_26_3 — línea 520

```text
3\. El interés de demora se calculará sobre el importe no ingresado en plazo o sobre la cuantía de la devolución cobrada improcedentemente, y resultará exigible durante el tiempo al que se extienda el retraso del obligado, salvo lo dispuesto en el apartado siguiente.
```

### dilaciones_art_26_4 — líneas 522-524

```text
4\. No se exigirán intereses de demora desde el momento en que la Administración tributaria incumpla por causa imputable a la misma alguno de los plazos fijados en esta ley para resolver hasta que se dicte dicha resolución o se interponga recurso contra la resolución presunta. Entre otros supuestos, no se exigirán intereses de demora a partir del momento en que se incumplan los plazos máximos para notificar la resolución de las solicitudes de compensación, el acto de liquidación o la resolución de los recursos administrativos, siempre que, en este último caso, se haya acordado la suspensión del acto recurrido.

Lo dispuesto en este apartado no se aplicará al incumplimiento del plazo para resolver las solicitudes de aplazamiento o fraccionamiento del pago.
```

### nueva_liquidacion_art_26_5 — línea 526

```text
5\. … la fecha de inicio del cómputo del interés de demora será la misma que, de acuerdo con lo establecido en el apartado 2 de este artículo, hubiera correspondido a la liquidación anulada y el interés se devengará hasta el momento en que se haya dictado la nueva liquidación, sin que el final del cómputo pueda ser posterior al plazo máximo para ejecutar la resolución.
```

### tipo_art_26_6 — líneas 528-530

```text
6\. El interés de demora será el interés legal del dinero vigente a lo largo del período en el que aquél resulte exigible, incrementado en un 25 por ciento, salvo que la Ley de Presupuestos Generales del Estado establezca otro diferente.

No obstante, en los supuestos de aplazamiento, fraccionamiento o suspensión de deudas garantizadas en su totalidad mediante aval solidario de entidad de crédito o sociedad de garantía recíproca o mediante certificado de seguro de caución, el interés de demora exigible será el interés legal.
```

## 1. Supuestos de exigencia y base

| Caso | Supuesto | Hechos | Esperado |
| :--- | :--- | :--- | :--- |
| `Autoliquidacion_Tardia` | 26.2.b | régimen del 27.2 no aplicable | interés sí, base = importe no ingresado |
| `Recargo_27_2` | 26.2.b | régimen del 27.2 aplicable | interés no, base `$0.00` |
| `Periodo_Ejecutivo_Sin_Recargo_Reducido` | 26.2.d | recargo ejecutivo ni reducido exigible | interés sí |
| `Devolucion_Improcedente` | 26.2.f | regularización voluntaria sin requerimiento | interés sí, base = devolución |
| `Sancion_Con_Plazo_Terminado` | 26.2.c | plazo de pago en voluntaria ya terminado | interés sí |
| `Sin_Supuesto` | séptimo constructor | — | interés no |

```catala
#[test]
declaration scope Test_W6LGT01_Autoliquidacion_Tardia:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_W6LGT01_Autoliquidacion_Tardia:
  # 26.2.b) sin la salvedad: base = importe no ingresado en plazo ($4,000.00), no la devolución.
  definition result.interest_trigger equals SelfAssessmentLateOrIncorrect
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $4,000.00
  definition result.improperly_refunded_amount equals $9,000.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $4,000.00
```

```catala
#[test]
declaration scope Test_W6LGT01_Recargo_27_2:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_W6LGT01_Recargo_27_2:
  # 26.2.b) in fine: «salvo lo dispuesto en el apartado 2 del artículo 27».
  definition result.interest_trigger equals SelfAssessmentLateOrIncorrect
  definition result.late_filing_surcharge_regime_applies equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $4,000.00
  definition result.improperly_refunded_amount equals $9,000.00
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
```

```catala
#[test]
declaration scope Test_W6LGT01_Periodo_Ejecutivo_Sin_Recargo_Reducido:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_W6LGT01_Periodo_Ejecutivo_Sin_Recargo_Reducido:
  # 26.2.d): la salvedad exige que sea exigible el recargo ejecutivo o el de apremio reducido; aquí
  # no lo es, así que el interés se exige.
  definition result.interest_trigger equals EnforcementPeriodStarted
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $4,000.00
  definition result.improperly_refunded_amount equals $9,000.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $4,000.00
```

```catala
#[test]
declaration scope Test_W6LGT01_Devolucion_Improcedente:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_W6LGT01_Devolucion_Improcedente:
  # 26.3: «sobre la cuantía de la devolución cobrada improcedentemente» → $9,000.00.
  definition result.interest_trigger equals ImproperRefundObtained
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $4,000.00
  definition result.improperly_refunded_amount equals $9,000.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $9,000.00
```

```catala
#[test]
declaration scope Test_W6LGT01_Sancion_Con_Plazo_Terminado:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_W6LGT01_Sancion_Con_Plazo_Terminado:
  # 26.2.c): la salvedad de las sanciones dura hasta que termina el plazo de pago en voluntaria; con
  # el plazo terminado el interés se exige sobre el importe de la sanción ($750.00).
  definition result.interest_trigger equals ActExecutionSuspended
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $750.00
  definition result.improperly_refunded_amount equals $0.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $750.00
```

```catala
#[test]
declaration scope Test_W6LGT01_Sin_Supuesto:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_W6LGT01_Sin_Supuesto:
  # Sin supuesto del art. 26.2 no hay interés ni base, aunque los dos importes estén informados.
  definition result.interest_trigger equals NoStatutoryTrigger
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $750.00
  definition result.improperly_refunded_amount equals $9,000.00
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
```

## 2. El tipo del período

| Caso | Interés legal | Ley de Presupuestos | Garantía | Esperado |
| :--- | :--- | :--- | :--- | :--- |
| `Legal_Incrementado` | 3 % | no | no | 3.75 % |
| `Presupuestos_3_74` | 3 % | sí, 3.74 % | no | 3.74 % |
| `Presupuestos_3_75` | 3 % | sí, 3.75 % | no | 3.75 % |
| `Presupuestos_3_76` | 3 % | sí, 3.76 % | no | 3.76 % |
| `Deuda_Garantizada` | 3 % | sí, 6 % | sí | 3 % |

```catala
#[test]
declaration scope Test_W6LGT01_Legal_Incrementado:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_W6LGT01_Legal_Incrementado:
  # 3 % × 1.25 = 3.75 %. El punto `u` del 25 por ciento, en la magnitud del tipo.
  definition result.legal_interest_rate equals 3%
  definition result.budget_act_sets_default_interest_rate equals false
  definition result.budget_act_default_interest_rate equals 0%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 3.75%
```

```catala
#[test]
declaration scope Test_W6LGT01_Presupuestos_3_74:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_W6LGT01_Presupuestos_3_74:
  # Frontera `u - 0.01`: la Ley de Presupuestos fija 3.74 % «otro diferente».
  definition result.legal_interest_rate equals 3%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 3.74%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 3.74%
```

```catala
#[test]
declaration scope Test_W6LGT01_Presupuestos_3_75:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_W6LGT01_Presupuestos_3_75:
  # El punto `u`: 3.75 % coincide con el incrementado y el tipo se publica igual.
  definition result.legal_interest_rate equals 3%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 3.75%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 3.75%
```

```catala
#[test]
declaration scope Test_W6LGT01_Presupuestos_3_76:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_W6LGT01_Presupuestos_3_76:
  # Frontera `u + 0.01`: 3.76 %.
  definition result.legal_interest_rate equals 3%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 3.76%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 3.76%
```

```catala
#[test]
declaration scope Test_W6LGT01_Deuda_Garantizada:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_W6LGT01_Deuda_Garantizada:
  # 26.6, párrafo segundo: con aval solidario o certificado de seguro de caución, interés legal puro
  # (3 %), sin el 25 por ciento y sin el tipo de la Ley de Presupuestos (6 %).
  definition result.legal_interest_rate equals 3%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 6%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals true
  assertion result.applicable_default_interest_rate = 3%
```

## 3. El período de devengo

```catala
#[test]
declaration scope Test_W6LGT01_Periodo_Sin_Dilaciones:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestPeriod

scope Test_W6LGT01_Periodo_Sin_Dilaciones:
  # Sin dilaciones, los 120 días del retraso devengan.
  definition result.delay_start_date equals |2026-01-31|
  definition result.delay_end_date equals |2026-05-30|
  definition result.delay_days equals 120
  definition result.administration_delays equals []
  assertion result.interest_excluded_days = 0
  assertion result.interest_accrual_days = 120
```

```catala
#[test]
declaration scope Test_W6LGT01_Periodo_Dos_Dilaciones:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestPeriod

scope Test_W6LGT01_Periodo_Dos_Dilaciones:
  # 26.4: el acto de liquidación (25 días) y la resolución de un recurso administrativo (20 días)
  # descuentan: 120 − 45 = 75 días de devengo.
  definition result.delay_start_date equals |2026-01-31|
  definition result.delay_end_date equals |2026-05-30|
  definition result.delay_days equals 120
  definition result.administration_delays equals [
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-02-28|
      -- delay_end_date: |2026-03-24|
      -- delay_days: 25
      -- delay_kind: AssessmentDeadline };
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-04-30|
      -- delay_end_date: |2026-05-19|
      -- delay_days: 20
      -- delay_kind: AdministrativeAppealResolutionDeadline }
  ]
  assertion result.interest_excluded_days = 45
  assertion result.interest_accrual_days = 75
```

```catala
#[test]
declaration scope Test_W6LGT01_Periodo_Fraccionamiento_No_Descuenta:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestPeriod

scope Test_W6LGT01_Periodo_Fraccionamiento_No_Descuenta:
  # 26.4, párrafo segundo: el plazo para resolver fraccionamientos no descuenta; el período sigue
  # siendo el del retraso.
  definition result.delay_start_date equals |2026-01-31|
  definition result.delay_end_date equals |2026-05-30|
  definition result.delay_days equals 120
  definition result.administration_delays equals [
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-02-28|
      -- delay_end_date: |2026-03-29|
      -- delay_days: 30
      -- delay_kind: DeferralOrInstalmentResolutionDeadline }
  ]
  assertion result.interest_excluded_days = 0
  assertion result.interest_accrual_days = 120
```

## 4. La nueva liquidación

```catala
#[test]
declaration scope Test_W6LGT01_Nueva_Liquidacion_Dentro:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestNewLiquidation

scope Test_W6LGT01_Nueva_Liquidacion_Dentro:
  # 26.5: inicio el de la liquidación anulada (31-12-2022) y fin el de la nueva (30-06-2026), que es
  # anterior al tope (31-08-2026).
  definition result.annulled_liquidation_interest_start_date equals |2022-12-31|
  definition result.new_liquidation_date equals |2026-06-30|
  definition result.resolution_execution_deadline equals |2026-08-31|
  assertion result.new_liquidation_interest_start_date = |2022-12-31|
  assertion result.new_liquidation_interest_end_date = |2026-06-30|
```

```catala
#[test]
declaration scope Test_W6LGT01_Nueva_Liquidacion_Tope:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestNewLiquidation

scope Test_W6LGT01_Nueva_Liquidacion_Tope:
  # La nueva liquidación se dicta el 30-09-2026, después del tope del 31-08-2026: el fin es el tope.
  definition result.annulled_liquidation_interest_start_date equals |2024-02-29|
  definition result.new_liquidation_date equals |2026-09-30|
  definition result.resolution_execution_deadline equals |2026-08-31|
  assertion result.new_liquidation_interest_start_date = |2024-02-29|
  assertion result.new_liquidation_interest_end_date = |2026-08-31|
```

## 5. El cálculo por días

```catala
#[test]
declaration scope Test_W6LGT01_Interes_Un_Tramo:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_W6LGT01_Interes_Un_Tramo:
  # $2,000.00 × 4 % × 365 ÷ 365 = $80.00 y tipo medio 4 %.
  definition result.default_interest_base equals $2,000.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-01|
      -- segment_end_date: |2025-12-31|
      -- segment_days: 365
      -- applicable_interest_rate: 4% }
  ]
  assertion result.default_interest_amount = $80.00
  assertion result.weighted_average_interest_rate = Present content 4%
```

```catala
#[test]
declaration scope Test_W6LGT01_Interes_Dos_Tramos_Tipo_Medio:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_W6LGT01_Interes_Dos_Tramos_Tipo_Medio:
  # 50 días al 3 % y 50 días al 7 %: Σ = 1.5 + 3.5 = 5.0; días 100 → tipo medio 5 % exacto; interés
  # $1,000.00 × 5.0 ÷ 365 = $13.70.
  definition result.default_interest_base equals $1,000.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-01-31|
      -- segment_end_date: |2026-03-21|
      -- segment_days: 50
      -- applicable_interest_rate: 3% };
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-03-22|
      -- segment_end_date: |2026-05-10|
      -- segment_days: 50
      -- applicable_interest_rate: 7% }
  ]
  assertion result.default_interest_amount = $13.70
  assertion result.weighted_average_interest_rate = Present content 5%
```

```catala
#[test]
declaration scope Test_W6LGT01_Interes_Dos_Tramos_Tipo_Medio_No_Exacto:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_W6LGT01_Interes_Dos_Tramos_Tipo_Medio_No_Exacto:
  # 100 días al 2.5 % y 265 días al 5 %: Σ = 2.5 + 13.25 = 15.75; interés
  # $2,000.00 × 15.75 ÷ 365 = $86.30. El tipo medio no se afirma porque el cociente no es finito.
  definition result.default_interest_base equals $2,000.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-31|
      -- segment_end_date: |2025-05-10|
      -- segment_days: 100
      -- applicable_interest_rate: 2.5% };
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-05-11|
      -- segment_end_date: |2026-01-30|
      -- segment_days: 265
      -- applicable_interest_rate: 5% }
  ]
  assertion result.default_interest_amount = $86.30
```

```catala
#[test]
declaration scope Test_W6LGT01_Interes_Lista_Vacia:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_W6LGT01_Interes_Lista_Vacia:
  # Sin tramos no hay retraso: interés $0.00 y cociente indefinido (`Absent`).
  definition result.default_interest_base equals $2,000.00
  definition result.interest_rate_segments equals []
  assertion result.default_interest_amount = $0.00
  assertion result.weighted_average_interest_rate = Absent
```

```catala
#[test]
declaration scope Test_W6LGT01_Interes_Base_De_Un_Centimo:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_W6LGT01_Interes_Base_De_Un_Centimo:
  # Frontera `$0 + 0.01`: $0.01 × 4 % × 365 ÷ 365 = $0.0004 → $0.00 al redondear a céntimos.
  definition result.default_interest_base equals $0.01
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-01|
      -- segment_end_date: |2025-12-31|
      -- segment_days: 365
      -- applicable_interest_rate: 4% }
  ]
  assertion result.default_interest_amount = $0.00
  assertion result.weighted_average_interest_rate = Present content 4%
```

```catala
#[test]
declaration scope Test_W6LGT01_Interes_Regularizacion_Ejercicios_Previos:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_W6LGT01_Interes_Regularizacion_Ejercicios_Previos:
  # Caso sintético del caso ordinario: regularización voluntaria de ejercicios previos. Base
  # $1,500.00 y dos tramos de tipo declarados por el llamador (120 días al 3.5 % y 245 días al 4.5 %;
  # ADR 018 §4). Σ = 4.2 + 11.025 = 15.225; interés = $1,500.00 × 15.225 ÷ 365 = $62.57.
  definition result.default_interest_base equals $1,500.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-06-30|
      -- segment_end_date: |2025-10-27|
      -- segment_days: 120
      -- applicable_interest_rate: 3.5% };
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-10-28|
      -- segment_end_date: |2026-06-29|
      -- segment_days: 245
      -- applicable_interest_rate: 4.5% }
  ]
  assertion result.default_interest_amount = $62.57
```
