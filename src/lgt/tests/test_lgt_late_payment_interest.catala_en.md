> Using Lgt_late_payment_interest

# Tests (Coder) — W6-LGT-01 Interés de demora: supuestos de exigencia, período de cómputo con sus exclusiones, tipo del período y cálculo por días

Todas las fechas esperadas están calculadas a mano desde `sources/lgt_58_2003/2026/BOE-A-2003-23186.md`
(art. 26, líneas 500-530) y desde las convenciones del ADR 003 §2.1 y §3 y del ADR 018 §2 y §4. Los
tipos y los días son datos del llamador: el módulo no los inventa, y por eso los casos usan tipos
redondos declarados como entradas (`4 %`, `5 %`), no los tipos históricos de las notas del BOE.

Fronteras del ticket (`$0` y `25 %`):

- **`$0`**: la base en `$0.00` y en `$0.01` (el punto inferior sería un importe negativo, que no es
  una base liquidable). El interés de una base de un céntimo se redondea a `$0.00` y se documenta.
- **`25 %`**: el incremento se prueba en el tipo resultante —`4 %` incrementado da `5 %` (el `u`)— y
  en el tipo de la Ley de Presupuestos por debajo (`4.99 %`), en el propio `5 %` y por encima
  (`5.01 %`), que es la magnitud en la que el texto fija el porcentaje.

## Supuestos de exigencia y base (arts. 26.1, 26.2 y 26.3)

```catala
#[test]
declaration scope Test_Interes_Autoliquidacion_Extemporanea_Devenga:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_Autoliquidacion_Extemporanea_Devenga:
  # Art. 26.2.b) sin la salvedad del art. 27.2: se exige interés y la base es el importe no ingresado
  # en plazo, no la devolución (que aquí es otro importe, para que se vea cuál se elige).
  definition result.interest_trigger equals SelfAssessmentLateOrIncorrect
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $1,000.00
  definition result.improperly_refunded_amount equals $5,000.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $1,000.00
```

```catala
#[test]
declaration scope Test_Interes_Autoliquidacion_Extemporanea_ConRecargoDel27_2:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_Autoliquidacion_Extemporanea_ConRecargoDel27_2:
  # Art. 26.2.b) in fine: «salvo lo dispuesto en el apartado 2 del artículo 27». Con el régimen del
  # recargo aplicándose, no se exige interés y la base es $0.00.
  definition result.interest_trigger equals SelfAssessmentLateOrIncorrect
  definition result.late_filing_surcharge_regime_applies equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $1,000.00
  definition result.improperly_refunded_amount equals $5,000.00
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
```

```catala
#[test]
declaration scope Test_Interes_PeriodoEjecutivo_ConRecargoReducido_NoDevenga:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_PeriodoEjecutivo_ConRecargoReducido_NoDevenga:
  # Art. 26.2.d): «salvo lo dispuesto en el apartado 5 del artículo 28 … cuando sea exigible el
  # recargo ejecutivo o el recargo de apremio reducido».
  definition result.interest_trigger equals EnforcementPeriodStarted
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals true
  definition result.unpaid_in_time_amount equals $12,000.00
  definition result.improperly_refunded_amount equals $0.01
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
```

```catala
#[test]
declaration scope Test_Interes_DevolucionImprocedente_BaseEsLaDevolucion:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_DevolucionImprocedente_BaseEsLaDevolucion:
  # Art. 26.3: la base de la devolución improcedente es «la cuantía de la devolución cobrada
  # improcedentemente», no el importe no ingresado, que aquí es distinto.
  definition result.interest_trigger equals ImproperRefundObtained
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $1,000.00
  definition result.improperly_refunded_amount equals $2,500.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $2,500.00
```

```catala
#[test]
declaration scope Test_Interes_DevolucionImprocedente_Regularizada_NoDevenga:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_DevolucionImprocedente_Regularizada_NoDevenga:
  # Art. 26.2.f) in fine: la misma salvedad del art. 27.2 para la devolución improcedente regularizada
  # voluntariamente sin requerimiento previo.
  definition result.interest_trigger equals ImproperRefundObtained
  definition result.late_filing_surcharge_regime_applies equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $0.01
  definition result.improperly_refunded_amount equals $2,500.00
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
```

