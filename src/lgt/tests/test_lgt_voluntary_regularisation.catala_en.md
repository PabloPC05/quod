> Using Lgt_voluntary_regularisation
> Using Lgt_late_payment_interest
> Using Lgt_prescription_periods
> Using Lgt_prescription_computation
> Using Lgt_prescription_interruption

# Tests de frontera — regularización voluntaria: recargo, interés y prescripción (arts. 26, 27 y 66 a 68 LGT)

Cada umbral del texto legal se prueba en los puntos en los que cambia el resultado, y cada estado de
la costura se prueba con el hecho que lo produce.

- **1 por ciento** (art. 27.2, párrafo primero): `0` y `1` meses completos, que dan el 1 por ciento del
  suelo y el 2 por ciento del primer mes completo, y `2` meses completos para el 3 por ciento.
- **12 meses** (art. 27.2, párrafo tercero): el día del duodécimo aniversario del término del plazo
  (todavía escala del 1 por ciento), el día anterior y el día siguiente, que estrena el 15 por ciento.
- **15 por ciento** (art. 27.2, párrafo tercero): el recargo del 15 por ciento y el interés que esa
  rama exige desde el día siguiente al término de los 12 meses.
- **25 por ciento** (art. 27.5): la reducción del recargo cuando concurren los ingresos y su ausencia
  cuando no concurren.
- **$0** (art. 26.3): la base sin importe, probada en `$0.00` y en `$0.01`, y los dos estados en los que
  no hay importe que publicar: el interés excluido y la tasa no acreditada.
- **Cuatro años y fecha de referencia** (arts. 66 y 68): el vencimiento acreditado se prueba el día
  anterior, el propio día del vencimiento y el día siguiente, y el acto anterior y posterior a él.

Las fechas de frontera son finales de mes y el 29 de febrero bisiesto (`boundary_dates`), que es donde
rompe el cómputo con `Date.add_round_down` (ADR 003, divergencia D-2). Los días del interés son un
hecho del expediente y se prueban con `0` (`zero_divisor`) y con la lista de dilaciones vacía y de un
solo elemento (`empty_and_singleton_list`).

Las fechas y los importes son sintéticos: no corresponden a ninguna persona ni a ningún expediente
real.

## Artículo 27.2 — escala del 1 por ciento, un mes completo

```catala
#[test]
declaration scope Test_Recargo_UnMesCompleto_Y_Reduccion:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Recargo_UnMesCompleto_Y_Reduccion:
  # Art. 27.2, párrafo primero: 1 % + 1 % × 1 mes completo = 2 %. Sobre $2,500.00 son $50.00. Art.
  # 27.5: con los dos ingresos hechos, la reducción es el 25 % de $50.00 = $12.50 y el recargo
  # reducido $37.50. La presentación es anterior a los 12 meses, así que el recargo excluye los
  # intereses devengados hasta ella y no hay importe de interés que publicar.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.presentation_date equals |2026-03-10|
  definition result.complete_months_of_delay equals 1
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 50
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-01-21|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.late_filing_surcharge_applies = true
  assertion result.surcharge_percentage = 2%
  assertion result.late_filing_surcharge = $50.00
  assertion result.surcharge_reduction_amount = $12.50
  assertion result.reduced_surcharge_amount = $37.50
  assertion result.enforcement_period_surcharges_also_chargeable = true
  assertion result.interest_excluded_by_surcharge_regime = true
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  assertion result.interest_accrual_days = 50
  assertion result.interest_accrual_start_date = Absent
  assertion result.default_interest_amount = Absent
```

## Artículo 27.2 — sin reducción y dos meses completos

```catala
#[test]
declaration scope Test_Recargo_Sin_Reduccion_DosMeses:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Recargo_Sin_Reduccion_DosMeses:
  # Art. 27.2, párrafo primero: 1 % + 1 % × 2 meses completos = 3 %. Art. 27.5: sin el ingreso del
  # recargo en su plazo no hay reducción y el importe reducido es el recargo entero. Art. 27.3: al
  # tiempo de la presentación se ingresó, así que no se añaden los recargos del período ejecutivo.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals true
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-03-31|
  definition result.complete_months_of_delay equals 2
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 60
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-02-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.surcharge_percentage = 3%
  assertion result.late_filing_surcharge = $75.00
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $75.00
  assertion result.enforcement_period_surcharges_also_chargeable = false
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
```

## Artículo 26.3 — la base sin importe: `$0.00` y `$0.01`