```catala
#[test]
declaration scope Test_Interes_Sancion_Recurrida_NoDevengaHastaElPlazo:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_Sancion_Recurrida_NoDevengaHastaElPlazo:
  # Art. 26.2.c) in fine: la suspensión de un recurso contra una sanción no devenga interés mientras
  # no haya terminado el plazo de pago en período voluntario abierto por la resolución que pone fin a
  # la vía administrativa.
  definition result.interest_trigger equals ActExecutionSuspended
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals true
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $3,000.00
  definition result.improperly_refunded_amount equals $0.00
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
```

```catala
#[test]
declaration scope Test_Interes_Sancion_Recurrida_ConPlazoTerminado_Devenga:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_Sancion_Recurrida_ConPlazoTerminado_Devenga:
  # La misma suspensión con el plazo de pago ya terminado: la salvedad no concurre y el interés se
  # exige (art. 26.2.c).
  definition result.interest_trigger equals ActExecutionSuspended
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $3,000.00
  definition result.improperly_refunded_amount equals $0.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $3,000.00
```

```catala
#[test]
declaration scope Test_Interes_AsistenciaMutua_Devenga:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_AsistenciaMutua_Devenga:
  # Art. 26.2.e): se exige al recibir la petición de cobro. La salvedad «salvo que dicha normativa
  # establezca otra cosa» remite a una norma que no está en `sources/` y queda como duda del cierre.
  definition result.interest_trigger equals MutualAssistanceCollectionRequest
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $7,500.00
  definition result.improperly_refunded_amount equals $0.00
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $7,500.00
```

```catala
#[test]
declaration scope Test_Interes_SinSupuestoDelTexto_NoDevenga:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual

scope Test_Interes_SinSupuestoDelTexto_NoDevenga:
  # Séptimo constructor: no hay supuesto del art. 26.2 y el módulo no inventa uno.
  definition result.interest_trigger equals NoStatutoryTrigger
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $100.00
  definition result.improperly_refunded_amount equals $100.00
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
```

## El tipo del período (art. 26.6)

```catala
#[test]
declaration scope Test_Tipo_InteresLegal_IncrementadoEnEl25:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_Tipo_InteresLegal_IncrementadoEnEl25:
  # Art. 26.6, párrafo primero: 4 % incrementado en un 25 por ciento da 5 %. Es el punto `u` del
  # umbral del 25 por ciento, en la magnitud del tipo resultante.
  definition result.legal_interest_rate equals 4%
  definition result.budget_act_sets_default_interest_rate equals false
  definition result.budget_act_default_interest_rate equals 0%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 5%
```

```catala
#[test]
declaration scope Test_Tipo_Presupuestos_PorDebajoDel25:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_Tipo_Presupuestos_PorDebajoDel25:
  # Frontera `u - 0.01` del tipo resultante: la Ley de Presupuestos fija 4.99 %.
  definition result.legal_interest_rate equals 4%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 4.99%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 4.99%
```

```catala
#[test]
declaration scope Test_Tipo_Presupuestos_EnElTipoDel25:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_Tipo_Presupuestos_EnElTipoDel25:
  # El punto `u`: 5 % coincide con el interés legal incrementado y el tipo se publica igual.
  definition result.legal_interest_rate equals 4%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 5%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 5%
```

```catala
#[test]
declaration scope Test_Tipo_Presupuestos_PorEncimaDel25:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_Tipo_Presupuestos_PorEncimaDel25:
  # Frontera `u + 0.01`: 5.01 %.
  definition result.legal_interest_rate equals 4%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 5.01%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals false
  assertion result.applicable_default_interest_rate = 5.01%
```