```catala
#[test]
declaration scope Test_Recargo_Base_Cero:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Recargo_Base_Cero:
  # Art. 26.3 y art. 27.2, párrafo segundo: el recargo se calcula sobre el importe a ingresar. Con
  # $0.00 no hay importe y el recargo es $0.00 aunque el tipo sea el 3 %.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals true
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-03-31|
  definition result.complete_months_of_delay equals 2
  definition result.amount_to_be_paid equals $0.00
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 0
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-02-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.surcharge_percentage = 3%
  assertion result.late_filing_surcharge = $0.00
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $0.00
  assertion result.interest_accrual_days = 0
```

```catala
#[test]
declaration scope Test_Recargo_Base_Un_Centimo:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Recargo_Base_Un_Centimo:
  # Art. 27.2, párrafo segundo: $0.01 × 1 % es una diezmilésima, que redondeada al céntimo es $0.00.
  # El único redondeo es el final del producto sobre el importe legal (ADR 003 §3.d).
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals true
  definition result.filing_deadline_date equals |2026-01-31|
  definition result.presentation_date equals |2026-02-28|
  definition result.complete_months_of_delay equals 0
  definition result.amount_to_be_paid equals $0.01
  definition result.surcharge_paid_within_voluntary_period equals true
  definition result.tax_debt_paid_within_voluntary_period equals true
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 0
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-02-01|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.surcharge_percentage = 1%
  assertion result.late_filing_surcharge = $0.00
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
```

## Artículo 27.2, párrafo tercero — la frontera de los 12 meses

```catala
#[test]
declaration scope Test_Doce_Meses_Dia_Anterior:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Doce_Meses_Dia_Anterior:
  # Art. 27.2, párrafo tercero: un día antes del término de los 12 meses todavía rige la escala del
  # párrafo primero: 1 % + 1 % × 11 meses completos = 12 % y el recargo excluye el interés.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2025-01-15|
  definition result.presentation_date equals |2026-01-14|
  definition result.complete_months_of_delay equals 11
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 0
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2025-01-16|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.surcharge_percentage = 12%
  assertion result.late_filing_surcharge = $300.00
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
  assertion result.interest_accrual_start_date = Absent
```

```catala
#[test]
declaration scope Test_Doce_Meses_Dia_Del_Aniversario:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Doce_Meses_Dia_Del_Aniversario:
  # Art. 27.2, párrafo tercero: el propio día del duodécimo aniversario del término del plazo todavía
  # está dentro de los 12 meses (ADR 018 §7.2): sigue la escala y el interés sigue excluido.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2025-01-15|
  definition result.presentation_date equals |2026-01-15|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 0
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2025-01-16|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.surcharge_percentage = 13%
  assertion result.late_filing_surcharge = $325.00
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
```

```catala
#[test]
declaration scope Test_Quince_Por_Ciento_Tasa_No_Acreditada:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Quince_Por_Ciento_Tasa_No_Acreditada:
  # Art. 27.2, párrafo tercero: el día siguiente al término de los 12 meses estrena el 15 por ciento
  # ($375.00) y, en esa rama, los intereses se exigen desde ese mismo día. Art. 26.6: el tipo del
  # interés no está en `sources/`, así que el expediente no lo acredita; el estado lo dice y el
  # importe no se publica. Un $0.00 aquí diría que no se debe nada y el texto no dice eso.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2025-01-15|
  definition result.presentation_date equals |2026-01-16|
  definition result.complete_months_of_delay equals 12
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 1
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2025-01-16|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.surcharge_percentage = 15%
  assertion result.late_filing_surcharge = $375.00
  assertion result.interest_excluded_by_surcharge_regime = false
  assertion result.interest_status = InterestDueRateNotAccredited
  assertion result.interest_accrual_start_date = Present content |2026-01-16|
  assertion result.default_interest_amount = Absent
```

```catala
#[test]
declaration scope Test_Quince_Por_Ciento_Tasa_Acreditada:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Quince_Por_Ciento_Tasa_Acreditada:
  # Arts. 26.3 y 26.6: con un tramo acreditado de 54 días al 5 % sobre $2,500.00 el interés es
  # $2,500.00 × 54 × 5 % ÷ 365 = $18.49. El tipo es un hecho sintético del expediente: no sale del
  # BOE y el módulo no lo escribe.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2025-01-15|
  definition result.presentation_date equals |2026-03-10|
  definition result.complete_months_of_delay equals 13
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 54
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2025-01-16|
  definition result.accredited_interest_rate_segments equals Present content [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-01-16|
      -- segment_end_date: |2026-03-10|
      -- segment_days: 54
      -- applicable_interest_rate: 5% }
  ]
  definition result.interest_segments_cover_accrual_period equals true
  assertion result.surcharge_percentage = 15%
  assertion result.interest_status = InterestDueAndComputed
  assertion result.interest_accrual_start_date = Present content |2026-01-16|
  assertion result.default_interest_amount = Present content $18.49
```

```catala
#[test]
declaration scope Test_Tramos_Que_No_Cubren_El_Periodo:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Tramos_Que_No_Cubren_El_Periodo:
  # El expediente aporta un tramo pero no acredita que cubra el período de devengo: el importe no se
  # publica. El módulo no aproxima el tipo ni supone que el tramo vale para todo el período.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2025-01-15|
  definition result.presentation_date equals |2026-03-10|
  definition result.complete_months_of_delay equals 13
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 54
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2025-01-16|
  definition result.accredited_interest_rate_segments equals Present content [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-01-16|
      -- segment_end_date: |2026-03-10|
      -- segment_days: 54
      -- applicable_interest_rate: 5% }
  ]
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.interest_status = InterestDueRateNotAccredited
  assertion result.default_interest_amount = Absent
```

## Artículo 26.2.b) in fine — el requerimiento previo y las dilaciones de la Administración

```catala
#[test]
declaration scope Test_Requerimiento_Previo_Interes_Desde_El_Vencimiento:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Requerimiento_Previo_Interes_Desde_El_Vencimiento:
  # Art. 27.1, párrafo segundo: con requerimiento previo no hay recargo del art. 27, así que el
  # interés del art. 26.2.b) se exige sin la salvedad y desde el día que el llamador acredita. Los
  # dos hechos no se confunden: el régimen del art. 27 no excluye el interés porque no hay régimen.
  definition result.prior_administrative_requirement equals true
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.presentation_date equals |2026-03-10|
  definition result.complete_months_of_delay equals 1
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 49
  definition result.administration_delays equals []
  definition result.interest_accrual_start_date_general equals |2026-01-21|
  definition result.accredited_interest_rate_segments equals Present content [
    Lgt_late_payment_interest.LgtInterestRateSegment {
      -- segment_start_date: |2026-01-21|
      -- segment_end_date: |2026-03-10|
      -- segment_days: 49
      -- applicable_interest_rate: 5% }
  ]
  definition result.interest_segments_cover_accrual_period equals true
  assertion result.late_filing_surcharge_applies = false
  assertion result.enforcement_period_surcharges_also_chargeable = false
  assertion result.late_filing_surcharge = $0.00
  assertion result.surcharge_reduction_amount = $0.00
  assertion result.reduced_surcharge_amount = $0.00
  assertion result.interest_excluded_by_surcharge_regime = false
  assertion result.interest_status = InterestDueAndComputed
  assertion result.interest_accrual_start_date = Present content |2026-01-21|
  assertion result.default_interest_amount = Present content $16.78
```

```catala
#[test]
declaration scope Test_Dilacion_Imputable_A_La_Administracion:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationCharge

scope Test_Dilacion_Imputable_A_La_Administracion:
  # Art. 26.4: los días de una dilación imputable a la Administración no devengan interés. De 54 días
  # de retraso, 10 son de la dilación del plazo de resolución, así que quedan 44 días de devengo.
  definition result.prior_administrative_requirement equals false
  definition result.presented_after_statutory_deadline equals true
  definition result.paid_or_requested_deferral_at_presentation equals false
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.presentation_date equals |2026-03-10|
  definition result.complete_months_of_delay equals 1
  definition result.amount_to_be_paid equals $2,500.00
  definition result.surcharge_paid_within_voluntary_period equals false
  definition result.tax_debt_paid_within_voluntary_period equals false
  definition result.instalment_granted_with_guarantee equals false
  definition result.liquidation_derived_from_late_declaration equals true
  definition result.sanction_suspension_before_voluntary_period_end equals false
  definition result.executive_or_reduced_enforcement_surcharge_chargeable equals false
  definition result.interest_delay_days equals 50
  definition result.administration_delays equals [
    Lgt_late_payment_interest.LgtAdministrationDelay {
      -- delay_start_date: |2026-02-01|
      -- delay_end_date: |2026-02-10|
      -- delay_days: 10
      -- delay_kind: AssessmentDeadline }
  ]
  definition result.interest_accrual_start_date_general equals |2026-01-21|
  definition result.accredited_interest_rate_segments equals Absent
  definition result.interest_segments_cover_accrual_period equals false
  assertion result.interest_accrual_days = 40
  assertion result.interest_excluded_days = 10
  assertion result.interest_status = InterestExcludedByLateFilingSurcharge
```