```catala
#[test]
declaration scope Test_Tipo_DeudaGarantizada_InteresLegalPuro:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestRate

scope Test_Tipo_DeudaGarantizada_InteresLegalPuro:
  # Art. 26.6, párrafo segundo: con aval solidario o certificado de seguro de caución el interés es
  # el legal, sin el 25 por ciento y sin el tipo de la Ley de Presupuestos.
  definition result.legal_interest_rate equals 4%
  definition result.budget_act_sets_default_interest_rate equals true
  definition result.budget_act_default_interest_rate equals 9%
  definition result.debt_secured_by_guarantee_or_insurance_certificate equals true
  assertion result.applicable_default_interest_rate = 4%
```

## El período de devengo (arts. 26.3 y 26.4)

```catala
#[test]
declaration scope Test_Periodo_SinDilaciones:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestPeriod

scope Test_Periodo_SinDilaciones:
  # Lista vacía de dilaciones: todos los días del retraso devengan. Ventana de fin de mes.
  definition result.delay_start_date equals |2026-01-31|
  definition result.delay_end_date equals |2026-04-30|
  definition result.delay_days equals 90
  definition result.administration_delays equals []
  assertion result.interest_excluded_days = 0
  assertion result.interest_accrual_days = 90
```

```catala
#[test]
declaration scope Test_Periodo_ConDosDilaciones_Descuenta:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestPeriod

scope Test_Periodo_ConDosDilaciones_Descuenta:
  # Art. 26.4, párrafo primero: el plazo máximo para notificar el acto de liquidación (20 días) y el
  # de las solicitudes de compensación (10 días) descuentan. 90 − 30 = 60 días.
  definition result.delay_start_date equals |2026-01-31|
  definition result.delay_end_date equals |2026-04-30|
  definition result.delay_days equals 90
  definition result.administration_delays equals [
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-02-28|
      -- delay_end_date: |2026-03-19|
      -- delay_days: 20
      -- delay_kind: AssessmentDeadline };
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-03-31|
      -- delay_end_date: |2026-04-09|
      -- delay_days: 10
      -- delay_kind: CompensationResolutionDeadline }
  ]
  assertion result.interest_excluded_days = 30
  assertion result.interest_accrual_days = 60
```

```catala
#[test]
declaration scope Test_Periodo_Aplazamiento_NoDescuenta:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestPeriod

scope Test_Periodo_Aplazamiento_NoDescuenta:
  # Art. 26.4, párrafo segundo: el incumplimiento del plazo para resolver aplazamientos y
  # fraccionamientos no descuenta días, así que el período sigue siendo el del retraso.
  definition result.delay_start_date equals |2026-01-31|
  definition result.delay_end_date equals |2026-04-30|
  definition result.delay_days equals 90
  definition result.administration_delays equals [
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-02-28|
      -- delay_end_date: |2026-03-31|
      -- delay_days: 25
      -- delay_kind: DeferralOrInstalmentResolutionDeadline }
  ]
  assertion result.interest_excluded_days = 0
  assertion result.interest_accrual_days = 90
```

```catala
#[test]
declaration scope Test_Periodo_ExcluidosMayoresQueElRetraso_SueloCero:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestPeriod

scope Test_Periodo_ExcluidosMayoresQueElRetraso_SueloCero:
  # Retraso cero (frontera del `$0` en días) con una dilación de 5: el suelo `0` evita publicar un
  # período negativo, que además rompería el divisor del tipo medio.
  definition result.delay_start_date equals |2026-01-31|
  definition result.delay_end_date equals |2026-01-31|
  definition result.delay_days equals 0
  definition result.administration_delays equals [
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-01-31|
      -- delay_end_date: |2026-02-04|
      -- delay_days: 5
      -- delay_kind: GeneralResolutionDeadline }
  ]
  assertion result.interest_excluded_days = 5
  assertion result.interest_accrual_days = 0
```

## La nueva liquidación (art. 26.5)

```catala
#[test]
declaration scope Test_NuevaLiquidacion_DentroDelPlazo:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestNewLiquidation

scope Test_NuevaLiquidacion_DentroDelPlazo:
  # Art. 26.5: la fecha de inicio es la de la liquidación anulada y el fin, la de la nueva
  # liquidación, que aquí es anterior al tope.
  definition result.annulled_liquidation_interest_start_date equals |2023-06-30|
  definition result.new_liquidation_date equals |2026-03-31|
  definition result.resolution_execution_deadline equals |2026-12-31|
  assertion result.new_liquidation_interest_start_date = |2023-06-30|
  assertion result.new_liquidation_interest_end_date = |2026-03-31|
```

```catala
#[test]
declaration scope Test_NuevaLiquidacion_TopeDeEjecucion:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestNewLiquidation

scope Test_NuevaLiquidacion_TopeDeEjecucion:
  # «sin que el final del cómputo pueda ser posterior al plazo máximo para ejecutar la resolución»:
  # la nueva liquidación se dicta después del tope y el fin es el tope.
  definition result.annulled_liquidation_interest_start_date equals |2024-02-29|
  definition result.new_liquidation_date equals |2027-05-31|
  definition result.resolution_execution_deadline equals |2026-12-31|
  assertion result.new_liquidation_interest_start_date = |2024-02-29|
  assertion result.new_liquidation_interest_end_date = |2026-12-31|
```

```catala
#[test]
declaration scope Test_NuevaLiquidacion_JustoEnElTope:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestNewLiquidation

scope Test_NuevaLiquidacion_JustoEnElTope:
  # Frontera: la nueva liquidación se dicta el mismo día del tope y el fin es ese día.
  definition result.annulled_liquidation_interest_start_date equals |2023-01-31|
  definition result.new_liquidation_date equals |2026-12-31|
  definition result.resolution_execution_deadline equals |2026-12-31|
  assertion result.new_liquidation_interest_end_date = |2026-12-31|
```

## El cálculo por días (arts. 26.3 y 26.6)

```catala
#[test]
declaration scope Test_Interes_UnTramo_365Dias:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_UnTramo_365Dias:
  # $1,000.00 × 5 % × 365 ÷ 365 = $50.00. Un solo tramo de un año completo.
  definition result.default_interest_base equals $1,000.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-01|
      -- segment_end_date: |2025-12-31|
      -- segment_days: 365
      -- applicable_interest_rate: 5% }
  ]
  assertion result.default_interest_amount = $50.00
  assertion result.weighted_average_interest_rate = Present content 5%
```

```catala
#[test]
declaration scope Test_Interes_DosTramos_TipoMedioExacto:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_DosTramos_TipoMedioExacto:
  # Dos tramos de 50 días al 2 % y al 8 %: la suma ponderada es 5.0 y los días son 100, así que el
  # tipo medio es 5 % exacto. El interés es $1,000.00 × 5.0 ÷ 365 = $13.70.
  definition result.default_interest_base equals $1,000.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-01-31|
      -- segment_end_date: |2026-03-21|
      -- segment_days: 50
      -- applicable_interest_rate: 2% };
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-03-22|
      -- segment_end_date: |2026-05-10|
      -- segment_days: 50
      -- applicable_interest_rate: 8% }
  ]
  assertion result.default_interest_amount = $13.70
  assertion result.weighted_average_interest_rate = Present content 5%
```

```catala
#[test]
declaration scope Test_Interes_ListaVacia_CeroSinCociente:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_ListaVacia_CeroSinCociente:
  # Lista vacía de tramos: no hay retraso, el interés es $0.00 literal y el tipo medio es `Absent`
  # porque el cociente no está definido (ADR 003 §3.e.4).
  definition result.default_interest_base equals $1,000.00
  definition result.interest_rate_segments equals []
  assertion result.default_interest_amount = $0.00
  assertion result.weighted_average_interest_rate = Absent
```

```catala
#[test]
declaration scope Test_Interes_BaseCero:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_BaseCero:
  # Frontera `$0`: base $0.00 con un tramo de 365 días al 5 % → interés $0.00 y tipo medio 5 %.
  definition result.default_interest_base equals $0.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-01|
      -- segment_end_date: |2025-12-31|
      -- segment_days: 365
      -- applicable_interest_rate: 5% }
  ]
  assertion result.default_interest_amount = $0.00
  assertion result.weighted_average_interest_rate = Present content 5%
```