## Artículos 66, 67 y 68 — el estado del derecho

```catala
#[test]
declaration scope Test_Prescripcion_Plazo_En_Curso:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Prescripcion_Plazo_En_Curso:
  # Art. 67.1.a): el plazo empieza el día siguiente al término del plazo de presentación, de modo que
  # el 20 de enero de 2026 da día inicial 21 de enero de 2026. Art. 66: cuatro años, que publica el
  # módulo del plazo. Con el vencimiento acreditado y sin ningún acto interruptivo, el derecho no
  # consta interrumpido y sigue vivo en la fecha de referencia.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-01-21|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2026-03-10|
  assertion result.prescription_years = 4
  assertion result.prescription_start_date = Present content |2026-01-21|
  assertion result.prescription_expiry_date = Present content |2030-01-21|
  assertion result.interruption_occurred = false
  assertion result.restart_state = NoInterruption
  assertion result.prescription_restart_date = Absent
  assertion result.effective_prescription_expiry_date = Present content |2030-01-21|
  assertion result.right_status = PrescriptionPeriodRunning
```

```catala
#[test]
declaration scope Test_Prescripcion_Sin_Vencimiento_Acreditado:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Prescripcion_Sin_Vencimiento_Acreditado:
  # Arts. 66 y 68: el día inicial consta, pero el vencimiento del plazo no está acreditado en el
  # expediente. El estado lo dice: no es «no prescrito» ni un cero, es que el derecho no se puede
  # declarar vivo ni extinguido con lo que hay.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Absent
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2026-03-10|
  assertion result.prescription_start_date = Present content |2026-01-21|
  assertion result.prescription_expiry_date = Absent
  assertion result.restart_state = NoInterruption
  assertion result.right_status = PrescriptionNotAccredited
```

```catala
#[test]
declaration scope Test_Prescripcion_El_Dia_Del_Vencimiento:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Prescripcion_El_Dia_Del_Vencimiento:
  # Arts. 66 y 68: el día del vencimiento el plazo todavía no ha transcurrido; la frontera se prueba
  # en el día anterior, el propio día y el siguiente.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-01-21|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2030-01-21|
  assertion result.right_status = PrescriptionPeriodRunning
```

```catala
#[test]
declaration scope Test_Prescripcion_Dia_Siguiente_Al_Vencimiento:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Prescripcion_Dia_Siguiente_Al_Vencimiento:
  # Arts. 66 y 68: un día después del vencimiento acreditado y sin acto interruptivo, el derecho está
  # extinguido.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-01-21|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2030-01-22|
  assertion result.right_status = PrescriptionExpired
```

```catala
#[test]
declaration scope Test_Acto_Posterior_Al_Vencimiento:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Acto_Posterior_Al_Vencimiento:
  # Art. 68.1 y ADR 054 §1: un acto posterior al vencimiento no interrumpe un plazo que ya estaba
  # extinguido. El estado del reinicio lo dice y el derecho está prescrito.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2030-06-30|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-01-21|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2030-07-01|
  assertion result.interruption_occurred = true
  assertion result.restart_state = PrescriptionAlreadyExpired
  assertion result.prescription_restart_date = Absent
  assertion result.right_status = PrescriptionExpired
```

```catala
#[test]
declaration scope Test_Acto_Interruptivo_Sin_Vencimiento_Del_Nuevo_Plazo:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Acto_Interruptivo_Sin_Vencimiento_Del_Nuevo_Plazo:
  # Arts. 68.1 y 68.6: el acto acreditado antes del vencimiento reinicia el cómputo el día siguiente.
  # El vencimiento del plazo nuevo es otro hecho que hay que acreditar: sin él el estado es
  # `PrescriptionNotAccredited`, no «no prescrito».
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2029-12-31|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-01-21|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2030-06-30|
  assertion result.restart_state = Restarted
  assertion result.prescription_restart_date = Present content |2030-01-01|
  assertion result.right_status = PrescriptionNotAccredited
```