```catala
#[test]
declaration scope Test_Interes_BaseDeUnCentimo:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_BaseDeUnCentimo:
  # Frontera `$0 + 0.01`: $0.01 × 5 % × 365 ÷ 365 = $0.0005, que se redondea a céntimos → $0.00.
  # El tipo medio sigue siendo el del tramo: el redondeo es del importe y no del tipo.
  definition result.default_interest_base equals $0.01
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-01|
      -- segment_end_date: |2025-12-31|
      -- segment_days: 365
      -- applicable_interest_rate: 5% }
  ]
  assertion result.default_interest_amount = $0.00
  assertion result.weighted_average_interest_rate = Present content 5%
```

```catala
#[test]
declaration scope Test_Interes_TramoDeUnDia:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_TramoDeUnDia:
  # Lista de un solo elemento y un solo día: $1,000.00 × 5 % × 1 ÷ 365 = $0.136986 → $0.14.
  definition result.default_interest_base equals $1,000.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-01-31|
      -- segment_end_date: |2026-01-31|
      -- segment_days: 1
      -- applicable_interest_rate: 5% }
  ]
  assertion result.default_interest_amount = $0.14
  assertion result.weighted_average_interest_rate = Present content 5%
```

```catala
#[test]
declaration scope Test_Interes_RegularizacionDeEjerciciosVarios:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_RegularizacionDeEjerciciosVarios:
  # Caso sintético del caso ordinario: regularización voluntaria de ejercicios previos, sin litigio.
  # La base $3,000.00 corresponde a dos ejercicios regularizados y el período se parte en dos tramos
  # de tipo (200 días al 4 % y 165 días al 5 %, tipos declarados por el llamador, no inventados:
  # ADR 018 §4). Σ = 0.04 × 200 + 0.05 × 165 = 16.25; interés = $3,000.00 × 16.25 ÷ 365 = $133.56.
  definition result.default_interest_base equals $3,000.00
  definition result.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-01|
      -- segment_end_date: |2025-07-19|
      -- segment_days: 200
      -- applicable_interest_rate: 4% };
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-07-20|
      -- segment_end_date: |2025-12-31|
      -- segment_days: 165
      -- applicable_interest_rate: 5% }
  ]
  assertion result.default_interest_amount = $133.56
```

## 10. El caso ordinario: regularización voluntaria de ejercicios previos y la conexión con el art. 27 auditado

La revisión `#pullrequestreview-6356628204` pide «extraer LGT01 con datos acreditados» sin esperar al
concurso ni al litigio. El caso ordinario de esta entrega es el contribuyente que regulariza
ejercicios anteriores sin procedimiento judicial ni concursal, y su coste lo decide el art. 26 con la
salvedad del art. 27.2: cuando la presentación extemporánea es **voluntaria y sin requerimiento
previo**, rige el régimen del art. 27.2 y el art. 26 **no añade interés de demora**; cuando no
concurre esa salvedad, el interés del art. 26 se devenga sobre el importe no ingresado.

La distinción importa: dentro del régimen del art. 27.2, su párrafo tercero manda exigir «el interés de
demora» desde el día siguiente al término de los doce meses cuando la presentación llega más tarde. Ese
interés residual es del art. 27 y lo compone `W6-LGT-02` (`Lgt_late_filing_surcharge`: el recargo, la
exclusión de interés `interest_excluded_by_surcharge` y la fecha de inicio `late_filing_interest_start_date`);
el art. 26 no lo duplica. Por eso
el escenario voluntario afirma `default_interest_due = false` —el art. 26 no añade nada— y no afirma
que el obligado no pague interés en ningún caso: lo que pague por el retraso más allá de los doce meses
lo compone el art. 27.

La conexión no es una suposición de esta prueba: `late_filing_surcharge_regime_applies` es la salida
`late_filing_surcharge_applies` de `LgtLateFilingSurchargeApplicability`, el scope de `W6-LGT-02`, que
está `auditado` en `docs/AUDIT_W6_LGT_SAN_2026-12-15.md` y con su contrato cableado en
`docs/wave6_backlog/lgt_deuda.json` (`consumes` de `W6-LGT-01`). Aquí entra ya calificada, que es lo
que el contrato congelado fija.

Las tasas y las fechas de los dos casos son **datos de la prueba declarados como entradas del
llamador** (ADR 018 §4): el interés legal del dinero y el tipo de la Ley de Presupuestos no están en
`sources/`, así que el motor no los inventa ni los escribe. Los tramos usan tipos redondos declarados
(`3.5 %`, `4.5 %`) y ventanas de fecha de fin de mes y de 31 de diciembre, que son las fronteras del
ADR 003 §2.1; no son los tipos históricos de las notas del BOE.

```catala
#[test]
declaration scope Test_Interes_RegularizacionVoluntaria_EjerciciosPrevios_SinInteres:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual
  output documento scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_RegularizacionVoluntaria_EjerciciosPrevios_SinInteres:
  # Caso ordinario de esta entrega: ejercicios regularizados de forma voluntaria, sin requerimiento
  # previo y sin litigio. El régimen del art. 27.2 aplica (salida auditada de W6-LGT-02), así que el
  # art. 26.2.b) no añade interés: la base es `$0.00` y sin tramos el interés también es `$0.00`, con
  # el tipo medio indefinido. Lo que cuesta el retraso en este caso lo compone el art. 27 —
  # recargo más, si la presentación pasa de doce meses, su interés del párrafo tercero—, no el art. 26.
  definition result.interest_trigger equals SelfAssessmentLateOrIncorrect
  definition result.late_filing_surcharge_regime_applies equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $4,200.00
  definition result.improperly_refunded_amount equals $0.00
  # La base del cálculo es la que publica el art. 26.3 para este supuesto: `$0.00`.
  definition documento.default_interest_base equals $0.00
  definition documento.interest_rate_segments equals []
  assertion result.default_interest_due = false
  assertion result.default_interest_base = $0.00
  assertion documento.default_interest_amount = $0.00
  assertion documento.weighted_average_interest_rate = Absent
```

```catala
#[test]
declaration scope Test_Interes_RegularizacionConRequerimiento_EjerciciosPrevios_Devenga:
  output result scope Lgt_late_payment_interest.LgtDefaultInterestAccrual
  output documento scope Lgt_late_payment_interest.LgtDefaultInterestAmount

scope Test_Interes_RegularizacionConRequerimiento_EjerciciosPrevios_Devenga:
  # El mismo contribuyente y los mismos ejercicios, pero la presentación ya no es la extemporánea sin
  # requerimiento previo del art. 27.2: la salvedad del art. 26.2.b) no concurre y el interés se
  # devenga sobre el importe no ingresado. Dos tramos declarados por el llamador (ADR 018 §4):
  # 184 días al 3.5 % (2024-07-01 a 2024-12-31) y 181 días al 4.5 % (2025-01-01 a 2025-06-30).
  # Σ = 0.035 × 184 + 0.045 × 181 = 6.44 + 8.145 = 14.585; interés = $2,500.00 × 14.585 ÷ 365 = $99.90.
  # El tipo medio no se afirma porque el cociente no es finito.
  definition result.interest_trigger equals SelfAssessmentLateOrIncorrect
  definition result.late_filing_surcharge_regime_applies equals false
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.unpaid_in_time_amount equals $2,500.00
  definition result.improperly_refunded_amount equals $0.00
  # La base del cálculo es el importe no ingresado que publica el art. 26.3.
  definition documento.default_interest_base equals $2,500.00
  definition documento.interest_rate_segments equals [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2024-07-01|
      -- segment_end_date: |2024-12-31|
      -- segment_days: 184
      -- applicable_interest_rate: 3.5% };
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2025-01-01|
      -- segment_end_date: |2025-06-30|
      -- segment_days: 181
      -- applicable_interest_rate: 4.5% }
  ]
  assertion result.default_interest_due = true
  assertion result.default_interest_base = $2,500.00
  assertion documento.default_interest_amount = $99.90
```