```catala
#[test]
declaration scope Test_Acto_Interruptivo_Con_Vencimiento_Del_Nuevo_Plazo:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Acto_Interruptivo_Con_Vencimiento_Del_Nuevo_Plazo:
  # Arts. 68.1 y 68.6: con el vencimiento del plazo reiniciado acreditado, el derecho sigue vivo en la
  # fecha de referencia.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2029-12-31|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2030-01-21|
  definition result.accredited_restarted_prescription_expiry_date equals Present content |2034-01-01|
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2030-06-30|
  assertion result.restart_state = Restarted
  assertion result.prescription_expiry_date = Present content |2030-01-21|
  assertion result.effective_prescription_expiry_date = Present content |2034-01-01|
  assertion result.right_status = PrescriptionPeriodRunning
```

```catala
#[test]
declaration scope Test_Regla_De_Devoluciones_Sin_Fecha_De_Relleno:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Regla_De_Devoluciones_Sin_Fecha_De_Relleno:
  # Art. 67.1.c) y ADR 043 §2: si la regla elegida consume una fecha que no consta, no se publica día
  # inicial y no se rellena con la fecha del plazo de presentación, que es el hecho de otra letra.
  definition result.prescribed_right equals RequestRefunds
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Absent
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2026-03-10|
  assertion result.prescription_start_date = Absent
  assertion result.right_status = PrescriptionNotAccredited
```

```catala
#[test]
declaration scope Test_Regla_De_Devoluciones_Con_Fecha:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Regla_De_Devoluciones_Con_Fecha:
  # Art. 67.1.c): con la fecha acreditada, el día inicial es el siguiente al vencimiento del plazo de
  # devolución. El 29 de febrero bisiesto es la fecha de frontera del cómputo (ADR 003, D-2).
  definition result.prescribed_right equals RequestRefunds
  definition result.start_rule equals RequestRefundFromRefundDeadline
  definition result.filing_deadline_date equals |2026-02-28|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Present content |2024-02-29|
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals []
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Present content |2028-03-01|
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2026-12-31|
  assertion result.prescription_start_date = Present content |2024-03-01|
  assertion result.right_status = PrescriptionPeriodRunning
```

```catala
#[test]
declaration scope Test_Acto_Sin_Vencimiento_Del_Plazo_En_Curso:
  output result scope Lgt_voluntary_regularisation.LgtRegularisationPrescriptionCheck

scope Test_Acto_Sin_Vencimiento_Del_Plazo_En_Curso:
  # Arts. 66 y 68 y ADR 044 §3: con un acto acreditado y sin el vencimiento del plazo en curso no se
  # puede saber si el acto interrumpió un plazo vivo o uno extinguido, así que el estado del reinicio
  # es `AwaitingExpiryAccreditation` y el derecho queda `PrescriptionNotAccredited`. No es «prescrito»
  # ni «no prescrito»: es que el expediente no lo acredita.
  definition result.prescribed_right equals DetermineTaxDebtByAssessment
  definition result.start_rule equals AssessmentFromFilingDeadline
  definition result.filing_deadline_date equals |2026-01-20|
  definition result.voluntary_period_end_date equals |2026-03-05|
  definition result.accrual_date equals Absent
  definition result.refund_deadline_date equals Absent
  definition result.latest_collection_action_notice_date equals Absent
  definition result.responsibility_facts_date equals Absent
  definition result.interruptive_acts equals [Lgt_prescription_interruption.LgtInterruptiveAct {
    -- act_date: |2029-12-31|
    -- act_kind: AdministrationAssessmentAction }]
  definition result.firm_resolution_notice_date equals Absent
  definition result.prosecutor_file_return_notice_date equals Absent
  definition result.insolvency_conclusion_firm_date equals Absent
  definition result.convenio_approval_date equals Absent
  definition result.debt_subject_to_convenio equals false
  definition result.convenio_debt_exigible_date equals Absent
  definition result.accredited_prescription_expiry_date equals Absent
  definition result.accredited_restarted_prescription_expiry_date equals Absent
  definition result.administrative_court_suspension_agreed equals false
  definition result.obligation_is_joint_shared equals false
  definition result.claim_limited_to_one_obligor equals false
  definition result.connected_obligations_with_different_taxation equals false
  definition result.reference_date equals |2030-06-30|
  assertion result.interruption_occurred = true
  assertion result.restart_state = AwaitingExpiryAccreditation
  assertion result.prescription_restart_date = Absent
  assertion result.effective_prescription_expiry_date = Absent
  assertion result.right_status = PrescriptionNotAccredited
```
